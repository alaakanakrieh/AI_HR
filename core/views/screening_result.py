from core.models import Candidate, JobPosition, Resume, ScreeningResult
from core.serializers import ScreeningResultSerializer
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

class ScreeningResultViewSet(viewsets.ReadOnlyModelViewSet):
  queryset = (ScreeningResult.objects.select_related('candidate', 'job_position').all().order_by('generated_at'))
  serializer_class = ScreeningResultSerializer

  @api_view(['GET'])
  def run_screening(request, pk):
    candidate_id = request.data.get('candidate_id')
    job_id = request.data.get('job_position_id')

    if not candidate_id or not job_id:
      return Response(
          {'error': 'candidate_id and job_position_id are required.'},
          status=status.HTTP_400_BAD_REQUEST,
      )

    return Response(
        {'message': 'Ready to connect AI screening service.'},
        status=status.HTTP_200_OK,)
