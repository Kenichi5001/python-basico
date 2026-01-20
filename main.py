def mostrar_menu():
    print("=== SISTEMA DE VENTAS ===")
    print("1. Agregar producto")
    print("2. Ver total")
    print("3. Salir")

productos = []

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio del producto: "))
        productos.append(precio)
        print("Producto agregado correctamente\n")

    elif opcion == "2":
        total = sum(productos)
        print(f"Total a pagar: S/ {total}\n")

    elif opcion == "3":
        print("Gracias por usar el sistema")
        break

    else:
        print("Opción inválida\n")
