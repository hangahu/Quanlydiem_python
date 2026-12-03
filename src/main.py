
import csv
from pathlib import Path


# Xác định thư mục gốc của dự án
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "sinhvien.csv"
RESULT_FILE = BASE_DIR / "result" / "baocao.txt"


# Hàm tính điểm trung bình
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


# Hàm xếp loại sinh viên
def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


# Hàm đọc dữ liệu sinh viên từ CSV
def doc_du_lieu(duong_dan):
    danh_sach = []

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        cot_can_co = {
            "ma_sv", "ho_ten", "diem_python", "diem_cSDL"
        }

        if not cot_can_co.issubset(reader.fieldnames or []):
            raise ValueError("File CSV thiếu cột dữ liệu cần thiết!")

        for so_dong, row in enumerate(reader, start=2):
            try:
                diem_python = float(row["diem_python"])
                diem_csdl = float(row["diem_cSDL"])

                if not (0 <= diem_python <= 10 and
                        0 <= diem_csdl <= 10):
                    raise ValueError

                sinh_vien = {
                    "ma_sv": row["ma_sv"],
                    "ho_ten": row["ho_ten"],
                    "diem_python": diem_python,
                    "diem_cSDL": diem_csdl,
                    "diem_tb": tinh_diem_trung_binh(
                        diem_python, diem_csdl
                    )
                }

                danh_sach.append(sinh_vien)

            except (ValueError, TypeError):
                raise ValueError(
                    f"Điểm không hợp lệ tại dòng {so_dong}!"
                )

    if not danh_sach:
        raise ValueError("Không có dữ liệu sinh viên!")

    return danh_sach


# Hàm tạo nội dung báo cáo
def tao_bao_cao(danh_sach):
    diem_cao_nhat = max(
        sv["diem_tb"] for sv in danh_sach
    )

    sinh_vien_cao_nhat = [
        sv for sv in danh_sach
        if sv["diem_tb"] == diem_cao_nhat
    ]

    noi_dung = [
        "BAO CAO THONG KE DIEM SINH VIEN",
        "================================",
        f"Tong so sinh vien: {len(danh_sach)}",
        f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}",
        "Sinh vien dat ket qua cao nhat:"
    ]

    for sv in sinh_vien_cao_nhat:
        noi_dung.append(
            f'{sv["ma_sv"]} - {sv["ho_ten"]}'
        )

    return "\n".join(noi_dung)


# Hàm chính của chương trình
def main():
    try:
        danh_sach = doc_du_lieu(DATA_FILE)

        print("\n========== QUAN LY DIEM SINH VIEN ==========")

        print(
            f'{"Ma SV":<10}{"Ho ten":<18}'
            f'{"Python":<10}{"CSDL":<10}'
            f'{"Diem TB":<10}{"Xep loai"}'
        )

        for sv in danh_sach:
            print(
                f'{sv["ma_sv"]:<10}'
                f'{sv["ho_ten"]:<18}'
                f'{sv["diem_python"]:<10.2f}'
                f'{sv["diem_cSDL"]:<10.2f}'
                f'{sv["diem_tb"]:<10.2f}'
                f'{xep_loai(sv["diem_tb"])}'
            )

        bao_cao = tao_bao_cao(danh_sach)

        print("\n========== KET QUA CAO NHAT ==========")
        print(bao_cao)

        RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(RESULT_FILE, "w", encoding="utf-8") as file:
            file.write(bao_cao)

        print(f"\nDa luu bao cao tai: {RESULT_FILE}")

    except FileNotFoundError:
        print("Loi: Khong tim thay file du lieu sinhvien.csv!")

    except (ValueError, OSError) as error:
        print(f"Loi: {error}")


if __name__ == "__main__":
    main()
