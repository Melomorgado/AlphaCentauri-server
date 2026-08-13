#account/models.py
from django.db import models

class Role(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Account(models.Model):
    id = models.AutoField(primary_key=True) # SERIAL PRIMARY KEY
    role = models.ForeignKey(Role, on_delete=models.CASCADE, null = True)
    username = models.CharField(max_length=100, unique= True)
    password = models.CharField(max_length= 100)
    codename = models.CharField(max_length=100, unique=True)
    first_name = models.CharField(max_length=100, blank = True, null=True)
    last_name = models.CharField(max_length=100, blank = True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class PlanetClass(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class PlanetDiscovery(models.Model):
    id = models.AutoField(primary_key=True)
    planet_class = models.ForeignKey(PlanetClass, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    planet_name = models.CharField(max_length=100)
    galaxy = models.CharField(max_length=100)
    star_system = models.CharField(max_length=100)
    description = models.TextField()
    discovery_date = models.DateField()
    cover_image = models.CharField(max_length = 100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
