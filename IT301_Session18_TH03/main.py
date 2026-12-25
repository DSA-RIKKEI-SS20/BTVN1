from suat_chieu import (
    make_shows,
    sort_shows,
    find_show,
    book_ticket,
    available_shows,
    format_shows,
)


def print_main_menu():
    print("\n===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def main():
    shows = make_shows()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Nhiều ghế trống nhất")
            print("3. Theo tên phim")
            raw_crit = input("Chọn tiêu chí (1-3): ").strip()
            if raw_crit not in ("1", "2", "3"):
                print("Lỗi: Tiêu chí phải là 1, 2 hoặc 3")
                continue
            sorted_list = sort_shows(shows, int(raw_crit))
            print(format_shows(sorted_list))

        elif choice == "2":
            show_id = input("Mã suất: ").strip()
            raw_qty = input("Số vé: ").strip()
            show = find_show(shows, show_id)
            if show is None:
                print(f"Lỗi: Không có suất {show_id}")
                continue
            if show[4] == 0:
                print(f"Lỗi: Suất {show[0]} đã hết vé")
                continue
            try:
                qty = int(raw_qty)
            except ValueError:
                print(f"Lỗi: Số vé phải từ 1 đến {show[4]}")
                continue
            ok, msg = book_ticket(shows, show_id, qty)
            if ok:
                print(msg)
            else:
                print(f"Lỗi: {msg}")

        elif choice == "3":
            avail = available_shows(shows)
            if not avail:
                print("Không còn suất nào có vé.")
            else:
                print(format_shows(avail))

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lỗi: Chức năng phải từ 1 đến 4")


if __name__ == "__main__":
    main()
