## Potencia:
def potencia(base, exponente):
    # caso base si exponente es 0

    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)
