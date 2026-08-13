from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .serializers import AccountSerializer
from .models import Account

class AccountView(APIView):
    def get(self, request):
        try:
            account = Account.objects.all()
            serializer = AccountSerializer(account, many=True)
            return Response(serializer.data)
        except Account.DoesNotExist:
            return Response(
                status=status.HTTP_404_NOT_FOUND
            )


class AccountCreate(APIView):
    def post(self, request):
        account = Account.objects.all()
        serializer = AccountSerializer(account, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccountEdit(APIView):
    def put(self, request, pk):
        account = Account.objects.get(pk=pk)
        serializer = AccountSerializer(account, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccountDelete(APIView):
    def delete(self, request, pk):
        account = Account.objects.get(pk=pk)
        account.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

