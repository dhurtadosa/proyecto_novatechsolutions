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


def editar_producto():
    id_producto = int(input("\nID del producto a editar: "))

    for producto in productos:
        if producto["id"] == id_producto:
            producto["nombre"] = input("Nuevo nombre: ")
            producto["precio"] = float(input("Nuevo precio: "))
            producto["categoria"] = input("Nueva categoría: ")
            producto["stock"] = int(input("Nuevo stock: "))

            print("Producto actualizado correctamente.")
            return

    print("Producto no encontrado.")


def eliminar_producto():
    id_producto = int(input("\nID del producto a eliminar: "))

    for producto in productos:
        if producto["id"] == id_producto:
            productos.remove(producto)
            print("Producto eliminado correctamente.")
            return

    print("Producto no encontrado.")


crear_producto()
listar_productos()
editar_producto()
listar_productos()
eliminar_producto()
listar_productos()
