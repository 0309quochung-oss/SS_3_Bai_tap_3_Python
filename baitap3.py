for i in range(3):

    print("\nNhan vien", i + 1)

    employee_id = input("Nhap ma nhan vien: ")
    full_name = input("Nhap ho va ten: ")
    department = input("Nhap phong ban: ")

    if employee_id.strip() == "" or full_name.strip() == "":
        print("Du lieu khong hop le")
    else:
        print("\nHo so nhan su")
        print("Ma nhan vien:", employee_id)
        print("Ho va ten:", full_name)
        print("Phong ban:", department)

print("\nHoan thanh")