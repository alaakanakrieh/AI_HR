from atexit import register
from django.contrib import admin
from .models import Candidate, Department, InterviewQuestionSet, JobPosition, Resume, ScreeningResult

# this is the default way to register models in the admin dashboard 
#admin.site.register(Post)

# Custumizations for the admin dashboard
# this method is used by the programmers.
@admin.register(Candidate) # this called admin decorator, it is used to register the model with the admin site
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'created_at')
    list_filter = ('full_name', 'email', 'phone', 'created_at')
    search_fields = ( 'full_name', 'email', 'phone')
    ordering = ('full_name', 'email', 'phone')

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    list_filter = ('name', 'description', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name', 'description')
    
@admin.register(InterviewQuestionSet)
class Interview_Question_SetAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job_position', 'screening_result','generated_at')
    list_filter = ('candidate', 'job_position', 'screening_result','generated_at')
    search_fields = ('candidate__full_name', 'job_position__department__name', 'screening_result__summary', 'technical_questions')
    ordering = ['candidate__full_name']
    
@admin.register(JobPosition)
class Job_PositionAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'description', 'required_skills', 'created_at')
    list_filter = ('title', 'department', 'description', 'required_skills', 'created_at')
    search_fields = ('title', 'department__name', 'description','required_skills')
    ordering = ('title', 'department__name')

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'file', 'uploaded_at')
    list_filter = ('candidate', 'file', 'uploaded_at')
    search_fields = ('candidate__full_name', 'file')
    ordering = ('candidate__full_name', 'file')
    
@admin.register(ScreeningResult)
class Screening_ResultAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job_position', 'score', 'recommendation', 'generated_at')
    list_filter = ('candidate', 'job_position', 'score', 'recommendation', 'generated_at')
    search_fields = ('candidate__full_name', 'job_position__title', 'recommendation')
    ordering = ('candidate__full_name', 'job_position__title', 'score')

#admin.site.register(Category)
#admin.site.register(Comment)