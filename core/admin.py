from atexit import register
from django.contrib import admin
from .models import Candidate, Department, InterviewQuestionSet, JobPosition, Resume, ScreeningResult

# this is the default way to register models in the admin dashboard 
# admin.site.register(Post)

# Custumizations for the admin dashboard
# this method is used by the programmers.
@admin.register(Candidate) # this called admin decorator, it is used to register the model with the admin site
class CandidateAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone", "created_at")
    search_fields = ("full_name", "email", "phone")

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)
    
@admin.register(InterviewQuestionSet)
class Interview_Question_SetAdmin(admin.ModelAdmin):
    list_display = ("id", "candidate", "job_position", "screening_result", "generated_at")
    list_filter = ("job_position",)
    search_fields = ("candidate__full_name", "job_position__title")
    list_select_related = ("candidate", "job_position")
    
@admin.register(JobPosition)
class Job_PositionAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "department", "created_at")
    list_filter = ("department",)
    search_fields = ("title", "description")
    list_select_related = ("department",)

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("id", "candidate", "file", "uploaded_at")
    search_fields = ("candidate__full_name", "candidate__email")
    list_select_related = ("candidate",)
    
@admin.register(ScreeningResult)
class Screening_ResultAdmin(admin.ModelAdmin):
    list_display = ("id", "candidate", "job_position", "score", "recommendation", "generated_at")
    list_filter = ("recommendation", "job_position")
    search_fields = ("candidate__full_name", "job_position__title")
    list_select_related = ("candidate", "job_position")

#admin.site.register(Category)
#admin.site.register(Comment)