from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService
from notifications import NotificationService

def main():
    """Simple test of the booking service with 2 test cases"""
    print("🚗 Simple Booking Service Test")
    print("=" * 40)
    
    # Initialize notification service
    notification_service = NotificationService()
    
    # Initialize booking service with notification
    booking_service = BookingService(notification_service=notification_service)
    
    # Add some cars
    cars = [
        Car("KA01AB1234", "Honda City", 12.9716, 77.5946),
        Car("KA02CD5678", "Maruti Swift", 12.9716, 77.5946)
    ]
    
    for car in cars:
        booking_service.add_car(car)
        print(f"✅ Added {car.model} ({car.license_plate})")
    
    # Add a user
    user = User("user123", "John Doe")
    booking_service.add_user(user)
    print(f"✅ Added user: {user.name}")
    
    # Test Case 1: UPI Payment
    print("\n💳 Test Case 1: UPI Payment")
    print("-" * 30)
    
    try:
        start_time = datetime.now()
        end_time = start_time + timedelta(hours=2)
        
        result = booking_service.complete_booking_flow(
            user=user,
            user_latitude=12.9716,
            user_longitude=77.5946,
            start_time=start_time,
            end_time=end_time,
            payment_type="upi",
            upi_id="john@upi"
        )
        
        print(f"✅ Booking successful!")
        print(f"   Car: {result['car']['model']}")
        print(f"   Amount: ${result['amount']:.2f}")
        print(f"   Payment: {result['payment_result']}")
        
    except Exception as e:
        print(f"❌ Booking failed: {e}")
    
    # Test Case 2: Credit Card Payment
    print("\n💳 Test Case 2: Credit Card Payment")
    print("-" * 30)
    
    try:
        start_time = datetime.now() + timedelta(hours=1)
        end_time = start_time + timedelta(hours=3)
        
        result = booking_service.complete_booking_flow(
            user=user,
            user_latitude=12.9716,
            user_longitude=77.5946,
            start_time=start_time,
            end_time=end_time,
            payment_type="credit_card",
            card_number="4111111111111111",
            cvv="123",
            expiry="12/25"
        )
        
        print(f"✅ Booking successful!")
        print(f"   Car: {result['car']['model']}")
        print(f"   Amount: ${result['amount']:.2f}")
        print(f"   Payment: {result['payment_result']}")
        
    except Exception as e:
        print(f"❌ Booking failed: {e}")
    
    print("\n" + "=" * 40)
    print("🎉 Test completed!")

if __name__ == "__main__":
    main()