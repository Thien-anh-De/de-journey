menu_prices = {
    "Cà phê sữa": 25000,
    "Matcha Latte": 35000,
    "Trà đào": 30000
}

daily_orders = [
    {"drink": "Cà phê sữa", "qty": 2, "status": "completed"},
    {"drink": "Matcha Latte", "qty": 1, "status": "completed"},
    {"drink": "Cà phê sữa", "qty": 1, "status": "cancelled"},
    {"drink": "Cà phê sữa", "qty": 3, "status": "completed"},
    {"drink": "Trà đào", "qty": 0, "status": "completed"},
    {"drink": "Matcha Latte", "qty": 2, "status": "completed"},
    {"drink": "Bạc xỉu", "qty": 1, "status": "completed"} # Món này chưa cập nhật giá trong menu_prices
]
# cach 1 : tho so, de tiep can
# def calculate_revenue_by_drink(orders, prices):
#     # Viết code của bạn ở đây
#     dict_count= {}
#     for order in orders:
#         drink_name = order["drink"]
#         if order.get("status") == "completed" and order.get("qty") > 0:
#             dict_count[drink_name] = dict_count.get(drink_name,0) + order["qty"]
#     dict_final={}
#     for name, total_value in dict_count.items(): # method item cho phep lay ra key + value
#         if name in prices :
#             dict_final[name] = dict_count[name] * prices[name]
#         else :
#             dict_final[name]=0
#     return dict_final
# print(calculate_revenue_by_drink(daily_orders, menu_prices))
# cach 2 : chuan DE
def calculate_revenue_by_drink(orders, prices):
    dict_count={}
    for order in orders:
        drink_name = order["drink"]
        if order.get("status")=="completed" and order.get("qty") > 0 :
            price = prices.get(drink_name,0)
            dict_count[drink_name] = dict_count.get(drink_name,0) + order["qty"] * price
    return dict_count
print(calculate_revenue_by_drink(daily_orders, menu_prices))
