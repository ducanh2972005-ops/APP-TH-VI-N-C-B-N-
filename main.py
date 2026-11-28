from html import escape

from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

#KẾT NỐI CƠ SỞ DỮ LIỆU

from server.database import ket_noi_co_so_du_lieu


#KHỞI TẠO ỨNG DỤNG FASTAPI

app = FastAPI(
    title="Ứng dụng tìm kiếm sách",
    description="API tìm kiếm và quản lý sách"
)

# THÊM SÁCH

class SachMoi(BaseModel):
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int | None = None


#HÀM LẤY DANH SÁCH SÁCH

def lay_danh_sach_sach(tu_khoa=""):

    ket_noi = ket_noi_co_so_du_lieu()

    try:

        if tu_khoa:

            ket_qua = ket_noi.execute(
                """
                SELECT
                    id,
                    ten_sach,
                    tac_gia,
                    nam_xuat_ban
                FROM sach
                WHERE ten_sach LIKE ?
                   OR tac_gia LIKE ?
                ORDER BY id
                """,
                (
                    f"%{tu_khoa}%",
                    f"%{tu_khoa}%"
                )
            ).fetchall()

        else:

            ket_qua = ket_noi.execute(
                """
                SELECT
                    id,
                    ten_sach,
                    tac_gia,
                    nam_xuat_ban
                FROM sach
                ORDER BY id
                """
            ).fetchall()

        return ket_qua

    finally:

        ket_noi.close()


#API TÌM KIẾM 

@app.get("/api/books/search")
def api_tim_kiem_sach(
    q: str = Query(default="")
):

    danh_sach = lay_danh_sach_sach(
        q.strip()
    )

    return [
        {
            "id": sach["id"],
            "ten_sach": sach["ten_sach"],
            "tac_gia": sach["tac_gia"],
            "nam_xuat_ban": sach["nam_xuat_ban"]
        }
        for sach in danh_sach
    ]


# API LẤY TOÀN BỘ SÁCH

@app.get("/api/books")
def api_lay_toan_bo_sach():

    danh_sach = lay_danh_sach_sach()

    return [
        {
            "id": sach["id"],
            "ten_sach": sach["ten_sach"],
            "tac_gia": sach["tac_gia"],
            "nam_xuat_ban": sach["nam_xuat_ban"]
        }
        for sach in danh_sach
    ]


# API LẤY CHI TIẾT DANH SÁCH 
@app.get("/api/books/{book_id}")
def api_chi_tiet_sach(book_id: int):

    ket_noi = ket_noi_co_so_du_lieu()

    try:

        sach = ket_noi.execute(
            """
            SELECT
                id,
                ten_sach,
                tac_gia,
                nam_xuat_ban
            FROM sach
            WHERE id = ?
            """,
            (book_id,)
        ).fetchone()

        if sach is None:

            raise HTTPException(
                status_code=404,
                detail="Không tìm thấy sách"
            )

        return {
            "id": sach["id"],
            "ten_sach": sach["ten_sach"],
            "tac_gia": sach["tac_gia"],
            "nam_xuat_ban": sach["nam_xuat_ban"]
        }

    finally:

        ket_noi.close()

#API THÊM SÁCH 

@app.post("/api/books")
def api_them_sach(sach: SachMoi):

    ket_noi = ket_noi_co_so_du_lieu()

    try:

        cursor = ket_noi.cursor()

        cursor.execute(
            """
            INSERT INTO sach (
                ten_sach,
                tac_gia,
                nam_xuat_ban
            )
            VALUES (?, ?, ?)
            """,
            (
                sach.ten_sach,
                sach.tac_gia,
                sach.nam_xuat_ban
            )
        )

        ket_noi.commit()

        ma_sach = cursor.lastrowid

        return {
            "message": "Thêm sách thành công",
            "id": ma_sach,
            "ten_sach": sach.ten_sach,
            "tac_gia": sach.tac_gia,
            "nam_xuat_ban": sach.nam_xuat_ban
        }

    finally:

        ket_noi.close()


#KIỂM TRA WED
@app.get(
    "/",
    response_class=HTMLResponse
)
def trang_chu(
    q: str = Query(default="")
):

    danh_sach = lay_danh_sach_sach(
        q.strip()
    )

    # DANH SÁCH 

    if danh_sach:

        noi_dung = ""

        for sach in danh_sach:

            noi_dung += f"""
            <tr>

                <td>
                    {sach["id"]}
                </td>

                <td>
                    {escape(str(sach["ten_sach"]))}
                </td>

                <td>
                    {escape(str(sach["tac_gia"]))}
                </td>

                <td>
                    {sach["nam_xuat_ban"] or ""}
                </td>

            </tr>
            """

    else:

        noi_dung = """
        <tr>

            <td
                colspan="4"
                class="empty"
            >
                Không tìm thấy sách phù hợp!
            </td>

        </tr>
        """

    #GIAO DIEN

    mau_giao_dien = """
    <!DOCTYPE html>

    <html lang="vi">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <title>
            Thư viện sách
        </title>

        <style>

            * {
                box-sizing: border-box;
            }

            body {

                margin: 0;

                font-family:
                    Arial,
                    sans-serif;

                background:
                    #eef2f7;

                color:
                    #263445;
            }

            header {

                background:
                    linear-gradient(
                        135deg,
                        #153e75,
                        #2676bd
                    );

                color:
                    white;

                text-align:
                    center;

                padding:
                    38px 15px;
            }

            header h1 {

                margin:
                    0 0 10px;

                font-size:
                    30px;
            }

            header p {

                margin:
                    0;

                opacity:
                    0.9;
            }

            .container {

                max-width:
                    1200px;

                margin:
                    35px auto;

                padding:
                    25px;

                background:
                    white;

                border-radius:
                    14px;

                box-shadow:
                    0 5px 20px
                    #00000012;
            }

            .search {

                display:
                    flex;

                gap:
                    10px;

                margin-bottom:
                    25px;
            }

            input {

                flex:
                    1;

                padding:
                    14px;

                border:
                    1px solid #ccd5e0;

                border-radius:
                    8px;

                font-size:
                    16px;

                min-width:
                    0;
            }

            button {

                padding:
                    14px 24px;

                border:
                    none;

                border-radius:
                    8px;

                background:
                    #2676bd;

                color:
                    white;

                font-size:
                    16px;

                cursor:
                    pointer;
            }

            button:hover {

                background:
                    #153e75;
            }

            .count {

                margin:
                    15px 0;

                color:
                    #536579;
            }

            table {

                width:
                    100%;

                border-collapse:
                    collapse;
            }

            th,
            td {

                padding:
                    14px 10px;

                border-bottom:
                    1px solid #e5eaf0;

                text-align:
                    left;
            }

            th {

                background:
                    #eaf2fb;

                color:
                    #153e75;
            }

            tr:hover td {

                background:
                    #f6f9fc;
            }

            .empty {

                text-align:
                    center;

                padding:
                    30px;

                color:
                    #d35454;
            }

            footer {

                text-align:
                    center;

                padding:
                    20px;

                color:
                    #718096;
            }

            @media (max-width: 600px) {

                .container {

                    margin:
                        15px;

                    padding:
                        15px;

                    overflow-x:
                        auto;
                }

                .search {

                    flex-direction:
                        column;
                }

                header h1 {

                    font-size:
                        24px;
                }

                th,
                td {

                    padding:
                        10px 6px;

                    font-size:
                        13px;
                }
            }

        </style>

    </head>

    <body>

        <header>

            <h1>
                📚 THƯ VIỆN SÁCH
            </h1>

            <p>
                Hệ thống tìm kiếm và tra cứu sách trực tuyến
            </p>

        </header>

        <main class="container">

            <h2>
                Tìm kiếm sách
            </h2>

            <form
                class="search"
                method="get"
                action="/"
            >

                <input
                    type="text"
                    name="q"
                    placeholder="Nhập tên sách hoặc tác giả..."
                    value="__QUERY__"
                >

                <button type="submit">
                    🔍 Tìm kiếm
                </button>

            </form>

            <div class="count">

                Tìm thấy
                __COUNT__
                cuốn sách

            </div>

            <table>

                <thead>

                    <tr>

                        <th>
                            ID
                        </th>

                        <th>
                            Tên sách
                        </th>

                        <th>
                            Tác giả
                        </th>

                        <th>
                            Năm xuất bản
                        </th>

                    </tr>

                </thead>

                <tbody>

                    __BOOKS__

                </tbody>

            </table>

        </main>

        <footer>

            Nguyễn Đức Anh - Bài tập tìm kiếm sách

        </footer>

    </body>

    </html>
    """
# MAU GIAO DIEN 

    trang = (
        mau_giao_dien

        .replace(
            "__QUERY__",
            escape(q, quote=True)
        )

        .replace(
            "__COUNT__",
            str(len(danh_sach))
        )

        .replace(
            "__BOOKS__",
            noi_dung
        )
    )

    return HTMLResponse(
        content=trang
    )