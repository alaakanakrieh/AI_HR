from core.models import Department
from rest_framework import serializers

class DepartmentSerializer(serializers.ModelSerializer):

  class Meta:
    model = Department
    fields = '__all__'
    read_only_fields = ('id', 'created_at')
    extra_kwargs = {
                'full_name': {
                    'error_messages': {'unique': 'A candidate with this full name already exists.'}}
    }
    