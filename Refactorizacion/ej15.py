def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: división entre cero"
    except TypeError:
        return "Error: tipos de datos no válidos"
