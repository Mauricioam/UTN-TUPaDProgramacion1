## factorial ejercicio 1)
def factorial(n):
    if n < 0:
        print("Error: debe ingresar un número entero positivo")
        return
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)