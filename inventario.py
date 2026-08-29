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


def listar_productos():
    print("\n--- LISTADO DE PRODUCTOS ---")

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print(
            f"ID: {producto['id']} | "
            f"Nombre: {producto['nombre']} | "
            f"Precio: ${producto['precio']} | "
            f"Categoría: {producto['categoria']} | "
            f"Stock: {producto['stock']}"
        )


crear_producto()
listar_productos()
