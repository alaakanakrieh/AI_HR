from django.forms import models
from core.models.department import Department

class Job_Position(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = [models.CharField(max_length=100) for _ in range(5)]  # List of required skills
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    