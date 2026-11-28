import sqlite3
from pathlib import Path


#  ĐƯỜNG DẪN CƠ SỞ DỮ LIỆU 

TEN_CO_SO_DU_LIEU = Path(__file__).resolve().parent / "books.db"


#HÀM KẾT NỐI CƠ SỞ DỮ LIỆU
def ket_noi_co_so_du_lieu():
    """
    Kết nối đến cơ sở dữ liệu SQLite.
    """

    ket_noi = sqlite3.connect(TEN_CO_SO_DU_LIEU)

    # Cho phép truy cập dữ liệu bằng tên cột
    ket_noi.row_factory = sqlite3.Row

    return ket_noi


#TAO CƠ SỞ DỮ LIỆU VÀ BẢNG SÁCH NẾU CHƯA TỒN TẠI
def tao_co_so_du_lieu():
    """
    Tạo bảng sach nếu bảng chưa tồn tại.
    """

    ket_noi = ket_noi_co_so_du_lieu()

    try:

        ket_noi.execute("""
            CREATE TABLE IF NOT EXISTS sach (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ten_sach TEXT NOT NULL,
                tac_gia TEXT NOT NULL,
                nam_xuat_ban INTEGER
            )
        """)

        ket_noi.commit()

        print("Đã tạo bảng sách thành công!")
        print("Database:", TEN_CO_SO_DU_LIEU)

    finally:

        ket_noi.close()


#CODE CHẠY KHI FILE NÀY ĐƯỢC THỰC THI TRỰC TIẾP

if __name__ == "__main__":

    tao_co_so_du_lieu()