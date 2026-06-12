import math

from routing.models import FuelStationRoute
from routing.services.location_distance_service import LocationDistanceService

class FuelOptimizerService:
    MAX_RANGE_MILES = 500  # Maximum distance between fuel stops in miles
    @classmethod
    def calculate_required_stop(cls, distance):
        needed_stop = math.floor(distance / cls.MAX_RANGE_MILES)
        return needed_stop

    @classmethod
    def generate_checkpoints(
        cls,
        distance,
    ):

        checkpoints = []

        current = cls.MAX_RANGE_MILES

        while current < distance:
            checkpoints.append(current)
            current += cls.MAX_RANGE_MILES

        return checkpoints

    
    @classmethod
    def get_cheapest_station_nearest(cls, latitude, longitude, range_miles = 50):
        stations = FuelStationRoute.objects.filter(latitude__isnull=False, longitude__isnull=False)
        nearby_stations = []
        search_range = range_miles
        
        while not nearby_stations and search_range <= 500:
            for station in stations:
                distance_miles = LocationDistanceService.calculate_distance(latitude, longitude, station.latitude, station.longitude)
                if distance_miles <= search_range:
                    nearby_stations.append(station)
            
            if not nearby_stations:
                search_range += 50  
        
        if not nearby_stations:
            return None
        
        cheapest_station = min(nearby_stations, key=lambda s: s.retail_price)
        return cheapest_station
    
    @classmethod
    def get_checkpoint_coordinates(cls,route_coordinates,stop_number,total_stops):
        position = int(
        len(route_coordinates)
        * stop_number
        / (total_stops + 1)
        )

        return route_coordinates[position]
    
    @classmethod
    def get_fuel_station_stops(cls, route_coordinates, total_stops):
        stops = []
        
        # Handle edge case: if no stops calculated, try to find at least one at midpoint
        if total_stops == 0:
            if route_coordinates and len(route_coordinates) > 0:
                # Find the midpoint of the route
                midpoint_index = len(route_coordinates) // 2
                checkpoint_coordinates = route_coordinates[midpoint_index]
                # Route coords are [longitude, latitude], swap to [latitude, longitude]
                station = cls.get_cheapest_station_nearest(checkpoint_coordinates[1], checkpoint_coordinates[0])
                if station:
                    stops.append({
                        "name": station.truckstop_name,
                        "city": station.city,
                        "state": station.state,
                        "price": float(station.retail_price),
                    })
            return stops
        
        # Normal case: distribute stops along the route
        for stop_number in range(1, total_stops + 1):
            checkpoint_coordinates = cls.get_checkpoint_coordinates(route_coordinates, stop_number, total_stops)
            # Route coords are [longitude, latitude], swap to [latitude, longitude]
            station = cls.get_cheapest_station_nearest(checkpoint_coordinates[1], checkpoint_coordinates[0])
            if station:
                stops.append({
                    "name": station.truckstop_name,
                    "city": station.city,
                    "state": station.state,
                    "price": float(station.retail_price),
                })
        return stops