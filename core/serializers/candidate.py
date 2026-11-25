from rest_framework import serializers
from core.models.candidate import Candidate

class CandidateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Candidate
        fields = ['id', 'full_name', 'email', 'phone','created_at']
        read_only_fields = ['id', 'created_at']
        extra_kwargs = {
            'full_name': {
                'error_messages': {'unique': 'A candidate with this full name already exists.'}
            },
        }
