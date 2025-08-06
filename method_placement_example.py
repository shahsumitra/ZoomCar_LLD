"""
Example showing better method placement decisions
"""

# ❌ Current approach - BookingService doing too much
class BookingService:
    def add_car(self, car): pass  # Data management
    def add_user(self, user): pass  # Data management
    def search_cars(self): pass  # Search orchestration
    def create_booking(self): pass  # Booking creation
    def process_payment(self): pass  # Payment orchestration
    def complete_booking_flow(self): pass  # Complex orchestration

# ✅ Better approach - Single responsibility
class CarRepository:
    """Manages car data"""
    def add_car(self, car): pass
    def get_car(self, car_id): pass
    def get_available_cars(self): pass

class UserRepository:
    """Manages user data"""
    def add_user(self, user): pass
    def get_user(self, user_id): pass

class SearchService:
    """Handles car search logic"""
    def search_cars(self, location, radius): pass
    def filter_by_availability(self, cars): pass

class BookingService:
    """Handles booking business logic"""
    def create_booking(self, car, user, start_time, end_time): pass
    def cancel_booking(self, booking_id): pass
    def get_booking_status(self, booking_id): pass

class PaymentService:
    """Handles payment business logic"""
    def process_payment(self, booking, payment_method): pass
    def validate_payment(self, payment_data): pass

class BookingOrchestrator:
    """Orchestrates the complete booking flow"""
    def complete_booking_flow(self, user, location, payment_method): pass

# 🎯 Method Placement Decision Examples

class Car:
    """Car entity - owns car-specific data and behavior"""
    def __init__(self, license_plate, model, latitude, longitude):
        self.license_plate = license_plate
        self.model = model
        self.latitude = latitude
        self.longitude = longitude
        self.is_available = True
    
    # ✅ Good: Car knows about its own state
    def is_available_for_booking(self) -> bool:
        return self.is_available
    
    # ✅ Good: Car can calculate distance to a point
    def distance_to(self, lat, lon) -> float:
        from utils import calculate_distance
        return calculate_distance(self.latitude, self.longitude, lat, lon)
    
    # ✅ Good: Car can mark itself as unavailable
    def mark_as_booked(self):
        self.is_available = False
    
    # ✅ Good: Car can mark itself as available
    def mark_as_available(self):
        self.is_available = True

class User:
    """User entity - owns user-specific data and behavior"""
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
    
    # ✅ Good: User knows about its own validation
    def is_valid_for_booking(self) -> bool:
        return bool(self.user_id and self.name)
    
    # ✅ Good: User can provide its display name
    def get_display_name(self) -> str:
        return f"{self.name} ({self.user_id})"

class Booking:
    """Booking entity - owns booking-specific data and behavior"""
    def __init__(self, booking_id, car, user, start_time, end_time):
        self.booking_id = booking_id
        self.car = car
        self.user = user
        self.start_time = start_time
        self.end_time = end_time
        self.amount = 0.0
        self.is_active = True
        self.payment = None
    
    # ✅ Good: Booking knows how to calculate its own amount
    def calculate_amount(self, pricing_strategy):
        self.amount = pricing_strategy.calculate_price(self.car, self.start_time, self.end_time)
        return self.amount
    
    # ✅ Good: Booking knows if it's paid
    def is_paid(self) -> bool:
        return self.payment is not None and self.payment.is_successful()
    
    # ✅ Good: Booking knows if it can be cancelled
    def can_be_cancelled(self) -> bool:
        return self.is_active and not self.is_paid()
    
    # ✅ Good: Booking can cancel itself
    def cancel(self):
        if not self.can_be_cancelled():
            raise ValueError("Booking cannot be cancelled")
        self.is_active = False
        self.car.mark_as_available()

class Payment:
    """Payment entity - owns payment-specific data and behavior"""
    def __init__(self, payment_id, amount, user_id, booking_id, payment_method):
        self.payment_id = payment_id
        self.amount = amount
        self.user_id = user_id
        self.booking_id = booking_id
        self.payment_method = payment_method
        self.status = PaymentStatus.SUCCESS
    
    # ✅ Good: Payment knows if it's successful
    def is_successful(self) -> bool:
        return self.status == PaymentStatus.SUCCESS
    
    # ✅ Good: Payment can validate its own data
    def is_valid(self) -> bool:
        return (self.amount > 0 and 
                self.user_id and 
                self.booking_id and 
                self.payment_method)

# 🎯 Service Layer - Orchestrates business logic

class BookingService:
    """Orchestrates booking operations"""
    def __init__(self, car_repo, user_repo, search_service, payment_service):
        self.car_repo = car_repo
        self.user_repo = user_repo
        self.search_service = search_service
        self.payment_service = payment_service
    
    # ✅ Good: Service orchestrates the booking creation
    def create_booking(self, car_id, user_id, start_time, end_time):
        car = self.car_repo.get_car(car_id)
        user = self.user_repo.get_user(user_id)
        
        if not car.is_available_for_booking():
            raise ValueError("Car not available")
        
        if not user.is_valid_for_booking():
            raise ValueError("Invalid user")
        
        booking = Booking(None, car, user, start_time, end_time)
        car.mark_as_booked()
        return booking
    
    # ✅ Good: Service orchestrates the cancellation
    def cancel_booking(self, booking_id):
        booking = self.get_booking(booking_id)
        if booking.can_be_cancelled():
            booking.cancel()
            return True
        return False

class BookingOrchestrator:
    """Orchestrates the complete booking flow"""
    def __init__(self, booking_service, search_service, payment_service):
        self.booking_service = booking_service
        self.search_service = search_service
        self.payment_service = payment_service
    
    # ✅ Good: Orchestrator coordinates the entire flow
    def complete_booking_flow(self, user_id, location, payment_method):
        # 1. Search for cars
        available_cars = self.search_service.search_cars(location)
        
        # 2. Create booking
        booking = self.booking_service.create_booking(
            available_cars[0].id, user_id, start_time, end_time
        )
        
        # 3. Process payment
        payment = self.payment_service.process_payment(booking, payment_method)
        
        return {"booking": booking, "payment": payment}

# 🎯 Utility Functions - No clear owner

def calculate_distance(lat1, lon1, lat2, lon2):
    """Utility function - no clear data owner"""
    # Implementation here
    pass

def validate_email(email):
    """Utility function - no clear data owner"""
    # Implementation here
    pass 