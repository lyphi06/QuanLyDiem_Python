import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sinhvien.csv"


def doc_danh_sach_sinh_vien(duong_dan=DATA_FILE):
    """Đọc danh sách sinh viên từ tệp CSV."""
    try:
        with open(duong_dan, mode="r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            required = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Tệp CSV thiếu cột dữ liệu bắt buộc.")
            students = []
            for row in reader:
                try:
                    p = float(row["diem_python"])
                    db = float(row["diem_cSDL"])
                except (TypeError, ValueError):
                    continue
                if not (0 <= p <= 10 and 0 <= db <= 10):
                    continue
                students.append({
                    "ma_sv": row["ma_sv"], "ho_ten": row["ho_ten"],
                    "diem_python": p, "diem_cSDL": db
                })
            return students
    except FileNotFoundError:
        print(f"Không tìm thấy tệp dữ liệu: {duong_dan}")
        return []


def tinh_diem_trung_binh(sinh_vien):
    return (sinh_vien["diem_python"] + sinh_vien["diem_cSDL"]) / 2


def xep_loai(diem):
    if diem >= 8:
        return "Giỏi"
    if diem >= 6.5:
        return "Khá"
    if diem >= 5:
        return "Trung bình"
    return "Yếu"


def tim_sinh_vien_cao_nhat(danh_sach):
    if not danh_sach:
        return None, None
    sv = max(danh_sach, key=tinh_diem_trung_binh)
    return sv, tinh_diem_trung_binh(sv)


def tao_bao_cao(danh_sach, duong_dan=None):
    lines = [f"Tổng số sinh viên: {len(danh_sach)}"]
    if danh_sach:
        sv, diem = tim_sinh_vien_cao_nhat(danh_sach)
        lines.extend([
            f"Điểm trung bình cao nhất: {diem:.2f}",
            f"Sinh viên đạt cao nhất: {sv['ho_ten']} ({sv['ma_sv']})"
        ])
    else:
        lines.append("Không có dữ liệu sinh viên hợp lệ.")
    report = "\n".join(lines) + "\n"
    if duong_dan:
        Path(duong_dan).parent.mkdir(parents=True, exist_ok=True)
        Path(duong_dan).write_text(report, encoding="utf-8")
    return report


def main():
    students = doc_danh_sach_sinh_vien()
    for sv in students:
        avg = tinh_diem_trung_binh(sv)
        print(f"{sv['ma_sv']} - {sv['ho_ten']}: "
              f"Python {sv['diem_python']:.1f}, CSDL {sv['diem_cSDL']:.1f}, "
              f"TB {avg:.2f} - {xep_loai(avg)}")
    report_path = DATA_FILE.parent.parent / "result" / "baocao.txt"
    print("\n" + tao_bao_cao(students, report_path))


if __name__ == "__main__":
    main()
