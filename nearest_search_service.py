from typing import List
from datetime import datetime
from utils import calculate_distance
from car import Car
from search_service import SearchService

class NearestSearchService(SearchService):
    def __init__(self,cars:List[Car]):
        self.cars =cars
    def search_cars(self, user_latitude: float, user_longitude: float, radius: float) -> List[Car]:
        """
        Search for available cars within a specified radius from the user's location.
        
        :param user_latitude: Latitude of the user's location.
        :param user_longitude: Longitude of the user's location.
        :param radius: Search radius in kilometers.
        :return: List of available cars within the specified radius.
        """
        available_cars = []
        for car in self.cars:
            if car.is_available:
                distance = calculate_distance(user_latitude, user_longitude, car.latitude, car.longitude)
                if distance <= radius:
                    available_cars.append(car)
        return available_cars