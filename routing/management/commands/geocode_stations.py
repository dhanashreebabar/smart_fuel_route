from django.core.management.base import BaseCommand
from routing.models import FuelStationRoute
from routing.services.geocode_service import GeocodeService

class Command(BaseCommand):
    help = 'Geocode  station addresses with update their latitude and longitude'

    def handle(self, *args, **kwargs):
        fuel_stations = FuelStationRoute.objects.filter(latitude__isnull=True, longitude__isnull=True)
        total_stations = fuel_stations.count()
        self.stdout.write(f"Found {total_stations} fuel stations to geocode.")
        
        for index, station in enumerate(fuel_stations, start=1):
            full_address = f"{station.address}, {station.city}, {station.state}"
            result = GeocodeService.geocode_address(full_address)
            if result:
                station.latitude = result['latitude']
                station.longitude = result['longitude']
                station.save(
                update_fields=[
                    "latitude",
                    "longitude",
                ]
            )
                self.stdout.write(self.style.SUCCESS(f"Geocoded {index}/{total_stations}: {station.truckstop_name}"))
            else:
                self.stdout.write(self.style.ERROR(f"Failed to geocode {index}/{total_stations}: {station.truckstop_name}")) 


