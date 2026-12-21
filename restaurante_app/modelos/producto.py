# Archivo: restaurante_app/modelos/producto.py
# Modelo que representa un producto (plato o bebida) del restaurante

class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(self, codigo, nombre, categoria, precio):
        """Constructor que inicializa los atributos del producto."""
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def aplicar_descuento(self, porcentaje):
        """Reduce el precio del producto según un porcentaje dado."""
        if 0 < porcentaje < 100:
            descuento = self.precio * (porcentaje / 100)
            self.precio = round(self.precio - descuento, 2)

    def __str__(self):
        """Devuelve una representación legible del producto como texto."""
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"
