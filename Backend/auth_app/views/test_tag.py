"""Test-only tag creation endpoint. Gated on DEBUG so it 404s in production."""

from django.conf import settings
from django.http import Http404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from core.models import Tag


@method_decorator(csrf_exempt, name="dispatch")
class TestTagView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        if not settings.DEBUG:
            raise Http404

        name = request.data.get("name")
        category = request.data.get("category")
        if not name or not category:
            return Response(
                {"error": "name and category are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        tag, _ = Tag.objects.get_or_create(name=name, category=category)
        return Response(
            {"id": tag.id, "name": tag.name, "category": tag.category},
            status=status.HTTP_200_OK,
        )
