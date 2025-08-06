from enum import Enum

class PaymentMethod(Enum):
    UPI = "upi"
    CREDIT_CARD = "credit_card"

class PaymentStatus(Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"
    REFUNDED = "refunded"

class Payment:
    def __init__(self, payment_id: str, amount: float, user_id: str, booking_id: str, payment_method: PaymentMethod = None):
        self.payment_id = payment_id
        self.amount = amount
        self.user_id = user_id
        self.booking_id = booking_id
        self.payment_method = payment_method
        self.status = PaymentStatus.SUCCESS  # Default to success for now
        self.transaction_id = None  # Will be set by payment processor
    
    def is_successful(self) -> bool:
        """Check if payment was successful"""
        return self.status == PaymentStatus.SUCCESS