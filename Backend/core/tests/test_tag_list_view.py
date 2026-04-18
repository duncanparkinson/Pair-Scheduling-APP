import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from core.models import Tag, User


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(username="u", email="u@x.com", password="pw")


@pytest.mark.django_db
class TestTagListView:
    def get_url(self):
        return reverse("tag-list")

    def test_unauthenticated_is_rejected(self, api_client):
        response = api_client.get(self.get_url())
        assert response.status_code == 403

    def test_returns_all_tags_ordered_by_category_then_name(self, api_client, user):
        Tag.objects.create(name="Python", category="language")
        Tag.objects.create(name="Java", category="language")
        Tag.objects.create(name="staff", category="role")
        api_client.force_authenticate(user=user)
        response = api_client.get(self.get_url())
        assert response.status_code == 200
        payload = response.data
        assert [(t["category"], t["name"]) for t in payload] == [
            ("language", "Java"),
            ("language", "Python"),
            ("role", "staff"),
        ]
