import pytest
from datetime import datetime, timezone

from core.models import SlotRule, Tag, User


@pytest.fixture
def volunteer(db):
    return User.objects.create_user(username="vol", email="vol@x.com", password="pw")


@pytest.mark.django_db
class TestSlotRuleTags:
    def test_slot_rule_can_have_descriptive_tags(self, volunteer):
        rule = SlotRule.objects.create(
            volunteer=volunteer,
            start_time=datetime(2026, 5, 1, 10, 0, tzinfo=timezone.utc),
        )
        python = Tag.objects.create(name="Python", category="language")
        pairing = Tag.objects.create(name="pairing", category="activity")
        rule.tags.add(python, pairing)
        assert set(rule.tags.all()) == {python, pairing}

    def test_slot_rule_offered_to_tags_empty_by_default(self, volunteer):
        rule = SlotRule.objects.create(
            volunteer=volunteer,
            start_time=datetime(2026, 5, 1, 10, 0, tzinfo=timezone.utc),
        )
        assert rule.offered_to_tags.count() == 0

    def test_slot_rule_offered_to_tags_restricts_audience(self, volunteer):
        rule = SlotRule.objects.create(
            volunteer=volunteer,
            start_time=datetime(2026, 5, 1, 10, 0, tzinfo=timezone.utc),
        )
        cohort_tag = Tag.objects.create(name="ITP-Mar-2026", category="cohort")
        rule.offered_to_tags.add(cohort_tag)
        assert list(rule.offered_to_tags.all()) == [cohort_tag]
