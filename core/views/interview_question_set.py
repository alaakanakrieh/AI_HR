from core.models import InterviewQuestionSet
from core.serializers import InterviewQuestionSetSerializer
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.decorators import api_view

class InterviewQuestionSetViewSet(viewsets.ReadOnlyModelViewSet):
  queryset = (InterviewQuestionSet.objects.select_related('candidate', 'job_position', 'screening_result').all().order_by('-generated_at'))
  serializer_class = InterviewQuestionSetSerializer

@api_view(['POST'])
def generate(request):
  screening_id = request.data.get('screening_result_id')

  if not screening_id:
    return Response(
        {'error': 'screening_result_id is required.'},
        status=status.HTTP_400_BAD_REQUEST,
    )

  return Response(
      {'message': 'Ready to connect AI question generator.'},
      status=status.HTTP_200_OK,
  )
