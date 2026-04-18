import pytest
from django.db import IntegrityError

from core.models import Tag, User


@pytest.mark.django_db
class TestTagModel:
    def test_str_includes_category_and_name(self):
        tag = Tag.objects.create(name="Python", category="language")
        assert str(tag) == "language:Python"

    def test_name_and_category_unique_together(self):
        Tag.objects.create(name="Python", category="language")
        with pytest.raises(IntegrityError):
            Tag.objects.create(name="Python", category="language")

    def test_same_name_different_category_allowed(self):
        Tag.objects.create(name="staff", category="role")
        Tag.objects.create(name="staff", category="cohort")
        assert Tag.objects.count() == 2


@pytest.mark.django_db
class TestUserTags:
    def test_user_can_have_multiple_tags(self):
        user = User.objects.create_user(username="u", email="u@x.com")
        python = Tag.objects.create(name="Python", category="language")
        staff = Tag.objects.create(name="staff", category="role")
        user.tags.add(python, staff)
        assert set(user.tags.all()) == {python, staff}

    def test_tag_reverse_lookup_to_users(self):
        tag = Tag.objects.create(name="Python", category="language")
        a = User.objects.create_user(username="a", email="a@x.com")
        b = User.objects.create_user(username="b", email="b@x.com")
        a.tags.add(tag)
        b.tags.add(tag)
        assert set(tag.users.all()) == {a, b}
