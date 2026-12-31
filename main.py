"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, normalize, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def show_stock(stock):
    """Chức năng 1: in các mã đã nhập và số mã."""
    for position, code in enumerate(stock, 1):
        print(f"{position}. {code}")
    print(f"Có {len(stock)} mã")


def ask_batch():
    """Hỏi một lô mã; trả list mã đã chuẩn hóa, sai thì báo ValueError."""
    return parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))


def check_menu():
    """Chức năng 2: báo lần lặp đầu tiên trong lô, không nhập vào hệ thống."""
    codes = ask_batch()
    duplicate = first_duplicate(codes)
    if duplicate is None:
        print(f"Lô {len(codes)} mã: không có mã lặp")
    else:
        first, repeat = duplicate
        print(f"Lô {len(codes)} mã: mã thứ {repeat} lặp lại mã thứ {first} ({codes[repeat - 1]})")


def import_menu(stock, known, positions):
    """Chức năng 3: nhập lô, cập nhật cả stock, known và positions."""
    # ask_batch kiểm tra cả lô trước, nên lô có một mã sai thì chưa có mã nào được nhập
    codes = ask_batch()
    old_size = len(stock)
    added, skipped = import_batch(stock, known, codes)
    # import_batch đã cập nhật stock và known; ở đây chỉ ghi vị trí của các mã mới
    for position in range(old_size + 1, len(stock) + 1):
        positions[stock[position - 1]] = position
    print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
    if skipped:
        print("Mã bị bỏ: " + ", ".join(skipped))


def find_menu(positions):
    """Chức năng 4: tra vị trí một mã bằng từ điển."""
    code = normalize(input("Mã đơn: "))
    position = position_of(positions, code)
    if position is None:
        print(f"Chưa có mã {code}")
    else:
        print(f"Mã {code} ở vị trí {position}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: position for position, code in enumerate(stock, 1)}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_stock(stock)
            elif choice == "2":
                check_menu()
            elif choice == "3":
                import_menu(stock, known, positions)
            elif choice == "4":
                find_menu(positions)
            elif choice == "5":
                print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Lỗi dữ liệu từ hàm nghiệp vụ: báo rồi quay lại menu
            print(f"Lỗi: {error}")
        except EOFError:
            # Hết dữ liệu nhập (ví dụ chạy bằng tệp): thoát êm
            print()
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
