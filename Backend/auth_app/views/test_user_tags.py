"""Test-only helper that replaces a user's tags. Gated on DEBUG."""

from django.conf import settings
from django.http import Http404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from core.models import Tag, User


@method_decorator(csrf_exempt, name="dispatch")
class TestUserTagsView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        if not settings.DEBUG:
            raise Http404

        email = request.data.get("email")
        tag_ids = request.data.get("tag_ids", [])
        if not email:
            return Response(
                {"error": "email is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"error": "user not found"}, status=status.HTTP_404_NOT_FOUND
            )

        tags = list(Tag.objects.filter(id__in=tag_ids))
        if len(tags) != len(tag_ids):
            return Response(
                {"error": "one or more tag ids unknown"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.tags.set(tags)
        return Response(
            {
                "email": user.email,
                "tag_ids": list(user.tags.values_list("id", flat=True)),
            },
            status=status.HTTP_200_OK,
        )
