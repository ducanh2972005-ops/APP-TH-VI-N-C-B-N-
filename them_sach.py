
import sqlite3
from pathlib import Path

# Đường dẫn chính xác đến cơ sở dữ liệu
TEN_CO_SO_DU_LIEU = Path(__file__).resolve().parent / "books.db"


def them_sach():
    """
    Thêm 10 cuốn sách mẫu vào cơ sở dữ liệu.
    """

    danh_sach_sach = [
        ("Lập trình Python cơ bản", "Nguyễn Văn An", 2024),
        ("Lập trình Python nâng cao", "Trần Văn Bình", 2025),
        ("Học FastAPI từ cơ bản đến nâng cao", "Nguyễn Văn Nam", 2025),
        ("Cơ sở dữ liệu SQL", "Lê Văn Minh", 2023),
        ("Lập trình Web với HTML CSS", "Phạm Văn Hùng", 2024),
        ("JavaScript cho người mới bắt đầu", "Hoàng Văn Long", 2024),
        ("Lập trình C++ cơ bản", "Đỗ Văn Thành", 2022),
        ("Lập trình Java", "Trần Văn Nam", 2023),
        ("Nhập môn trí tuệ nhân tạo", "Nguyễn Thị Lan", 2025),
        ("Phát triển ứng dụng Web", "Phạm Thị Hoa", 2024)
    ]

    ket_noi = None

    try:
        # Kết nối cơ sở dữ liệu
        ket_noi = sqlite3.connect(TEN_CO_SO_DU_LIEU)

        # Thêm sách vào bảng sach
        ket_noi.executemany("""
            INSERT INTO sach
            (ten_sach, tac_gia, nam_xuat_ban)
            VALUES (?, ?, ?)
        """, danh_sach_sach)

        # Lưu dữ liệu
        ket_noi.commit()

        print("Đã thêm sách vào cơ sở dữ liệu thành công!")
        print("Số sách vừa thêm:", len(danh_sach_sach))
        print("Đường dẫn database:", TEN_CO_SO_DU_LIEU)

    except sqlite3.Error as loi:
        if ket_noi:
            ket_noi.rollback()

        print("Lỗi cơ sở dữ liệu:", loi)

    finally:
        if ket_noi:
            ket_noi.close()


# Chạy chương trình
if __name__ == "__main__":
    them_sach()
