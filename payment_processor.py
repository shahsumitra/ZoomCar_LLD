from abc import ABC, abstractmethod
from payment import PaymentMethod

class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float, **kwargs):
        pass

class UPIPaymentProcessor(PaymentProcessor):
    def process_payment(self, amount: float, **kwargs):
        upi_id = kwargs.get('upi_id')
        if not upi_id:
            raise ValueError("UPI ID is required")
        print(f"Processing UPI payment of {amount} with UPI ID: {upi_id}")
        return f"UPI payment processed: {amount}"

class CreditCardPaymentProcessor(PaymentProcessor):
    def process_payment(self, amount: float, **kwargs):
        card_number = kwargs.get('card_number')
        if not card_number:
            raise ValueError("Card number is required")
        print(f"Processing credit card payment of {amount} with card: {card_number[-4:]}")
        return f"Credit card payment processed: {amount}"

class PaymentFactory:
    def create_processor(self, payment_type: str):
        if payment_type == "upi":
            return UPIPaymentProcessor()
        elif payment_type == "credit_card":
            return CreditCardPaymentProcessor()
        else:
            raise ValueError(f"Invalid payment type: {payment_type}")

class PaymentService:
    def __init__(self):
        self.payment_factory = PaymentFactory()
    
    def process_payment(self, payment_type: str, amount: float, **kwargs):
        processor = self.payment_factory.create_processor(payment_type)
        return processor.process_payment(amount, **kwargs)

        