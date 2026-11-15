def visualizar_inventario(inventario):

    print("===== STOCK ACTUAL =====\n")
    if(not len(inventario)):
        print("No se tiene ningun elemento en la lista.")
        return
    
    for item in inventario:
        print(f"{item["herramienta"]}: {item["cantidad"]} unidades")

