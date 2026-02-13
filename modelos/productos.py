from dataclasses import dataclass


@dataclass
class Producto:
    producto_id: int
    nombre: str
    precio: float

    def actualizar(self, **kwargs):
        campos_validos = ["nombre", "precio"]

        for c in campos_validos:
            valor = kwargs.get(c)
            if valor is None:
                continue

            if c == "nombre" and isinstance(valor, str):
                valor = valor.strip()
                if not valor:
                    continue

            if c == "precio":
                valor = float(valor)
                if valor < 0:
                    raise ValueError("El precio no puede ser negativo.")

            setattr(self, c, valor)
