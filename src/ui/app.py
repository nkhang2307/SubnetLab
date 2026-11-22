"""Cửa sổ chính, menu và kết quả hiện tại.

Phụ trách: TV3. Đã kết nối dữ liệu và xử lý giao diện.
"""
import tkinter as tk
from tkinter import messagebox

from src.ui.export_view import ExportView
from src.ui.help_view import HelpView
from src.ui.ip_view import IPView
from src.ui.subnet_view import SubnetView
from src.ui.vlsm_view import VLSMView

class SubnetLabApp(tk.Tk):
    """Cửa sổ chính, menu và kết quả hiện tại."""
    WidthApp = 1330
    HeightApp = 730

    def __init__(self):
        """Nhận cửa sổ Tkinter chính và thiết lập ứng dụng."""
        super().__init__()

        self.withdraw()
        self.title("SubnetLab - Nhóm 5")
        self.configure(bg="#ffffff")
        self.update_idletasks()
        self.geometry(f"{self.WidthApp}x{self.HeightApp}+{(self.winfo_screenwidth() - self.WidthApp) // 2}+{(self.winfo_screenheight() - self.HeightApp) // 2}")
      
        self.views = {}
        self.nav_buttons = {}
        self.view_name = None
        self.current_results = []
        self.current_requested_hosts = None
        self.current_source = None

        self.build_layout()
        self.build_menu()

        self.show_view("IP")
        self.deiconify()

    def build_menu(self):
        """Tạo menu điều hướng."""
        menu_items = [
            ("IP", "Phân Tích IP/CIDR"),
            ("SUBNET", "Chia Subnet (FLSM)"),
            ("VLSM", "Chia Subnet (VLSM)"),
            ("EXPORT", "Xuất Kết Quả"),
            ("HELP", "Hướng Dẫn"),
        ]

        navbar = tk.Frame(self.menu, bg="#f5f5f5")
        navbar.pack(fill=tk.X, padx=10)

        for key, text in menu_items:
            btn = tk.Button(
                navbar,
                text=text,
                font=("Times New Roman", 12),
                fg="#334155",
                bg="#f5f5f5",
                activebackground="#e2e8f0",
                activeforeground="#0f172a",
                relief="flat",
                bd=0,
                anchor="w",
                padx=12,
                pady=8,
                cursor="hand2",
                command=lambda k=key: self.show_view(k),
            )
            btn.pack(fill=tk.X, pady=2)
            self.nav_buttons[key] = btn

    def build_layout(self):
        """Tạo bố cục cửa sổ chính."""
        self.sidebar = tk.Frame(self, bg="#f5f5f5", width=270)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)

        vertical_line = tk.Frame(self, bg="#cbd5e1", width=1)
        vertical_line.pack(side=tk.LEFT, fill=tk.Y)

        sidebar_title = tk.Frame(self.sidebar, bg="#f5f5f5", height=48)
        sidebar_title.pack(fill=tk.X, padx=16, pady=(16, 14))
        canvas = tk.Canvas(sidebar_title, width=24, height=24, bg="#f5f5f5", highlightthickness=0)
        canvas.pack(side=tk.LEFT, padx=(0, 8))
        set_title = tk.Label(
            sidebar_title,
            text="SubnetLab",
            font=("Times New Roman", 14, "bold"),
            fg="#0f172a",
            bg="#f5f5f5",
        )
        set_title.pack(side=tk.LEFT)

        self.menu = tk.Frame(self.sidebar, bg="#f5f5f5")
        self.menu.pack(fill=tk.X)

        self.content = tk.Frame(self, bg="#ffffff")
        self.content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.views["IP"] = IPView(self.content, self)
        self.views["SUBNET"] = SubnetView(self.content, self)
        self.views["VLSM"] = VLSMView(self.content, self)
        self.views["EXPORT"] = ExportView(self.content, self)
        self.views["HELP"] = HelpView(self.content, self)

    def show_view(self, view_name):
        """Chuyển màn hình theo tên."""
        for v in self.views.values():
            v.pack_forget()

        showView = self.views[view_name]
        showView.pack(fill=tk.BOTH, expand=True)
        self.view_name = view_name
        if view_name == "EXPORT":
            showView.refresh_results()

        for k, btn in self.nav_buttons.items():
            if k == view_name:
                btn.config(
                    bg="#0066cc",
                    fg="#ffffff",
                    activebackground="#0052a3",
                    activeforeground="#ffffff",
                    font=("Times New Roman", 12, "bold"),
                )
            else:
                btn.config(
                    bg="#f5f5f5",
                    fg="#334155",
                    activebackground="#e2e8f0",
                    activeforeground="#0f172a",
                    font=("Times New Roman", 12),
                )

    def set_current_results(self, results, requested_hosts=None, source=None):
        """Lưu bộ dữ liệu hiện tại để hiển thị và xuất file."""
        self.current_results = list(results)
        self.current_requested_hosts = requested_hosts
        self.current_source = source
        if "EXPORT" in self.views:
            self.views["EXPORT"].refresh_results()

    def clear_current_results(self, source):
        if self.current_source is source:
            self.set_current_results([])

    def show_error(self, message):
        """Hiển thị thông báo lỗi."""
        messagebox.showerror("SubnetLab - Lỗi", str(message), parent=self)

    def run(self):
        """Chạy vòng lặp giao diện."""
        self.mainloop()
