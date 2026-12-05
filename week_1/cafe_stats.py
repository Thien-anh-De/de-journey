daily_orders = [
    {"drink": "Cà phê sữa", "qty": 2, "status": "completed"},
    {"drink": "Matcha Latte", "qty": 1, "status": "completed"},
    {"drink": "Cà phê sữa", "qty": 1, "status": "cancelled"},
    {"drink": "Cà phê sữa", "qty": 3, "status": "completed"},
    {"drink": "Trà đào", "qty": 0, "status": "completed"},
    {"drink": "Matcha Latte", "qty": 2, "status": "completed"}
]
def count_sold_drinks(orders):
    dict_count ={}
    for order in orders :
        drink_name=order["drink"]
        if order.get("status") == "completed" and order.get("qty")>0 :
            dict_count[drink_name]= dict_count.get(drink_name,0) + order["qty"]
    return dict_count

print(count_sold_drinks(daily_orders))
