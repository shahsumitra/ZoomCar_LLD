from typing import List, Dict
from datetime import datetime
from utils import calculate_distance
from car import Car

from abc import ABC, abstractmethod


class SearchService(ABC):
    @abstractmethod
    def search_cars(self,user_latitude: float, user_longitude: float, radius: float) -> List[Car]:
        """
        Search for available cars within a specified radius from the user's location.
        
        :param user_latitude: Latitude of the user's location.
        :param user_longitude: Longitude of the user's location.
        :param radius: Search radius in kilometers.
        :return: List of available cars within the specified radius.
        """
        pass

    