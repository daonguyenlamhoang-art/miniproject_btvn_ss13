cars = []
next_id = 1

while True:
    print("===================================")
    print("   QUẢN LÝ BÃI XE SMART PARKING    ")
    print("===================================")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out")
    print("5. Thoát chương trình")
    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except:
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:
        case 1:
            plate = input("Nhập biển số xe: ").strip()
            while plate == "":
                print("Biển số không được để trống")
                plate = input("Nhập lại biển số xe: ").strip()
            duplicate = False
            for car in cars:
                if car["plate"] == plate:
                    duplicate = True
                    break
            if duplicate:
                print("Biển số đã tồn tại!")
                continue

            while True:
                try:
                    car_type = int(input("Loại xe (1-Xe máy, 2-Ô tô): "))
                    if car_type == 1 or car_type == 2:
                        break
                    print("Chỉ được nhập 1 hoặc 2!")
                except:
                    print("Vui lòng nhập số")

            while True:
                try:
                    entry_time = int(input("Nhập giờ vào: "))
                    break
                except:
                    print("Giờ vào phải là số")

            car = {
                "id": next_id,
                "plate": plate,
                "type": car_type,
                "entry_time": entry_time
            }
            cars.append(car)
            next_id += 1
            print("Check-in thành công!")

        case 2:
            if len(cars) == 0:
                print("[Thông báo: Bãi xe hiện đang trống!]")
            else:
                print(" ID | Biển số xe  | Loại xe | Giờ vào")
                print("_________________________________________")
                for car in cars:
                    if car["type"] == 1:
                        vehicle_type = "Xe máy"
                    else:
                        vehicle_type = "Ô tô"
                    print(
                        f"{car['id']:<4} |" f"{car['plate']:<15} | "f"{vehicle_type:<7} | "f"{car['entry_time']}"
                    )
        case 3:
            plate = input("Nhập biển số xe cần tìm: ").strip()
            found = False
            for car in cars:
                if car["plate"] == plate:
                    print("Thông tin chi tiết:", car)
                    found = True
                    break

            if found == False:
                print(f"Không tìm thấy biển số {plate} trong hệ thống!")

        case 5:
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")