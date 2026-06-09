list_trip = [
    {
        "id": "CX001",
        "route": "Sài Gòn - Đà Lạt",
        "ticket_price": 300000,
        "available_seats": 5,
        "total_seats": 40,
        "estimated_revenue": 10500000,
        "status": "Hút khách"
    },
    {
        "id": "CX002",
        "route": "Sài Gòn - Nha Trang",
        "ticket_price": 250000,
        "available_seats": 18,
        "total_seats": 40,
        "estimated_revenue": 5500000,
        "status": "Bình thường"
    },
    {
        "id": "CX003",
        "route": "Hà Nội - Hải Phòng",
        "ticket_price": 180000,
        "available_seats": 30,
        "total_seats": 45,
        "estimated_revenue": 2700000,
        "status": "Bình thường"
    },
    {
        "id": "CX004",
        "route": "Đà Nẵng - Huế",
        "ticket_price": 120000,
        "available_seats": 2,
        "total_seats": 35,
        "estimated_revenue": 3960000,
        "status": "Hút khách"
    },
    {
        "id": "CX005",
        "route": "Cần Thơ - Sài Gòn",
        "ticket_price": 150000,
        "available_seats": 12,
        "total_seats": 30,
        "estimated_revenue": 2700000,
        "status": "Bình thường"
    }
]


def get_validate_input(prompt, input_type="str"):
    while True:
        user_input = input(prompt).strip()

        if user_input == "":
            print("Không được để trống!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("Phải lớn hơn 0!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên!")
                continue
        return user_input


def classify_status(available_seats, total_seats):
    if available_seats == 0:
        return "Hết vé"

    rate = available_seats / total_seats

    if rate < 0.15:
        return "Hút khách"
    elif rate <= 0.8:
        return "Bình thường"
    else:
        return "Ế khách"


def calculate_revenue(ticket_price, available_seats, total_seats):
    sold_seats = total_seats - available_seats
    return sold_seats * ticket_price


def show_trip():
    if not list_trip:
        print("Danh sách chuyến xe rỗng!")
        return
    print("\n---------------- DANH SÁCH CHUYẾN XE ----------------")
    print(
        f"{'MÃ':<8}"
        f"{'TUYẾN ĐƯỜNG':<30}"
        f"{'GIÁ VÉ':<15}"
        f"{'GHẾ TRỐNG':<12}"
        f"{'TỔNG GHẾ':<12}"
        f"{'DOANH THU':<15}"
        f"{'TRẠNG THÁI'}"
    )
    print("-" * 110)
    for trip in list_trip:
        print(
            f"{trip['id']:<8}"
            f"{trip['route']:<30}"
            f"{trip['ticket_price']:<15}"
            f"{trip['available_seats']:<12}"
            f"{trip['total_seats']:<12}"
            f"{trip['estimated_revenue']:<15}"
            f"{trip['status']}"
        )


def add_trip():
    trip_id = get_validate_input("Nhập mã chuyến xe: ").upper()
    for trip in list_trip:
        if trip["id"] == trip_id:
            print("Mã chuyến xe đã tồn tại!")
            return
    route = get_validate_input("Nhập tuyến đường: ")
    ticket_price = get_validate_input("Nhập giá vé: ", "int")
    total_seats = get_validate_input("Nhập tổng số ghế: ", "int")
    available_seats = total_seats
    new_trip = {
        "id": trip_id,
        "route": route,
        "ticket_price": ticket_price,
        "available_seats": available_seats,
        "total_seats": total_seats,
        "estimated_revenue": 0,
        "status": classify_status(
            available_seats,
            total_seats
        )
    }
    list_trip.append(new_trip)
    print("Thêm chuyến xe thành công!")

def book_ticket():
    trip_id = input("Nhập mã chuyến xe: ").upper()
    for trip in list_trip:
        if trip["id"] == trip_id:
            quantity = get_validate_input(
                "Nhập số vé đặt: ",
                "int"
            )
            if quantity > trip["available_seats"]:
                print("Số vé vượt quá ghế trống!")
                return
            trip["available_seats"] -= quantity
            trip["estimated_revenue"] = calculate_revenue(
                trip["ticket_price"],
                trip["available_seats"],
                trip["total_seats"]
            )
            trip["status"] = classify_status(
                trip["available_seats"],
                trip["total_seats"]
            )
            print("Đặt vé thành công!")
            return
    print("Không tìm thấy chuyến xe!")


def delete_trip():
    trip_id = input("Nhập mã chuyến xe cần xóa: ").upper()

    for trip in list_trip:

        if trip["id"] == trip_id:

            confirm = input(
                "Bạn có chắc muốn xóa? (Y/N): "
            ).upper()

            if confirm == "Y":
                list_trip.remove(trip)
                print("Đã xóa chuyến xe!")
            else:
                print("Đã hủy thao tác!")

            return

    print("Không tìm thấy chuyến xe!")


def search_trip():
    keyword = input(
        "Nhập mã hoặc tuyến đường cần tìm: "
    ).lower()

    found = False

    print(
        f"\n{'MÃ':<8}"
        f"{'TUYẾN ĐƯỜNG':<30}"
        f"{'GIÁ VÉ':<15}"
        f"{'GHẾ TRỐNG':<12}"
        f"{'TỔNG GHẾ':<12}"
        f"{'DOANH THU':<15}"
        f"{'TRẠNG THÁI'}"
    )

    print("-" * 110)

    for trip in list_trip:

        if (
            keyword == trip["id"].lower()
            or keyword in trip["route"].lower()
        ):

            found = True

            print(
                f"{trip['id']:<8}"
                f"{trip['route']:<30}"
                f"{trip['ticket_price']:<15}"
                f"{trip['available_seats']:<12}"
                f"{trip['total_seats']:<12}"
                f"{trip['estimated_revenue']:<15}"
                f"{trip['status']}"
            )

    if not found:
        print("Không tìm thấy dữ liệu!")


def statistic_status():
    sold_out = 0
    hot = 0
    normal = 0
    bad = 0

    for trip in list_trip:

        if trip["status"] == "Hết vé":
            sold_out += 1

        elif trip["status"] == "Hút khách":
            hot += 1

        elif trip["status"] == "Bình thường":
            normal += 1

        elif trip["status"] == "Ế khách":
            bad += 1

    print("\n----- THỐNG KÊ -----")
    print("Hết vé:", sold_out)
    print("Hút khách:", hot)
    print("Bình thường:", normal)
    print("Ế khách:", bad)


def main():
    while True:
        print("""
================ MENU ================
1. Hiển thị danh sách chuyến xe
2. Khai báo chuyến xe mới
3. Cập nhật đặt vé
4. Hủy chuyến xe
5. Tìm kiếm chuyến xe
6. Thống kê trạng thái
7. Thoát chương trình
======================================
""")

        choice = input("Nhập lựa chọn: ")

        match choice:

            case "1":
                show_trip()
            case "2":
                add_trip()
            case "3":
                book_ticket()
            case "4":
                delete_trip()
            case "5":
                search_trip()
            case "6":
                statistic_status()
            case "7":
                print("Cảm ơn đã sử dụng chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()