raw_orders = [
    {"order_id": "ORD01", "customer": "An", "amount": 150000, "status": "completed"},
    {"order_id": "ORD02", "customer": "Bình", "amount": None, "status": "completed"},
    {"order_id": "ORD03", "customer": "Chi", "amount": 200000, "status": "cancelled"},
    {"order_id": "ORD04", "customer": "Dũng", "status": "completed"},
    {"order_id": "ORD05", "customer": "An", "amount": 50000, "status": "completed"}
]
def calculate_valid_revenue(orders):
    total_revenue = 0
    for order in orders:
        if order.get("status") == "completed" and order.get("amount") is not None:
            total_revenue += order.get("amount")
    return total_revenue

print(calculate_valid_revenue(raw_orders))