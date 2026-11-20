def alta_nuevo_producto(inventario):
    print("======= ALTA NUEVO PRODUCTO =======")

    nuevo_nombre = input("Ingresa el nombre del producto: ")
    nuevo_nombre = nuevo_nombre.strip()
#validaciones de entrada de usuario
    if not len(nuevo_nombre):
        raise ValueError("No ingresaste ningún nombre")


# validación para evitar nombre duplicado
    for n in inventario:
        if n["herramienta"].lower() == nuevo_nombre.lower():
            raise ValueError("El artículo ya esta en el inventario.")

    
    try:
        cantidad_producto = int(input(f"Ingresa la cantidad para producto {nuevo_nombre}: "))

    except ValueError:
        raise ValueError("La cantidad debe ser número entero")

    if cantidad_producto < 0:
        raise ValueError("El número debe ser mayor o igual que 0")

    
    inventario.append({"herramienta": nuevo_nombre, "cantidad": cantidad_producto})