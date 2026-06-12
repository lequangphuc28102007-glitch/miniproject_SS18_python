
orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]

def create_order(orders_list):
    print("================ TẠO MỚI ĐƠN HÀNG ================")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()

        if not order_id.startswith("HD"):
            print("Mã đơn phải bắt đầu bằng HD")
            continue

        if len(order_id) > 10:
            print("Mã đơn quá dài")
            continue

        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue

        if find_order_index_by_id(orders_list, order_id) != -1:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return
        break

    while True:
        agent_name = input("Nhập tên đại lý: ").strip().title()

        if not any(char.isalpha() for char in agent_name):
            print("ít nhất phải có một chữ cái!")
            continue

        if len(agent_name) > 10:
            print("Tên đại lí quá dài")
            continue

        if not agent_name:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        break

    while True:
        try:
            total_amount = float(input("Nhập giá trị đơn hàng (VND): "))
            amount_str = input(...).replace(",", "")
            total_amount = int(amount_str)
            
            if total_amount > 10000000000:
                print("giá trị đơn hàng quá lớn!")

            if total_amount <= 0:
                print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")
                continue
            break
        except ValueError:
            print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")

    new_order = {"id": order_id, "agent_name": agent_name, "total_amount": total_amount, "status": "Unpaid"}
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")
    print("Trạng thái mặc định của đơn hàng mới là: Unpaid")
    
create_order(orders)