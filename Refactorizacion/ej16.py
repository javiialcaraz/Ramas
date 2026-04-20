def process_order(order):
    if not order.is_valid():
        return "Invalid order"
    apply_order_operations(order)
    return "Order processed"


def apply_order_operations(order):
    calculate_shipping(order)
    apply_discount(order)
    update_stock(order)
    notify_customer(order)


def calculate_shipping(order):
    calculate_shipping_cost(order)


def apply_discount(order):
    calculate_discount(order)


def update_stock(order):
    update_inventory(order)


def notify_customer(order):
    send_email(order)
