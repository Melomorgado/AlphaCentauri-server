#account/serializer.py
from accounts.models import Account
from accounts.models import Role
from rest_framework import serializers
from accounts import models

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account 
        fields = '__all__'

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = '__all__'

class PlanetClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.PlanetClass
        fields = '__all__'

class PlanetDiscoverySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.PlanetDiscovery
        fields = '__all__'


