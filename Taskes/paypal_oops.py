from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def processPayment(self, amount):
        pass

class CreditCardPayment(PaymentMethod):
    def processPayment(self, amount):
        print("Credit Card Payment processed for Rs." + str(amount))

class PayPalPayment(PaymentMethod):
    def processPayment(self, amount):
        print("PayPal Payment processed for Rs." + str(amount))

payments = [CreditCardPayment(), PayPalPayment()]
amounts = [500, 750]

for payment, amt in zip(payments, amounts):
    payment.processPayment(amt)