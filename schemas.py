from pydantic import BaseModel, EmailStr
from typing import List, Optional, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    pass


# Esquemas de Usuario
class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr
    telefono: Optional[str] = None
    direccion: Optional[str] = None


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None


class Usuario(UsuarioBase):
    id: int
    fecha_registro: datetime
    
    class Config:
        from_attributes = True


# Esquemas de Pedido
class PedidoBase(BaseModel):
    producto: str
    cantidad: int
    precio_unitario: float


class PedidoCreate(PedidoBase):
    usuario_id: int


class PedidoUpdate(BaseModel):
    producto: Optional[str] = None
    cantidad: Optional[int] = None
    precio_unitario: Optional[float] = None
    estado: Optional[str] = None


class Pedido(PedidoBase):
    id: int
    usuario_id: int
    total: float
    estado: str
    fecha_pedido: datetime
    
    class Config:
        from_attributes = True


class UsuarioConPedidos(Usuario):
    pedidos: List[Pedido] = []


class PedidoConUsuario(Pedido):
    usuario: Usuario
