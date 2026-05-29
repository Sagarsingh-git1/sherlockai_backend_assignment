from django.urls import path
from .views import CoinAPIView,CoinDetailAPIView,CoinGraphAPIView



urlpatterns=[
    
    path('all_coins/', CoinAPIView.as_view(),name='all-coins'),

    path('coin_detail/<str:symbol>/',CoinDetailAPIView.as_view(),name='coin-detail'),

    path('coin_graph/<str:symbol>/',CoinGraphAPIView.as_view(),name='coin-graph'),

]