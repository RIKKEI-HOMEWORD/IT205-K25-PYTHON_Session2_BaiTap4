print("===== PRE-SURGERY SCREENING SYSTEM =====")

# Nhập dữ liệu
age = int(input("Enter patient's age: "))
blood_pressure = int(input("Enter systolic blood pressure (mmHg): "))
blood_sugar = int(input("Enter blood sugar level (mg/dL): "))

# =================================
# KIỂM TRA DỮ LIỆU KHÔNG HỢP LỆ
# =================================

if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("ERROR: Dữ liệu nhập vào không hợp lệ.")

# =================================
# KIỂM TRA ĐIỀU KIỆN PHẪU THUẬT
# =================================

else:

    failed = False

    print("\n===== SCREENING RESULT =====")

    # Kiểm tra tuổi
    if age >= 75:
        print("- Từ chối: Tuổi vượt ngưỡng an toàn (<75).")
        failed = True

    # Kiểm tra huyết áp
    if blood_pressure < 90 or blood_pressure > 140:
        print("- Từ chối: Huyết áp ngoài giới hạn an toàn (90-140 mmHg).")
        failed = True

    # Kiểm tra đường huyết
    if blood_sugar >= 150:
        print("- Từ chối: Đường huyết quá cao (<150 mg/dL).")
        failed = True

    # Kết luận cuối cùng
    if failed:
        print("\nKẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
    else:
        print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

print("=================================")