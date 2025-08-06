from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService

# Simple test with just one booking
print("🚗 Simple Booking Test")
print("=" * 30)

# Setup
booking_service = BookingService()
booking_service.add_car(Car("KA01AB1234", "Honda City", 12.9716, 77.5946))
user = User("user123", "John Doe")

# Test booking with UPI payment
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

print(f"✅ Booking completed!")
print(f"   Car: {result['car']['model']}")
print(f"   Amount: ${result['amount']:.2f}")
print(f"   Payment: {result['payment_result']}") 