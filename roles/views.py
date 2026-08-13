from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Role
from .serializers import RoleSerializer

class RoleView(APIView):
    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)

class RoleCreate(APIView):
    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RoleEdit(APIView):
    def put(self, request, pk):
        role = Role.objects.get(pk=pk)
        serializer = RoleSerializer(instance=role, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Reponse(
                status=status.HTTP_200_OK,
                data=serializer.data
            )

class RoleDelete(APIView):
    def delete(self, request, pk):
        role = Role.objects.get(pk=pk)
        role.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

