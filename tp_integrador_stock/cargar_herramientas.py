def cargar_herramientas(inventario):
    print("==== CARGA DE STOCK INICIAL ====")
    print("="*24)
    # bloque de validación de la carga inicial de las herramientas a cargar.
    # cada validación tiene un raise para capturar error.
    while True:
        # se evalua:
        # validar tipo de dato que necesitamos
        # validación extra: (mayor q 0)
        try:
            try:
                carga_inicial = int(input("Ingrese la cantidad de herramientas distintas a cargar: (número entero):  "))
            except ValueError:
                raise ValueError("Debe ingresar un número")
            
            if carga_inicial <= 0:
                raise ValueError("El número debe ser mayor que 0")
            
            break
        
        except ValueError as error:
            print(f"Error: {error}. Intenta nuevamente \n")
            
    # aca veremos de solicitar en loop el dato correcto
    for n in range(carga_inicial):
        while True:
            try:
                nombre = input(f"Ingrese nombre de la herramienta {n+1}: ").strip()

                if not len(nombre):
                    raise ValueError("Debe ingresar un nombre válido")

                if nombre.isnumeric():
                    raise ValueError("El nombre no solo puede contener números")


                # validar si nombre existe. Sacar afuera a una función
            
                for itm in inventario:
                    if itm["herramienta"].lower() == nombre.lower():
                        raise ValueError("El nombre igresado esta duplicado")
                break

            except ValueError as error:
                print(f"Error: {error} Intenta nuevamente \n")

        while True:
            try:
                try:

                    cargar_cantidad = int(input(f"Ingrese la cantidad para {nombre}: "))
                except ValueError:
                    raise ValueError("Debe ingresar un número")
                
                if cargar_cantidad < 0:
                    raise ValueError("El número no debe ser negativo")

                break

            except ValueError as error:
                print(f"Error: {error} Intenta nuevamente \n")
        # si no se ha capturado ningun error, se agrega la herramienta.
        inventario.append({"herramienta": nombre, "cantidad": cargar_cantidad})
    print("Herramientas cargadas:\n")
    for item in range(len(inventario)):
        nombre_herramienta = inventario[item]["herramienta"]
        cantidad_herramienta = inventario[item]["cantidad"]
        print(f"{nombre_herramienta} = {cantidad_herramienta}\n")
