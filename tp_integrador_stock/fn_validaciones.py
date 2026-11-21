def pedir_unidades(texto_solicitud):
    try:
        unidades = int(input(texto_solicitud))
    except ValueError:
        raise ValueError("El ingreso debe ser un número entero.")

    if unidades <= 0:
        raise ValueError("Las unidades deben ser mayores que 0.")

    return unidades
