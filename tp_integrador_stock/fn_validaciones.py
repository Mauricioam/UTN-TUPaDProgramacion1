def pedir_unidades():
    try:
        unidades = int(input("Unidades del movimiento: "))
    except ValueError:
        raise ValueError("Las unidades deben ser un número entero.")

    if unidades <= 0:
        raise ValueError("Las unidades deben ser mayores que 0.")

    return unidades
