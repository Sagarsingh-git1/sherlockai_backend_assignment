from django.urls import path
from .views import RegistrationAPIView,ProfileAPIView,ProfileUpdateAPIView,LogoutAPIView,GoogleLoginAPIView,google_signup
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView

urlpatterns=[
    path('register/', RegistrationAPIView.as_view(),name='register'),

    path('login/',TokenObtainPairView.as_view(),name='login'),

    path('token/refresh/',TokenRefreshView.as_view(),name='token-refresh'),

    path('view_profile/',ProfileAPIView.as_view(),name='view-profile'),

    path('update_profile/',ProfileUpdateAPIView.as_view(),name='update-profile'),

    path('logout/',LogoutAPIView.as_view(),name='logout'),

    path('google_signup/',google_signup, name='google-signup' ),

    path('google_login/',GoogleLoginAPIView.as_view(),name='goole-login')

]