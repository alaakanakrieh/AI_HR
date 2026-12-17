from ..models import ScreeningResult, InterviewQuestionSet, InterviewSession, InterviewAnswers
from .whatsapp import WhatsAppService
from django.utils import timezone
from django.db import transaction

class InterviewSessionService:
    @staticmethod
    def normalize_phone(raw: str) -> str:
        """'whatsapp:+962 79-123 4567' -> '+962791234567'."""
        phone = raw.strip()
        if phone.lower().startswith("whatsapp:"):
            phone = phone.split(":", 1)[1]

        phone = phone.replace(" ", "").replace("-", "")

        if phone.startswith("00"):
            phone = "+" + phone[2:]
        elif not phone.startswith("+"):
            phone = "+" + phone
        return phone

    @staticmethod
    def send_invite(candidate, job_position, hr_number: str = ""):
        """Create a session and return (session, invite_text)."""
        screening = ScreeningResult.objects.filter(candidate=candidate,job_position=job_position).order_by("-generated_at").first()
        
        try:
            latest_screening_result = ScreeningResult.objects.filter(candidate=candidate,job_position=job_position).latest('generated_at')
        except ScreeningResult.DoesNotExist:
            raise ValueError("Run screening first.")
        
        if latest_screening_result.recommendation == "reject":
           raise ValueError("Candidate was rejected at screening.")
        
        if not candidate.phone or not candidate.phone.strip():
            raise ValueError("Candidate has no phone number.")
                
        try:
            latest_interview_question_set = InterviewQuestionSet.objects.filter(candidate=candidate,job_position=job_position).latest('generated_at')
        except InterviewQuestionSet.DoesNotExist:
            raise ValueError
        
        if InterviewSession.objects.filter(candidate=candidate, status__in=[InterviewSession.Status.INVITED, InterviewSession.Status.IN_PROGRESS]).exists():
            raise ValueError("An interview session already exists for this candidate.")
        
        # Flatten means taking multiple separate lists and combining them into one single list.
        question_set = InterviewQuestionSet.objects.filter(candidate=candidate, job_position=job_position).order_by("-generated_at").first()
        questions = []
        for question in question_set.technical_questions:
            questions.append({"category": "technical","text": question})

        for question in question_set.behavioral_questions:
            questions.append({"category": "behavioral","text": question})

        for question in question_set.follow_up_questions:
            questions.append({"category": "follow_up","text": question})
        
        candidate_number = InterviewSessionService.normalize_phone(candidate.phone)
        hr_number = InterviewSessionService.normalize_phone(hr_number) if hr_number else ""
        
        session = InterviewSession.objects.create(
            candidate=candidate,
            job_position=job_position,
            question_set=question_set,
            screening_result=latest_screening_result,
            questions=questions,
            current_index=0,
            status=InterviewSession.Status.INVITED,
            candidate_number=candidate_number,
            hr_number=hr_number
        )     
           
        invite_text = (
        f"Hi {candidate.full_name}, you've been invited to a short "
        f"written interview for {job_position.title} "
        f"({len(questions)} questions). "
        f"Reply START when you're ready."
        )   
        return session, invite_text
        
    @staticmethod
    def find_active_session(from_number: str):
        """Return the invited/in_progress session for this phone, or None."""
        return (InterviewSession.objects.filter(
            candidate_number=InterviewSessionService.normalize_phone(from_number),
            status__in=[InterviewSession.Status.INVITED, InterviewSession.Status.IN_PROGRESS,],)
        .order_by("-created_at").first())

    # session: The current interview session.
    # text: The message received from the candidate.
    @staticmethod
    def record_reply(session, text: str) -> dict:
        """Handle one candidate message. Return {"reply": str, "finished": bool}."""

        questions = session.questions
        message = text.strip()
        if session.status == InterviewSession.Status.INVITED:
            if message.upper() == "START":
                session.status = InterviewSession.Status.IN_PROGRESS
                session.started_at = timezone.now()
                session.current_index = 0
                session.save()
                return {"reply": questions[0]["text"], "finished": False}
            else:
                return {"reply":"Reply START when you're ready", "finished": False}
            
        if session.status == InterviewSession.Status.IN_PROGRESS:
            current_question = questions[session.current_index]
            if not message:
                return {"reply": current_question["text"], "finished": False}
        
            with transaction.atomic():

                InterviewAnswers.objects.create(
                    session=session,
                    order=session.current_index,
                    category=current_question["category"],
                    question_text=current_question["text"],
                    answer_text=message
                )
            
                if session.current_index == len(questions) - 1:
                    session.status = InterviewSession.Status.COMPLETED
                    session.completed_at = timezone.now()
                    session.save()
                    return {"reply": "Thank you, that's everything. HR will be in touch.","finished": True}
                else:
                    session.current_index += 1
                    session.save()
            
            return {"reply": questions[session.current_index]["text"], "finished": False}
          
    @staticmethod
    def evaluate(session):
        """Run the evaluation flow and return the AnswerEvaluation."""
        if session.status != InterviewSession.Status.COMPLETED:
            raise ValueError(
                "Interview session must be completed before evaluation."
            )

        from core.flows.interview_evaluation.flow import InterviewEvaluationFlow

        InterviewEvaluationFlow().kickoff(session_id=session.id)
        session.refresh_from_db()
        return session.evaluation
        
    @staticmethod
    def format_question(session) -> str:
        """'Question 3 of 12 (technical):\n<text>'""" 
        
    @staticmethod
    def format_evaluation_for_hr(evaluation) -> str:
        """The WhatsApp message HR receives at the end."""
        
        session = evaluation.session
        screening = ScreeningResult.objects.filter(candidate=session.candidate, job_position=session.job_position).order_by('-generated_at').first()
        evaluation = session.evaluation
        
        if screening is None:
            raise ValueError("No screening result found for this candidate and job.")
        
        return {
            "candidate_name": session.candidate.full_name,
            "job": session.job_position.title,
            "screening_score": screening.score,
            "interview_score": evaluation.interview_score,
            "final_score": evaluation.final_score,
            "recommendation": evaluation.final_recommendation,
            "strengths": evaluation.strengths,
            "concerns": evaluation.concerns,
            "summary": evaluation.summary,
        }