from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def apply_disocunt(self):
        pass


class FlatDiscountStrategy(DiscountStrategy):
    def apply_disocunt(self, discount_amount, total_amount):
        return total_amount - discount_amount
    


class PercentageDiscountStrategy(DiscountStrategy):
    def apply_disocunt(self, discount_percentage, total_amount):
        return total_amount - (total_amount* discount_percentage/ 100)