def make_shows():
    """Trả về dữ liệu mẫu gồm 6 suất chiếu.
    Mỗi suất: [mã, phim, giờ, phòng, ghế trống]
    """
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def sort_shows(shows, criterion):
    """Sắp xếp danh sách suất chiếu bằng sorted() với khóa tuple.
    Không sửa danh sách gốc shows.
    criterion:
      1 - giờ tăng, cùng giờ phòng tăng
      2 - ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng
      3 - tên phim A-Z, cùng phim giờ tăng
    """
    if criterion == 1:
        return sorted(shows, key=lambda s: (s[2], s[3]))
    elif criterion == 2:
        return sorted(shows, key=lambda s: (-s[4], s[2], s[3]))
    elif criterion == 3:
        return sorted(shows, key=lambda s: (s[1].lower(), s[2]))
    else:
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")


def find_show(shows, show_id):
    """Tìm suất chiếu theo mã (không phân biệt hoa thường)."""
    target = show_id.strip().upper()
    for s in shows:
        if s[0].upper() == target:
            return s
    return None


def book_ticket(shows, show_id, quantity):
    """Đặt vé cho một suất chiếu.
    Trả về tuple (thành_công: bool, thông_báo: str).
    """
    show = find_show(shows, show_id)
    if show is None:
        return False, f"Không có suất {show_id.strip()}"
    if show[4] == 0:
        return False, f"Suất {show[0]} đã hết vé"
    if not isinstance(quantity, int) or quantity < 1 or quantity > show[4]:
        return False, f"Số vé phải từ 1 đến {show[4]}"
    show[4] -= quantity
    return True, f"Đã đặt vé suất {show[0]}, còn {show[4]} ghế"


def available_shows(shows):
    """Lọc các suất còn vé (> 0 ghế) và sắp xếp theo tiêu chí 1."""
    remaining = [s for s in shows if s[4] > 0]
    return sort_shows(remaining, 1)


def format_shows(shows):
    """Định dạng danh sách suất chiếu thành chuỗi để in ra màn hình."""
    lines = []
    for idx, s in enumerate(shows, start=1):
        lines.append(f"{idx}. {s[0]} | {s[2]} | {s[3]} | {s[1]} | {s[4]} ghế")
    return "\n".join(lines)
