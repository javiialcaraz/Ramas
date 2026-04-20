def process_payment(order):
    if order.payment_method == "credit_card":
        return process_credit_card(order)

    if order.payment_method == "paypal":
        return process_paypal(order)

    return "Unsupported payment method"


def process_credit_card(order):
    if not is_valid_credit_card(order.card_details):
        return "Invalid card"
    return process_credit_card_payment(order)


def process_paypal(order):
    if not is_valid_paypal_account(order.paypal_account):
        return "Invalid PayPal account"
    return process_paypal_payment(order)
