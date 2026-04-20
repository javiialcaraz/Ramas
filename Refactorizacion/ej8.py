class Order:
    def __init__(self, total):
        self.total = total

    def calculate_discount(self):
        raise NotImplementedError


class RegularOrder(Order):
    def calculate_discount(self):
        return self.total * 0.1


class PremiumOrder(Order):
    def calculate_discount(self):
        return self.total * 0.2
