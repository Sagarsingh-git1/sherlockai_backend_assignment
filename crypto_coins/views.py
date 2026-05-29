from rest_framework.response import Response
from rest_framework import status
import requests
from rest_framework.views import APIView

class CoinAPIView(APIView):
    def get(self,request):
        response=requests.get("https://api.binance.com/api/v3/ticker/24hr")

        return Response(response.json())
    

class CoinDetailAPIView(APIView):

    def get(self,request,symbol):

        response=requests.get("https://api.binance.com/api/v3/ticker/24hr")

        data=response.json()

        for coin in data:
            trend=""
            if coin["symbol"]==symbol.upper():

                change=float(coin["priceChangePercent"])
                
                if change>0:
                    trend="UP"
                elif change<0:
                    trend="DOWN"
                else:
                    trend="NO_CHANGE"
                    
                return Response({
                    "symbol":coin["symbol"],
                    "last_price":coin["lastPrice"],
                    "change_percentage":coin['priceChangePercent'],
                    "trend":trend
                })
            
        return Response({"error":f"Coin with symbol: {symbol.upper()} not found!"},status=status.HTTP_404_NOT_FOUND)


class CoinGraphAPIView(APIView):
    
    def get(self,request,symbol):
        response=requests.get("https://api.binance.com/api/v3/klines",params={
            "symbol":symbol.upper(),
            "interval":"1h",
            "limit":24
        })
        
        data=response.json()
        
        if isinstance(data,dict) and 'code' in data:
            return Response({"error":data['msg']},status=status.HTTP_404_NOT_FOUND)

        result=[]

        for candlestick in data:
            result.append({
                "open_time":candlestick[0],
                "open_price":candlestick[1],
                "high_price":candlestick[2],
                "low_price":candlestick[3],
                "close_price":candlestick[4]
            })

            return Response(result)
        





                
                
        

    