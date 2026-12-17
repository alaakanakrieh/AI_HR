from django.db import models
from .interview_session import InterviewSession

class InterviewAnswers(models.Model):
    class Category(models.TextChoices):
        TECHNICAL = "technical", "Technical"
        BEHAVIORAL = "behavioral", "Behavioral"
        FOLLOW_UP = "follow_up", "Follow Up"
        
    session = models.ForeignKey(InterviewSession, on_delete=models.CASCADE, related_name="answers")
    order = models.PositiveIntegerField(default=0)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.TECHNICAL)
    question_text = models.TextField(blank=True)
    answer_text = models.TextField(blank=True)
    answered_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = "answers"
        ordering = ["order"]
        unique_together = ("session", "order")
        
    def __str__(self):
        return f"total_questions: len{self.question_text}"