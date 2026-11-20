"""Màn hình nhập nhu cầu phòng ban và chia VLSM.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import tkinter as tk
from src.ui.result_table import ResultTable

class VLSMView(tk.Frame):
    """Màn hình nhập nhu cầu phòng ban và chia VLSM."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()
        pass

    def build_widgets(self):
        """Tạo ô nhập mạng gốc và danh sách phòng ban."""
        vlsm = tk.Frame(self, bg="#ffffff", padx=20, pady=16)
        vlsm.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            vlsm,
            text="Chia Subnet Bằng Kỹ Thuật VLSM",
            font=("Times New Roman", 14, "bold"),
            bg="#ffffff",
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 12))

        cardUnity = tk.Frame(vlsm, bg="#ffffff", bd=1, relief=tk.SOLID, padx=12, pady=10)
        cardUnity.pack(fill=tk.X, pady=(8, 8))

        vlsmSubnet = tk.Frame(cardUnity, bg="#ffffff")
        vlsmSubnet.pack(fill=tk.X)
        tk.Label(vlsmSubnet, text="Địa chỉ IPv4/CIDR:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=0, sticky="w")
        tk.Entry(vlsmSubnet, font=("Times New Roman", 12), width=18, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(6, 14))
        tk.Label(vlsmSubnet, text="Tên phòng ban:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w")
        tk.Entry(vlsmSubnet, font=("Times New Roman", 12), width=15, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(6, 10))
        tk.Label(vlsmSubnet, text="Số lượng host:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=4, sticky="w")
        tk.Entry(vlsmSubnet, font=("Times New Roman", 12), width=8, relief=tk.SOLID, bd=1).grid(row=0, column=5, sticky="ns", ipady=2, padx=(6, 8))
        tk.Button(
            vlsmSubnet,
            text="+ thêm phòng ban",
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=6, sticky="ns", padx=(0, 6))
        tk.Button(
            vlsmSubnet,
            text="chia subnet",
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=7, sticky="ns")

        statusSubnet = tk.Frame(vlsm, bg="#ffffff", bd=1, relief=tk.SOLID, padx=10, pady=6)
        statusSubnet.pack(fill=tk.X, pady=(6, 0))
        self.statusSubnet = tk.StringVar(value="-")
        tk.Label(
            statusSubnet,
            text="Phần mạng còn trống:",
            font=("Times New Roman", 12, "bold"),
            bg="#ffffff",
        ).pack(side=tk.LEFT)
        tk.Label(
            statusSubnet,
            textvariable=self.statusSubnet,
            font=("Times New Roman", 12),
            fg="#334155",
            bg="#f8fafc",
            anchor="w",
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0))

        vlsm_cols = [
            ("name", "Phòng ban", 120, "center"),
            ("requested_hosts", "Số host yêu cầu", 145, "center"),
            ("hosts", "Số host cấp phát", 145, "center"),
            ("network", "NetID", 160, "center"),
            ("ip_range", "Dải IP", 200, "center"),
            ("subnet", "Subnetmask", 145, "center"),
            ("broadcast", "Broadcast", 145, "center"),
            ("wildcardmask", "Wildcard Mask", 140, "center"),
        ]
        ResultTable(vlsm, columns=vlsm_cols, height=7).pack(fill=tk.BOTH, expand=True, pady=(12, 0))

        resultAnalyst = tk.Frame(vlsm, bg="#ffffff", padx=12, pady=8)
        resultAnalyst.pack(fill=tk.X, pady=(10, 8))
        tk.Button(
            resultAnalyst,
            text="xuất Excel/PDF →",
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            command=lambda: (
                self.pack_forget(),
                self.app.views["EXPORT"].pack(fill=tk.BOTH, expand=True),
            ),
        ).pack(side=tk.RIGHT)
        pass

    def add_requirement(self):
        """Thêm một nhu cầu phòng ban."""
        pass

    def remove_requirement(self):
        """Xóa nhu cầu được chọn."""
        pass

    def get_requirements(self):
        """Đọc danh sách nhu cầu thành các HostRequirement."""
        pass

    def calculate(self):
        """Gọi cấp phát VLSM và hiển thị mạng đã cấp, mạng còn trống."""
        pass

    def clear(self):
        """Xóa nhu cầu và kết quả."""
        pass
