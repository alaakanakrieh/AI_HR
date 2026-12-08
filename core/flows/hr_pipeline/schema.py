# Here to sync all the informations together
from pydantic import BaseModel
from typing import Optional, Dict


class HRPipelineState(BaseModel):
    
    candidate_id: Optional[int] = None
    job_position_id: Optional[int] = None
    
    #inputs --> Called Identifiers
    candidate_resume: str = ""
    job_title: str = ""
    job_description: str = ""
    required_skills: str = ""
    
    #outputs
    screening_output: Dict = {}
    interview_output: Optional[Dict] = None
    final_output: Dict = {}
    