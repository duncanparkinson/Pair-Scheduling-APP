from rest_framework import serializers

from .models import Tag, User
from .serializers.tag_serializer import TagSerializer


class UserSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        write_only=True,
        required=False,
        source="tags",
    )

    class Meta:
        model = User

        # Fields that will be exposed in the API (GET / PATCH responses)
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "role",
            "group",
            "status",
            "last_login",
            "date_joined",
            "is_active",
            "is_staff",
            "is_superuser",
            "tags",
            "tag_ids",
        ]

        read_only_fields = [
            "id",
            "last_login",
            "date_joined",
            "is_staff",
            "is_superuser",
        ]

    def validate_role(self, value):
        """
        Validate that the role value is one of the allowed options,
        It runs automatically when serializer.is_valid() is called
        """
        allowed_roles = {"volunteer", "trainee", "admin"}
        if value not in allowed_roles:
            raise serializers.ValidationError("Invalid role.")
        return value

    def validate_status(self, value):
        """
        Validate that the status value is one of the allowed options.
        """
        allowed_statuses = {"active", "disable", "banned"}
        if value not in allowed_statuses:
            raise serializers.ValidationError("Invalid status.")
        return value

    def validate_email(self, value):
        """
        Ensure email is unique across users
        """
        qs = User.objects.filter(email=value)

        # If updating an existing user, exclude itself from the check
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError("A user with this email already exists.")

        return value

    def create(self, validated_data):
        """
        create method (only for testing)
        Since authentication is handled via Google, we do NOT handle passwords here

        This method is used when
        POST /api/users/  (for testing because users will be created via Google auth)
        """
        tags = validated_data.pop("tags", None)
        user = User(**validated_data)

        # Prevent password-based login
        user.set_unusable_password()

        # Save user to database
        user.save()

        if tags is not None:
            user.tags.set(tags)

        return user

    def update(self, instance, validated_data):
        tags = validated_data.pop("tags", None)
        user = super().update(instance, validated_data)
        if tags is not None:
            user.tags.set(tags)
        return user
