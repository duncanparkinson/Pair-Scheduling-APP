import json

import pytest

from core.models import Tag


@pytest.mark.django_db
def test_current_user_profile_get_authenticated(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="sara",
        email="sara@example.com",
        password="securepass123",
        role="trainee",
        status="active",
    )
    client.login(username="sara", password="securepass123")

    response = client.get("/api/profile/")
    assert response.status_code == 200

    data = response.json()
    assert data["email"] == "sara@example.com"
    assert data["role"] == "trainee"
    assert data["status"] == "active"


@pytest.mark.django_db
def test_current_user_profile_get_unauthenticated(client):
    response = client.get("/api/profile/")
    assert response.status_code == 403


@pytest.mark.django_db
def test_current_user_profile_patch_updates_role(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="emiliano",
        email="emiliano@example.com",
        password="strongpass456",
        role="trainee",
        status="active",
    )
    client.login(username="emiliano", password="strongpass456")

    response = client.patch(
        "/api/profile/", data={"role": "volunteer"}, content_type="application/json"
    )
    assert response.status_code == 200

    data = response.json()
    user.refresh_from_db()
    assert user.role == "volunteer"
    # Ensure response reflects the change
    assert data["role"] == "volunteer"


@pytest.mark.django_db
def test_current_user_profile_patch_invalid_role(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="kaska",
        email="kaska@example.com",
        password="securepass678",
        role="trainee",
        status="active",
    )
    client.login(username="kaska", password="securepass678")

    response = client.patch(
        "/api/profile/",
        data={"role": "hacker"},  # invalid role
        content_type="application/json",
    )
    assert response.status_code == 400

    data = response.json()
    assert "role" in data

    assert data["role"][0] == '"hacker" is not a valid choice.'


@pytest.mark.django_db
def test_profile_get_includes_tags(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="tags-read", email="tags-read@example.com", password="pw"
    )
    python = Tag.objects.create(name="Python", category="language")
    user.tags.add(python)
    client.login(username="tags-read", password="pw")

    response = client.get("/api/profile/")
    assert response.status_code == 200
    data = response.json()
    assert data["tags"] == [{"id": python.id, "name": "Python", "category": "language"}]


@pytest.mark.django_db
def test_profile_patch_replaces_tag_ids(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="tags-write", email="tags-write@example.com", password="pw"
    )
    python = Tag.objects.create(name="Python", category="language")
    java = Tag.objects.create(name="Java", category="language")
    user.tags.add(python)
    client.login(username="tags-write", password="pw")

    response = client.patch(
        "/api/profile/",
        data=json.dumps({"tag_ids": [java.id]}),
        content_type="application/json",
    )
    assert response.status_code == 200
    user.refresh_from_db()
    assert list(user.tags.values_list("id", flat=True)) == [java.id]


@pytest.mark.django_db
def test_profile_patch_rejects_unknown_tag_id(client, django_user_model):
    user = django_user_model.objects.create_user(
        username="tags-bad", email="tags-bad@example.com", password="pw"
    )
    client.login(username="tags-bad", password="pw")

    response = client.patch(
        "/api/profile/",
        data=json.dumps({"tag_ids": [9999]}),
        content_type="application/json",
    )
    assert response.status_code == 400
    assert "tag_ids" in response.json()
