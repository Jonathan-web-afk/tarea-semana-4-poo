# Archivo: restaurante_app/main.py
# Punto de arranque del sistema de gestión de restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Función principal que instancia objetos y ejecuta las operaciones del sistema."""
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===\n")

    # 1. Crear instancia del servicio principal
    mi_restaurante = Restaurante("Sabores del Pacífico")

    # 2. Crear objetos de la clase Producto
    plato1 = Producto("P01", "Encebollado Mixto", "Plato Fuerte", 4.50)
    plato2 = Producto("P02", "Ceviche de Camarón", "Entrada", 6.00)
    bebida1 = Producto("B01", "Jugo de Maracuyá", "Bebida", 1.50)

    # Aplicar un descuento de ejemplo a uno de los productos
    plato2.aplicar_descuento(10)

    # 3. Agregar productos al servicio del restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    print()

    # 4. Crear objetos de la clase Cliente
    cliente1 = Cliente("0912345678", "Carlos Mendoza", 4)
    cliente2 = Cliente("0987654321", "María Fernanda Ruiz", 7)

    # 5. Registrar clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    print()

    # 6. Simular pedidos realizados por los clientes
    mi_restaurante.asignar_pedido(cliente1, plato1)
    mi_restaurante.asignar_pedido(cliente1, bebida1)
    mi_restaurante.asignar_pedido(cliente2, plato2)

    # 7. Mostrar la información organizada en consola (usa automáticamente __str__)
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
