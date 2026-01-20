# crud.py
import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

CUSTOMERS_TABLE = "customers"
ORDERS_TABLE = "orders"


# -------------------------
# Helper: Convert order_details JSON to plain English
# -------------------------
def order_details_to_text(order_details):
    lines = []
    for item in order_details:
        parts = [
            f"{item['qty']} x {item['size']} {item['item_name']}"
        ]
        if item.get("exclude"):
            parts.append(f"without {', '.join(item['exclude'])}")
        if item.get("addons"):
            parts.append(f"with {', '.join(item['addons'])}")
        lines.append(" ".join(parts))
    return "; ".join(lines)


# -------------------------
# Create Order
# -------------------------
def create_order(order):
    # Upsert customer
    supabase.table(CUSTOMERS_TABLE).upsert({
        "phone": order.phone,
        "customer_name": order.customer_name,
        "email": order.email,
        "address": order.address
    }).execute()

    # Insert order
    inserted = supabase.table(ORDERS_TABLE).insert({
        "phone": order.phone,
        "status": order.status,
        "order_details": [item.model_dump() for item in order.order_details]
    }).execute()

    return inserted.data


# -------------------------
# Get all orders (with customer info & plain text order_details)
# -------------------------
def get_orders_with_customer():
    # Fetch customers
    customers = {
        c["phone"]: c
        for c in supabase.table(CUSTOMERS_TABLE).select("*").execute().data
    }

    # Fetch orders
    orders = supabase.table(ORDERS_TABLE).select("*").execute().data

    # Merge and convert order_details to plain English
    result = []
    for o in orders:
        result.append({
            "order_id": o["order_id"],
            "phone": o["phone"],
            "status": o["status"],
            "order_details": o["order_details"],
            "order_text": order_details_to_text(o["order_details"]),
            "created_at": o["created_at"],
            "customer": customers.get(o["phone"])
        })
    return result


# -------------------------
# Get single order by ID
# -------------------------
def get_order(order_id: int):
    orders = supabase.table(ORDERS_TABLE).select("*").eq("order_id", order_id).execute().data
    if not orders:
        return None

    o = orders[0]

    # Fetch customer
    customer = supabase.table(CUSTOMERS_TABLE).select("*").eq("phone", o["phone"]).execute().data
    customer = customer[0] if customer else None

    return {
        "order_id": o["order_id"],
        "phone": o["phone"],
        "status": o["status"],
        "order_details": o["order_details"],
        "order_text": order_details_to_text(o["order_details"]),
        "created_at": o["created_at"],
        "customer": customer
    }


# -------------------------
# Update an order
# -------------------------
def update_order(order_id: int, updates: dict):
    if "order_details" in updates:
        # Convert order_details to list of dicts
        updates["order_details"] = [item.model_dump() if hasattr(item, "model_dump") else item for item in updates["order_details"]]

    updated = supabase.table(ORDERS_TABLE).update(updates).eq("order_id", order_id).execute().data
    if not updated:
        return None
    return get_order(order_id)


# -------------------------
# Delete an order by ID
# -------------------------
def delete_order(order_id: int):
    deleted = supabase.table(ORDERS_TABLE).delete().eq("order_id", order_id).execute().data
    return deleted if deleted else None
