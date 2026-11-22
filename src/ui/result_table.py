"""Bảng kết quả dùng chung.

Phụ trách: TV3. Đã kết nối dữ liệu và xử lý giao diện.
"""
import tkinter as tk
from tkinter import ttk
from src.core.ip_calculator import get_address_class

class ResultTable(tk.Frame):
    """Bảng kết quả dùng chung."""
    tableColumns = [
        ("stt", "STT", 70, "center"),
        ("class", "Lớp", 70, "center"),
        ("network", "NetID", 160, "center"),
        ("ip_range", "Dải IP", 200, "center"),
        ("subnet", "Subnetmask", 145, "center"),
        ("broadcast", "Broadcast", 145, "center"),
        ("usablehosts", "Số host khả dụng", 135, "center"),
        ("wildcardmask", "Wildcard Mask", 140, "center"),
    ]
    vlsmColumns = [
        ("name", "Phòng ban", 120, "center"),
        ("requested_hosts", "Số host yêu cầu", 145, "center"),
        ("hosts", "Số host cấp phát", 145, "center"),
        ("network", "NetID", 160, "center"),
        ("ip_range", "Dải IP", 200, "center"),
        ("subnet", "Subnetmask", 145, "center"),
        ("broadcast", "Broadcast", 145, "center"),
        ("wildcardmask", "Wildcard Mask", 140, "center"),
    ]

    def __init__(self, parent, columns=None, height=10):
        """Nhận vùng chứa của bảng."""
        super().__init__(parent, bg="#ffffff", bd=1, relief=tk.SOLID, highlightbackground="#cbd5e1")
        
        self.columns = columns

        self.table_wrapper = tk.Frame(self, bg="#ffffff")
        self.table_wrapper.pack(fill="both", expand=True)
        self.table_wrapper.rowconfigure(0, weight=1)
        self.table_wrapper.columnconfigure(0, weight=1)

        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")
        style.configure(
            "Subnet.Treeview",
            background="#ffffff",
            foreground="#1f2328",
            fieldbackground="#ffffff",
            rowheight=30,
            font=("Times New Roman", 12),
            borderwidth=0,
        )
        style.configure(
            "Subnet.Treeview.Heading",
            background="#4E4E4E",
            foreground="#ffffff",
            font=("Times New Roman", 12, "bold"),
            relief="solid",
            borderwidth=1,
            bordercolor="#737373",
            padding=(8, 6),
        )
        style.map(
            "Subnet.Treeview.Heading",
            background=[("active", "#5E5E5E")],
        )
        
        self.tree = ttk.Treeview(
            self.table_wrapper,
            show="headings",
            selectmode="browse",
            height=height,
            style="Subnet.Treeview",
        )

        self.v_scrollbar = ttk.Scrollbar(
            self.table_wrapper,
            orient="vertical",
            command=self.tree.yview,
        )
        self.h_scrollbar = ttk.Scrollbar(
            self.table_wrapper,
            orient="horizontal",
            command=self.tree.xview,
        )
        self.tree.configure(
            yscrollcommand=self.v_scrollbar.set,
            xscrollcommand=self.h_scrollbar.set,
        )

        self.tree.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.h_scrollbar.grid(row=1, column=0, sticky="ew")

        self.build_columns()

    def build_columns(self, columns=None):
        """Tạo các cột theo SubnetResult."""
        if columns is not None:
            self.columns = columns

        tcolumns = self.columns if self.columns else self.tableColumns
        self.tree["columns"] = [c[0] for c in tcolumns]
        for col_id, heading_text, width, anchor in tcolumns:
            self.tree.heading(col_id, text=heading_text, anchor="center")
            self.tree.column(
                col_id,
                width=width,
                minwidth=min(width, 70),
                anchor=anchor,
                stretch=True,
            )

    def getTypeTableResults(self, mode=None):
        if mode == "vlsm":
            self.build_columns(self.vlsmColumns)
        else:
            self.build_columns(self.tableColumns)

    def display_results(self, results, requested_hosts=None):
        """Đưa danh sách SubnetResult lên bảng."""
        self.clear()
        self.results = list(results)
        for index, result in enumerate(self.results):
            values = {
                "stt": index + 1,
                "class": get_address_class(result.network),
                "name": result.name,
                "requested_hosts": requested_hosts[index] if requested_hosts is not None else "-",
                "hosts": result.usable_hosts,
                "usablehosts": result.usable_hosts,
                "network": f"{result.network}/{result.prefix}",
                "ip_range": f"{result.first_ip} - {result.last_ip}",
                "subnet": result.mask,
                "broadcast": result.broadcast,
                "wildcardmask": result.wildcard,
            }
            self.tree.insert("", "end", iid=str(index), values=[values[c] for c in self.tree["columns"]])

    def get_selected_result(self):
        """Lấy kết quả đang được chọn."""
        selection = self.tree.selection()
        return self.results[int(selection[0])] if selection else None

    def clear(self):
        """Xóa các hàng trong bảng."""
        children = self.tree.get_children()
        if children:
            self.tree.delete(*children)
        self.results = []
