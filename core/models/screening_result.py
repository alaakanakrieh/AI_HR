from django.db import models
from core.models.job_position import Job_Position
from core.models.candidate import Candidate

class Screening_Result(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    job_position = models.ForeignKey(Job_Position, on_delete=models.CASCADE)
    score = models.FloatField(0.0, 100.0)
    strengths = models.TextField()
    missing_skills = models.TextField()
    recommendation = models.CharField(choices=[('proceed', 'Proceed'), ('hold', 'Hold'), ('reject', 'Reject')], max_length=200)
    summary = models.TextField()
    raw_report = models.FileField(upload_to='screening_reports/')
    generated_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.candidate} - {self.job_position.title} - {self.score} - {self.strengths} - {self.missing_skills} - {self.recommendation} - {self.summary}"
   