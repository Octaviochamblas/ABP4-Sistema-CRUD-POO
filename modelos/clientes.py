from dataclasses import dataclass


@dataclass
class Persona:
    nombre: str
    apellido: str

    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}".strip()


@dataclass
class Cliente(Persona):
    correo: str
    cliente_id: int

    def actualizar(self, **kwargs):
        campos_validos = ["nombre", "apellido", "correo"]

        for c in campos_validos:
            valor = kwargs.get(c)

            if valor is None:
                continue

            if isinstance(valor, str):
                valor = valor.strip()
                if not valor:
                    continue

            if c == "correo":
                valor = valor.lower()

            setattr(self, c, valor)

    def resumen(self) -> str:
        return f"ID: {self.cliente_id} | Nombre: {self.nombre} {self.apellido} | Correo: {self.correo}"
