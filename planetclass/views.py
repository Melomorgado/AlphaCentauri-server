from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PlanetClassSerializer
from .models import PlanetClass

class PlanetClassCreate(APIView):
    def post(self, request):
        serializer = PlanetClassSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(

                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PlanetClassList(APIView):
    def get(self, request):
        try:
            planetclass_list = PlanetClass.objects.all()
            serializer = PlanetClassSerializer(planetclass_list, many=True)
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )
        except PlanetClass.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

class PlanetClassUpdate(APIView):
    def put(self, request, pk):
        try:
            planetclass_update = PlanetClass.objects.get(pk=id)
            serializer = PlanetClassSerializer(planetclass_update, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    serializer.data,
                    status=status.HTTP_200_OK
                )
        except PlanetClass.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

class PlanetClassDelete(APIView):
    def delete(self, request, pk):
        try:
            planetclass_delete = PlanetClass.objects.get(pk=id)
            planetclass_delete.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except PlanetClass.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
