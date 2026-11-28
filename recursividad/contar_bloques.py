#contar bloques
def contar_bloques(n):
    if n <= 1:
        return n
    return n + contar_bloques(n - 1)

