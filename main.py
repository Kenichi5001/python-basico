def mostrar_menu():
    print("\n=== SISTEMA DE VENTAS ===")
    print("1. Agregar producto")
    print("2. Ver total")
    print("3. Salir")


def agregar_producto(productos):
    try:
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio del producto: "))
        productos.append(precio)
        print(f"Producto '{nombre}' agregado correctamente.")
    except ValueError:
        print("Error: ingrese un precio válido.")


def ver_total(productos):
    if not productos:
        print("No hay productos registrados.")
    else:
        total = sum(productos)
        print(f"Total a pagar: S/ {total:.2f}")


def main():
    productos = []

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto(productos)
        elif opcion == "2":
            ver_total(productos)
        elif opcion == "3":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida.")


main()

