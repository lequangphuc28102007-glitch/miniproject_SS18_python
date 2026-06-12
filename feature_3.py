orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]


def update_payment_status(orders_list):
    print("================ CẬP NHẬT TRẠNG THÁI THANH TOÁN ================")
    if len(orders_list) == 0:
        print("[Thông báo]: Hệ thống hiện chưa có đơn hàng nào để cập nhật!")
        return

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    order_index = find_order_index_by_id(orders_list, order_id)
    if order_index == -1:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {order_id}! (ERR-03)")
        return

    order = orders_list[order_index]
    print(f"Tìm thấy đơn hàng của: {order['agent_name']} (Giá trị: {order['total_amount']:,} VND)")

    if order["status"] == "Paid":
        print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
        return

    order["status"] = "Paid"
    print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
    
update_payment_status(orders)