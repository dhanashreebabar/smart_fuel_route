import math

class LocationDistanceService:
    @classmethod
    def calculate_distance(cls, lat1, lon1, lat2, lon2):
        # radius of the earth 
        radius = 3958.8

        #we need to convert coordinates from degree to the radians

        phi1 = math.radians(lat1)
        phi2 = math.radians(lat2)

        del_phi = math.radians(lat2 - lat1)
        del_lambda = math.radians(lon2 - lon1)
        a= (math.sin(del_phi/2)**2+ math.cos(phi1)* math.cos(phi2)*math.sin(del_lambda/2)**2)
        d= 2*radius*math.atan2(math.sqrt(a), math.sqrt(1-a))

        return d * radius