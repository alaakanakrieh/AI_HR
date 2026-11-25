from core.models import InterviewQuestionSet
from rest_framework import serializers

class InterviewQuestionSetSerializer(serializers.ModelSerializer):
  candidate_name = serializers.CharField(source='candidate.full_name', read_only=True)
  job_title = serializers.CharField(source='jobposition.title', read_only=True)

  class Meta:
    model = InterviewQuestionSet
    fields = '__all__'
    read_only_fields = ('id','technical_questions','behavioral_questions','follow_up_questions','generated_at')