import validar_num as accfn


# ejercicio 1 de factorial
import factorial as fn1
try:
    lim1 = accfn.validar_num("Ingrese el número hasta donde desea imprimir: ")
    for n in range(lim1+1):
        print(f"{n}!: {fn1.factorial(n)}")
except ValueError as err:
    print(f"Error: {err}")


# ejercicio 2: sucesión de fibonacci
import fibonacci as fn2

try:
    
    lim = accfn.validar_num("Ingrese el número de posición hasta donde se debe imprimir: ")

    for n in range(1,lim+1):
        print(f"Posición {n}: {fn2.fibonacci(n)}")
    
except ValueError as err:
    print(f"Error: {err}")






# ejercicio 3: potencias de base
import potencia as fn3

try:
    base = accfn.validar_num("Base: ")
    exponente = accfn.validar_num("Exponente (entero no negativo): ")

    print(f"{base}^{exponente} = {fn3.potencia(base, exponente)}")
except ValueError as err:
    print(f"Error: {err}")

## ejercicio 4: num a binario
import num_binario as fn4
try:
    num_binario = accfn.validar_num("Ingrese número a convertir a binario: ")

    print(fn4.a_binario(num_binario))


except ValueError as err:
    print(f"Error: {err}")


### ejercicio 5: de palindromo
import palindromo as fn5

try:
    # asi se mantiene consistente en caso de mayusculas
    palabra = input("Ingrese la palabra para comprobar: ").strip().lower()

    if(len(palabra) <= 0):
        raise ValueError("Error: debe ingresar palabra")

    if palabra.isdecimal():
        raise TypeError("No se permite números")

    print(fn5.es_palindromo(palabra))

except ValueError as err:
    print(f"Error:{err}")

## ejercicio 6: suma de digitos en una números
import suma_digitos as fn6

try:
    num_digitos = accfn.validar_num("Ingresa el número a sumar digitos: ")

    print(fn6.suma_digitos(num_digitos))

except ValueError as err:
    print(f"Error: {err}")

# ejercicio 7 piramide de bloques

import contar_bloques as fn7

try:
    cantidad_bloques = accfn.validar_num("Ingresar niveles de bloques: ")

    print(fn7.contar_bloques(cantidad_bloques))

except ValueError as err:
    print(f"Error: {err}")


## ejercicio 8 contar cantidad de digitos
import contar_digitos as fn8
try:
    numero_positivo = accfn.validar_num("Ingresar el número: ")
    digitos = accfn.validar_num("Ingresá el digito a contar: ")

    if digitos > 9:
        raise ValueError("El dígito debe ser de 0 a 9")

    print(fn8.contar_digito(numero_positivo,digitos))

except ValueError as err:
    print(f"Error: {err}")
