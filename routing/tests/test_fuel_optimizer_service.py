from django.test import TestCase
from routing.services.fuel_optimizer_service import FuelOptimizerService

class TestFuelOptimizerService(TestCase):

    def test_calculate_required_stop(self):
        distance_miles = 2200
        stops_needed = FuelOptimizerService.calculate_required_stop(distance_miles)
        self.assertEqual(stops_needed, 2)

    def test_generate_checkpoints(self):
        distance_miles = 2200
        checkpoints= FuelOptimizerService.generate_checkpoints(distance_miles)
        self.assertEqual(checkpoints, [500,1000,1500,2000])
        
    def test_get_cheapest_station_nearest(self):
        latitude = 40.7128
        longitude = -74.0060
        cheapest_station = FuelOptimizerService.get_cheapest_station_nearest(latitude, longitude)
        self.assertIsNotNone(cheapest_station)

    def test_get_checkpoint_coordinates(self):
        route_coordinates = [
            [0, 0],
            [1, 1],
            [2, 2],
            [3, 3],
            [4, 4],
        ]
        stop_number = 1
        total_stops = 2
        checkpoint_coordinates = FuelOptimizerService.get_checkpoint_coordinates(route_coordinates, stop_number, total_stops)
        self.assertEqual(checkpoint_coordinates, [2, 2])

    def test_get_fuel_station_stops(self):
        route_coordinates = [
            [0, 0],
            [1, 1],
            [2, 2],
            [3, 3],
            [4, 4],
        ]
        total_stops = 2
        fuel_station_stops = FuelOptimizerService.get_fuel_station_stops(route_coordinates, total_stops)
        self.assertIsInstance(fuel_station_stops, list)