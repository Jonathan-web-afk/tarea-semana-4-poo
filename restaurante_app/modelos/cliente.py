# Archivo: restaurante_app/modelos/cliente.py
# Modelo que representa a un cliente del restaurante

class Cliente:
    """Representa a un cliente registrado en el sistema del restaurante."""

    def __init__(self, cedula, nombre, mesa):
        """Constructor que inicializa los datos básicos del cliente."""
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.consumo_total = 0.0

    def registrar_consumo(self, monto):
        """Suma el valor de un producto consumido al total del cliente."""
        if monto > 0:
            self.consumo_total = round(self.consumo_total + monto, 2)

    def __str__(self):
        """Devuelve una representación legible del cliente como texto."""
        return (
            f"Cliente: {self.nombre} (CI: {self.cedula}) | "
            f"Mesa: {self.mesa} | Consumo acumulado: ${self.consumo_total:.2f}"
        )
