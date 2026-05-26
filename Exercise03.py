# Số lượng nhân sự cần nhập
total_employee = 3

# Vòng lặp nhập đúng 3 nhân sự
for current_employee in range(1, total_employee + 1):

    # Nhập dữ liệu nhân viên
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department_name = input("Nhập phòng ban: ")

    # Xử lý edge cases
    if employee_id == "" or employee_name == "":
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    # In phiếu hồ sơ điện tử nếu dữ liệu hợp lệ
    print("\n========== PHIẾU HỒ SƠ ĐIỆN TỬ ==========")
    print(f"Mã nhân viên: {employee_id}")
    print(f"Họ và tên: {employee_name}")
    print(f"Phòng ban: {department_name}")

# Kết thúc chương trình
print("\nĐã hoàn tất onboarding cho 3 nhân sự hôm nay.")