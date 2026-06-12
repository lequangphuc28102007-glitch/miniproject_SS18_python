orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]


# hàm phụ trợ tính năng 5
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


def show_financial_report(orders_list):
    print("================ BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ================")
    if len(orders_list) == 0:
        print("[Thông báo]: Hệ thống hiện chưa có đơn hàng nào để tính doanh thu!")
        return

    total_revenue, discount_percent, discount_amount = calculate_financials(orders_list)
    print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {total_revenue:,.0f} VND")
    print(f"+ Tỷ lệ chiết khấu áp dụng: {discount_percent}%")
    print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount_amount:,.0f} VND")

    if discount_percent > 0:
        print("[Thông báo]: Doanh thu đã đạt mốc chiết khấu doanh nghiệp.")
    else:
        print("[Thông báo]: Doanh thu chưa đạt mốc chiết khấu 100,000,000 VND.")
        
        
show_financial_report(orders)