employee_count = int(input("Nhập số lượng nhân viên: "))

for i in range(employee_count):

    print(f"\nNhân viên {i + 1}")

    # Nhập tên nhân viên
    while True:
        employee_name = input("Tên nhân viên: ")

        if employee_name.strip() == "":
            print("Tên nhân viên không được để trống!")
        else:
            break

    # Nhập số ngày đi làm
    while True:
        try:
            working_days = int(input("Số ngày đi làm: "))

            if working_days <= 0:
                print("Số ngày đi làm phải lớn hơn 0!")
            else:
                break

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    # Hiển thị thông tin
    print("Thông tin nhân viên:")
    print("Tên:", employee_name)
    print("Số ngày đi làm:", working_days)

    # Đánh giá chuyên cần
    if working_days >= 20:
        print("Nhân viên chuyên cần tốt")
    else:
        print("Nhân viên cần cải thiện chuyên cần")

    # Hỏi tiếp tục
    continue_choice = input("\nTiếp tục chương trình? (y/n): ").lower()

    if continue_choice == "n":
        print("Chương trình kết thúc")
        break