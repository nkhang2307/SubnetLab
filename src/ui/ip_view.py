"""Màn hình phân tích IPv4/CIDR.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import tkinter as tk

from src.ui.export_view import ExportView

class IPView(tk.Frame):
    """Màn hình phân tích IPv4/CIDR."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()
        pass

    def build_widgets(self):
        """Tạo ô nhập và vùng kết quả."""
        ip = tk.Frame(self, bg="#ffffff", padx=20, pady=16)
        ip.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            ip,
            text="Phân Tích IPv4/CIDR",
            font=("Times New Roman", 14, "bold"),
            bg="#ffffff",
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 12))

        cardUnity = tk.Frame(ip, bg="#ffffff", bd=1, relief=tk.SOLID, padx=14, pady=12)
        cardUnity.pack(fill=tk.X)

        ipAnalyst = tk.Frame(cardUnity, bg="#ffffff")
        ipAnalyst.pack(fill=tk.X)
        tk.Label(ipAnalyst, text="Địa chỉ IPv4:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=0, sticky="w")
        tk.Entry(ipAnalyst, font=("Times New Roman", 12), width=22, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(15, 14))
        tk.Label(ipAnalyst, text="Subnetmask:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w")
        tk.Entry(ipAnalyst, font=("Times New Roman", 12), width=16, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(15, 12))
        tk.Button(
            ipAnalyst,
            text="phân tích",
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=4, sticky="ns", padx=(0, 6))
        tk.Button(
            ipAnalyst,
            text="xóa",
            font=("Times New Roman", 12),
            fg="#334155",
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=5, sticky="ns")

        resultAnalyst = tk.Frame(ip, bg="#cbd5e1", highlightbackground="#94a3b8", highlightthickness=1)
        resultAnalyst.pack(fill=tk.X, pady=(12, 8))
        resultAnalyst.grid_columnconfigure(0, weight=0, minsize=200)
        resultAnalyst.grid_columnconfigure(1, weight=1)

        resultTable = [
            ("class", "Lớp:"),
            ("network", "NetID:"),
            ("smask", "Subnetmask:"),
            ("ipRange", "Dải IP:"),
            ("broadcast", "Broadcast:"),
            ("hosts", "Số host khả dụng:"),
            ("wildcard", "Wildcard Mask:")
        ]

        for idx, (k, title) in enumerate(resultTable):
            row_bg = "#f1f5f9" if idx % 2 == 0 else "#ffffff"
            top_pad = 0 if idx == 0 else 1

            tk.Label(
                resultAnalyst,
                text=title,
                font=("Times New Roman", 12, "bold"),
                bg=row_bg,
                anchor="w",
                padx=14,
                pady=6,
            ).grid(row=idx, column=0, sticky="nsew", pady=(top_pad, 0))

            var = tk.StringVar(value="-")
            tk.Label(
                resultAnalyst,
                textvariable=var,
                font=("Times New Roman", 12),
                bg=row_bg,
                anchor="w",
                padx=16,
                pady=6,
            ).grid(row=idx, column=1, sticky="nsew", padx=(1, 0), pady=(top_pad, 0))

        export = tk.Frame(ip, bg="#ffffff")
        export.pack(fill=tk.X, pady=(4, 0))
        tk.Button(
            export,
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
        """Lấy dữ liệu IP/prefix hoặc CIDR từ giao diện."""
        pass

    def calculate(self):
        """Gọi module tính IP/CIDR và hiển thị kết quả."""
        pass

    def clear(self):
        """Xóa dữ liệu nhập và kết quả."""
        pass
