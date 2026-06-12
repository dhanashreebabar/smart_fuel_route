import pandas as pd
from django.core.management.base import BaseCommand
from routing.models import FuelStationRoute

class Command(BaseCommand):
    help = 'Import fuel price data from a CSV file'

    
    def handle(self, *args, **kwargs):
        csv_file_path = 'data/fuel-prices-for-be-assessment.csv'  

        # Read the csv file records 
        try:
            df = pd.read_csv(csv_file_path)
            self.stdout.write(self.style.SUCCESS(f"Successfully found CSV file records: {csv_file_path}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error reading CSV file: {e}"))
            return
        FuelStationRoute.objects.all().delete()  # Clear existing records if any
        fuel_stations = []
        errors = []
        
        for index, row in df.iterrows():
            try:
                fuel_station_route = FuelStationRoute(
                    opis_truckstop_id=row['OPIS Truckstop ID'],
                    truckstop_name=row['Truckstop Name'],
                    address=row['Address'],
                    city=row['City'],
                    state=row['State'],
                    rack_id=row.get('Rack ID', None),
                    retail_price=row['Retail Price'],
                    latitude=row.get('latitude', None),
                    longitude=row.get('longitude', None)
                )
                fuel_stations.append(fuel_station_route)
            except Exception as e:
                errors.append(f"Error importing row {index}: {e}")
        
   
        if fuel_stations:
            FuelStationRoute.objects.bulk_create(fuel_stations, batch_size=1000)
            self.stdout.write(self.style.SUCCESS(f"Successfully imported {len(fuel_stations)} records"))
        
       
        if errors:
            for error in errors:
                self.stdout.write(self.style.ERROR(error))





