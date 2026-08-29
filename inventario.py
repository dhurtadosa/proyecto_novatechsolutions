print("Sistema de Inventario - NovaTech Solutions")

productos = []


def crear_producto():
    producto = {
        "id": int(input("ID: ")),
        "nombre": input("Nombre: "),
        "precio": float(input("Precio: ")),
        "categoria": input("Categoría: "),
        "stock": int(input("Stock: "))
    }

    productos.append(producto)
    print("Producto creado correctamente.")


crear_producto()
