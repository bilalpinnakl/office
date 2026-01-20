# schemas.py
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional


# -------------------------
# Order item schema
# -------------------------
class OrderItem(BaseModel):
    item_name: str = Field(..., example="burger")
    qty: int = Field(..., example=2)
    size: str = Field(..., example="jumbo")  # small / medium / large / jumbo
    exclude: List[str] = Field(default_factory=list, example=["onion", "mayo"])
    addons: List[str] = Field(default_factory=list, example=["cheese", "lettuce"])


# -------------------------
# Request to create an order
# -------------------------
class OrderCreate(BaseModel):
    phone: str = Field(..., example="03001234567")
    customer_name: str = Field(..., example="Bilal")
    email: Optional[EmailStr] = Field(None, example="bilal@example.com")
    address: Optional[str] = Field(None, example="Karachi")
    status: str = Field(default="pending", example="booked")  # booked / pending / cancelled
    order_details: List[OrderItem]


# -------------------------
# Request to update an order
# -------------------------
class OrderUpdate(BaseModel):
    status: Optional[str] = Field(None, example="cancelled")  # booked / pending / cancelled
    order_details: Optional[List[OrderItem]] = None


# -------------------------
# Response schema for order retrieval
# -------------------------
class CustomerResponse(BaseModel):
    phone: str
    customer_name: str
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    created_at: Optional[str] = None


class OrderResponse(BaseModel):
    order_id: int
    phone: str
    status: str
    order_details: List[OrderItem]
    order_text: str  # plain English description
    created_at: Optional[str] = None
    customer: Optional[CustomerResponse] = None
