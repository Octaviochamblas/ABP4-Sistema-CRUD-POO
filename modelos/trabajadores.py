from dataclasses import dataclass


@dataclass
class Trabajador:
    trabajador_id: int
    nombre: str
    apellido: str
    correo: str
    cargo: str

    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}".strip()

    def actualizar(self, **kwargs):
        campos_validos = ["nombre", "apellido", "correo", "cargo"]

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
