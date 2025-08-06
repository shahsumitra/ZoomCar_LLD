from datetime import datetime
from typing import Optional
from car import Car
from user import User
from payment import Payment, PaymentStatus

class Booking:
    def __init__(self, booking_id: int, car: Car, user: User, 
                 start_time: datetime, end_time: datetime):
        self.booking_id = booking_id
        self.car = car
        self.user = user
        self.start_time = start_time
        self.end_time = end_time
        self.amount = 0.0
        self.is_active = True
        self.payment: Optional[Payment] = None
        self.created_at = datetime.now()
    
    def calculate_amount(self, pricing_strategy) -> float:
        """Calculate the booking amount using the provided pricing strategy"""
        self.amount = pricing_strategy.calculate_price(self.car, self.start_time, self.end_time)
        return self.amount
    
    def add_payment(self, payment: Payment):
        """Add payment to the booking"""
        self.payment = payment
    
    def is_paid(self) -> bool:
        """Check if the booking has been paid for"""
        return self.payment is not None and self.payment.is_successful()
    
    def can_cancel(self) -> bool:
        """Check if the booking can be cancelled"""
        return self.is_active and not self.is_paid()
    
    def cancel(self):
        """Cancel the booking"""
        if self.can_cancel():
            self.is_active = False
            self.car.is_available = True
        else:
            raise ValueError("Booking cannot be cancelled")
    
    def __str__(self):
        return f"Booking(id={self.booking_id}, car={self.car.license_plate}, user={self.user.name}, amount={self.amount})"
        