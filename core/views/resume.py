from core.models import Resume
from core.serializers import ResumeSerializer
from rest_framework import viewsets
from rest_framework.parsers import FormParser, MultiPartParser

class ResumeViewSet(viewsets.ModelViewSet):
  queryset = (Resume.objects.select_related('candidate').all().order_by('-uploaded_at'))
  serializer_class = ResumeSerializer
  parser_classes = (MultiPartParser, FormParser)
