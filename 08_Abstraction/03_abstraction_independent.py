from abc import ABC, abstractmethod

class Notification(ABC):

    def __init__(self, recipient):
        self.recipient = recipient

    @abstractmethod
    def send(self, message):
        pass

    def get_recipient(self):
        return self.recipient

class EmailNotification(Notification):

    def send(self, message):
        print(f"Sending email to {self.recipient}: {message}")

class SMSNotification(Notification):

    def send(self, message):
        print(f"Sending SMS to {self.recipient}: {message}")


email = EmailNotification("user@example.com")
email.send("Test Passed")
print(email.get_recipient())

sms = SMSNotification("9876543210")
sms.send("Build failed")
print(sms.get_recipient())

    