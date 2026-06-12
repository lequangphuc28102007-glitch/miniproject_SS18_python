orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]

def calculate_financials(orders_list):
    total_revenue = 0
    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["total_amount"]

    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0
    discount_amount = total_revenue * discount_percent / 100
    return total_revenue, discount_percent, discount_amount

calculate_financials(orders)