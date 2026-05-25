# =========================================
# HỆ THỐNG QUẢN LÝ BỆNH NHÂN
# PHÒNG KHÁM TƯ NHÂN
# =========================================

# Import thư viện random
import random

# =========================================
# KHỐI NHẬP THÔNG TIN BỆNH NHÂN
# =========================================

patient_name = input(
    "Nhập tên bệnh nhân (Ví dụ: Nguyễn Văn A): "
)

gender = input(
    "Nhập giới tính (Nam/Nữ): "
)

birth_year = int(input(
    "Nhập năm sinh bằng số nguyên (Ví dụ: 2005): "
))

phone_number = input(
    "Nhập số điện thoại (Ví dụ: 0912345678): "
)

email = input(
    "Nhập email bệnh nhân: "
)

initial_symptoms = input(
    "Nhập triệu chứng ban đầu: "
)

medical_fee = float(input(
    "Nhập chi phí khám (Ví dụ: 150000.5): "
))

# =========================================
# KHỐI TẠO MÃ BỆNH NHÂN TỰ ĐỘNG
# Định dạng: BN + Năm sinh + 3 số ngẫu nhiên
# =========================================

random_number = random.randint(100, 999)

patient_code = "BN" + str(birth_year) + str(random_number)

# =========================================
# KHỐI HIỂN THỊ THẺ BỆNH NHÂN
# =========================================

print("\n==========================================")
print("          THẺ THÔNG TIN BỆNH NHÂN")
print("==========================================")

print("Mã bệnh nhân      :", patient_code)
print("Tên bệnh nhân     :", patient_name)
print("Giới tính         :", gender)
print("Năm sinh          :", birth_year)
print("Số điện thoại     :", phone_number)
print("Email             :", email)
print("Triệu chứng       :", initial_symptoms)
print("Chi phí khám      :", medical_fee, "VNĐ")

print("==========================================")

# =========================================
# KHỐI KIỂM TRA KIỂU DỮ LIỆU
# =========================================

print("\n========== KIỂM TRA KIỂU DỮ LIỆU ==========")

print("patient_name      ->", type(patient_name))
print("gender            ->", type(gender))
print("birth_year        ->", type(birth_year))
print("phone_number      ->", type(phone_number))
print("email             ->", type(email))
print("initial_symptoms  ->", type(initial_symptoms))
print("medical_fee       ->", type(medical_fee))
print("patient_code      ->", type(patient_code))

print("===========================================")