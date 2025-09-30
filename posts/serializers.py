from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    """
    Serializer for Post model.

    Handles serialization/deserialization of Post objects.
    - created_datetime is read-only (auto-generated)
    - id is read-only (auto-incremented)
    """

    class Meta:
        model = Post
        fields = ['id', 'username', 'title', 'content', 'created_datetime']
        read_only_fields = ['id', 'created_datetime']


class PostUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating Post model.

    Only allows updating title and content.
    Cannot modify id, username, or created_datetime.
    """

    class Meta:
        model = Post
        fields = ['title', 'content']

    def validate(self, data):
        """
        Ensure at least one field (title or content) is provided for update.
        """
        if not data:
            raise serializers.ValidationError("At least one field (title or content) must be provided.")
        return data