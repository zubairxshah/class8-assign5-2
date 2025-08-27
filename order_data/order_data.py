from agents import function_tool
from typing import Optional
from utils.log_handler import log_event

# Simulated order database
orders = {
    "12345": {"status": "Shipped", "item": "Laptop", "delivery_date": "2025-08-20"},
    "67890": {"status": "Processing", "item": "Headphones", "delivery_date": "2025-08-25"},
    "11111": {"status": "Delivered", "item": "Smartphone", "delivery_date": "2025-08-10"}
}

@function_tool(
    is_enabled=lambda input: "order" in input.lower() and any(id in input for id in orders.keys())
)
def get_order_status(order_id: str) -> str:
    """
    Fetch the status of an order given its order ID.
    
    Args:
        order_id (str): The order ID to look up.
    
    Returns:
        str: The order status information or an error message.
    """
    # Log tool invocation
    log_event(f"Tool get_order_status called with order_id: {order_id}")
    
    if order_id in orders:
        order = orders[order_id]
        return f"Order {order_id}: {order['item']} is {order['status']}. Estimated delivery: {order['delivery_date']}."
    return "Order not found."