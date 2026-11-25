from django.db import models
from core.models.department import Department

class JobPosition(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE,related_name="department")
    title = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    