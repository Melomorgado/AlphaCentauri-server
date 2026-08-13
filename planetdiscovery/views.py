from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PlanetDiscoverySerializer
from .models import PlanetDiscovery


class PlanetDiscoveryCreate(APIView):
    def post(self, request):
        serializer = PlanetDiscoverySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PlanetDiscoveryList(APIView):
    def get(self, request):
        try:
            planets = PlanetDiscovery.objects.all()
            serializer = PlanetDiscoverySerializer(planets, many=True)
            return Response(serializer.data)
        except PlanetDiscovery.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

class PlanetDiscoveryEdit(APIView):
    def put(self, request, id):
        planetdiscover = PlanetDiscovery.objects.get(id=id)
        serializer = PlanetDiscoverySerializer(planetdiscover, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PlanetDiscoveryDelete(APIView):
    def delete(self, request, id):
        try:
            planetdiscover = PlanetDiscovery.objects.get(id=id)
            planetdiscover.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except PlanetDiscovery.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)





