from core.models import ScreeningResult
from rest_framework import serializers

class ScreeningResultSerializer(serializers.ModelSerializer):
  candidate_name = serializers.CharField(source='candidate.full_name', read_only=True)
  job_title = serializers.CharField(source='job_position.title', read_only=True)

  class Meta:
    model = ScreeningResult
    fields = '__all__'
    read_only_fields = ('id','score','strengths','weaknesses','summary','recommendation','generated_at')
