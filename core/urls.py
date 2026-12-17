from django.urls import path
#from rest_framework import routers

#router = routers.DefaultRouter()
#router.register(r'candidates', PostViewSet)

from core import views
from core.views import TwilioWhatsAppWebhookView
from core.views.interview_views import (SendInterviewView, InterviewSessionDetailView)

urlpatterns = [
    path("departments/", views.create_department, name="create-department"),
    path("job-positions/", views.create_job_position, name="create-job-position"),
    path("candidates/", views.create_candidate, name="create-candidate"),
    path("resumes/", views.upload_resume, name="upload-resume"),
    path(
        "interviews/",
        views.SendInterviewView.as_view(),
        name="send-interview",
    ),
    path(
        "interviews/<int:pk>/",
        views.InterviewSessionDetailView.as_view(),
        name="interview-session-detail",
    ),
    path(
        "screening-results/<int:pk>/",
        views.get_screening_result,
        name="view-screening-result",
    ),
    path(
        "interview-question-sets/<int:pk>/",
        views.get_interview_question_set,
        name="view-interview-questions",
    ),
    
    path(
        "whatsapp/webhook/",
        TwilioWhatsAppWebhookView.as_view(),
        name="whatsapp-webhook",
    ),
    
    path(
        "interviews/<int:pk>/answers/",
        views.RecordAnswerView.as_view(),
        name="record-interview-answer",
    ),
        
    path(
        "interviews/<int:pk>/evaluate/",
        views.EvaluateInterviewView.as_view(),
        name="evaluate-interview",
    ),
] 
# urlpatterns += router.urls
