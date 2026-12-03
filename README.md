# QuanLyDiem_Python

## 1. Giới thiệu
Chương trình quản lý điểm sinh viên được viết bằng Python, sử dụng dữ liệu từ tệp CSV.

## 2. Môi trường
- Hệ điều hành: Ubuntu Linux
- Ngôn ngữ: Python 3
- Thư viện kiểm thử: unittest (thư viện có sẵn của Python)

## 3. Cấu trúc dự án
```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── baocao.txt
├── .gitignore
├── LICENSE
└── README.md
```

## 4. Cách chạy chương trình
Từ thư mục gốc của dự án, chạy:
```bash
python3 src/main.py
```

## 5. Chạy kiểm thử
```bash
python3 -m unittest discover -s tests
```

## 6. Định dạng dữ liệu
Tệp `data/sinhvien.csv` sử dụng các cột:
- `ma_sv`: Mã sinh viên
- `ho_ten`: Họ tên
- `diem_python`: Điểm Python
- `diem_cSDL`: Điểm Cơ sở dữ liệu

## 7. Thông tin tác giả
- Họ tên: Lý Đình Phi
- Mã sinh viên: 2400682
- Lớp: K4828_CNTT1
Dự án được xây dựng và kiểm thử trên môi trường Ubuntu Linux với Python 3
