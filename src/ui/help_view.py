"""Màn hình hướng dẫn sử dụng.

Phụ trách: TV3. Hướng dẫn thao tác các chức năng.
"""
import tkinter as tk

class HelpView(tk.Frame):
    """Màn hình hướng dẫn sử dụng."""

    def __init__(self, parent, app):
        """Nhận vùng chứa màn hình hướng dẫn."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()

    def build_widgets(self):
        """Tạo vùng hiển thị hướng dẫn."""
        help = tk.Frame(self, bg="#ffffff", padx=20, pady=16)
        help.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            help,
            text="Hướng Dẫn Sử Dụng SubnetLab",
            font=("Times New Roman", 14, "bold"),
            bg="#ffffff",
            anchor="w",
        ).pack(fill=tk.X)
        content = tk.Text(help, wrap="word", font=("Times New Roman", 12), relief="flat", padx=12, pady=12)
        content.pack(fill=tk.BOTH, expand=True, pady=(12, 0))
        content.insert("1.0", self.get_help_content())
        content.configure(state="disabled")

    def get_help_content(self):
        """Cung cấp hướng dẫn nhập, tính toán và xuất file."""
        return """1. Phân tích IPv4/CIDR
Nhập IPv4 và subnet mask hoặc prefix: 192.168.1.10 + 255.255.255.0, hoặc 24.
Bạn cũng có thể nhập trực tiếp 192.168.1.10/24 và để trống mask.
Bấm “phân tích” để xem lớp IP, network, broadcast, wildcard và dải host.
CIDR /31 có 2 địa chỉ cho liên kết điểm-điểm; /32 có 1 địa chỉ đơn lẻ.

2. Chia subnet bằng nhau (FLSM)
Nhập mạng gốc, ví dụ 192.168.1.0/24. Chọn chia theo số subnet hoặc số host mỗi subnet.
Ví dụ: 4 subnet cho ra 4 mạng /26; 50 host mỗi subnet cũng cho ra các mạng /26.
Với số subnet không phải lũy thừa của 2, ứng dụng cấp đúng số mạng yêu cầu; phần còn lại chưa cấp.
Giao diện hiển thị tối đa 4096 subnet cho mỗi lần tính.

3. Chia VLSM
Nhập mạng gốc, ví dụ 192.168.1.0/24. Thêm từng phòng ban cùng số host nguyên dương.
Ví dụ: Kinh doanh 100, Kỹ thuật 50, Kế toán 20. Bấm “chia subnet”.
Kết quả: 192.168.1.0/25, 192.168.1.128/26, 192.168.1.192/27; còn trống 192.168.1.224/27.
Chọn một phòng ban trong danh sách nhu cầu rồi bấm “Xóa phòng ban đã chọn” để bỏ.
Chia FLSM và cấp phát VLSM dùng subnet LAN đến /30; mạng gốc /31 và /32 chưa hỗ trợ.

4. Xuất Excel/PDF
Từ màn hình đã tính, bấm “xuất Excel/PDF →”. Chọn định dạng, nhập tên tệp và chọn thư mục.
Kiểm tra bảng xem trước, rồi bấm “xuất Excel/PDF”. Nút “mở thư mục” mở nơi lưu kết quả.
Menu Xuất Kết Quả sử dụng bộ kết quả được tính gần nhất. Nút xuất trên từng màn hình dùng kết quả của chính màn hình đó.
Thay đổi dữ liệu đầu vào hoặc xóa kết quả sẽ yêu cầu tính lại trước khi xuất.

5. Đầu vào và lỗi
IP phải có 4 octet từ 0 đến 255; subnet mask phải liên tục; prefix từ 0 đến 32.
Số mạng và số host phải là số nguyên dương. Ứng dụng báo lỗi nếu thiếu địa chỉ.
Nếu thiếu thư viện xuất file, cài bằng: python -m pip install -r requirements.txt.
"""
