"""
Object Relationships and Dependencies Flow

MAIN
├── Creates: Car, User, NotificationService, BookingService
├── Calls: booking_service.add_car()
├── Calls: booking_service.add_user()
└── Calls: booking_service.complete_booking_flow()

BOOKING_SERVICE
├── Contains: cars[], users[], bookings[]
├── Uses: NotificationService (injected)
├── Uses: SearchService (strategy)
├── Uses: PricingStrategy (strategy)
├── Uses: PaymentProcessor (strategy)
└── Creates: Booking objects

BOOKING
├── Contains: car, user, start_time, end_time, amount, payment
├── Uses: PricingStrategy.calculate_price()
└── Uses: Payment object

PAYMENT_PROCESSOR
├── Uses: PaymentMethod enum
├── Creates: Payment objects
└── Uses: UPIPaymentProcessor or CreditCardPaymentProcessor

NOTIFICATION_SERVICE
├── Uses: NotificationFactory
├── Creates: EmailNotification, SMSNotification, PushNotification
└── Sends: notifications via different channels

SEARCH_SERVICE
├── Uses: Car objects
├── Uses: calculate_distance() utility
└── Returns: available cars list

PRICING_STRATEGY
├── Uses: Car, start_time, end_time
└── Returns: calculated price
"""

print("🔗 Object Relationships Diagram")
print("=" * 50)

print("""
MAIN
├── Creates: Car, User, NotificationService, BookingService
├── Calls: booking_service.add_car()
├── Calls: booking_service.add_user()
└── Calls: booking_service.complete_booking_flow()

BOOKING_SERVICE
├── Contains: cars[], users[], bookings[]
├── Uses: NotificationService (injected)
├── Uses: SearchService (strategy)
├── Uses: PricingStrategy (strategy)
├── Uses: PaymentProcessor (strategy)
└── Creates: Booking objects

BOOKING
├── Contains: car, user, start_time, end_time, amount, payment
├── Uses: PricingStrategy.calculate_price()
└── Uses: Payment object

PAYMENT_PROCESSOR
├── Uses: PaymentMethod enum
├── Creates: Payment objects
└── Uses: UPIPaymentProcessor or CreditCardPaymentProcessor

NOTIFICATION_SERVICE
├── Uses: NotificationFactory
├── Creates: EmailNotification, SMSNotification, PushNotification
└── Sends: notifications via different channels

SEARCH_SERVICE
├── Uses: Car objects
├── Uses: calculate_distance() utility
└── Returns: available cars list

PRICING_STRATEGY
├── Uses: Car, start_time, end_time
└── Returns: calculated price
""")

print("\n🎯 Key Design Patterns Used:")
print("   ✅ Strategy Pattern: Payment, Search, Pricing")
print("   ✅ Factory Pattern: Notification, Payment")
print("   ✅ Dependency Injection: Services injected into BookingService")
print("   ✅ Single Responsibility: Each class has one purpose")
print("   ✅ Loose Coupling: Objects depend on abstractions") 