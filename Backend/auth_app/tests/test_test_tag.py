import pytest
from django.test import override_settings
from rest_framework.test import APIClient

from core.models import Tag


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
class TestTestTagEndpoint:
    url = "/auth/test-tag/"

    @override_settings(DEBUG=True)
    def test_creates_tag(self, api_client):
        response = api_client.post(
            self.url,
            {"name": "Python", "category": "language"},
            format="json",
        )
        assert response.status_code == 200
        assert response.data["name"] == "Python"
        assert response.data["category"] == "language"
        assert Tag.objects.count() == 1

    @override_settings(DEBUG=True)
    def test_is_idempotent(self, api_client):
        api_client.post(
            self.url,
            {"name": "Python", "category": "language"},
            format="json",
        )
        response = api_client.post(
            self.url,
            {"name": "Python", "category": "language"},
            format="json",
        )
        assert response.status_code == 200
        assert Tag.objects.count() == 1

    @override_settings(DEBUG=False)
    def test_not_available_in_production(self, api_client):
        response = api_client.post(
            self.url,
            {"name": "Python", "category": "language"},
            format="json",
        )
        assert response.status_code == 404
