from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.order import Order
from app.schemas.order_schema import OrderRead
from app.routes.admin_routes import get_current_admin

router = APIRouter(prefix="/admins/orders", tags=["admin-orders"])

@router.get("/", response_model=list[OrderRead])
def list_orders(db: Session = Depends(get_db), _: object = Depends(get_current_admin)):
    return db.query(Order).order_by(Order.order_date.desc()).all()

@router.get("/{order_id}", response_model=OrderRead)
def get_order(order_id: int, db: Session = Depends(get_db), _: object = Depends(get_current_admin)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.patch("/{order_id}/fulfill")
def fulfill_order(order_id: int, db: Session = Depends(get_db), _: object = Depends(get_current_admin)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.order_status = "fulfilled"
    db.add(order)
    db.commit()
    db.refresh(order)
    return {"status": "fulfilled"}
