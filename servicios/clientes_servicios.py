import json
import os
from dataclasses import asdict
from typing import List, Optional, Dict

from modelos.clientes import Cliente
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError

class ClientesServicios:
    def __init__(self, ruta_json: str):
        self.ruta_json = ruta_json
        self._data = self._cargar_data()
        self._clientes: List[Cliente] = self._hidratar(self._data.get("items", []))

    def _asegurar_carpeta(self):
        carpeta = os.path.dirname(self.ruta_json)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)

    def _cargar_data(self) -> Dict:
        self._asegurar_carpeta()

        if not os.path.exists(self.ruta_json):
            return {"ultimo_id": 0, "items": []}

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            return {"ultimo_id": 0, "items": []}
        except OSError as e:
            raise PersistenciaError(f"No se pudo leer el archivo JSON: {e}")


        data.setdefault("ultimo_id", 0)
        data.setdefault("items", [])
        return data

    def _guardar_data(self) -> None:
        try:
            self._data["items"] = [asdict(c) for c in self._clientes]
            self._asegurar_carpeta()
            with open(self.ruta_json, "w", encoding="utf-8") as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)
        except OSError as e:
            raise PersistenciaError(f"No se pudo guardar el archivo JSON: {e}")

    def _hidratar(self, lista: List[Dict]) -> List[Cliente]:
        out = []
        for c in lista:
            out.append(
                Cliente(
                    nombre=c["nombre"],
                    apellido=c["apellido"],
                    correo=c["correo"],
                    cliente_id=int(c["cliente_id"]),
                )
            )
        return out

    def _nuevo_id(self) -> int:
        self._data["ultimo_id"] = int(self._data.get("ultimo_id", 0)) + 1
        return self._data["ultimo_id"]

    def _correo_valido(self, correo: str) -> bool:
        correo = (correo or "").strip()
        if "@" not in correo:
            return False
        dominio = correo.split("@")[-1]
        return "." in dominio

    # ===== CRUD =====
    def crear_cliente(self, nombre: str, apellido: str, correo: str) -> Cliente:
        nombre = (nombre or "").strip()
        apellido = (apellido or "").strip()
        correo = (correo or "").strip().lower()

        if not nombre or not apellido:
            raise ValidacionError("Nombre y apellido son obligatorios.")

        if not self._correo_valido(correo):
            raise ValidacionError("Correo inválido.")

        if self.buscar_por_correo(correo) is not None:
            raise ValidacionError("Ya existe un cliente con ese correo.")

        nuevo = Cliente(
            cliente_id=self._nuevo_id(),
            nombre=nombre,
            apellido=apellido,
            correo=correo,
        )

        self._clientes.append(nuevo)
        self._guardar_data()
        return nuevo


    def listar(self) -> List[Cliente]:
        return sorted(self._clientes, key=lambda x: x.cliente_id)

    def buscar_por_id(self, cliente_id: int) -> Optional[Cliente]:
        for c in self._clientes:
            if c.cliente_id == cliente_id:
                return c
        return None

    def buscar_por_correo(self, correo: str) -> Optional[Cliente]:
        correo = (correo or "").strip().lower()
        for c in self._clientes:
            if c.correo == correo:
                return c
        return None

    def editar_cliente(self, cliente_id: int, **kwargs) -> Cliente:
        c = self.buscar_por_id(cliente_id)
        if not c:
            raise NoEncontradoError("Cliente no encontrado.")

        c.actualizar(**kwargs)
        self._guardar_data()
        return c

        c.actualizar(**kwargs)
        self._guardar_data()
        return c

    def eliminar_cliente(self, cliente_id: int) -> None:
        antes = len(self._clientes)
        self._clientes = [c for c in self._clientes if c.cliente_id != cliente_id]

        if len(self._clientes) == antes:
            raise NoEncontradoError("Cliente no encontrado.")

        self._guardar_data()


    def buscar_por_nombre(self, nombre: str):
        nombre = (nombre or "").strip().lower()
        return [
            c for c in self._clientes
            if c.nombre.lower() == nombre
        ]

    def buscar_por_apellido(self, apellido: str):
        apellido = (apellido or "").strip().lower()
        return [
            c for c in self._clientes
            if c.apellido.lower() == apellido
        ]

    def buscar_general(self, valor: str):
        valor = (valor or "").strip().lower()

        resultados = []

        for c in self._clientes:
            if (
                str(c.cliente_id) == valor or
                c.nombre.lower() == valor or
                c.apellido.lower() == valor or
                c.correo.lower() == valor
            ):
                resultados.append(c)

        return resultados
