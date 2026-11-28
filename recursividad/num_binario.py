## decimal a binario
def a_binario(n):
    if n < 2:
        return str(n)
    return a_binario(n // 2) + str(n % 2)



