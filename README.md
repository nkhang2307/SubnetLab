# SubnetLab

Phần mềm tính IPv4, subnet bằng nhau, CIDR và VLSM bằng Python + Tkinter, theo tài liệu phân công nhóm 5 thành viên.

**Trạng thái:** Đã tích hợp giao diện IP/CIDR, FLSM, VLSM và xuất Excel/PDF tiếng Việt. Các màn hình có tính toán, hiển thị kết quả, xóa dữ liệu và báo lỗi đầu vào. Xuất file dùng kết quả đang xem trước.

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
| `assets/fonts/` | Font DejaVuSans và giấy phép đi kèm | TV4 |
| `output/` | Nơi lưu file xuất | TV4 |
| `requirements.txt` | Hai thư viện phục vụ xuất file | TV4 |
| `.gitignore` | Bỏ qua cache, môi trường và file xuất | TV3 |

Các file `__init__.py` khai báo package, không chứa thuật toán.

## Quy ước triển khai

- Giữ phần tính toán trong `src/core/`, độc lập với Tkinter và xuất file.
- `src/core/` chỉ dùng thư viện chuẩn; được phép dùng `ipaddress` để kiểm tra và xử lý IP. Tự viết thuật toán cấp phát VLSM.
- Giao diện và bộ xuất file dùng các trường dữ liệu chung trong `models.py`.
- Đầu vào không hợp lệ báo `ValueError`; giao diện hiển thị lỗi cho người dùng.
- FLSM/VLSM cấp subnet LAN đến /30. Màn hình IP/CIDR xử lý /31 với 2 địa chỉ và /32 với 1 địa chỉ.
- Cài các thư viện xuất file bằng `python -m pip install -r requirements.txt`. Thuật toán và giao diện chỉ cần thư viện chuẩn, bao gồm Tkinter.
- Đã kèm font `assets/fonts/DejaVuSans.ttf` và giấy phép; không cần cài font lên hệ thống.

## Cài đặt và chạy

Dùng Python 3.10 trở lên có Tkinter (bản Python chuẩn trên Windows đã kèm Tkinter). Tại thư mục gốc dự án:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Sử dụng

1. **IP/CIDR:** nhập `192.168.1.10` và mask `255.255.255.0` hoặc prefix `24`; hoặc nhập `192.168.1.10/24` và để trống mask. Bấm **phân tích**.
2. **FLSM:** nhập `192.168.1.0/24`; chọn **số lượng subnet**, nhập `4`, hoặc chọn **số lượng host trên mỗi subnet**, nhập `50`. Cả hai ví dụ cho các mạng `/26`. Giao diện giới hạn 4096 subnet mỗi lần tính để tránh treo cửa sổ.
3. **VLSM:** nhập `192.168.1.0/24`; thêm Kinh doanh `100`, Kỹ thuật `50`, Kế toán `20`, rồi bấm **chia subnet**. Các mạng được cấp lần lượt là `192.168.1.0/25`, `192.168.1.128/26`, `192.168.1.192/27`; còn trống `192.168.1.224/27`. Có thể chọn/xóa phòng ban hoặc xóa tất cả.
4. **Xuất file:** bấm **xuất Excel/PDF →** từ màn hình đã tính; kiểm tra bảng xem trước, chọn định dạng, tên tệp; bấm **chọn thư mục lưu…** để chọn nơi lưu rồi bấm **xuất Excel/PDF**. Thư mục mặc định là `SubnetLab/output/` trong thư mục người dùng (ví dụ `C:\Users\admin\SubnetLab\output`), dùng được cả khi chạy bản `.exe`. Nếu xóa trống ô thư mục, ứng dụng mở hộp thoại chọn nơi lưu khi xuất; bấm hủy sẽ không xuất tệp. Ứng dụng hỏi trước khi ghi đè tệp.

Menu Xuất Kết Quả dùng bộ kết quả tính gần nhất; nút xuất trên mỗi màn hình lấy lại kết quả của chính màn hình đó. Khi sửa đầu vào hoặc xóa kết quả, cần tính lại trước khi xuất. Excel/PDF có các trường của `SubnetResult` và thêm nhu cầu host cho kết quả VLSM. Màn hình Hướng Dẫn có ví dụ và quy tắc nhập.

## Kiểm thử

```bash
python -m unittest discover -s tests -v
```

`tests/test_regressions.py` kiểm tra đầu vào VLSM và xuất file. `tests/test_ui_integration.py` dùng widget Tkinter thật để kiểm tra nút bấm, các phép tính, xem trước, điều hướng, xuất Excel/PDF và lỗi; cần môi trường có màn hình cùng các thư viện trong `requirements.txt`.

28 test khung cũ vẫn đang được bỏ qua (`skip`); dữ liệu `data/scenarios.json` còn trống, TV5 cần tiếp tục bổ sung bộ kiểm thử chức năng đầy đủ.
