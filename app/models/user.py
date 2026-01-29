from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship  # <--- Add this import
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)

    # <--- Add this line to link back to products
    products = relationship("Product", back_populates="owner")
    # Add this line below the 'products' relationship
    orders = relationship("Order", back_populates="customer")
