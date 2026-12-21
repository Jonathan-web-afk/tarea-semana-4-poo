# Tarea Semana 4: Organización Modular de un Proyecto Python con POO

**Estudiante:** Jonathan Zambrano Jarrin  
**Asignatura:** Programación Orientada a Objetos  

---

## Descripción del sistema desarrollado

Este proyecto implementa un sistema básico de gestión de restaurante llamado **"Sabores del Pacífico"** utilizando Programación Orientada a Objetos (POO) en Python. El sistema permite registrar platos y bebidas en un menú, inscribir clientes asignados a una mesa, asociar pedidos a su consumo acumulado y visualizar toda la información formateada en consola.

---

## Estructura del proyecto

El proyecto sigue una arquitectura modular separando los datos de la lógica de negocio:

```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Clase Producto: atributos (código, nombre, categoría, precio) y métodos propios.
│   └── cliente.py       # Clase Cliente: atributos (cédula, nombre, mesa, consumo) y registro de gastos.
├── servicios/
│   └── restaurante.py   # Clase Restaurante: gestiona las listas de productos, clientes y pedidos.
└── main.py              # Archivo principal que importa los módulos, crea instancias y ejecuta el sistema.
```

---

## Importancia de modularizar el software y separar responsabilidades

Dividir el código en carpetas como `modelos` y `servicios` mejora notablemente la calidad del desarrollo por tres razones principales:

1. **Mantenimiento sencillo:** Si en el futuro se necesita cambiar la forma en que se calcula un descuento o cómo se muestra un cliente, solo se edita el archivo correspondiente en `modelos/` sin afectar el resto del programa.
2. **Reutilización y orden:** Cada clase tiene una única responsabilidad clara (`Producto` y `Cliente` representan entidades; `Restaurante` coordina las operaciones), evitando archivos extensos y difíciles de leer.
3. **Escalabilidad:** Esta organización permite agregar nuevas entidades (como `Empleado` o `Factura`) o nuevos servicios sin desordenar el punto de arranque en `main.py`.
