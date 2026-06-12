from django.test import TestCase
from routing.services.fuel_cost_service import FuelCostService

class FuelCostServiceTestCase(TestCase):

    def test_calculate_total_cost(self):
        distance_miles = 2200
        average_price = 3.0
        self.assertEqual(FuelCostService.calculate_total_cost(distance_miles, 300))
