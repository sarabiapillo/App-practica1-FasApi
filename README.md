# API de Usuarios y Pedidos - FastAPI

Aplicación web para gestionar usuarios y pedidos usando FastAPI.

## Características

- ✅ CRUD completo de usuarios
- ✅ CRUD completo de pedidos
- ✅ Relaciones entre usuarios y pedidos
- ✅ Validación de datos con Pydantic
- ✅ Base de datos SQLite con SQLAlchemy
- ✅ Documentación automática (Swagger UI)

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Ejecutar la aplicación

```bash
python main.py
```

O con uvicorn directamente:
```bash
uvicorn main:app --reload
```

La API estará disponible en: `http://localhost:8000`

## Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints principales

### Usuarios

- `POST /usuarios/` - Crear usuario
- `GET /usuarios/` - Listar usuarios
- `GET /usuarios/{id}` - Obtener usuario con sus pedidos
- `PUT /usuarios/{id}` - Actualizar usuario
- `DELETE /usuarios/{id}` - Eliminar usuario

### Pedidos

- `POST /pedidos/` - Crear pedido
- `GET /pedidos/` - Listar pedidos
- `GET /pedidos/{id}` - Obtener pedido con información del usuario
- `GET /pedidos/usuario/{usuario_id}` - Obtener pedidos de un usuario
- `PUT /pedidos/{id}` - Actualizar pedido
- `DELETE /pedidos/{id}` - Eliminar pedido

## Ejemplos de uso

### Crear un usuario

```json
POST /usuarios/
{
  "nombre": "Juan Pérez",
  "email": "juan@example.com",
  "telefono": "123456789",
  "direccion": "Calle Principal 123"
}
```

### Crear un pedido

```json
POST /pedidos/
{
  "usuario_id": 1,
  "producto": "Laptop HP",
  "cantidad": 2,
  "precio_unitario": 500.00
}
```

## Estructura del proyecto

```
app1/
├── main.py              # Punto de entrada
├── database.py          # Configuración de BD
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Esquemas Pydantic
├── routers/
│   ├── usuarios.py      # Endpoints de usuarios
│   └── pedidos.py       # Endpoints de pedidos
├── requirements.txt     # Dependencias
└── README.md
```
