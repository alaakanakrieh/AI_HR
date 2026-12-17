import logging
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from core.models import Candidate, JobPosition, InterviewSession
from core.services.interview_session_service import InterviewSessionService
from core.services.whatsapp import WhatsAppService
from core.serializers import SendInterviewSerializer, InterviewSessionSerializer, RecordAnswerSerializer, AnswerEvaluationSerializer

logger = logging.getLogger(__name__)

class SendInterviewView(APIView):
    """
    POST /api/interviews/send/
    Body:
    {
        "candidate_id": 1,
        "job_position_id": 2
    }
    Creates an interview session and attempts to send
    the invitation through WhatsApp.
    """
    
    def post(self, request, *args, **kwargs):

        serializer = SendInterviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        candidate = get_object_or_404(Candidate, pk=serializer.validated_data["candidate_id"])

        job_position = get_object_or_404(JobPosition, pk=serializer.validated_data["job_position_id"])

        try:
            session, invite_text = InterviewSessionService.send_invite(candidate, job_position)

        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)

        except Exception:
            logger.exception("Unexpected error while creating interview session")
            return Response({"detail": "An unexpected error occurred while creating the interview."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        warning = None

        if WhatsAppService.can_send():
            try:
                WhatsAppService.send(f"whatsapp:{session.candidate_number}",invite_text)
            except Exception as exc:
                logger.exception("Failed to send interview invitation")
                warning = f"Invite not delivered: {exc}"
        else:
            warning = "The interview session was created, but the WhatsApp invitation could not be delivered."

        response_data = {
            "session": InterviewSessionSerializer(session).data,
            "invite_text": invite_text,
        }

        if warning:
            response_data["warning"] = warning

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )
        

class InterviewSessionDetailView(APIView):
    def get(self, request, pk, *args, **kwargs):

        session = get_object_or_404(InterviewSession, pk=pk)
        serializer = InterviewSessionSerializer(session)
        return Response(serializer.data, status=status.HTTP_200_OK)

class RecordAnswerView(APIView):
    def post(self, request, pk, *args, **kwargs):
        session = get_object_or_404(InterviewSession, pk=pk)

        serializer = RecordAnswerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            result = InterviewSessionService.record_reply(session, serializer.validated_data["text"])
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception:
            logger.exception("Unexpected error while recording interview answer")
            return Response({"detail": "An unexpected error occurred while recording the answer."},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(result, status=status.HTTP_200_OK)
    
class EvaluateInterviewView(APIView):
    def post(self, request, pk, *args, **kwargs):
        session = get_object_or_404(InterviewSession, pk=pk)

        try:
            evaluation = InterviewSessionService.evaluate(session)

        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)

        except Exception:
            logger.exception("Unexpected error during interview evaluation")
            return Response({"detail": "An unexpected error occurred during interview evaluation."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(AnswerEvaluationSerializer(evaluation).data, status=status.HTTP_200_OK)