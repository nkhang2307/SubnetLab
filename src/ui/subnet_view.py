"""Màn hình chia subnet bằng nhau.

Phụ trách: TV3. Giao diện đã kết nối với các module xử lý.
"""
import tkinter as tk

from src.ui.result_table import ResultTable
from src.core.cidr import normalize_network
from src.core.subnetting import (split_by_subnet_count, split_by_host_count,
                                calculate_prefix_for_hosts, calculate_prefix_for_subnets)
from src.core.validators import validate_host_count, validate_subnet_count
from ipaddress import IPv4Network

class SubnetView(tk.Frame):
    """Màn hình chia subnet bằng nhau."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.results = []
        self.network_var = tk.StringVar(self)
        self.count_var = tk.StringVar(self)
        self.build_widgets()
        for var in (self.network_var, self.count_var, self.methodDefault):
            var.trace_add("write", self.invalidate_results)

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
        tk.Entry(subnetAnalyst, textvariable=self.network_var, font=("Times New Roman", 12), width=20, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(8, 16))
        tk.Label(subnetAnalyst, text="Số lượng:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w", padx=(8, 8))
        tk.Entry(subnetAnalyst, textvariable=self.count_var, font=("Times New Roman", 12), width=10, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(0, 12))
        tk.Button(
            subnetAnalyst,
            text="chia subnet",
            command=self.calculate,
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
            command=self.clear,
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

        self.result_table = ResultTable(subnet, height=11)
        self.result_table.pack(fill=tk.BOTH, expand=True, pady=(12, 0))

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
            command=self.export_results,
        ).pack(side=tk.RIGHT)  

    def get_input(self):
        """Lấy mạng gốc, số mạng hoặc số host mỗi mạng."""
        network = normalize_network(self.network_var.get().strip())
        validator = validate_subnet_count if self.methodDefault.get() == "subnets" else validate_host_count
        return network, validator(self.count_var.get())

    def calculate(self):
        """Gọi module chia subnet và cập nhật bảng."""
        try:
            network, count = self.get_input()
            base_prefix = IPv4Network(network).prefixlen
            if self.methodDefault.get() == "subnets":
                calculate_prefix_for_subnets(base_prefix, count)
                result_count = count
                split = split_by_subnet_count
            else:
                new_prefix = calculate_prefix_for_hosts(count)
                if new_prefix < base_prefix:
                    raise ValueError("Mạng gốc không đủ địa chỉ cho nhu cầu host.")
                result_count = 1 << (new_prefix - base_prefix)
                split = split_by_host_count
            if result_count > 4096:
                raise ValueError("Có quá nhiều subnet để hiển thị (tối đa 4096). Hãy chọn mạng gốc nhỏ hơn hoặc tăng số host.")
            results = split(network, count)
        except ValueError as error:
            self.invalidate_results()
            self.app.show_error(error)
            return
        self.results = results
        self.result_table.display_results(results)
        self.app.set_current_results(results, source=self)

    def clear(self):
        """Xóa dữ liệu nhập và kết quả."""
        self.network_var.set("")
        self.count_var.set("")
        self.methodDefault.set("subnets")
        self.invalidate_results()

    def invalidate_results(self, *_):
        self.results = []
        self.result_table.clear()
        self.app.clear_current_results(self)

    def export_results(self):
        if not self.results:
            self.app.show_error("Hãy tính kết quả trước khi xuất file.")
            return
        self.app.set_current_results(self.results, source=self)
        self.app.show_view("EXPORT")
