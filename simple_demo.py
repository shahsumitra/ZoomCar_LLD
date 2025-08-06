from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService
from notifications import NotificationService

# Simple demo showing object interactions
print("🚗 Simple Object Interaction Demo")
print("=" * 40)

# 1. Create objects
print("\n1. Creating objects...")
car1 = Car("KA01AB1234", "Honda City", 12.9716, 77.5946)
car2 = Car("KA02CD5678", "Maruti Swift", 12.9716, 77.5946)
user = User("user123", "John Doe")

print(f"   Created car: {car1.model}")
print(f"   Created car: {car2.model}")
print(f"   Created user: {user.name}")

# 2. Create services
print("\n2. Creating services...")
notification_service = NotificationService()
booking_service = BookingService(notification_service=notification_service)

# 3. Add objects to services
print("\n3. Adding objects to services...")
booking_service.add_car(car1)
booking_service.add_car(car2)
booking_service.add_user(user)

# 4. Demonstrate object interactions
print("\n4. Object interactions...")

# Booking flow
start_time = datetime.now()
end_time = start_time + timedelta(hours=2)

result = booking_service.complete_booking_flow(
    user=user,
    user_latitude=12.9716,
    user_longitude=77.5946,
    start_time=start_time,
    end_time=end_time,
    payment_method_input="upi",
    upi_id="john@upi"
)

print(f"   Booking result: {result}")

print("\n" + "=" * 40)
print("✅ Demo completed!") 