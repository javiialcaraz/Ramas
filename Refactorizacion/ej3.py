def is_available(item):
    return True

def verificar_disponibilidad(order):
    for item in order.items:
        if not is_available(item):
            return False
    return True

def calcular_total(order):
    total = 0
    for item in order.items:
        total += item.price * item.quantity
    return total

def aplicar_descuento(total, order):
    if order.discount_code:
        return total - (total * 0.1)
    return total

def process_order(order):
    if not verificar_disponibilidad(order):
        return "Item not available"

    total = calcular_total(order)
    total = aplicar_descuento(total, order)

    return total
