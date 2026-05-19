from datetime import datetime

print("===== HỆ THỐNG ĐÁNH GIÁ BỆNH NHÂN =====")

name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám: "))

current_year = datetime.now().year

if name.strip() == "":
    print("Tên bệnh nhân không được để trống")

elif birth_year < 1900 or birth_year > current_year:
    print("Năm sinh không hợp lệ")

elif days_sick < 0:
    print("Số ngày bị bệnh không hợp lệ")

elif temperature < 30 or temperature > 45:
    print("Nhiệt độ không hợp lệ")

elif medical_fee <= 0:
    print("Chi phí khám không hợp lệ")

else:

    age = current_year - birth_year

    surcharge = medical_fee * 0.10
    total_fee = medical_fee + surcharge

    if temperature > 38 and days_sick > 3:
        health_status = "Nguy hiểm"

    elif temperature > 38:
        health_status = "Sốt cao"

    elif temperature > 37.5:
        health_status = "Sốt nhẹ"

    else:
        health_status = "Bình thường"

    if health_status == "Nguy hiểm":

        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"

    else:
        priority = "Bình thường"

    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")

    print("Tên:", name)
    print("Tuổi:", age)
    print("Nhiệt độ:", temperature, "°C")
    print("Số ngày bệnh:", days_sick)

    print("\nTình trạng:", health_status)
    print("Mức độ ưu tiên:", priority)

    print("\nTổng chi phí:", total_fee, "VND")
    print("Mức chi phí:", fee_level)