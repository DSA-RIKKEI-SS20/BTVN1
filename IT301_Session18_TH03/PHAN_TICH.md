# PHÂN TÍCH VÀ THIẾT KẾ - CGV SHOWTIMES CLI

## 1. Input / Output từng chức năng & luồng chương trình

| Chức năng | Input | Output (trường hợp thường) | Output (bẫy dữ liệu / lỗi) |
|---|---|---|---|
| **1. Xem lịch theo tiêu chí** | Chọn tiêu chí `1`, `2`, hoặc `3` | In danh sách 6 suất theo đúng thứ tự, đánh số `1..6`, không sửa lịch gốc | Nhập ngoài `1..3` → `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` |
| **2. Đặt vé** | `Mã suất` (không phân biệt hoa/thường), `Số vé` | `Đã đặt vé suất <mã>, còn <n> ghế`, giảm trực tiếp số ghế trống | Không tìm thấy mã → `Lỗi: Không có suất <mã>`; 0 ghế → `Lỗi: Suất <mã> đã hết vé`; số vé `< 1` hoặc `> ghế trống` → `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| **3. Xem suất còn vé** | Không cần nhập thêm | Danh sách các suất có `ghế trống > 0` sắp xếp theo tiêu chí 1 | Không còn suất nào → thông báo hết suất còn vé |
| **4. Thoát** | Chọn `4` | In lời chào và kết thúc vòng lặp | — |

### Luồng chương trình (mã giả)
```text
Khởi tạo shows = make_shows()
LẶP VÔ HẠN:
    In menu chính (1-4)
    Đọc choice
    NẾU choice == "1":
        In menu phụ (1-3), đọc crit
        NẾU crit không thuộc {"1", "2", "3"}: in "Lỗi: Tiêu chí phải là 1, 2 hoặc 3"
        NGƯỢC LẠI: in format_shows(sort_shows(shows, int(crit)))
    NẾU choice == "2":
        Đọc show_id, raw_qty
        Tìm suất; nếu không có / hết vé / số vé không hợp lệ -> in "Lỗi: ..."
        Ngược lại: trừ ghế và in "Đã đặt vé suất <mã>, còn <n> ghế"
    NẾU choice == "3":
        Lọc suất ghế > 0, sắp theo tiêu chí 1 và in
    NẾU choice == "4":
        Thoát vòng lặp
    NGƯỢC LẠI:
        In "Lỗi: Chức năng phải từ 1 đến 4"
```

---

## 2. Khóa tuple của từng tiêu chí & chạy tay tiêu chí 2

Trong Python, hai tuple được so sánh **lần lượt từng phần tử từ trái sang phải** (so phần tử đầu trước; nếu bằng nhau mới so tiếp phần tử thứ hai, v.v.).

- **Tiêu chí 1 (giờ tăng, cùng giờ phòng tăng):** `key=lambda s: (s[2], s[3])`
- **Tiêu chí 2 (ghế giảm, cùng ghế giờ tăng rồi phòng tăng):** `key=lambda s: (-s[4], s[2], s[3])`
- **Tiêu chí 3 (tên phim A-Z, cùng phim giờ tăng):** `key=lambda s: (s[1].lower(), s[2])`

### Chạy tay tiêu chí 2 trên 6 suất mẫu
| Mã | Phim | Giờ | Phòng | Ghế trống | Khóa `(-ghế, giờ, phòng)` | Thứ tự sau xếp |
|---|---|---|---|---|---|---|
| S01 | Lật Mặt 8 | 19:30 | P3 | 42 | `(-42, "19:30", "P3")` | 5 |
| S02 | Doraemon | 09:15 | P1 | 120 | `(-120, "09:15", "P1")` | 1 |
| S03 | Lật Mặt 8 | 09:15 | P2 | 42 | `(-42, "09:15", "P2")` | 3 |
| S04 | Mai | 21:50 | P1 | 0 | `(0, "21:50", "P1")` | 6 |
| S05 | Doraemon | 14:00 | P2 | 80 | `(-80, "14:00", "P2")` | 2 |
| S06 | Mai | 19:30 | P1 | 42 | `(-42, "19:30", "P1")` | 4 |

Kết quả: **S02 → S05 → S03 → S06 → S01 → S04**.

---

## 3. Vì sao `(ghế trống, giờ, phòng)` với `reverse=True` bị sai?
- Khi dùng `reverse=True`, Python đảo ngược **toàn bộ** thứ tự của cả tuple chứ không riêng số ghế.
- Ở nhóm cùng **42 ghế** (`S03`, `S06`, `S01`), thứ tự đúng là:
  `S03 (09:15, P2) → S06 (19:30, P1) → S01 (19:30, P3)`.
- Khi dùng `reverse=True`, thứ tự bị đảo ngược thành:
  **`S01 (19:30, P3) → S06 (19:30, P1) → S03 (09:15, P2)`** (giờ muộn đứng trước giờ sớm, phòng lớn đứng trước phòng nhỏ).

---

## 4. Big-O của `sort_shows` & sự khác biệt giữa `sorted()` và `list.sort()`
- **Độ phức tạp thời gian của `sort_shows`:** $O(n \log n)$ (Python dùng thuật toán Timsort).
- **`sorted(iterable, key=...)`:** tạo và **trả về một list mới** đã sắp xếp, **không sửa đổi** danh sách gốc.
- **`list.sort(key=...)`:** sắp xếp trực tiếp tại chỗ (in-place) trên danh sách gốc và **trả về `None`**. Do đó đề bài yêu cầu dùng `sorted()` để bảo toàn thứ tự lịch gốc.
