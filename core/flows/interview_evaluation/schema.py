from pydantic import BaseModel
from typing import Optional, Dict

class InterviewEvaluationState(BaseModel):
    
    session_id: Optional[int] = None
    
    #inputs --> Called Identifiers
    job_title: str = ""
    job_description: str = ""
    required_skills: str = ""
    screening_report: str = ""
    qa_pairs: str = ""
    
    #output
    evaluation_output: Dict = {}
    