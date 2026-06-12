orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]


def show_orders(orders_list):
    if len(orders_list) == 0:
        print("[Thông báo]: Hệ thống hiện chưa có đơn hàng nào!")
        return

    print("================ DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ================")
    print(f"{'MÃ ĐƠN':<8} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':>15} | {'TRẠNG THÁI':<10}")
    print("-" * 75)
    for order in orders_list:
        print(f"{order['id']:<8} | {order['agent_name']:<25} | {order['total_amount']:>15,} | {order['status']:<10}")
    print("-" * 75)

show_orders(orders)