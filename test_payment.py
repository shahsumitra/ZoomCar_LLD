#!/usr/bin/env python3
"""
Test script to demonstrate and verify the payment implementation for ZoomCar LLD.
This script tests the complete payment flow from booking creation to payment processing.
"""

from datetime import datetime, timedelta
from car import Car
from user import User
from booking_service import BookingService
from payment import PaymentMethod, PaymentStatus
from payment_processor import PaymentProcessorError

def test_payment_implementation():
    """Test the complete payment implementation"""
    print("🚗 Testing ZoomCar Payment Implementation")
    print("=" * 50)
    
    # Initialize services
    booking_service = BookingService()
    
    # Create test data
    car = Car("KA01AB1234", "Honda City", 12.9716, 77.5946)
    user = User("user123", "John Doe")
    
    # Test 1: Create booking
    print("\n📋 Test 1: Creating a booking")
    start_time = datetime.now()
    end_time = start_time + timedelta(hours=2)
    
    try:
        booking = booking_service.create_booking(car, user, start_time, end_time)
        print(f"✅ Booking created successfully!")
        print(f"   Booking ID: {booking.booking_id}")
        print(f"   Car: {booking.car.license_plate}")
        print(f"   Amount: ${booking.amount:.2f}")
        print(f"   Duration: 2 hours")
    except Exception as e:
        print(f"❌ Booking creation failed: {e}")
        return
    
    # Test 2: Process UPI payment
    print("\n💳 Test 2: Processing UPI payment")
    try:
        payment = booking_service.process_payment(
            booking=booking,
            payment_method=PaymentMethod.UPI,
            upi_id="john.doe@upi"
        )
        print(f"✅ UPI payment successful!")
        print(f"   Transaction ID: {payment.transaction_id}")
        print(f"   Status: {payment.status.value}")
        print(f"   Amount: ${payment.amount:.2f}")
    except PaymentProcessorError as e:
        print(f"❌ UPI payment failed: {e}")
    
    # Test 3: Check booking status after payment
    print("\n📊 Test 3: Checking booking status after payment")
    try:
        status = booking_service.get_booking_status(booking.booking_id)
        print(f"✅ Booking status retrieved!")
        print(f"   Is Paid: {status['is_paid']}")
        print(f"   Payment Status: {status['payment_status']}")
        print(f"   Transaction ID: {status['transaction_id']}")
    except Exception as e:
        print(f"❌ Status check failed: {e}")
    
    # Test 4: Process Credit Card payment (new booking)
    print("\n💳 Test 4: Processing Credit Card payment")
    car2 = Car("KA02CD5678", "Maruti Swift", 12.9716, 77.5946)
    booking2 = booking_service.create_booking(car2, user, start_time, end_time)
    
    try:
        payment2 = booking_service.process_payment(
            booking=booking2,
            payment_method=PaymentMethod.CREDIT_CARD,
            card_number="4111111111111111",
            cvv="123",
            expiry="12/25"
        )
        print(f"✅ Credit Card payment successful!")
        print(f"   Transaction ID: {payment2.transaction_id}")
        print(f"   Status: {payment2.status.value}")
        print(f"   Amount: ${payment2.amount:.2f}")
    except PaymentProcessorError as e:
        print(f"❌ Credit Card payment failed: {e}")
    
    # Test 5: Test payment validation
    print("\n🔍 Test 5: Testing payment validation")
    try:
        # Try to process payment without required parameters
        booking_service.process_payment(
            booking=booking,
            payment_method=PaymentMethod.UPI
            # Missing upi_id parameter
        )
    except PaymentProcessorError as e:
        print(f"✅ Payment validation working correctly!")
        print(f"   Error: {e}")
    
    # Test 6: Test booking cancellation
    print("\n❌ Test 6: Testing booking cancellation")
    car3 = Car("KA03EF9012", "Hyundai i20", 12.9716, 77.5946)
    booking3 = booking_service.create_booking(car3, user, start_time, end_time)
    
    try:
        booking_service.cancel_booking(booking3.booking_id)
        print(f"✅ Booking cancelled successfully!")
        print(f"   Car availability: {car3.is_available}")
    except Exception as e:
        print(f"❌ Booking cancellation failed: {e}")
    
    # Test 7: Test paid booking cancellation (should fail)
    print("\n🚫 Test 7: Testing paid booking cancellation (should fail)")
    try:
        booking_service.cancel_booking(booking.booking_id)
        print(f"❌ Should not be able to cancel paid booking")
    except ValueError as e:
        print(f"✅ Correctly prevented cancellation of paid booking!")
        print(f"   Error: {e}")
    
    # Test 8: Get user bookings
    print("\n👤 Test 8: Getting user bookings")
    try:
        user_bookings = booking_service.get_user_bookings("user123")
        print(f"✅ Retrieved {len(user_bookings)} bookings for user")
        for booking in user_bookings:
            print(f"   Booking {booking.booking_id}: ${booking.amount:.2f} - {'Paid' if booking.is_paid() else 'Unpaid'}")
    except Exception as e:
        print(f"❌ Failed to get user bookings: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Payment implementation test completed!")
    print("\n📋 Summary of Design Patterns Used:")
    print("   ✅ Strategy Pattern: Payment processors")
    print("   ✅ Factory Pattern: Payment processor creation")
    print("   ✅ Observer Pattern: Payment status tracking")
    print("   ✅ Command Pattern: Payment processing commands")

def test_payment_entities():
    """Test payment entities and their relationships"""
    print("\n🔧 Testing Payment Entities")
    print("-" * 30)
    
    from payment import Payment, PaymentStatus, PaymentMethod
    
    # Test Payment entity
    payment = Payment(
        payment_id="pay_123",
        booking_id="book_456",
        user_id="user_789",
        amount=50.0,
        payment_method=PaymentMethod.UPI
    )
    
    print(f"✅ Payment entity created: {payment}")
    print(f"   Status: {payment.status.value}")
    print(f"   Method: {payment.payment_method.value}")
    
    # Test status updates
    payment.update_status(PaymentStatus.SUCCESS, "txn_abc123")
    print(f"✅ Payment status updated: {payment.status.value}")
    print(f"   Transaction ID: {payment.transaction_id}")
    
    # Test validation methods
    print(f"✅ Payment is successful: {payment.is_successful()}")
    print(f"✅ Payment can be refunded: {payment.can_refund()}")

if __name__ == "__main__":
    test_payment_entities()
    test_payment_implementation() 