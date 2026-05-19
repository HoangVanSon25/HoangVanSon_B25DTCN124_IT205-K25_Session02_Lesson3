patient_name = input("Nhập tên bệnh nhân: ")
patient_age = input("Nhập tuổi bệnh nhân: ")

if not patient_age.strip() or not patient_name.strip():
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    patient_age = int(patient_age)
    if patient_age < 0 or patient_age > 150:
        print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    elif patient_age < 6:
        print(f"Tên Bệnh nhân: {patient_name}, Tuổi: {patient_age}")
        print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi")
    elif patient_age > 6 and patient_age < 80:
        print(f"Tên Bệnh nhân: {patient_name}, Tuổi: {patient_age}")
        print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
    else:
        print(f"Tên Bệnh nhân: {patient_name}, Tuổi: {patient_age}")
        print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")