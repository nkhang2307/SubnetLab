"""Màn hình chọn định dạng và vị trí xuất file.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import tkinter as tk

from src.ui.result_table import ResultTable

class ExportView(tk.Frame):
    """Màn hình chọn định dạng và vị trí xuất file."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.build_widgets()
        pass

    def build_widgets(self):
        """Tạo lựa chọn định dạng và nút xuất."""
        export = tk.Frame(self, bg="#ffffff", padx=20, pady=16)
        export.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            export,
            text="Xuất Kết Quả Thành Tệp Excel/PDF",
            font=("Times New Roman", 14, "bold"),
            bg="#ffffff",
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 12))

        cardUnity = tk.Frame(export, bg="#ffffff", bd=1, relief=tk.SOLID, padx=14, pady=12)
        cardUnity.pack(fill=tk.X)
        
        formatFile = tk.Frame(cardUnity, bg="#ffffff")
        formatFile.pack(fill=tk.X, pady=(0, 8))
        self.formatFile = tk.StringVar(value="xlsx")
        tk.Label(formatFile, text="Định dạng tệp:", font=("Times New Roman", 12, "bold"), bg="#ffffff", width=15, anchor="w").pack(side=tk.LEFT)
        for text, val in [
            ("Excel (.xlsx)", "xlsx"),
            ("PDF (.pdf)", "pdf")
        ] : tk.Radiobutton(
            formatFile,
            text=text,
            variable=self.formatFile,
            value=val,
            font=("Times New Roman", 12),
            bg="#ffffff",
            cursor="hand2",
            activebackground="#ffffff",
            selectcolor="#ffffff",
        ).pack(side=tk.LEFT, padx=(0, 14))
        fileName = tk.Frame(cardUnity, bg="#ffffff")
        fileName.pack(fill=tk.X, pady=(0, 8))
        tk.Label(fileName, text="Tên tệp:", font=("Times New Roman", 12, "bold"), bg="#ffffff", width=15, anchor="w").grid(row=0, column=0, sticky="w")
        tk.Entry(fileName, font=("Times New Roman", 12), width=36, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2)
        dirPath = tk.Frame(cardUnity, bg="#ffffff")
        dirPath.pack(fill=tk.X, pady=(0, 8))
        tk.Label(dirPath, text="Thư mục:", font=("Times New Roman", 12, "bold"), bg="#ffffff", width=15, anchor="w").grid(row=0, column=0, sticky="w")
        tk.Entry(dirPath, font=("Times New Roman", 12), width=42, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="nsew", ipady=2)
        tk.Button(
            dirPath,
            text="chọn thư mục",
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=2, sticky="ns", padx=(8, 0))

        ResultTable(export, height=9).pack(fill=tk.BOTH, expand=True, pady=(12, 0))

        satusData = tk.Frame(export, bg="#ffffff", pady=10)
        satusData.pack(fill=tk.X)
        self.satusData = tk.StringVar(value="Chưa có dữ liệu!")
        tk.Label(
            satusData,
            textvariable=self.satusData,
            font=("Times New Roman", 12, "bold"),
            fg="#ffa053",
            bg="#ffffff",
        ).pack(side=tk.LEFT)
        tk.Button(
            satusData,
            text="mở thư mục",
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).pack(side=tk.RIGHT)
        tk.Button(
            satusData,
            text="xuất Excel/PDF",
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
        ).pack(side=tk.RIGHT, padx=(0, 8))
        pass

    def choose_output_path(self, file_format):
        """Mở hộp thoại chọn đường dẫn xuất file."""
        pass

    def export_excel(self):
        """Chuyển bộ kết quả hiện tại cho hàm xuất Excel."""
        pass

    def export_pdf(self):
        """Chuyển bộ kết quả hiện tại cho hàm xuất PDF."""
        pass