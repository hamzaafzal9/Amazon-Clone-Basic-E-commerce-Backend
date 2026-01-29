from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core import database, deps
from app.models import product as product_model
from app.models import user as user_model
from app.schemas import product as product_schema

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.post("/", response_model=product_schema.ProductResponse)
def create_product(
    product: product_schema.ProductCreate, 
    db: Session = Depends(database.get_db),
    current_user: user_model.User = Depends(deps.get_current_user)
):
    # 1. Logic Check: (Optional) Ensure the user is a SELLER
    # For now, we allow any logged-in user, but normally you'd check:
    # if current_user.role != "seller": raise HTTPException(...)

    # 2. Create the Product
    new_product = product_model.Product(
        **product.model_dump(),  # Automatically map fields like name, price
        seller_id=current_user.id # <--- Link it to the logged-in user
    )
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

@router.get("/", response_model=List[product_schema.ProductResponse])
def get_products(db: Session = Depends(database.get_db)):
    products = db.query(product_model.Product).all()
    return products
