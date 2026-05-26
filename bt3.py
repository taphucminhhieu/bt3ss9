order_list = ["GE001", "GE002", "GE003"]
choice = 0

while True : 
    choice = input('''===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình 
nhập lựa chọn của bạn (1-4) : ''')
    match choice :
        case 1: 
            print("Danh sách đơn hàng hiện tại")
            for i,o in enumerate(order_list,start= 1):
                print(f"{i}. {o}")
        case 2: 
            input_data = input("NHập mã đơn hàng mới: ")
            # khoảng trắng
            new_data = input_data.strip().upper()
            # thêm danh sách vào cuối 
            order_list.append(new_data)
        case 3: 
            input_data_delete = input("Nhập mã cần xoá : ")

            if input_data_delete in order_list : 
                order_list.remove(input_data_delete)
            else: 
                print ("Không tìm thấy mã đơn hàng cần xóa.")
        case 4: 
            print("Thoát chương trình.")
            break 
        case _:
            print("lựa chọn 0 hợp lệ")

# phân tích : 
# luồng : có 4 chức năng 
# chức năng 1 cho phép hiển thị thì dùng enumerate() để nó liệu kê cả index và chuỗi
# chức năng 2 cho nhập dữ liẹu sau đó tạo 1 biên mới lưu trữ mã đã nhập vào để thay đổi 
# xong nhét vào list
# chức năng 3: cho người dùng nhập mã vào 
# xét value nếu như ko thầy mã cần xoá thì in ko thấy còn nếu thấy thì xoá theo mã người dùng nhập
# case 4 cho thoát chương trình 
# còn nếu nhập ngoài dữ liệu thì out
