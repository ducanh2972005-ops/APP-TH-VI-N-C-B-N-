
import sqlite3
from pathlib import Path

# Đường dẫn đến database
DATABASE = (
    Path(__file__).resolve().parent.parent
    / "server"
    / "books.db"
)


def tim_kiem_sach(tu_khoa):
    """
    Tìm kiếm sách theo tên sách hoặc tác giả.
    """

    ket_noi = sqlite3.connect(DATABASE)
    ket_noi.row_factory = sqlite3.Row

    try:
        ket_qua = ket_noi.execute("""
            SELECT id, ten_sach, tac_gia, nam_xuat_ban
            FROM sach
            WHERE ten_sach LIKE ?
               OR tac_gia LIKE ?
            ORDER BY id
        """, (f"%{tu_khoa}%", f"%{tu_khoa}%")).fetchall()

        return ket_qua

    finally:
        ket_noi.close()


if __name__ == "__main__":

    print("===== TÌM KIẾM SÁCH =====")

    tu_khoa = input("Nhập tên sách hoặc tác giả: ")

    ket_qua = tim_kiem_sach(tu_khoa)

    if ket_qua:
        print("\nKẾT QUẢ TÌM KIẾM:")

        for sach in ket_qua:
            print("-------------------------")
            print("ID:", sach["id"])
            print("Tên sách:", sach["ten_sach"])
            print("Tác giả:", sach["tac_gia"])
            print("Năm xuất bản:", sach["nam_xuat_ban"])

    else:
        print("Không tìm thấy sách!")
