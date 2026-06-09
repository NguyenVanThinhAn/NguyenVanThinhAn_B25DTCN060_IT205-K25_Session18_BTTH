orders = [
    {"id":"HD01","name":"Dai ly Hoang Long","price":45000000,"status":"Paid"},
    {"id":"HD02","name":"Tap hoa Minh Thu","price":15000000,"status":"Unpaid"}
]

def signal_render_order(index,data):
    return f"{index}. [{data["id"]}] Đại lý: {data["name"]} | Giá trị: {data["price"]} | Trạng thái: {data["status"]}"

def render_orders(data_in):
    if len(data_in) == 0:
        print("Danh sách trống!")
    
    for i,data in enumerate(data_in):
        print(signal_render_order(i+1,data))

def find_index_order(data_in,data_id):
    for i,data in enumerate(data_in):
        if data["id"] == data_id:
            return i
    return -1

def add_order(data_in,data_add):
    if find_index_order(data_in,data_add["id"]) >= 0:
        return "ERR-01: Lỗi, mã đơn hàng đã tồn tại"
    
    data_in.append(data_add)
    return "Tạo mới đơn hàng thành công!"

def update_order_status(data_in,data_id):
    data_index = find_index_order(data_in,data_id)
    if data_index < 0:
        return "ERR-03: Lỗi, không tìm thấy mã đơn hàng"
    
    if data_in[data_index]["status"] == "Paid":
        return "ERR-04: Lỗi, đơn hàng đã được thanh toán từ trước"
    
    data_in[data_index]["status"] = "Paid"
    return "Cập nhật trạng thái thành công!"

def calculate_revenue(data_in):
    total_revenue = 0
    for data in data_in:
        if data["status"] == "Paid":
            total_revenue += data["price"]
    
    discount_percent = 0
    if total_revenue >= 100000000:
        discount_percent = 5
        
    discount_money = total_revenue * (discount_percent / 100)
    
    return (total_revenue, discount_percent, discount_money)

while True:
    select = input("""
1.Xem danh sách đơn hàng hiện có
2.Tạo mới đơn hàng đại lý
3.Cập nhật trạng thái thanh toán
4.Tính tổng doanh thu & Chiết khấu
5.Thoát chương trình
Lựa chọn của bạn: """)
    
    match select:
        case "1":
            render_orders(orders)
        case "2":
            id_in = None
            name_in = None
            price_in = None
        
            while True:
                id_in = input("Nhập vào mã đơn hàng: ").strip().upper()
                if not id_in:
                    print("Mã đơn hàng không được để trống")
                    continue
                break

            while True:
                name_in = input("Nhập vào tên đại lý: ").strip()
                if not name_in:
                    print("Tên đại lý không được để trống")
                    continue
                break

            while True:
                try:
                    price_in = int(input("Nhập vào giá trị đơn hàng: "))
                    if price_in <= 0:
                        raise Exception("Giá trị phải lớn hơn 0")
                    break
                except:
                    print("Lỗi, giá trị đơn hàng phải là số nguyên và lớn hơn 0")
            
            print(add_order(orders,{"id":id_in,"name":name_in,"price":price_in,"status":"Unpaid"}))
        case "3":
            id_in = None

            while True:
                id_in = input("Nhập vào mã đơn hàng cần cập nhật: ").strip().upper()
                if not id_in:
                    print("Mã đơn hàng không được để trống")
                    continue
                break

            print(update_order_status(orders,id_in))
        case "4":
            revenue_data = calculate_revenue(orders)
            print(f"Tổng doanh thu: {revenue_data[0]}")
            print(f"Phần trăm chiết khấu: {revenue_data[1]}%")
            print(f"Tiền chiết khấu: {revenue_data[2]:.2f}")
        case "5":
            print("Đã thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")