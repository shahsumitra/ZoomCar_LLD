from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime

class NotificationService(ABC):
    """Abstract base class for notification services"""
    
    @abstractmethod
    def send_notification(self, recipient: str, subject: str, message: str, **kwargs) -> bool:
        """
        Send a notification to the recipient
        
        :param recipient: The recipient (email, phone, etc.)
        :param subject: Subject/title of the notification
        :param message: The message content
        :param kwargs: Additional parameters
        :return: True if sent successfully, False otherwise
        """
        pass

class EmailNotificationService(NotificationService):
    """Email notification service"""
    
    def __init__(self, smtp_server: str = "smtp.gmail.com", smtp_port: int = 587):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        # In a real implementation, you would configure SMTP credentials here
    
    def send_notification(self, recipient: str, subject: str, message: str, **kwargs) -> bool:
        """
        Send email notification
        
        :param recipient: Email address of the recipient
        :param subject: Email subject
        :param message: Email body
        :param kwargs: Additional parameters (sender, cc, bcc, etc.)
        :return: True if sent successfully, False otherwise
        """
        try:
            # Simulate email sending (in real implementation, use smtplib)
            print(f"📧 Sending email to: {recipient}")
            print(f"   Subject: {subject}")
            print(f"   Message: {message}")
            print(f"   ✅ Email sent successfully!")
            
            # In real implementation, you would use smtplib like this:
            # import smtplib
            # from email.mime.text import MIMEText
            # from email.mime.multipart import MIMEMultipart
            #
            # msg = MIMEMultipart()
            # msg['From'] = sender_email
            # msg['To'] = recipient
            # msg['Subject'] = subject
            # msg.attach(MIMEText(message, 'plain'))
            #
            # server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            # server.starttls()
            # server.login(sender_email, password)
            # server.send_message(msg)
            # server.quit()
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to send email: {e}")
            return False

class BookingNotificationService:
    """Service for sending booking-related notifications"""
    
    def __init__(self, notification_service: NotificationService):
        self.notification_service = notification_service
    
    def send_booking_confirmation(self, user_email: str, booking_data: Dict[str, Any]) -> bool:
        """Send booking confirmation email"""
        subject = f"Booking Confirmation - {booking_data['car']['model']}"
        
        message = f"""
Dear {booking_data['user']},

Your car booking has been confirmed!

Booking Details:
- Booking ID: {booking_data['booking_id']}
- Car: {booking_data['car']['model']} ({booking_data['car']['license_plate']})
- Start Time: {booking_data['start_time']}
- End Time: {booking_data['end_time']}
- Amount: ${booking_data['amount']:.2f}
- Payment Status: {'Paid' if booking_data['is_paid'] else 'Pending'}

Thank you for choosing our service!

Best regards,
ZoomCar Team
        """
        
        return self.notification_service.send_notification(user_email, subject, message)
    
    def send_payment_confirmation(self, user_email: str, payment_data: Dict[str, Any]) -> bool:
        """Send payment confirmation email"""
        subject = "Payment Confirmation"
        
        message = f"""
Dear Customer,

Your payment has been processed successfully!

Payment Details:
- Transaction ID: {payment_data.get('transaction_id', 'N/A')}
- Amount: ${payment_data['amount']:.2f}
- Payment Method: {payment_data['payment_method']}
- Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Thank you for your payment!

Best regards,
ZoomCar Team
        """
        
        return self.notification_service.send_notification(user_email, subject, message)
    
    def send_booking_cancellation(self, user_email: str, booking_data: Dict[str, Any]) -> bool:
        """Send booking cancellation email"""
        subject = "Booking Cancellation"
        
        message = f"""
Dear {booking_data['user']},

Your booking has been cancelled.

Cancelled Booking Details:
- Booking ID: {booking_data['booking_id']}
- Car: {booking_data['car']['model']} ({booking_data['car']['license_plate']})
- Start Time: {booking_data['start_time']}
- End Time: {booking_data['end_time']}

If you have any questions, please contact our support team.

Best regards,
ZoomCar Team
        """
        
        return self.notification_service.send_notification(user_email, subject, message)
    
    def send_reminder_notification(self, user_email: str, booking_data: Dict[str, Any]) -> bool:
        """Send booking reminder email"""
        subject = "Booking Reminder"
        
        message = f"""
Dear {booking_data['user']},

This is a reminder for your upcoming car booking.

Booking Details:
- Booking ID: {booking_data['booking_id']}
- Car: {booking_data['car']['model']} ({booking_data['car']['license_plate']})
- Start Time: {booking_data['start_time']}
- End Time: {booking_data['end_time']}

Please arrive on time for your booking.

Best regards,
ZoomCar Team
        """
        
        return self.notification_service.send_notification(user_email, subject, message) 