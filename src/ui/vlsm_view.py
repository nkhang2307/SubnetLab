"""Màn hình nhập nhu cầu phòng ban và chia VLSM.

Phụ trách: TV3. Giao diện đã kết nối với các module xử lý.
"""
import tkinter as tk
from tkinter import ttk
from ipaddress import IPv4Network
from src.core.cidr import normalize_network
from src.core.models import HostRequirement
from src.core.validators import validate_host_count, validate_lan_prefix
from src.core.vlsm import allocate_vlsm, sort_host_requirements
from src.ui.result_table import ResultTable

class VLSMView(tk.Frame):
    """Màn hình nhập nhu cầu phòng ban và chia VLSM."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.results = []
        self.requested_hosts = []
        self.requirements = []
        self.network_var = tk.StringVar(self)
        self.name_var = tk.StringVar(self)
        self.hosts_var = tk.StringVar(self)
        self.build_widgets()
        for var in (self.network_var, self.name_var, self.hosts_var):
            var.trace_add("write", self.invalidate_results)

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
        tk.Entry(vlsmSubnet, textvariable=self.network_var, font=("Times New Roman", 12), width=18, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2, padx=(6, 14))
        tk.Label(vlsmSubnet, text="Tên phòng ban:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=2, sticky="w")
        tk.Entry(vlsmSubnet, textvariable=self.name_var, font=("Times New Roman", 12), width=15, relief=tk.SOLID, bd=1).grid(row=0, column=3, sticky="ns", ipady=2, padx=(6, 10))
        tk.Label(vlsmSubnet, text="Số lượng host:", font=("Times New Roman", 12, "bold"), bg="#ffffff").grid(row=0, column=4, sticky="w")
        tk.Entry(vlsmSubnet, textvariable=self.hosts_var, font=("Times New Roman", 12), width=8, relief=tk.SOLID, bd=1).grid(row=0, column=5, sticky="ns", ipady=2, padx=(6, 8))
        tk.Button(
            vlsmSubnet,
            text="+ thêm phòng ban",
            command=self.add_requirement,
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=6, sticky="ns", padx=(0, 6))
        tk.Button(
            vlsmSubnet,
            text="chia subnet",
            command=self.calculate,
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
        ).grid(row=1, column=6, sticky="e", pady=(8, 0))

        requirements_frame = tk.Frame(vlsm, bg="#ffffff")
        requirements_frame.pack(fill=tk.X, pady=6)
        self.requirement_table = ttk.Treeview(requirements_frame, columns=("name", "hosts"), show="headings", height=3)
        self.requirement_table.heading("name", text="Phòng ban")
        self.requirement_table.heading("hosts", text="Số host yêu cầu")
        self.requirement_table.column("name", width=240)
        self.requirement_table.column("hosts", width=140)
        self.requirement_table.pack(side=tk.LEFT, fill=tk.X, expand=True)
        scroll = ttk.Scrollbar(requirements_frame, orient="vertical", command=self.requirement_table.yview)
        scroll.pack(side=tk.LEFT, fill=tk.Y)
        self.requirement_table.configure(yscrollcommand=scroll.set)
        tk.Button(requirements_frame, text="Xóa phòng ban đã chọn", command=self.remove_requirement).pack(side=tk.RIGHT, padx=8)
        tk.Button(vlsm, text="Xóa tất cả", command=self.clear).pack(anchor="e")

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

        self.result_table = ResultTable(vlsm, height=7)
        self.result_table.getTypeTableResults("vlsm")
        self.result_table.pack(fill=tk.BOTH, expand=True, pady=(12, 0))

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
            command=self.export_results,
        ).pack(side=tk.RIGHT)

    def add_requirement(self):
        """Thêm một nhu cầu phòng ban."""
        try:
            name = self.name_var.get().strip()
            if not name:
                raise ValueError("Nhập tên phòng ban.")
            if any(r.name.casefold() == name.casefold() for r in self.requirements):
                raise ValueError("Tên phòng ban đã tồn tại.")
            hosts = validate_host_count(self.hosts_var.get())
        except ValueError as error:
            self.app.show_error(error)
            return False
        self.requirements.append(HostRequirement(name, hosts))
        self.refresh_requirements()
        self.name_var.set("")
        self.hosts_var.set("")
        self.invalidate_results()
        return True

    def remove_requirement(self):
        """Xóa nhu cầu được chọn."""
        selection = self.requirement_table.selection()
        if not selection:
            self.app.show_error("Chọn phòng ban cần xóa trong danh sách nhu cầu.")
            return
        for index in sorted((int(i) for i in selection), reverse=True):
            del self.requirements[index]
        self.refresh_requirements()
        self.invalidate_results()

    def get_requirements(self):
        """Đọc danh sách nhu cầu thành các HostRequirement."""
        return list(self.requirements)

    def calculate(self):
        """Gọi cấp phát VLSM và hiển thị mạng đã cấp, mạng còn trống."""
        if self.name_var.get().strip() or self.hosts_var.get().strip():
            if not self.add_requirement():
                return
        try:
            network = IPv4Network(normalize_network(self.network_var.get().strip()))
            validate_lan_prefix(network.prefixlen)
            requirements = sort_host_requirements(self.get_requirements())
            result = allocate_vlsm(network, requirements)
        except ValueError as error:
            self.invalidate_results()
            self.app.show_error(error)
            return
        self.results = result.allocated_subnets
        self.requested_hosts = [r.hosts for r in requirements]
        self.result_table.display_results(self.results, self.requested_hosts)
        self.statusSubnet.set(", ".join(result.remaining_networks) or "Đã cấp phát hết mạng gốc")
        self.app.set_current_results(self.results, self.requested_hosts, source=self)

    def clear(self):
        """Xóa nhu cầu và kết quả."""
        self.network_var.set("")
        self.name_var.set("")
        self.hosts_var.set("")
        self.requirements.clear()
        self.refresh_requirements()
        self.invalidate_results()

    def refresh_requirements(self):
        rows = self.requirement_table.get_children()
        if rows:
            self.requirement_table.delete(*rows)
        for index, requirement in enumerate(self.requirements):
            self.requirement_table.insert("", "end", iid=str(index), values=(requirement.name, requirement.hosts))

    def invalidate_results(self, *_):
        self.results = []
        self.requested_hosts = []
        self.result_table.clear()
        self.statusSubnet.set("-")
        self.app.clear_current_results(self)

    def export_results(self):
        if not self.results:
            self.app.show_error("Hãy tính kết quả trước khi xuất file.")
            return
        self.app.set_current_results(self.results, self.requested_hosts, source=self)
        self.app.show_view("EXPORT")
