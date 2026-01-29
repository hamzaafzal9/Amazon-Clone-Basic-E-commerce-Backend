from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core import database, deps
from app.models import review as review_model
from app.models import product as product_model
from app.models import user as user_model
from app.schemas import review as review_schema

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)

@router.post("/{product_id}", response_model=review_schema.ReviewResponse)
def create_review(
    product_id: int,
    review: review_schema.ReviewCreate,
    db: Session = Depends(database.get_db),
    current_user: user_model.User = Depends(deps.get_current_user)
):
    # 1. Check if product exists
    product = db.query(product_model.Product).filter(product_model.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # 2. Create Review
    new_review = review_model.Review(
        product_id=product.id,
        user_id=current_user.id,
        rating=review.rating,
        comment=review.comment
    )
    
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    
    return new_review