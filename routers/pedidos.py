from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import get_db

router = APIRouter(
    prefix="/pedidos",
    tags=["pedidos"]
)


@router.post("/", response_model=schemas.Pedido)
def crear_pedido(pedido: schemas.PedidoCreate, db: Session = Depends(get_db)):
    """Crear un nuevo pedido"""
    # Verificar que el usuario existe
    usuario = db.query(models.Usuario).filter(models.Usuario.id == pedido.usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Calcular el total
    total = pedido.cantidad * pedido.precio_unitario
    
    db_pedido = models.Pedido(
        **pedido.model_dump(),
        total=total
    )
    db.add(db_pedido)
    db.commit()
    db.refresh(db_pedido)
    return db_pedido


@router.get("/", response_model=List[schemas.Pedido])
def listar_pedidos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener lista de pedidos"""
    pedidos = db.query(models.Pedido).offset(skip).limit(limit).all()
    return pedidos


@router.get("/{pedido_id}", response_model=schemas.PedidoConUsuario)
def obtener_pedido(pedido_id: int, db: Session = Depends(get_db)):
    """Obtener un pedido por ID con información del usuario"""
    pedido = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@router.get("/usuario/{usuario_id}", response_model=List[schemas.Pedido])
def obtener_pedidos_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Obtener todos los pedidos de un usuario"""
    usuario = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    pedidos = db.query(models.Pedido).filter(models.Pedido.usuario_id == usuario_id).all()
    return pedidos


@router.put("/{pedido_id}", response_model=schemas.Pedido)
def actualizar_pedido(pedido_id: int, pedido: schemas.PedidoUpdate, db: Session = Depends(get_db)):
    """Actualizar un pedido"""
    db_pedido = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if db_pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    # Actualizar solo los campos proporcionados
    pedido_data = pedido.model_dump(exclude_unset=True)
    for key, value in pedido_data.items():
        setattr(db_pedido, key, value)
    
    # Recalcular el total si cambiaron cantidad o precio
    if 'cantidad' in pedido_data or 'precio_unitario' in pedido_data:
        db_pedido.total = db_pedido.cantidad * db_pedido.precio_unitario
    
    db.commit()
    db.refresh(db_pedido)
    return db_pedido


@router.delete("/{pedido_id}")
def eliminar_pedido(pedido_id: int, db: Session = Depends(get_db)):
    """Eliminar un pedido"""
    db_pedido = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if db_pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    db.delete(db_pedido)
    db.commit()
    return {"mensaje": "Pedido eliminado correctamente"}
