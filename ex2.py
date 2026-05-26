# 1. Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 2. Thêm đơn hàng mới vào cuối danh sách
# Trạng thái: ['GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
express_orders.append("GE104")

# 3. Chèn đơn hàng hỏa tốc vào đầu danh sách
# Trạng thái: ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
express_orders.insert(0, "GE100-FAST")

# 4. Sửa mã đơn hàng bị nhập sai (Bây giờ 'GE102-WRONG' đã chuyển sang index 2)
express_orders[2] = "GE102-UPDATED"

# 5. Xóa đơn hàng bị khách hủy bằng giá trị trực tiếp để tránh lỗi index
express_orders.remove("GE103-CANCEL")

# 6. Lấy đơn hàng ĐẦU TIÊN (Hỏa tốc) ra để bắt đầu giao
current_order = express_orders.pop(0)

# 7. Hiển thị kết quả kiểm tra hệ thống
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

if "GE102-WRONG" in express_orders:
    idx = express_orders.index("GE102-WRONG")
    express_orders[idx] = "GE102-UPDATED"