from django.db import models
from core.models.job_position import Job_Position

class Interview_Question_Set(models.Model):
    candidate = models.ForeignKey('core.Candidate', on_delete=models.CASCADE)
    job_position = models.ForeignKey(Job_Position, on_delete=models.CASCADE)
    screening_result = models.ForeignKey('core.Screening_Result', on_delete=models.CASCADE)
    technical_questions = models.JSONField()
    behavioral_questions = models.JSONField()
    follow_up_questions = models.JSONField()
    generated_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.job_position.title} - {self.technical_questions}"