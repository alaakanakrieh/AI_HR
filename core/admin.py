from atexit import register
from django.contrib import admin
from .models import Candidate, Department, InterviewQuestionSet, JobPosition, Resume, ScreeningResult, AnswerEvaluation, InterviewAnswers, InterviewSession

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

@admin.register(AnswerEvaluation)
class Answer_EvaluationAdmin(admin.ModelAdmin):
    list_display = ("id", "session", "interview_score", "final_score", "final_recommendation", "generated_at")
    list_filter = ("final_recommendation", "session")
    search_fields = ("session", "interview_score")
    list_select_related = ("session", "interview_score")

@admin.register(InterviewAnswers)
class Interview_AnswersAdmin(admin.ModelAdmin):
    list_display = ("id", "session", "order", "category", "answered_at")
    list_filter = ("id", "session", "order", "category", "answered_at")
    search_fields = ("session", "order", "category")
    list_select_related = ("session", "order", "category")

@admin.register(InterviewSession)
class Interview_SessionAdmin(admin.ModelAdmin):
    list_display = ("id", "candidate", "job_position", "questions", "status", "completed_at")
    list_filter = ("id", "candidate", "job_position", "questions", "status", "completed_at")
    search_fields = ("candidate", "job_position", "questions")
    list_select_related = ("candidate", "job_position", "questions")


#admin.site.register(Category)
#admin.site.register(Comment)