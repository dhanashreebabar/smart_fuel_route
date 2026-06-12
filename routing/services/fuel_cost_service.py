class FuelCostService:

    MPG = 10

    @classmethod
    def calculate_total_cost(
        cls,
        distance_miles,
        average_price,
    ):
        gallons_needed = (
            distance_miles / cls.MPG
        )

        return round(
            gallons_needed * average_price,
            2,
        )