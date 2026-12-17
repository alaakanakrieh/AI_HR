from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from .interview_session import InterviewSession

class AnswerEvaluation(models.Model):
    class Recommendation(models.TextChoices):
        HIRE = "hire", "Hire"
        HOLD = "hold", "Hold"
        REJECT = "reject", "Reject"
        
    session = models.OneToOneField(InterviewSession, on_delete=models.CASCADE, related_name="evaluation")
    per_answer = models.JSONField(default=list)
    interview_score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)],)
    final_score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)],)
    strengths = models.JSONField(default=list)
    concerns = models.JSONField(default=list)
    final_recommendation = models.CharField(max_length=30, choices=Recommendation.choices, default=Recommendation.HIRE)
    summary = models.TextField(blank=True)
    raw_report = models.JSONField(default=dict)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "evaluation"
        ordering = ["-generated_at"]
        
    def __str__(self):
        return f"The Report: {self.raw_report}"