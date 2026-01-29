from pydantic import BaseModel
from typing import Optional

# 1. Base Schema (Shared properties)
class ProductBase(BaseModel):
    name: str
    description: str
    price: int  # Price in cents (e.g., 1000 = $10.00)
    stock_quantity: int
    category: str
    image_url: Optional[str] = None

# 2. Create Schema (What the user sends)
class ProductCreate(ProductBase):
    pass

# 3. Response Schema (What we send back)
class ProductResponse(ProductBase):
    id: int
    seller_id: int  # We want to know who sells this!

    class Config:
        from_attributes = True