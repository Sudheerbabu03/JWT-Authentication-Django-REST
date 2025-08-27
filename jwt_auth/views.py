from django.shortcuts import render
from jwt_auth.serializers import UserSerializer
from jwt_auth.models import Users
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated,AllowAny


class Registrationview(APIView):
    def post(self,request):
        data=request.data
        serializer=UserSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"User registerd"},status=201)
        return Response({"error":serializer.errors},status=400)
    


class LoginView(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        data=request.data
        user=Users.objects.get(id=data['id'])
        if not user:
            return Response({"error":str(Users.DoesNotExist)},status=404)
        refresh=RefreshToken.for_user(user)
        return Response({"User":user.name,"refresh":str(refresh),"access":str(refresh.access_token)},status=200)
    

class TestAuth(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):

        data=request.user
        serializer=UserSerializer(data)
        return Response(serializer.data)
        
        