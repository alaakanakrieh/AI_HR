from django.db import models
from core.models.job_position import JobPosition

class InterviewQuestionSet(models.Model):
    candidate = models.ForeignKey('core.Candidate', on_delete=models.CASCADE)
    job_position = models.ForeignKey(JobPosition, on_delete=models.CASCADE)
    screening_result = models.ForeignKey('core.ScreeningResult', on_delete=models.CASCADE)
    technical_questions = models.JSONField(default=list)
    behavioral_questions = models.JSONField(default=list)
    follow_up_questions = models.JSONField(default=list)
    generated_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.job_position.title} - {self.screening_result}"