from pydantic import BaseModel
from datetime import datetime

# 1. Create Schema (What user sends)
class ReviewCreate(BaseModel):
    rating: int
    comment: str

# 2. Response Schema (What we show)
class ReviewResponse(BaseModel):
    id: int
    user_id: int
    rating: int
    comment: str
    created_at: datetime
    
    # We'll add a helper to show the user's email if we wanted, 
    # but for now let's keep it simple.
    
    class Config:
        from_attributes = True