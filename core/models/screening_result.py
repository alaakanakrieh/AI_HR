from django.db import models
from django.db.models.fields import FloatField
from core.models.job_position import JobPosition
from core.models.candidate import Candidate
from django.core.validators import MaxValueValidator, MinValueValidator

class ScreeningResult(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE,related_name="screening_results")
    job_position = models.ForeignKey(JobPosition, on_delete=models.CASCADE)
    score = FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    strengths = models.TextField()
    missing_skills = models.TextField()
    recommendation = models.CharField(choices=[('proceed', 'Proceed'), ('hold', 'Hold'), ('reject', 'Reject')], max_length=200)
    summary = models.TextField()
    raw_report = models.JSONField(default=list)
    generated_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.candidate} - {self.job_position.title} - {self.score} - {self.missing_skills} - {self.recommendation} "
   