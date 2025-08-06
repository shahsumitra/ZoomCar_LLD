from abc import ABC, abstractmethod
from datetime import datetime
from car import Car

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_price(self, car: Car, start_time: datetime, end_time: datetime):
        """
        Calculate the price for booking a car based on the pricing strategy.
        
        :param car: The car being booked.
        :param start_time: The start time of the booking.
        :param end_time: The end time of the booking.
        :return: The calculated price for the booking.
        """
        pass

class HourlyPricingStrategy(PricingStrategy):
    def calculate_price(self, car: Car, start_time: datetime, end_time: datetime) -> float:
        """
        Calculate the price for booking a car on an hourly basis.
        
        :param car: The car being booked.
        :param start_time: The start time of the booking.
        :param end_time: The end time of the booking.
        :return: The calculated price for the booking.
        """
        duration = (end_time - start_time).total_seconds() / 3600  # Convert to hours
        return duration * 10.0  # Assuming a rate of $10 per hour
    
    