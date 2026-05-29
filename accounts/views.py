
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser,FormParser
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegistrationSerializer,ProfileSerializer,ProfileUpdateSerializer

from google.oauth2 import id_token
from google.auth.transport import requests
from django.conf import settings
from .models import User
from django.shortcuts import render

# Create your views here.

class RegistrationAPIView(APIView):

    parser_classes=[MultiPartParser,FormParser]
    def get(self,request):
        return Response({'message':'Get method allowed'},status=status.HTTP_200_OK)

    def post(self,request):

        serializer=RegistrationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Registration successful.'},status=status.HTTP_201_CREATED)
        
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            
class ProfileAPIView(APIView):

    permission_classes=[IsAuthenticated]

    def get(self,request):
        serializer=ProfileSerializer(request.user)
        return Response(serializer.data,status=status.HTTP_200_OK)

class ProfileUpdateAPIView(APIView):

    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser,FormParser]

    def patch(self,request):
        
        serializer=ProfileUpdateSerializer(instance=request.user,data=request.data,partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Details updated successfully!","data":serializer.data},status=status.HTTP_200_OK)
        
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class LogoutAPIView(APIView):

    permission_classes=[IsAuthenticated]

    def post(self,request):
        try:
            refresh=request.data['refresh']

            token=RefreshToken(refresh)

            token.blacklist()

            return Response({'message':'Logged out successfully!'},status=status.HTTP_205_RESET_CONTENT)
        
        except Exception as e:

            return Response({'message':'Invalid Token'},status=status.HTTP_400_BAD_REQUEST)
        


class GoogleLoginAPIView(APIView):

    def post(self,request):

       
        token=request.data.get("token")

        if not token:
            return Response({"error":"Google token required!"},status=status.HTTP_400_BAD_REQUEST)
        
        try:
            idinfo=id_token.verify_oauth2_token(
                token,
                requests.Request(),
                settings.GOOGLE_CLIENT_ID
            )

            email=idinfo.get("email")

            if not email:
                return Response(
                    {"error": "Email not provided by Google!"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            email_verified=idinfo.get("email_verified")
            if not email_verified:
                return Response(
                    {"error":"Email Address not verified!"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            first_name=idinfo.get("given_name","")
            last_name=idinfo.get("family_name","")


            user,created=User.objects.get_or_create(
                email=email,
                defaults={
                    "username":email.split("@")[0],
                    "first_name":first_name,
                    "last_name":last_name
                }
            )

            print("email-->",email)
            print('created-->',created)

            refresh=RefreshToken.for_user(user)

            return Response(
                {"access":str(refresh.access_token),
                 "refresh":str(refresh)},
                 status=status.HTTP_200_OK
            )

        except ValueError as e:
            return Response({"error":str(e)},status=status.HTTP_400_BAD_REQUEST)




def google_signup(request):
    return render(request,'google_signup.html',{"google_client_id":settings.GOOGLE_CLIENT_ID})

    





    
    
    