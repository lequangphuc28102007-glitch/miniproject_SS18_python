"""
Mini Project: Hệ Thống Quản Lý Đơn Hàng Đại Lý
Phiên bản: Hoàn thiện bằng Function + bám thực tế vận hành
"""

orders = [
        {"id":"HD01", "agent_name":"Dai ly Hoang Long", "total_amount":45000000, "status":"Paid"},
        {"id":"HD02", "agent_name":"Tap hoa Minh Thu", "total_amount":15000000, "status":"Unpaid"},
        {"id":"HD03", "agent_name":"Sieu thi MiniMart", "total_amount":75000000, "status":"Paid"}
    ]

def find_order_index_by_id(orders_list, order_id):
    order_id = order_id.strip().upper()
    for index, order in enumerate(orders_list):
        if order["id"] == order_id:
            return index
    return -1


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


def create_order(orders_list):
    print("================ TẠO MỚI ĐƠN HÀNG ================")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
        if find_order_index_by_id(orders_list, order_id) != -1:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return
        break

    while True:
        agent_name = input("Nhập tên đại lý: ").strip().title()
        if not agent_name:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        break

    while True:
        try:
            total_amount = int(input("Nhập giá trị đơn hàng (VND): "))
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


def main():
    while True:
        try:
            choice = int(input("""
=========================================================
              QUẢN LÝ ĐƠN HÀNG - AGENT ORDER
=========================================================
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình
=========================================================
Mời chọn chức năng (1-5): """))
            if choice < 1 or choice > 5:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")
                continue

            match choice:
                case 1:
                    show_orders(orders)
                case 2:
                    create_order(orders)
                case 3:
                    update_payment_status(orders)
                case 4:
                    show_financial_report(orders)
                case 5:
                    print("Cảm ơn bạn đã sử dụng phần mềm!")
                    print("[Chương trình kết thúc]")
                    break
        except ValueError:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")


if __name__ == "__main__":
    main()
