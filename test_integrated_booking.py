#!/usr/bin/env python3
"""
Test file for integrated booking service with search strategy and payment processing
"""

from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService
from payment import PaymentMethod

def test_integrated_booking_service():
    """Test the complete booking flow with search and payment"""
    print("🚗 Testing Integrated Booking Service")
    print("=" * 60)
    
    # Initialize booking service
    booking_service = BookingService()
    
    # Add some cars to the service
    print("\n📦 Adding cars to the service...")
    cars = [
        Car("KA01AB1234", "Honda City", 12.9716, 77.5946),  # Bangalore center
        Car("KA02CD5678", "Maruti Swift", 12.9716, 77.5946), # Same location
        Car("KA03EF9012", "Hyundai i20", 12.9716, 77.5946), # Same location
        Car("KA04GH3456", "Toyota Innova", 13.0827, 77.5877), # Different location
        Car("KA05IJ7890", "Mahindra XUV", 12.9716, 77.5946)  # Same location
    ]
    
    for car in cars:
        booking_service.add_car(car)
        print(f"   ✅ Added {car.model} ({car.license_plate}) at ({car.latitude}, {car.longitude})")
    
    # Add users
    print("\n👥 Adding users...")
    users = [
        User("user123", "John Doe"),
        User("user456", "Jane Smith"),
        User("user789", "Bob Johnson")
    ]
    
    for user in users:
        booking_service.add_user(user)
        print(f"   ✅ Added user: {user.name} ({user.user_id})")
    
    # Test 1: Search for cars
    print("\n🔍 Test 1: Search for available cars")
    user_latitude, user_longitude = 12.9716, 77.5946  # Bangalore center
    available_cars = booking_service.search_available_cars(user_latitude, user_longitude, radius=5.0)
    print(f"✅ Found {len(available_cars)} cars near ({user_latitude}, {user_longitude})")
    
    for car in available_cars:
        print(f"   🚗 {car.model} ({car.license_plate})")
    
    # Test 2: Complete booking flow with UPI payment
    print("\n💳 Test 2: Complete booking flow with UPI payment")
    try:
        start_time = datetime.now()
        end_time = start_time + timedelta(hours=2)
        
        result = booking_service.complete_booking_flow(
            user=users[0],
            user_latitude=user_latitude,
            user_longitude=user_longitude,
            start_time=start_time,
            end_time=end_time,
            payment_method_input="upi",
            upi_id="john.doe@upi"
        )
        
        print(f"✅ Booking completed successfully!")
        print(f"   Booking ID: {result['booking_id']}")
        print(f"   Car: {result['car']['model']} ({result['car']['license_plate']})")
        print(f"   Amount: ${result['amount']:.2f}")
        print(f"   Payment: {result['payment_result']}")
        print(f"   Is Paid: {result['is_paid']}")
        
    except Exception as e:
        print(f"❌ Booking failed: {e}")
    
    # Test 3: Complete booking flow with Credit Card payment
    print("\n💳 Test 3: Complete booking flow with Credit Card payment")
    try:
        start_time = datetime.now() + timedelta(hours=1)
        end_time = start_time + timedelta(hours=3)
        
        result = booking_service.complete_booking_flow(
            user=users[1],
            user_latitude=user_latitude,
            user_longitude=user_longitude,
            start_time=start_time,
            end_time=end_time,
            payment_method_input="credit_card",
            card_number="4111111111111111",
            cvv="123",
            expiry="12/25"
        )
        
        print(f"✅ Booking completed successfully!")
        print(f"   Booking ID: {result['booking_id']}")
        print(f"   Car: {result['car']['model']} ({result['car']['license_plate']})")
        print(f"   Amount: ${result['amount']:.2f}")
        print(f"   Payment: {result['payment_result']}")
        print(f"   Is Paid: {result['is_paid']}")
        
    except Exception as e:
        print(f"❌ Booking failed: {e}")
    
    # Test 4: Check booking status
    print("\n📊 Test 4: Check booking status")
    try:
        booking = booking_service.get_booking(1)
        if booking:
            status = booking_service.get_booking_status(1)
            print(f"✅ Booking status retrieved:")
            print(f"   Booking ID: {status['booking_id']}")
            print(f"   Car: {status['car']['model']} ({status['car']['license_plate']})")
            print(f"   User: {status['user']}")
            print(f"   Amount: ${status['amount']:.2f}")
            print(f"   Is Active: {status['is_active']}")
            print(f"   Is Paid: {status['is_paid']}")
            print(f"   Payment Status: {status['payment_status']}")
        else:
            print("❌ Booking not found")
    except Exception as e:
        print(f"❌ Status check failed: {e}")
    
    # Test 5: Get user bookings
    print("\n👤 Test 5: Get user bookings")
    try:
        user_bookings = booking_service.get_user_bookings("user123")
        print(f"✅ Found {len(user_bookings)} bookings for user123")
        for booking in user_bookings:
            print(f"   Booking {booking.booking_id}: ${booking.amount:.2f} - {'Paid' if booking.is_paid() else 'Unpaid'}")
    except Exception as e:
        print(f"❌ Failed to get user bookings: {e}")
    
    # Test 6: Search after some cars are booked
    print("\n🔍 Test 6: Search after some cars are booked")
    available_cars = booking_service.search_available_cars(user_latitude, user_longitude, radius=5.0)
    print(f"✅ Found {len(available_cars)} available cars after bookings")
    
    for car in available_cars:
        print(f"   🚗 {car.model} ({car.license_plate})")
    
    print("\n" + "=" * 60)
    print("🎉 Integrated Booking Service Test Completed!")
    print("\n📋 Summary of Design Patterns Used:")
    print("   ✅ Strategy Pattern: Payment processors")
    print("   ✅ Strategy Pattern: Search service")
    print("   ✅ Strategy Pattern: Pricing strategy")
    print("   ✅ Factory Pattern: Payment processor creation")
    print("   ✅ Command Pattern: Complete booking flow")

if __name__ == "__main__":
    test_integrated_booking_service() 