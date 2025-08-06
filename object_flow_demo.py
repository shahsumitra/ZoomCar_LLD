from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService
from notifications import NotificationService

print("🔄 Object Creation Flow Demo")
print("=" * 50)

# Step 1: Main creates basic objects
print("\n1️⃣ MAIN: Creating basic objects")
car1 = Car("KA01AB1234", "Honda City", 12.9716, 77.5946)
car2 = Car("KA02CD5678", "Maruti Swift", 12.9716, 77.5946)
user = User("user123", "John Doe")
print(f"   ✅ Created: {car1.model}, {car2.model}, {user.name}")

# Step 2: Main creates services
print("\n2️⃣ MAIN: Creating services")
notification_service = NotificationService()
booking_service = BookingService(notification_service=notification_service)
print(f"   ✅ Created: NotificationService, BookingService")

# Step 3: Main adds objects to BookingService
print("\n3️⃣ MAIN → BookingService: Adding objects")
booking_service.add_car(car1)
booking_service.add_car(car2)
booking_service.add_user(user)
print(f"   ✅ Added cars and user to BookingService")

# Step 4: Main calls BookingService.complete_booking_flow()
print("\n4️⃣ MAIN → BookingService: Calling complete_booking_flow()")
start_time = datetime.now()
end_time = start_time + timedelta(hours=2)

# Step 5: BookingService creates internal objects
print("\n5️⃣ BookingService: Creating internal objects")
print("   📍 BookingService.search_available_cars() → SearchService")
print("   📍 SearchService.search_cars() → returns available cars")
print("   📍 BookingService.create_booking() → creates Booking object")
print("   📍 Booking.calculate_amount() → uses PricingStrategy")
print("   📍 BookingService.process_payment() → uses PaymentProcessor")

# Step 6: Execute the flow
result = booking_service.complete_booking_flow(
    user=user,
    user_latitude=12.9716,
    user_longitude=77.5946,
    start_time=start_time,
    end_time=end_time,
    payment_method_input="upi",
    upi_id="john@upi"
)

print(f"\n6️⃣ RESULT: {result}")

print("\n" + "=" * 50)
print("📋 Object Creation Flow Summary:")
print("   Main → creates Car, User, NotificationService, BookingService")
print("   Main → BookingService.add_car() → stores cars")
print("   Main → BookingService.add_user() → stores users")
print("   Main → BookingService.complete_booking_flow() → orchestrates everything")
print("   BookingService → creates Booking, uses PaymentProcessor, NotificationService")
print("   ✅ All objects work together!") 