from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core import database, deps
from app.models import order as order_model
from app.models import product as product_model
from app.models import user as user_model
from app.schemas import order as order_schema
from typing import List

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/", response_model=order_schema.OrderResponse)
def create_order(
    order_data: order_schema.OrderCreate, 
    db: Session = Depends(database.get_db),
    current_user: user_model.User = Depends(deps.get_current_user)
):
    # 1. Calculate Total Price & Prepare Items
    total_amount = 0
    db_order_items = []
    
    for item in order_data.items:
        # Find the product in DB to get real price and seller
        product = db.query(product_model.Product).filter(product_model.Product.id == item.product_id).first()
        
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        # Calculate cost
        cost = product.price * item.quantity
        total_amount += cost
        
        # Prepare the OrderItem record
        new_item = order_model.OrderItem(
            product_id=product.id,
            seller_id=product.seller_id, # Link to Seller for Multi-Vendor!
            quantity=item.quantity,
            price_at_purchase=product.price
        )
        db_order_items.append(new_item)

    # 2. Create the Order (The Receipt)
    new_order = order_model.Order(
        customer_id=current_user.id,
        total_amount=total_amount,
        status="Pending"
    )
    
    db.add(new_order)
    db.commit()
    db.refresh(new_order) # Get the new ID (e.g., Order #5)

    # 3. Save the Items (Linked to the Order)
    for item in db_order_items:
        item.order_id = new_order.id # Link item to the receipt
        db.add(item)
    
    db.commit()

    return new_order

@router.get("/my-orders", response_model=List[order_schema.OrderResponse])
def read_user_orders(
    db: Session = Depends(database.get_db),
    current_user: user_model.User = Depends(deps.get_current_user)
):
    # Fetch orders where the customer_id matches the logged-in user
    orders = db.query(order_model.Order)\
        .filter(order_model.Order.customer_id == current_user.id)\
        .order_by(order_model.Order.created_at.desc())\
        .all()
    return orders

# 1. Schema for Status Update
class OrderStatusUpdate(BaseModel):
    status: str

# 2. Endpoint to Update Status
@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    status_update: OrderStatusUpdate,
    db: Session = Depends(database.get_db),
    current_user: user_model.User = Depends(deps.get_current_user)
):
    # Find the order
    order = db.query(order_model.Order).filter(order_model.Order.id == order_id).first()
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    # In a real app, we would check if 'current_user' is the seller of the items in this order.
    # For simplicity in this clone, we assume any logged-in user can update (or check role="seller").
    
    order.status = status_update.status
    db.commit()
    
    return {"message": "Status updated successfully"}