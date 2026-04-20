class PaymentFactory:
    @staticmethod
    def create(method_type):
        methods = {
            "credit_card": CreditCardPayment,
            "paypal": PayPalPayment
        }
        return methods.get(method_type, None)()
