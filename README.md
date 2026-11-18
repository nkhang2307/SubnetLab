# SubnetLab

Bộ khung phần mềm tính IPv4, subnet bằng nhau, CIDR và VLSM bằng Python + Tkinter, theo tài liệu phân công nhóm 5 thành viên.

**Trạng thái:** Đã triển khai ba lớp dữ liệu trong `src/core/models.py` bằng `dataclass` của thư viện chuẩn. Các module còn lại chỉ có khung hàm và `pass`. Chưa có thuật toán, giao diện hay chức năng xuất file. `python3 main.py` hiện kết thúc mà không mở cửa sổ.

Model chỉ lưu dữ liệu; kiểm tra đầu vào và tính toán do các module khác thực hiện. `dataclass` tự tạo hàm khởi tạo `__init__`, giúp truyền và đọc các trường như `HostRequirement(name="Kế toán", hosts=50)`. Mỗi `VLSMResult` có danh sách mạng riêng, không dùng chung danh sách mặc định với kết quả khác.

## Cấu trúc và phân công

| Đường dẫn | Mục đích | Phụ trách |
| --- | --- | --- |
| `main.py` | Điểm khởi chạy | TV3 |
| `src/core/models.py` | Dữ liệu dùng chung: SubnetResult, HostRequirement, VLSMResult | TV1 |
| `src/core/validators.py` | Kiểm tra IPv4, mask, prefix, số host và số mạng | TV1 |
| `src/core/ip_calculator.py` | Network, broadcast, wildcard, dải host và lớp IP | TV1 |
| `src/core/subnetting.py` | Chia subnet cùng kích thước | TV1 |
| `src/core/cidr.py` | Phân tích CIDR, đổi prefix/mask | TV2 |
| `src/core/vlsm.py` | Tính khối, sắp xếp, cấp phát, kiểm tra chồng lấn và mạng trống | TV2 |
| `src/ui/app.py` | Cửa sổ chính, menu và lưu kết quả | TV3 |
| `src/ui/ip_view.py` | Màn hình IP/CIDR | TV3 |
| `src/ui/subnet_view.py` | Màn hình subnet bằng nhau | TV3 |
| `src/ui/vlsm_view.py` | Màn hình phòng ban và VLSM | TV3 |
| `src/ui/result_table.py` | Bảng hiển thị chung | TV3 |
| `src/ui/export_view.py` | Chọn định dạng, đường dẫn và xuất file | TV3 |
| `src/ui/help_view.py` | Hướng dẫn sử dụng | TV3 |
| `src/exporters/excel_export.py` | Xuất Excel | TV4 |
| `src/exporters/pdf_export.py` | Xuất PDF tiếng Việt | TV4 |
| `tests/test_ip.py` | Kiểm thử IPv4 | TV5 |
| `tests/test_subnetting.py` | Kiểm thử subnet bằng nhau | TV5 |
| `tests/test_cidr.py` | Kiểm thử CIDR | TV5 |
| `tests/test_vlsm.py` | Kiểm thử VLSM | TV5 |
| `tests/test_export.py` | Kiểm thử xuất file | TV5 |
| `data/scenarios.json` | Danh sách kịch bản mẫu, hiện để trống `[]` | TV5 |
| `assets/fonts/` | Chỗ bổ sung font DejaVuSans và giấy phép | TV4 |
| `output/` | Nơi lưu file xuất | TV4 |
| `requirements.txt` | Hai thư viện phục vụ xuất file | TV4 |
| `.gitignore` | Bỏ qua cache, môi trường và file xuất | TV3 |

Các file `__init__.py` khai báo package, không chứa thuật toán.

## Quy ước triển khai

- Giữ phần tính toán trong `src/core/`, độc lập với Tkinter và xuất file.
- `src/core/` chỉ dùng thư viện chuẩn; được phép dùng `ipaddress` để kiểm tra và xử lý IP. Tự viết thuật toán cấp phát VLSM.
- Thống nhất các trường dữ liệu trong `models.py` trước khi ghép module. Các tham số đang là chữ ký đề xuất cho nhóm cùng hoàn thiện.
- Đầu vào không hợp lệ dự kiến báo `ValueError`; giao diện hiển thị lỗi cho người dùng.
- Bản cơ bản cấp subnet LAN đến /30. Với /31, /32 phải xử lý riêng hoặc báo chưa hỗ trợ.
- Chỉ khi viết xuất file mới cần cài `python3 -m pip install -r requirements.txt`.
- Thêm font thật `assets/fonts/DejaVuSans.ttf` và giấy phép tương ứng trước khi xuất PDF tiếng Việt.

## Kiểm tra khung

```bash
python3 -m unittest discover -s tests -v
```

Các ca kiểm thử hiện có `pass` và được đánh dấu bỏ qua (`skip`), chưa xác nhận độ đúng chức năng. TV5 cần viết nội dung kiểm thử và gỡ dấu `skip` khi triển khai.

Sau khi hoàn thiện ứng dụng, chạy từ thư mục gốc bằng:

```bash
python3 main.py
```
