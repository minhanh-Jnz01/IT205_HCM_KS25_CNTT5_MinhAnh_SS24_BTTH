class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def find_drink(code):
    i = 0
    while i < len(menu):
        if menu[i].code == code:
            return menu[i]
        i += 1
    return None


def is_duplicate(code):
    return find_drink(code) is not None


def show_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")
    print("Mã món | Tên món          | Giá bán | Trạng thái")
    print("-------------------------------------------------")
    i = 0
    while i < len(menu):
        d = menu[i]
        status = "Đang bán" if d.is_available else "Ngừng bán"
        print(f"{d.code:<6} | {d.name:<16} | {d.price:<7} | {status}")
        i += 1


def add_drink():
    code = input("Nhập mã món: ")
    if is_duplicate(code):
        print("Mã món đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên món: ")
    try:
        price = int(input("Nhập giá bán: "))
    except:
        print("Giá bán không hợp lệ!")
        return

    if price <= 0:
        print("Giá bán không hợp lệ!")
        return

    menu.append(Drink(code, name, price))
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")


def update_status():
    code = input("Nhập mã món cần cập nhật: ")
    d = find_drink(code)

    if d is None:
        print("Không tìm thấy món có mã này!")
        return

    d.toggle_available()
    status = "Đang bán" if d.is_available else "Ngừng bán"
    print(f"Đã cập nhật trạng thái món {d.code}.")
    print(f"Trạng thái hiện tại: {status}")


while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===\n")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            show_menu()
        case "2":
            add_drink()
        case "3":
            update_status()
        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        case _:
            continue