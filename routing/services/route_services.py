import requests
from django.conf import settings


class RouteService:
    BASE_URL = 'https://api.openrouteservice.org'
    @classmethod
    def get_route(
        cls,
        start_coordinates,
        destination_coordinates,
    ):

        response = requests.post(
            f"{cls.BASE_URL}/v2/directions/driving-car/geojson",
            headers={
                "Authorization":
                settings.OPEN_ROUTE_SERVICE_KEY,
                "Content-Type":
                "application/json",
            },
            json={
                "coordinates": [
                    start_coordinates,
                    destination_coordinates,
                ]
            },
            timeout=30,
        )

        response.raise_for_status()

        return response.json()

    @staticmethod
    def get_distance(route):
        meters = (
            route.get("features", [{}])[0]
            ["properties"]
            ["segments"][0]
            ["distance"]

        )
        return round(meters * 0.000621371, 2) 
    
    @staticmethod
    def get_route_coordinates(route):
        return route.get("features", [{}])[0]["geometry"]["coordinates"]
    
