from django.urls import path
from rest_framework import routers
from rest_framework.routers import DefaultRouter
#from .views import CandidateViewSet, DepartmentViewSet, InterviewQuestionSetViewSet, JobPositionViewSet, ResumeViewSet, ScreeningResultViewSet
from core.views import create_candidate, create_department
from core.views import generate
from core.serializers import ScreeningResultSerializer

router = routers.DefaultRouter()
#router.register(r'candidates', PostViewSet)

urlpatterns = [
    #path('posts/get_post/', get_posts, name='get_post'),
    path('candidate/', create_candidate, name='create_candidate'),
    path('department/', create_department, name='create_department'),
    path('interview_question_set/', generate, name='generate'),
    path('screening_result/', ScreeningResultSerializer, name='ScreeningResultSerializer')
    
    ] 
urlpatterns += router.urls
