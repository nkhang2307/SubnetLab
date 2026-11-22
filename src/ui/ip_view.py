"""Màn hình phân tích IPv4/CIDR.

Phụ trách: TV3. Giao diện đã kết nối với các module xử lý.
"""
import tkinter as tk

from src.core.cidr import analyze_cidr, mask_to_prefix, parse_cidr
from src.core.ip_calculator import get_address_class
from src.core.validators import validate_ipv4, validate_prefix, validate_subnet_mask

class IPView(tk.Frame):
    """Màn hình phân tích IPv4/CIDR."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.results = []
        self.ip_var = tk.StringVar(self)
        self.mask_var = tk.StringVar(self)
        self.result_vars = {}
        self.build_widgets()
        for var in (self.ip_var, self.mask_var):
            var.trace_add("write", self.invalidate_results)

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
        tk.Label(ipAnalyst, text="IPv4 hoặc CIDR:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=0, sticky="w")
        tk.Entry(ipAnalyst, textvariable=self.ip_var, font=("Times New Roman", 12), width=22, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(15, 14))
        tk.Label(ipAnalyst, text="Mask / prefix:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w")
        tk.Entry(ipAnalyst, textvariable=self.mask_var, font=("Times New Roman", 12), width=16, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(15, 12))
        tk.Button(
            ipAnalyst,
            text="phân tích",
            command=self.calculate,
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
            command=self.clear,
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

            var = tk.StringVar(self, value="-")
            self.result_vars[k] = var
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
            command=self.export_results,
        ).pack(side=tk.RIGHT)

    def get_input(self):
        """Lấy dữ liệu IP/prefix hoặc CIDR từ giao diện."""
        text = self.ip_var.get().strip()
        mask = self.mask_var.get().strip()
        if "/" in text:
            address, prefix = parse_cidr(text)
        else:
            address = validate_ipv4(text)
            if not mask:
                raise ValueError("Nhập subnet mask hoặc prefix (ví dụ 24).")
            prefix = None
        if mask:
            entered_prefix = mask_to_prefix(validate_subnet_mask(mask)) if "." in mask else validate_prefix(mask.removeprefix("/"))
            if prefix is not None and prefix != entered_prefix:
                raise ValueError("Prefix trong CIDR không khớp với mask/prefix đã nhập.")
            prefix = entered_prefix
        return str(address), prefix

    def calculate(self):
        """Gọi module tính IP/CIDR và hiển thị kết quả."""
        try:
            address, prefix = self.get_input()
            result = analyze_cidr(f"{address}/{prefix}", name=address)
        except ValueError as error:
            self.invalidate_results()
            self.app.show_error(error)
            return
        self.results = [result]
        values = {"class": get_address_class(address), "network": f"{result.network}/{result.prefix}",
                  "smask": result.mask, "ipRange": f"{result.first_ip} - {result.last_ip}",
                  "broadcast": result.broadcast, "hosts": result.usable_hosts, "wildcard": result.wildcard}
        for key, value in values.items():
            self.result_vars[key].set(value)
        self.app.set_current_results(self.results, source=self)

    def clear(self):
        """Xóa dữ liệu nhập và kết quả."""
        self.ip_var.set("")
        self.mask_var.set("")
        self.invalidate_results()

    def invalidate_results(self, *_):
        self.results = []
        for var in self.result_vars.values():
            var.set("-")
        self.app.clear_current_results(self)

    def export_results(self):
        if not self.results:
            self.app.show_error("Hãy tính kết quả trước khi xuất file.")
            return
        self.app.set_current_results(self.results, source=self)
        self.app.show_view("EXPORT")
