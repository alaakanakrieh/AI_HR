from django.db import models
from .job_position import JobPosition
from .interview_question_set import InterviewQuestionSet
from .candidate import Candidate

class InterviewSession(models.Model):
    class Status(models.TextChoices):
        INVITED = "invited", "Invited"
        IN_PROGRESS = "in_progress", "In Progress"
        COMPLETED = "completed", "Completed"
        EVALUATED = "evaluated", "Evaluated"
        CANCELLED = "cancelled", "Cancelled"
        
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name="interview_sessions")
    job_position = models.ForeignKey(JobPosition, on_delete=models.CASCADE, related_name="interview_sessions")
    question_set = models.ForeignKey(InterviewQuestionSet, on_delete=models.CASCADE, related_name="interview_sessions")
    screening_result = models.ForeignKey('ScreeningResult', on_delete=models.SET_NULL, null=True, related_name="interview_sessions")
    questions = models.JSONField(default=list)
    current_index = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.INVITED)
    candidate_number = models.CharField(max_length=30, db_index=True)
    hr_number = models.CharField(max_length=30, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True)
    
    class Meta:
        db_table = "interview_sessions"
        ordering = ["-completed_at"]
        
    def __str__(self):
        return f"total_questions: len{self.questions}"