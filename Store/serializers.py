from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Store

class StoreSerializer(serializers.ModelSerializer):
    # Clients can read the owner, but only the server can assign it.
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    def validate_price(self, value):
        # Prevent negative prices from reaching the database.
        if value < 0:
            raise serializers.ValidationError("Price cannot be negative.")
        return value

    class Meta:
        model = Store
        fields = [
            "user",
            "name",
            "description",
            "price",
            "created_at"
        ]


class UserSerializer(serializers.ModelSerializer):
    stores = serializers.PrimaryKeyRelatedField(
        many=True,
        read_only=True,
        source="store_set",
    )

    class Meta:
        model = User
        fields = ["id", "username", "stores"]