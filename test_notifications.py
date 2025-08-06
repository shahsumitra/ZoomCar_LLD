from notifications import NotificationService

def test_notifications():
    """Test different notification types"""
    print("🔔 Testing Notification Service")
    print("=" * 40)
    
    # Initialize notification service
    notification_service = NotificationService()
    
    # Test 1: Email notification
    print("\n📧 Test 1: Email Notification")
    notification_service.send_notification("email", "Your booking has been confirmed!")
    
    # Test 2: SMS notification
    print("\n📱 Test 2: SMS Notification")
    notification_service.send_notification("sms", "Your payment was successful!")
    
    # Test 3: Push notification
    print("\n🔔 Test 3: Push Notification")
    notification_service.send_notification("push", "Your car is ready for pickup!")
    
    # Test 4: Invalid notification type (should fail)
    print("\n❌ Test 4: Invalid Notification Type")
    try:
        notification_service.send_notification("invalid", "This should fail")
    except ValueError as e:
        print(f"✅ Correctly caught error: {e}")
    
    print("\n" + "=" * 40)
    print("🎉 Notification tests completed!")

if __name__ == "__main__":
    test_notifications() 