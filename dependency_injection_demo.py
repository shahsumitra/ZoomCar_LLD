"""
Demo showing why Main should create dependencies, not BookingService
"""

# ❌ BAD APPROACH: BookingService creates its own dependencies
class BadBookingService:
    def __init__(self):
        # BookingService is doing too much - creating other services
        self.notification_service = NotificationService()
        self.payment_processor = PaymentProcessor()
        self.search_service = SearchService()
    
    def complete_booking(self):
        # Hard to test, hard to customize
        pass

# ✅ GOOD APPROACH: Main creates and injects dependencies
class GoodBookingService:
    def __init__(self, notification_service=None, payment_processor=None, search_service=None):
        # BookingService only manages bookings
        # Dependencies are injected from outside
        self.notification_service = notification_service
        self.payment_processor = payment_processor
        self.search_service = search_service
    
    def complete_booking(self):
        # Easy to test, easy to customize
        pass

print("🔧 Dependency Injection Demo")
print("=" * 50)

print("\n❌ BAD: BookingService creates its own dependencies")
print("   Problems:")
print("   - Tight coupling (BookingService depends on concrete NotificationService)")
print("   - Hard to test (can't easily mock dependencies)")
print("   - Hard to customize (can't switch notification types)")
print("   - Violates Single Responsibility (BookingService does too much)")

print("\n✅ GOOD: Main creates and injects dependencies")
print("   Benefits:")
print("   - Loose coupling (BookingService depends on abstractions)")
print("   - Easy to test (can inject mock objects)")
print("   - Easy to customize (can inject different implementations)")
print("   - Single Responsibility (each class has one purpose)")

print("\n🎯 Real Example:")
print("   Main creates: NotificationService, PaymentProcessor, SearchService")
print("   Main injects: these services into BookingService")
print("   BookingService: only manages booking logic")
print("   Result: Clean, testable, flexible code")

print("\n📋 Key Principles:")
print("   ✅ Dependency Injection: Inject dependencies, don't create them")
print("   ✅ Single Responsibility: Each class has one reason to change")
print("   ✅ Loose Coupling: Depend on abstractions, not concretions")
print("   ✅ Testability: Easy to test with mock objects") 