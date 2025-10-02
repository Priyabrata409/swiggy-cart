from abc import ABC, abstractmethod
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self):
        pass


class CreditCardPaymentStrategy(PaymentStrategy):
    def pay(self):
        print("Paying Via Credit card")

    
class UPIPaymentStrategy(PaymentStrategy):
    def pay(self):
        print("Paying Via UPI card")