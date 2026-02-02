from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    telefono = Column(String, nullable=True)
    direccion = Column(String, nullable=True)
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    # Relación con pedidos
    pedidos = relationship("Pedido", back_populates="usuario")


class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    producto = Column(String)
    cantidad = Column(Integer)
    precio_unitario = Column(Float)
    total = Column(Float)
    estado = Column(String, default="pendiente")  # pendiente, procesando, enviado, entregado
    fecha_pedido = Column(DateTime, default=datetime.utcnow)
    
    # Relación con usuario
    usuario = relationship("Usuario", back_populates="pedidos")
