import subprocess
import sys
import time
from suat_chieu import make_shows, sort_shows, book_ticket, available_shows


def test_1_sorting_criteria():
    shows = make_shows()
    original = [list(s) for s in shows]

    c1 = sort_shows(shows, 1)
    assert [s[0] for s in c1] == ["S02", "S03", "S05", "S06", "S01", "S04"], f"Sai tiêu chí 1: {c1}"

    c2 = sort_shows(shows, 2)
    assert [s[0] for s in c2] == ["S02", "S05", "S03", "S06", "S01", "S04"], f"Sai tiêu chí 2: {c2}"

    c3 = sort_shows(shows, 3)
    assert [s[0] for s in c3] == ["S02", "S05", "S03", "S01", "S06", "S04"], f"Sai tiêu chí 3: {c3}"

    assert shows == original, "sort_shows đã làm thay đổi lịch gốc!"
    print("[PASS] Mục 1: Sắp xếp 3 tiêu chí & không sửa lịch gốc")


def test_2_booking_and_available():
    shows = make_shows()
    ok, msg = book_ticket(shows, "s05", 80)
    assert ok and msg == "Đã đặt vé suất S05, còn 0 ghế", msg

    ok, msg = book_ticket(shows, "S05", 1)
    assert not ok and msg == "Suất S05 đã hết vé", msg

    ok, msg = book_ticket(shows, "S04", 1)
    assert not ok and msg == "Suất S04 đã hết vé", msg

    ok, msg = book_ticket(shows, "S02", 200)
    assert not ok and msg == "Số vé phải từ 1 đến 120", msg

    ok, msg = book_ticket(shows, "S99", 1)
    assert not ok and msg == "Không có suất S99", msg

    avail = available_shows(shows)
    assert all(s[4] > 0 for s in avail)
    assert "S05" not in [s[0] for s in avail] and "S04" not in [s[0] for s in avail]
    print("[PASS] Mục 2: Đặt vé, xử lý lỗi và lọc suất còn vé")


def test_3_performance_20000():
    big_shows = [
        [f"S{i:05d}", f"Phim {i % 50}", f"{(i % 24):02d}:{(i % 60):02d}", f"P{(i % 10) + 1}", i % 150]
        for i in range(20000)
    ]
    start = time.time()
    sort_shows(big_shows, 1)
    sort_shows(big_shows, 2)
    sort_shows(big_shows, 3)
    elapsed = time.time() - start
    assert elapsed < 2.0, f"Quá chậm: {elapsed:.3f}s"
    print(f"[PASS] Mục 3: Xếp 20.000 suất x 3 tiêu chí trong {elapsed:.3f}s (< 2s)")


def test_4_cli_main():
    user_input = "\n".join([
        "1", "1",
        "1", "2",
        "1", "5",
        "2", "S05", "80",
        "2", "S99", "1",
        "2", "S04", "1",
        "2", "S02", "999",
        "3",
        "4",
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    out = proc.stdout
    assert "Lỗi: Tiêu chí phải là 1, 2 hoặc 3" in out
    assert "Đã đặt vé suất S05, còn 0 ghế" in out
    assert "Lỗi: Không có suất S99" in out
    assert "Lỗi: Suất S04 đã hết vé" in out
    assert "Lỗi: Số vé phải từ 1 đến 120" in out
    assert proc.returncode == 0
    print("[PASS] Mục 4: Chạy thử CLI main.py với đủ luồng hợp lệ và dữ liệu sai")


if __name__ == "__main__":
    test_1_sorting_criteria()
    test_2_booking_and_available()
    test_3_performance_20000()
    test_4_cli_main()
    print("\n=> ĐẠT CẢ 4 MỤC KIỂM TRA!")
