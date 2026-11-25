from core.models import JobPosition
from core.serializers import JobPositionSerializer
from rest_framework import viewsets

class JobPositionViewSet(viewsets.ModelViewSet):
  queryset = (JobPosition.objects.select_related('department').all().order_by('-created_at'))
  serializer_class = JobPositionSerializer
