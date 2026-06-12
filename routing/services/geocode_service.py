import os
import requests
from django.conf import settings
from django.core.cache import cache

class GeocodeService:
    BASE_URL = 'https://api.openrouteservice.org/geocode/search'
    @classmethod
    def geocode_address(cls, address):

        cache_key = f"geocode_{address}"

        cached = cache.get(cache_key)

        if cached:
            return cached

        api_key = settings.OPEN_ROUTE_SERVICE_KEY

        if not api_key:
            raise ValueError(
                "OPEN_ROUTE_SERVICE_KEY is not configured."
            )

        params = {
            "api_key": api_key,
            "text": address,
            "size": 1,
        }

        try:
            response = requests.get(
                cls.BASE_URL,
                headers={
                    "Authorization": api_key,
                },
                params={
                    "text": address,
                    "size": 1,
                },
                timeout=30,
            )

            response.raise_for_status()

            data = response.json()

            if data.get("features"):

                coordinates = (
                    data["features"][0]
                    ["geometry"]
                    ["coordinates"]
                )

                longitude = coordinates[0]
                latitude = coordinates[1]

                result = {
                    "latitude": latitude,
                    "longitude": longitude,
                }

                cache.set(
                    cache_key,
                    result,
                    timeout=60 * 60,
                )

                return result

        except Exception as e:
            print(
                f"Error geocoding '{address}': {e}"
            )

        return None



