"""Màn hình chia subnet bằng nhau.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import tkinter as tk

from src.ui.result_table import ResultTable

class SubnetView(tk.Frame):
    """Màn hình chia subnet bằng nhau."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()
        pass

    def build_widgets(self):
        """Tạo ô nhập mạng gốc và lựa chọn cách chia."""
        subnet = tk.Frame(self, bg="#ffffff", padx=20, pady=16)
        subnet.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            subnet,
            text="Chia Subnet Bằng Kỹ Thuật FLSM",
            font=("Times New Roman", 14, "bold"),
            bg="#ffffff",
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 12))

        cardUnity = tk.Frame(subnet, bg="#ffffff", bd=1, relief=tk.SOLID, padx=14, pady=12)
        cardUnity.pack(fill=tk.X)

        subnetAnalyst = tk.Frame(cardUnity, bg="#ffffff")
        subnetAnalyst.pack(fill=tk.X)
        tk.Label(subnetAnalyst, text="Địa chỉ IPv4/CIDR:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=0, sticky="w")
        tk.Entry(subnetAnalyst, font=("Times New Roman", 12), width=20, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(8, 16))
        tk.Label(subnetAnalyst, text="Số lượng:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w", padx=(8, 8))
        tk.Entry(subnetAnalyst, font=("Times New Roman", 12), width=10, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(0, 12))
        tk.Button(
            subnetAnalyst,
            text="chia subnet",
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2"
        ).grid(row=0, column=4, sticky="ns", padx=(0, 6))
        tk.Button(
            subnetAnalyst,
            text="xóa",
            font=("Times New Roman", 12),
            fg="#334155",
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=5, sticky="ns")

        method = tk.Frame(cardUnity, bg="#ffffff")
        method.pack(fill=tk.X, pady=(8, 0))
        self.methodDefault = tk.StringVar(value="subnets")
        tk.Label(method, text="Chia subnet theo:", font=("Times New Roman", 12), fg="#475569", bg="#ffffff").pack(side=tk.LEFT)
        tk.Radiobutton(
            method,
            text="số lượng subnet",
            variable=self.methodDefault,
            value="subnets",
            font=("Times New Roman", 12),
            bg="#ffffff",
            cursor="hand2",
            activebackground="#ffffff",
            selectcolor="#ffffff",
        ).pack(side=tk.LEFT, padx=(8, 14))
        tk.Radiobutton(
            method,
            text="số lượng host trên mỗi subnet",
            variable=self.methodDefault,
            value="hosts",
            font=("Times New Roman", 12),
            bg="#ffffff",
            cursor="hand2",
            activebackground="#ffffff",
            selectcolor="#ffffff",
        ).pack(side=tk.LEFT)

        ResultTable(subnet, height=11).pack(fill=tk.BOTH, expand=True, pady=(12, 0))

        resultAnalyst = tk.Frame(subnet, bg="#ffffff", padx=12, pady=8)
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

    def get_input(self):
        """Lấy mạng gốc, số mạng hoặc số host mỗi mạng."""
        pass

    def calculate(self):
        """Gọi module chia subnet và cập nhật bảng."""
        pass

    def clear(self):
        """Xóa dữ liệu nhập và kết quả."""
        pass
