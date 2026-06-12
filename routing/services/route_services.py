import requests
from django.conf import settings
from django.core.cache import cache

class RouteService:
    BASE_URL = 'https://api.openrouteservice.org'
    @classmethod
    def get_route(
        cls,
        start_coordinates,
        destination_coordinates,
    ):
        cache_key = (
            f"route_"
            f"{start_coordinates[0]}_"
            f"{start_coordinates[1]}_"
            f"{destination_coordinates[0]}_"
            f"{destination_coordinates[1]}"
        )

        cached_route = cache.get(cache_key)

        if cached_route:
            return cached_route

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

        response.raise_for_status()

        route = response.json()

        cache.set(
            cache_key,
            route,
            timeout=60 * 60,
        )  
        return route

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
    
