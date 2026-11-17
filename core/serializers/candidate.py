from django.contrib.postgres import serializers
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

    def validate_full_name(self, value):
        """
        The database only blocks exact duplicates ("Technology" twice).
        Here we also block "technology" if "Technology" already exists.
        """
        value = value.strip()
        if Candidate.objects.filter(full_name__iexact=value).exists():
            raise serializers.ValidationError('A Candidate with this full_name already exists.')
        return value
