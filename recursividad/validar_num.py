def validar_num(mensaje):
    try:
        numero = int(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un número entero.")
    if numero < 0:
        raise ValueError("El número no puede ser negativo.")
    return numero