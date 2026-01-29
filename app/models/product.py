from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Integer)  # Stored in cents (e.g., $10.00 = 1000) to avoid decimal errors
    stock_quantity = Column(Integer)
    image_url = Column(String)
    category = Column(String)
    
    # The Foreign Key links this product to a specific User (Seller)
    seller_id = Column(Integer, ForeignKey("users.id"))

    # This creates a virtual link so you can access details like product.owner.email
    owner = relationship("User", back_populates="products")

    reviews = relationship("Review", back_populates="product")
