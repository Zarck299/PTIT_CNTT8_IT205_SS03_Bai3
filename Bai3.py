# Phân tích
# Input: mã nhân viên(employee_id), tên nhân viên(full_name) và phòng ban công tác của họ(department)
# Output: Phiếu hồ sơ nhân viên khi nhập thành công và cảnh báo lỗi khi nhập thất bại

#Giai pháp đề xuất: 
# Phương thức .strip() sẽ loại bỏ toàn bộ khoảng trắng ở đầu và cuối chuỗi.
# Nếu HR nhập toàn khoảng trắng (ví dụ: "   "), sau khi .strip() chuỗi sẽ trở thành chuỗi rỗng "".
# Điều kiện kiểm tra tính hợp lệ sẽ là: if not employee_id.strip() or not full_name.strip():

#Pseudocode:
# BẮT ĐẦU
#     IN "=== HỆ THỐNG QUẢN LÝ HỒ SƠ NHÂN SỰ ==="
    
#     VÒNG LẶP i CHẠY TỪ 1 ĐẾN 3:
#         IN "--- Nhập thông tin cho nhân viên thứ [i] ---"
#         NHẬP employee_id từ bàn phím
#         NHẬP full_name từ bàn phím
#         NHẬP department từ bàn phím
#         // Kiểm tra bẫy dữ liệu (Edge cases)
#         NẾU (employee_id sau khi xóa khoảng trắng là RỖNG) HOẶC (full_name sau khi xóa khoảng trắng là RỖNG) THÌ:
#             IN "[LỖI]: Mã nhân viên và Họ tên không được bỏ trống hoặc chỉ chứa khoảng trắng!"
#             IN "[HỆ THỐNG]: Hủy bỏ tiến trình tạo phiếu cho nhân viên này."
#         NGƯỢC LẠI:
#             // Dữ liệu hợp lệ, tiến hành in phiếu
#             IN Khung viền "PHIẾU HỒ SƠ ĐIỆN TỬ"
#             IN Chi tiết: Mã NV, Họ Tên, Phòng ban vừa nhập (đã chuẩn hóa .strip())
#             IN Khung viền đóng
#         IN "----------------------------------------"
#     IN "=== HOÀN THÀNH QUÁ TRÌNH NHẬP LIỆU CHO 3 NHÂN VIÊN ==="
# KẾT THÚC

#Phần code:
print("===       HỆ THỐNG QUẢN LÝ HỒ SƠ NHÂN SỰ       ===\n")
for i in range(1, 4):
    print(f"--- Đang nhập thông tin cho nhân viên thứ {i} ---")
    employee_id = input("Mã nhân viên (Ví dụ: NV001): ")
    full_name = input("Họ và tên nhân viên: ")
    department = input("Phòng ban công tác: ")
    
    print("\n[HỆ THỐNG]: Đang xử lý và kiểm tra dữ liệu...")
    if not employee_id.strip() or not full_name.strip():
        print("\033[91m" + "[LỖI ĐỎ]: Dữ liệu không hợp lệ!")
        print("Mã nhân viên và Họ tên tuyệt đối không được để trống hoặc chứa toàn khoảng trắng." + "\033[0m")
        print("[HỆ THỐNG]: Từ chối in Phiếu Hồ sơ Điện tử cho lượt này.")
    else:
        valid_id = employee_id.strip()
        valid_name = full_name.strip()
        valid_dept = department.strip() if department.strip() else "Chưa xác định"
        print("+" + "-"*46 + "+")
        print(f"|{'PHIẾU HỒ SƠ ĐIỆN TỬ':^46}|")
        print("+" + "-"*46 + "+")
        print(f"| 1. Mã nhân viên : {valid_id:<27}|")
        print(f"| 2. Họ và tên    : {valid_name:<27}|")
        print(f"| 3. Phòng ban    : {valid_dept:<27}|")
        print("+" + "-"*46 + "+")
        print("[HỆ THỐNG]: In phiếu thành công.")

    print("\n" + "-"*50 + "\n")
print("===   HOÀN THÀNH QUÁ TRÌNH DUYỆT 3 NHÂN VIÊN   ===")