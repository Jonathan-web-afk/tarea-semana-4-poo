# Archivo: restaurante_app/servicios/restaurante.py
# Servicio encargado de gestionar los productos y clientes del restaurante

class Restaurante:
    """Gestiona el catálogo de productos y los clientes atendidos en el restaurante."""

    def __init__(self, nombre_restaurante):
        """Constructor que inicializa el nombre del restaurante y sus listas de registro."""
        self.nombre_restaurante = nombre_restaurante
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un objeto Producto en el menú del restaurante."""
        self.menu.append(producto)
        print(f"Producto agregado al menú: {producto.nombre}")

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema del restaurante."""
        self.clientes.append(cliente)
        print(f"Cliente registrado: {cliente.nombre} en Mesa {cliente.mesa}")

    def asignar_pedido(self, cliente, producto):
        """Asocia el consumo de un producto a un cliente registrado."""
        cliente.registrar_consumo(producto.precio)
        print(f"Pedido registrado -> {cliente.nombre} pidió '{producto.nombre}' (${producto.precio:.2f})")

    def mostrar_menu(self):
        """Imprime en consola todos los productos disponibles en el menú."""
        print(f"\n--- MENÚ DE {self.nombre_restaurante.upper()} ---")
        if not self.menu:
            print("No hay productos registrados en el menú.")
        else:
            for producto in self.menu:
                print(f"  * {producto}")

    def mostrar_clientes(self):
        """Imprime en consola todos los clientes registrados y su consumo."""
        print(f"\n--- CLIENTES ATENDIDOS EN {self.nombre_restaurante.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        else:
            for cliente in self.clientes:
                print(f"  * {cliente}")
