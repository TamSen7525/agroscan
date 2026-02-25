from rest_framework import serializers
from classifications.models import Classification
from users.serializers import UserSerializer


class ClassificationSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    original_image_url = serializers.SerializerMethodField()
    result_image_url = serializers.SerializerMethodField()

    class Meta:
        model = Classification
        fields = [
            "id", "owner", "team", "title",
            "original_image", "result_image",
            "original_image_url", "result_image_url",
            "status", "error_message",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "owner", "status", "result_image", "error_message", "created_at", "updated_at"]
        extra_kwargs = {
            "original_image": {"write_only": True},
        }

    def get_original_image_url(self, obj):
        request = self.context.get("request")
        if obj.original_image and request:
            return request.build_absolute_uri(obj.original_image.url)
        return None

    def get_result_image_url(self, obj):
        request = self.context.get("request")
        if obj.result_image and request:
            return request.build_absolute_uri(obj.result_image.url)
        return None


class ClassificationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classification
        fields = ["title", "original_image", "team"]
