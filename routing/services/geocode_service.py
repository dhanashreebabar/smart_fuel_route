import os
import requests
from django.conf import settings


class GeocodeService:
    BASE_URL = 'https://api.openrouteservice.org/geocode/search'
    @classmethod
    def geocode_address(cls, address):
        api_key = settings.OPEN_ROUTE_SERVICE_KEY
        if not api_key:
            raise ValueError("OPEN_ROUTE_SERVICE_KEY is not configured. Please set it in your .env file.")
        
        params = {
            'api_key': api_key,
            'text': address,
            'size': 1
        }
        try:
            response = requests.get(cls.BASE_URL, params=params)
            response.raise_for_status()
            data = response.json()
            if data['features']:
                coordinates = data['features'][0]['geometry']['coordinates']
                longitude = coordinates[0]
                latitude = coordinates[1]
                return {
                    "latitude": latitude,
                    "longitude": longitude,
                }
        except Exception as e:
            print(f"Error geocoding address '{address}': {e}")
        return None



