from crewai.flow import Flow, start, listen, or_, router
from core.models import ScreeningResult, InterviewQuestionSet, Resume, Candidate, JobPosition
from core.services import ResumeParser
from .schema import HRPipelineState
from core.crews import ResumeScreeningCrew, InterviewQuestionCrew
from core.utils import parse_json_output
import json

VALID_RECOMMENDATIONS = {"proceed", "hold", "reject"}

class HrPipelineFlow(Flow[HRPipelineState]):
    
    @start() # this is the first step of the flow
    async def screen_resume(self):
        result = await (
            ResumeScreeningCrew().crew().kickoff_async(
                inputs={
                    "candidate_resume": self.state.candidate_resume,
                    "job_title": self.state.job_title,
                    "job_description": self.state.job_description,
                    "required_skills": self.state.required_skills
                }
            )
        )
        try:
            self.state.screening_output = parse_json_output(result.raw)
        except json.JSONDecodeError as exc:
            self.state.screening_output = {"error": f"Invalid JSON returned by screen resume agent"}
        return self.state.screening_output
    
    @router(screen_resume)
    def route_by_recommendation(self):
        """Send the flow down one branch based on the screening recommendation"""
        rec = self.state.screening_output.get("recommendation")
        if not rec:
            raise ValueError("Screening result does not contain a recommendation.")

        return rec.strip().lower()  # proceed | hold | reject

    @listen(or_("proceed","hold"))
    async def generate_questions(self):
        result = await (
            InterviewQuestionCrew().crew().kickoff_async(
                inputs={
                    "candidate_resume": self.state.candidate_resume,
                    "job_title": self.state.job_title,
                    "job_description": self.state.job_description,
                    "screening_report": json.dumps(self.state.screening_output)
                }
            )
        )
        try:
            self.state.interview_output = parse_json_output(result.raw)
        except json.JSONDecodeError as exc:
            self.state.interview_output = {"error": f"Invalid JSON returned by interview question agent"}
        return self.state.interview_output

    @listen("reject")
    def handle_reject(self):
        """Rejected: no interview questions are generated"""
        return self.state.final_output

    # this function is for compiling results, and to make this we will make another listen function
    @listen(generate_questions)
    def compile_results(self):
        self.state.final_output = {
            "screening_report": self.state.screening_output,
            "interview_questions": None,
        }
        return self.state.final_output
    
    # @staticmethod is a decorator that tells Python that a method belongs to a class but does not need access to the class itself or to an instance of that class.
    @staticmethod
    def _load_inputs_from_db(candidate_id,job_position_id):
        # We need something to extract the PDF or Word file (Resume) and return it's informations. --> We need to create the service folder
        candidate = Candidate.objects.get(pk=candidate_id)
        job_position = JobPosition.objects.get(pk=job_position_id)
        resume = (
            Resume.objects.filter(candidate=candidate)
            .order_by("-uploaded_at")
            .first()
        )
        
        if resume is None:
            raise ValueError(f"Candidate {candidate.full_name} has no uploaded resume.")
        
        resume_text = ResumeParser.extract_text(resume.file)
        
        if not resume_text:
            raise ValueError(f"Uploaded resume of {candidate.full_name} appears to be empty.")
        
        return candidate, resume_text, job_position
    
    # This function is to write the results from the screening report and the interview questions into the database.
    def _persist_results(self, candidate, job_position):

        report = self.state.screening_output or {}
        recommendation = str(report.get("recommendation", "hold")).lower().strip()
        if recommendation not in VALID_RECOMMENDATIONS:
            recommendation = "hold"
            
        screening = ScreeningResult.objects.create(
            candidate=candidate,
            job_position=job_position,
            score=float(report.get("score", 0)),
            strengths=report.get("strengths", []),
            missing_skills=report.get("missing_skills", []),
            recommendation=recommendation,
            summary=report.get("summary", ""),
            raw_report=report,
        )
        
        questions = self.state.interview_output
        if not questions:
            return screening, None
        
        question_set = InterviewQuestionSet.objects.create(
            candidate=candidate,
            job_position=job_position,
            screening_result=screening,
            technical_questions=questions.get("technical_questions", []),
            behavioral_questions=questions.get("behavioral_questions", []),
            follow_up_questions=questions.get("follow_up_questions", []),
        )
        return screening, question_set
    
    # This function is to run the entire flow, and it will be called from the view. --> Called Kickoff function
    def kickoff(
            self,
            candidate_id=None,
            job_position_id=None,
            candidate_resume="",
            job_title="",
            job_description="",
            required_skills="",
            persist=None):

        candidate = job_position = None

        # This will extract the informations from the database.
        if candidate_id is not None and job_position_id is not None:
            candidate, resume_text, job_position = self._load_inputs_from_db(candidate_id, job_position_id)
            self.state.candidate_id = candidate.id
            self.state.job_position_id = job_position.id
            self.state.candidate_resume = resume_text
            self.state.job_title = job_position.title
            self.state.job_description = job_position.description
            self.state.required_skills = ", ".join(job_position.required_skills or [])

            if persist is None:
                persist = True
        else:
            self.state.candidate_resume = candidate_resume
            self.state.job_title = job_title
            self.state.job_description = job_description
            self.state.required_skills = required_skills
            persist = False

        # this is what makes all the run.
        super().kickoff()

        if persist and candidate is not None and job_position is not None:
            self._persist_results(candidate, job_position)

        return self.state.final_output
    
    
    
# The difference between using the async and not using it: 
# Without async (Synchronous): Normally, Python executes instructions sequentially. It waits for each function to finish before moving to the next one.
# With async (Asynchronous): With async and await, Python can handle other tasks while waiting for an operation to finish.