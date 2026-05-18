age = int(input("nhập tuổi của bạn(<75): "))
systolic_blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập chỉ số đường huyết: "))
if age < 0 | systolic_blood_pressure < 0 | blood_sugar < 0:
    print(" Dữ liệu nhập vào không hợp lệ")
if age > 75:
    print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT!!!")
elif systolic_blood_pressure < 90 | systolic_blood_pressure > 150:
    print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT!!!")
elif blood_sugar >= 150:
    print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT!!!")
else:
    print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")