from core.models import Resume
from rest_framework import serializers

class ResumeSerializer(serializers.ModelSerializer):
  candidate_name = serializers.CharField(source='candidate.full_name', read_only=True)

  class Meta:
    model = Resume
    fields = ('id', 'candidate', 'candidate_name', 'file', 'uploaded_at')
    read_only_fields = ('id', 'uploaded_at')

  # Only allow PDF or DOCX resumes
  def validate_file(self, value):
    if not value.name.lower().endswith(('.pdf', '.docx')):
      raise serializers.ValidationError('Only PDF and DOCX files are allowed.')
    return value
