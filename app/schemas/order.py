from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# 1. Item Schema (What's inside the cart)
class OrderItemSchema(BaseModel):
    product_id: int
    quantity: int

# 2. Create Order Schema (The Checkout Payload)
class OrderCreate(BaseModel):
    items: List[OrderItemSchema]

# 3. Response Schema (What we show back)
class OrderResponse(BaseModel):
    id: int
    total_amount: int
    status: str
    created_at: datetime
    # We could list items here too, but let's keep it simple for now

    class Config:
        from_attributes = True