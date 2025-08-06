from datetime import datetime
from typing import List, Optional, Dict, Any
import uuid

from booking import Booking
from car import Car
from user import User
from payment import Payment, PaymentMethod, PaymentStatus
from payment_processor import PaymentService
from pricing_strategy import PricingStrategy, HourlyPricingStrategy
from search_service import SearchService
from nearest_search_service import NearestSearchService
from notifications import NotificationService

class BookingService:
    def __init__(self, search_service: SearchService = None, notification_service: NotificationService = None):
        self.bookings: List[Booking] = []
        self.cars: List[Car] = []
        self.users: List[User] = []
        
        # Strategies
        self.pricing_strategy: PricingStrategy = HourlyPricingStrategy()
        self.search_service: SearchService = search_service
        self.payment_service = PaymentService()
        self.notification_service = notification_service
    
    def add_car(self, car: Car):
        """Add a car to the service"""
        self.cars.append(car)
        if not self.search_service:
            self.search_service = NearestSearchService(self.cars)
    
    def add_user(self, user: User):
        """Add a user to the service"""
        self.users.append(user)
    
    def search_available_cars(self, user_latitude: float, user_longitude: float, 
                            radius: float = 5.0) -> List[Car]:
        """Search for available cars near user location"""
        if not self.search_service:
            raise ValueError("Search service not initialized")
        
        return self.search_service.search_cars(user_latitude, user_longitude, radius)
    
    def create_booking(self, car: Car, user: User, start_time: datetime, 
                      end_time: datetime) -> Booking:
        """Create a new booking"""
        if not car.is_available:
            raise ValueError("Car is not available for booking")
        
        if start_time >= end_time:
            raise ValueError("Start time must be before end time")
        
        # Create booking
        booking_id = len(self.bookings) + 1
        booking = Booking(booking_id, car, user, start_time, end_time)
        
        # Calculate amount
        booking.calculate_amount(self.pricing_strategy)
        
        # Mark car as unavailable
        car.is_available = False
        
        # Add to bookings list
        self.bookings.append(booking)
        
        return booking
    
    def process_payment(self, booking: Booking, payment_type: str, 
                       **payment_params) -> str:
        """Process payment for a booking"""
        try:
            # Process payment using simplified service
            result = self.payment_service.process_payment(
                payment_type=payment_type,
                amount=booking.amount,
                **payment_params
            )
            
            # Create a simple payment record for the booking
            payment_method_enum = PaymentMethod.UPI if payment_type == "upi" else PaymentMethod.CREDIT_CARD
            
            payment = Payment(
                payment_id=str(uuid.uuid4()),
                booking_id=str(booking.booking_id),
                user_id=booking.user.user_id,
                amount=booking.amount,
                payment_method=payment_method_enum
            )
            
            # Add payment to booking
            booking.add_payment(payment)
            
            return result
            
        except Exception as e:
            print(f"Payment processing failed: {e}")
            raise
    
    def complete_booking_flow(self, user: User, user_latitude: float, 
                            user_longitude: float, start_time: datetime, 
                            end_time: datetime, payment_type: str, 
                            radius: float = 5.0, **payment_params) -> Dict[str, Any]:
        """Complete booking flow: search -> book -> pay"""
        
        # Step 1: Search for available cars
        available_cars = self.search_available_cars(user_latitude, user_longitude, radius)
        
        if not available_cars:
            raise ValueError("No cars available in your area")
        
        # Step 2: Create booking with first available car
        selected_car = available_cars[0]
        booking = self.create_booking(selected_car, user, start_time, end_time)
        
        # Step 3: Process payment
        payment_result = self.process_payment(booking, payment_type, **payment_params)
        
        # Step 4: Send notification if service is available
        if self.notification_service:
            booking_message = f"Booking confirmed! Car: {selected_car.model}, Amount: ${booking.amount:.2f}"
            self.notification_service.send_notification("email", booking_message)
        
        # Step 5: Return booking summary
        return {
            "booking_id": booking.booking_id,
            "car": {
                "model": selected_car.model,
                "license_plate": selected_car.license_plate
            },
            "user": user.name,
            "start_time": start_time,
            "end_time": end_time,
            "amount": booking.amount,
            "payment_result": payment_result,
            "is_paid": booking.is_paid()
        }
    
    def get_booking(self, booking_id: int) -> Optional[Booking]:
        """Get booking by ID"""
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None
    
    def get_user_bookings(self, user_id: str) -> List[Booking]:
        """Get all bookings for a user"""
        return [booking for booking in self.bookings if booking.user.user_id == user_id]
    
    def cancel_booking(self, booking_id: int) -> bool:
        """Cancel a booking"""
        booking = self.get_booking(booking_id)
        if not booking:
            raise ValueError("Booking not found")
        
        if booking.is_paid():
            raise ValueError("Cannot cancel a paid booking")
        
        booking.cancel()
        return True
    
    def get_booking_status(self, booking_id: int) -> dict:
        """Get comprehensive booking status"""
        booking = self.get_booking(booking_id)
        if not booking:
            raise ValueError("Booking not found")
        
        status = {
            "booking_id": booking.booking_id,
            "car": {
                "model": booking.car.model,
                "license_plate": booking.car.license_plate
            },
            "user": booking.user.name,
            "start_time": booking.start_time,
            "end_time": booking.end_time,
            "amount": booking.amount,
            "is_active": booking.is_active,
            "is_paid": booking.is_paid(),
            "payment_status": booking.payment.status.value if booking.payment else None,
            "transaction_id": booking.payment.transaction_id if booking.payment else None
        }
        
        return status
    
    def set_pricing_strategy(self, strategy: PricingStrategy):
        """Set the pricing strategy for the service"""
        self.pricing_strategy = strategy
    
    def set_search_service(self, search_service: SearchService):
        """Set the search strategy for the service"""
        self.search_service = search_service