from .schema import InterviewEvaluationState
from crewai.flow import Flow, start
from core.models import InterviewSession, AnswerEvaluation
from core.crews.answer_evaluation.crew import AnswerEvaluationCrew
import json
from core.utils import parse_json_output

class InterviewEvaluationFlow(Flow[InterviewEvaluationState]):
    @start()
    async def evaluate_answers(self):
        # TODO: run AnswerEvaluationCrew with kickoff_async and the five inputs,
        # then parse_json_output(result.raw) into self.state.evaluation_output,
        # On JSONDecodeError, log it and store {"error": "..."}.
        result = await (
            AnswerEvaluationCrew().crew().kickoff_async(
                inputs={
                    "job_title": self.state.job_title,
                    "job_description": self.state.job_description,
                    "required_skills": self.state.required_skills,
                    "screening_report": self.state.screening_report,
                    "qa_pairs": self.state.qa_pairs,
                }
            )
        )
        try:
            self.state.evaluation_output = parse_json_output(result.raw)
        except json.JSONDecodeError as exc:
            self.state.evaluation_output = {
                "error": "Invalid JSON returned by answer evaluation agent"
            }

        return self.state.evaluation_output   
        
    def kickoff(self, session_id):
        session = InterviewSession.objects.select_related(
            "job_position","screening_result").get(pk=session_id)
        # TODO 1: fill the state from session.job_position and 
        #         session.screening_result.raw_report (json.dumps it).
        # TODO 2: build qa_pairs from session.answer.all(), e.g.
        #         "Q1 (technical): ...\nA1: ...\n\nQ2 (behavioral): ..."
        self.state.screening_report = json.dumps(session.screening_result.raw_report
            if session.screening_result else {})
        
        self.state.session_id = session.id
        self.state.job_title = session.job_position.title
        self.state.job_description = session.job_position.description
        self.state.required_skills = ", ".join(session.job_position.required_skills or [])
        
        answers = session.answers.all().order_by("order")

        self.state.qa_pairs = "\n\n".join(
            f"Q{answer.order} ({answer.category}): {answer.question_text}\n"
            f"A{answer.order}: {answer.answer_text}"
            for answer in answers
        )
        super().kickoff()
        return self._persist(session)

    def _persist(self, session):
        report = self.state.evaluation_output or {}

        interview_score = float(report.get("interview_score", 0))
        interview_score = max(0.0, min(100.0, interview_score))

        if session.screening_result:
            screening_score = float(session.screening_result.score)
            final_score = (0.4 * screening_score+ 0.6 * interview_score)
        else:
            final_score = interview_score

        final_score = round(final_score, 1)
        
        recommendation = str(report.get("recommendation", "hold")).strip().lower()

        if recommendation not in {"hire", "hold", "reject"}:
            recommendation = "hold"
            
        evaluation = AnswerEvaluation.objects.create(
            session=session,
            per_answer=report.get("answers", []),
            interview_score=interview_score,
            final_score=final_score,
            strengths=report.get("strengths", []),
            concerns=report.get("concerns", []),
            final_recommendation=recommendation,
            summary=report.get("summary", ""),
            raw_report=report,
        )
        
        session.status = "evaluated"
        session.save(update_fields=["status"])
        
        return evaluation