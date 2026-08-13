#accounts/views.py
from rest_framework import status
from accounts.models import Account, Role, PlanetClass, PlanetDiscovery

from accounts.serializers import AccountSerializer, RoleSerializer
from accounts import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

class AccountListCreateView(APIView):
    def get(self, request):
        accounts = Account.objects.all()
        serializer = AccountSerializer(accounts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AccountSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )



    
class AccountListDetailView(APIView):
    def delete(self, request, id):
        try:
            account = Account.objects.get(id = id)
            account.delete()
            return Response(status = status.HTTP_204_NO_CONTENT)
        except Account.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)
    def get(self, request, id):
        try:
            serializer = AccountSerializer(data = request.data)
            account = Account.objects.get(id = id)
            return Response(
                serializer.data,
                status = status.HTTP_200_GOOD
            )
        except Account.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)


    def put(self, request, id):
        account = Account.objects.get(id = id)
        serializer = AccountSerializer(instance = account, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )


        

        

class RoleListCreateView(APIView):
    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many = True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RoleSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )

class RoleListDetailView(APIView):
    def get(self, request, id):
        try:
            role = Role.objects.get(id = id)
            serializer = RoleSerializer(role, many = True)
            return Response(serializer.data)
        except Role.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)

    def put(self, request, id):
        role = Role.objects.get(id = id)
        serializer = RoleSerializer(instance = role, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )
    def delete(self, request, id):
        try:
            role = Role.objects.get(id = id)
            role.delete()
            return Response(status = status.HTTP_204_NO_CONTENT)
        except Role.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)



    

class PlanetClassCreateView(APIView):
    def get(self, request):
        try:
            planets =  PlanetClass.objects.all()
            serializer = serializers.PlanetClassSerializer(planets, many = True)
            return Response(serializer.data)
        except Exception as e:
            return Response(status = status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def post(self, request):
        serializer = serializers.PlanetClassSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(status = status.HTTP_400_BAD_REQUEST)

class PlanetClassDetailView(APIView):
    def get(self, request, id):
        try:
            planetClass = PlanetClass.objects.get(id = id)
            serializer = PlanetClassSerializer(planetClass, many = True)
            return Response(serializer.data)
        except PlanetClass.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)
    def put(self, request, id):
        planetClass = PlanetClass.objects.get(id = id)
        serializer = PlanetClassSerializer(instance = planetClass, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_201_CREATED
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, id):
        try:
            planetClass = PlanetClass.objects.get(id = id)
            planetClass.delete()
            return Response(status = status.HTTP_204_NO_CONTENT)
        except PlanetClass.DoesNotExist:
            return Response(status = status.HTTP_404_NO_CONTENT)



class PlanetDiscoveryCreateView(APIView):
    def get(self, request):
        try:
            pd  = PlanetDiscovery.objects.all()
            serializer = serializers.PlanetDiscoverySerializer(pd, many = True)
            return Response(
                serializer.data,
                status = status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                status = status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
            serializer = serializers.PlanetDiscoverySerializer(data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    serializer.data,
                    status = status.HTTP_201_CREATED
                )  
            return Response(status = status.HTTP_400_BAD_REQUEST)

class PlanetDiscoveryDetailView(APIView):
    def get(self, request, id):
        try:
            planetDiscovery = PlanetDiscovery.objects.get(id = id)
            serializer = PlanetDiscoverySerializer(planetDiscovery, many = True)
            return Response(serializer.data,
                            status = status.HTTP_200_OK)
        except PlanetDiscovery.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)

    def put(self, request, id):
        planetDiscovery = PlanetDiscovery.objects.get(id = id)
        serializer = PlanetDiscoverySerializer(instance = planetDiscovery, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status = status.HTTP_200_OK
            )
        return Response(
            status = status.HTTP_400_BAD_REQUEST
        )
    def delete(self, request, id):
        try:
            planetDiscovery = PlanetDiscovery.objects.get(id = id)
            planetDiscovery.delete()
            return Response(status = status.HTTP_204_NO_CONTENT)
        except PlanetDiscovery.DoesNotExist:
            return Response(status = status.HTTP_404_NOT_FOUND)



    
            

