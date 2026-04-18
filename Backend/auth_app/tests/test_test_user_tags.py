import pytest
from django.test import override_settings
from rest_framework.test import APIClient

from core.models import Tag, User


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(username="vol", email="vol@x.com", password="pw")


@pytest.mark.django_db
class TestTestUserTagsEndpoint:
    url = "/auth/test-user-tags/"

    @override_settings(DEBUG=True)
    def test_sets_user_tags(self, api_client, user):
        python = Tag.objects.create(name="Python", category="language")
        java = Tag.objects.create(name="Java", category="language")
        response = api_client.post(
            self.url,
            {"email": user.email, "tag_ids": [python.id, java.id]},
            format="json",
        )
        assert response.status_code == 200
        assert set(user.tags.values_list("id", flat=True)) == {python.id, java.id}

    @override_settings(DEBUG=True)
    def test_replaces_existing_tags(self, api_client, user):
        python = Tag.objects.create(name="Python", category="language")
        java = Tag.objects.create(name="Java", category="language")
        user.tags.set([python])
        api_client.post(
            self.url,
            {"email": user.email, "tag_ids": [java.id]},
            format="json",
        )
        assert list(user.tags.values_list("id", flat=True)) == [java.id]

    @override_settings(DEBUG=True)
    def test_rejects_unknown_tag(self, api_client, user):
        response = api_client.post(
            self.url,
            {"email": user.email, "tag_ids": [9999]},
            format="json",
        )
        assert response.status_code == 400

    @override_settings(DEBUG=False)
    def test_not_available_in_production(self, api_client, user):
        response = api_client.post(
            self.url,
            {"email": user.email, "tag_ids": []},
            format="json",
        )
        assert response.status_code == 404
