
def consulta_stock(inventario):
    # se hace comparación de la entrada del usuario con lo q tenemos en herramientas.
    # no retorna nada
    print("==== CONSULTA DE STOCK =====\n")
    #validación caso no tengamos herramientas.
    if not len(inventario):
        print("No se tiene cargada ninguna herramienta.")
        return

    consulta_herramienta = input("Ingresa nombre de herramienta a consultar: ").strip()
    

    if not len(consulta_herramienta):
        raise ValueError("No ingresaste ningún nombre")
        


    for item in inventario:
        if item["herramienta"].lower() == consulta_herramienta.lower():
            print(f"{item["herramienta"]} = {item["cantidad"]}")
            return

    print(f"El artículo {consulta_herramienta} no esta disponible.")

