from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send_notification(self, message: str):
        pass

class EmailNotification(Notification):
    def send_notification(self, message: str):
        print(f"📧 Sending email notification: {message}")

class SMSNotification(Notification):
    def send_notification(self, message: str):
        print(f"📱 Sending SMS notification: {message}")

class PushNotification(Notification):
    def send_notification(self, message: str):
        print(f"🔔 Sending push notification: {message}")
        

class NotificationFactory:
    def create_notification(self, notification_type: str):
        if notification_type == "email":
            return EmailNotification()
        elif notification_type == "sms":
            return SMSNotification()
        elif notification_type == "push":
            return PushNotification()
        else:
            raise ValueError(f"Invalid notification type: {notification_type}")
        
class NotificationService:
    def __init__(self):
        self.notification_factory = NotificationFactory()
    
    def send_notification(self, notification_type: str, message: str):
        notification = self.notification_factory.create_notification(notification_type)
        notification.send_notification(message)
        
        
        
        
        
        
        