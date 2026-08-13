from rest_framework import serializers
from .models import Account
from django.contrib.auth.hashers import make_password


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = '__all__'

    def create(self, validated_data):
        raw_password = validated_data['password']

        if raw_password:
            validated_data['password'] = make_password(raw_password)

        return super().create(validated_data)
