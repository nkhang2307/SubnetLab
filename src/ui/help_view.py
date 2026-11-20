"""Màn hình hướng dẫn sử dụng.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import tkinter as tk

class HelpView(tk.Frame):
    """Màn hình hướng dẫn sử dụng."""

    def __init__(self, parent, app):
        """Nhận vùng chứa màn hình hướng dẫn."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()
        pass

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
        pass

    def get_help_content(self):
        """Cung cấp hướng dẫn nhập, tính toán và xuất file."""
        pass