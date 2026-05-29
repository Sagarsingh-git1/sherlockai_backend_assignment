from rest_framework.response import Response
import requests
from rest_framework.views import APIView
from rest_framework import status


class WeatherAPIView(APIView):
    
    def get(self,request):

        response=requests.get("https://api.data.gov.sg/v1/environment/air-temperature")

        data=response.json()

        result=[]

        '''
        As the API is returning only one station and reading so no for loop is executed.
          if api returns more than 1 data for example 50 places and its reading then for loops 
          will be executed to fetch the data correctly
          
        '''

        if data['metadata']['stations'][0]['id']==data['items'][0]['readings'][0]['station_id']:
            result.append({
                "place":data['metadata']['stations'][0]["name"],
                "station_id":data['metadata']['stations'][0]['id'],
                "temperature":data['items'][0]['readings'][0]['value'],
                "latitude":data['metadata']['stations'][0]['location']['latitude'],
                "longitude":data['metadata']['stations'][0]['location']['longitude']

            })
            return Response(result)
        
        