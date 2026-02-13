# 🧾 ABP 4 - Sistema CRUD con POO y JSON

## 📌 Descripción

Sistema desarrollado en Python utilizando Programación Orientada a Objetos (POO).

Permite gestionar:

- 👤 Clientes
- 📦 Productos
- 👷 Trabajadores

El sistema realiza operaciones CRUD y persiste los datos en archivos JSON.
CRUD:
C → Create   (Crear)
R → Read     (Leer)
U → Update   (Actualizar)
D → Delete   (Eliminar)

## 🎯 Funcionalidades

✔ Crear registros  
✔ Listar registros  
✔ Editar registros  
✔ Eliminar registros  
✔ Buscar por distintos criterios  
✔ Gestión de errores con excepciones personalizadas  
✔ Persistencia en archivos JSON  

---

## 🏗 Estructura del proyecto

```
proyecto/
├── modelos/
│   ├── clientes.py
│   ├── productos.py
│   └── trabajadores.py
│
├── servicios/
│   ├── clientes_servicios.py
│   ├── productos_servicios.py
│   ├── trabajadores_servicios.py
│   └── errores.py
│
├── menus/
│   ├── menu_clientes.py
│   ├── menu_productos.py
│   └── menu_trabajadores.py
│
├── base_datos/
│   ├── clientes.json
│   ├── productos.json
│   └── trabajadores.json
│
├── docs/
│   ├── pregunta.md
│   └── diagrama_clases.puml
│
├── main.py
└── README.md
```


---

## ⚙ Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
- Manejo de archivos JSON
- Excepciones personalizadas (raise / try / except)
- PlantUML (diagrama de clases)
- Markdown (documentación)

---

## ▶ Cómo ejecutar el proyecto

1. Abrir terminal en la carpeta raíz.
2. Ejecutar:

python main.py


3. Usar el menú interactivo.

---

## 🧠 Conceptos aplicados

- Clases y herencia
- Encapsulamiento
- Separación por capas (modelo, servicio, interfaz)
- Persistencia de datos
- Gestión estructurada de errores

---

## 👨‍🏫 Autor

Proyecto académico desarrollado para el módulo ABP 4.