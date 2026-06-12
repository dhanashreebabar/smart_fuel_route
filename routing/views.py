from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

from routing.services.fuel_optimizer_service import FuelOptimizerService
from .serializers import RouteSerializer
from .services.geocode_service import GeocodeService
from .services.route_services import RouteService
from rest_framework import status
from routing.services.fuel_cost_service import FuelCostService


class RouteView(APIView):

    def post(self,request):
        serializer = RouteSerializer(data= request.data)
        serializer.is_valid(raise_exception=True)
        start = serializer.validated_data['start']
        destination = serializer.validated_data['destination']
        try:
            start_coordinates = GeocodeService.geocode_address(start)
            destination_coordinates = GeocodeService.geocode_address(destination)
        except Exception as e:
            return Response({"error": "An error has occurred while geocoding addresses."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        if not start_coordinates:
            return Response({"error": "Invalid start location."}, status=400)
        if not destination_coordinates:
            return Response({"error": "Invalid destination location."}, status=400)

        route = RouteService.get_route(
             [
                start_coordinates["longitude"],
                start_coordinates["latitude"],
            ],
            [
                destination_coordinates["longitude"],
                destination_coordinates["latitude"],
            ],
        )
        distance = (RouteService.get_distance(route))
        stops = (FuelOptimizerService.calculate_required_stop(distance))
        route_coordinates = RouteService.get_route_coordinates(route)
        fuel_station_stops = FuelOptimizerService.get_fuel_station_stops(route_coordinates, stops)

        if fuel_station_stops:
            average_price = sum(stop["price"] for stop in fuel_station_stops) / len(fuel_station_stops)
        else:
            average_price = 3.50
        
        total_cost = FuelCostService.calculate_total_cost(distance, average_price)

        return Response({
            "start": start,
            "destination": destination,
            "distance_miles": distance,
            "fuel_stops": fuel_station_stops,
            "total_fuel_cost": total_cost,
            "recommended_stations": fuel_station_stops,
            "estimated_total_fuel_cost": total_cost,
            "route": route,
        }, status=status.HTTP_200_OK)
