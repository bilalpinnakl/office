from fastapi import FastAPI, HTTPException
from crud import (
    create_order,
    get_orders_with_customer,
    get_order,
    update_order,
    delete_order
)
from schemas import OrderCreate, OrderUpdate
from tools import get_menu_tool

app = FastAPI(title="Food Order API")

# ----------------------
# ORDER ENDPOINTS
# ----------------------

@app.get("/orders")
def read_orders():
    return get_orders_with_customer()

@app.get("/orders/{order_id}")
def read_order(order_id: int):
    order = get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.post("/orders")
def add_order(order: OrderCreate):
    inserted = create_order(order)
    return {"message": "Order created successfully", "data": inserted}

@app.put("/orders/{order_id}")
def edit_order(order_id: int, updates: OrderUpdate):
    updated = update_order(order_id, updates.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order updated successfully", "data": updated}

@app.delete("/orders/{order_id}")
def remove_order(order_id: int):
    deleted = delete_order(order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}

# ----------------------
# TOOL ENDPOINT (KB ACCESS)
# ----------------------

@app.post("/tool/get_menu")
def get_menu(query: str):
    return get_menu_tool(query)
