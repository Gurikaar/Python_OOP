from abc import ABC, abstractmethod

class Payment(ABC):

    def __init__(self, payment_amount):
        self.payment_amount = payment_amount

    @abstractmethod
    def process_payment(self):
        pass

    def payment_status(self):
        print("Payment processing completed")

class CardPayment(Payment):

    def __init__(self, payment_amount):
        super().__init__(payment_amount)

    def process_payment(self):
        print(f"Processing card payment of {self.payment_amount}")

class UPIPayment(Payment):

    def __init__(self, payment_amount):
        super().__init__(payment_amount)

    def process_payment(self):
        print(f"Processing UPI payment of {self.payment_amount}")

card = CardPayment(500)
card.process_payment()
card.payment_status()

upi = UPIPayment(500)
upi.process_payment()
upi.payment_status()
