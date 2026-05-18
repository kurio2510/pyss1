# (1) Phân tích và thiết kế giải pháp
# a.Phân tích Input / Output
# Dữ liệu đầu vào (Input):
# Hệ thống yêu cầu nhân viên lễ tân nhập 3 thông tin
# Kiểu dữ liệu string

# Dữ liệu đầu ra (Output):
# Sau khi nhập xong, hệ thống hiển thị phiếu khám bệnh điện tử theo định dạng:
# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]

# b.Đề xuất giải pháp
# Cách xử lý:
# Sử dụng hàm input() để nhập dữ liệu từ bàn phím
# Lưu dữ liệu vào các biến:
# patient_name
# medical_code
# department
# Sử dụng hàm print() để hiển thị phiếu khám bệnh.

# c.Thiết kế thuật toán
# Bắt đầu chương trình

# Hiển thị tiêu đề hệ thống
# Nhập họ tên bệnh nhân
# Nhập mã bệnh án
# Nhập khoa/phòng khám

# Hiển thị phiếu khám bệnh điện tử:
# Bệnh nhân: [Tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa]
# Kết thúc chương trình

# (2) Triển khai code
print("===== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN =====")

patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print(
    f"Bệnh nhân: {patient_name} - "
    f"Mã BA: {medical_code} - "
    f"Chuyển tới: {department}"
)