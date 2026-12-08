"""Màn hình chọn định dạng và vị trí xuất file.

Phụ trách: TV3. Xuất bộ kết quả hiện tại qua các module của TV4.
"""
import os
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

from src.ui.result_table import ResultTable

class ExportView(tk.Frame):
    """Màn hình chọn định dạng và vị trí xuất file."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        super().__init__(parent, bg="#ffffff")
        self.app = app
        self.filename_var = tk.StringVar(self, value="ketqua")
        self.directory_var = tk.StringVar(self, value=str(Path.home() / "SubnetLab" / "output"))
        self.build_widgets()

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
        tk.Entry(fileName, textvariable=self.filename_var, font=("Times New Roman", 12), width=36, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="ns", ipady=2)
        dirPath = tk.Frame(cardUnity, bg="#ffffff")
        dirPath.pack(fill=tk.X, pady=(0, 8))
        tk.Label(dirPath, text="Thư mục lưu:", font=("Times New Roman", 12, "bold"), bg="#ffffff", width=15, anchor="w").grid(row=0, column=0, sticky="w")
        tk.Entry(dirPath, textvariable=self.directory_var, font=("Times New Roman", 12), width=42, relief=tk.SOLID, bd=1).grid(row=0, column=1, sticky="nsew", ipady=2)
        tk.Button(
            dirPath,
            text="chọn thư mục lưu…",
            command=self.choose_directory,
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).grid(row=0, column=2, sticky="ns", padx=(8, 0))

        self.result_table = ResultTable(export, height=9)
        self.result_table.pack(fill=tk.BOTH, expand=True, pady=(12, 0))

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
            command=self.open_directory,
            font=("Times New Roman", 12),
            bg="#e2e8f0",
            relief="flat",
            cursor="hand2",
        ).pack(side=tk.RIGHT)
        tk.Button(
            satusData,
            text="xuất Excel/PDF",
            command=self.export_selected,
            font=("Times New Roman", 12, "bold"),
            fg="#ffffff",
            bg="#0066cc",
            activebackground="#0052a3",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
        ).pack(side=tk.RIGHT, padx=(0, 8))

    def refresh_results(self):
        requested = self.app.current_requested_hosts
        self.result_table.getTypeTableResults("vlsm" if requested is not None else None)
        self.result_table.display_results(self.app.current_results, requested)
        count = len(self.app.current_results)
        self.satusData.set(f"Có {count} mạng sẵn sàng xuất" if count else "Chưa có dữ liệu!")

    def choose_directory(self):
        initial_directory = Path(self.directory_var.get().strip()).expanduser()
        while not initial_directory.is_dir() and initial_directory != initial_directory.parent:
            initial_directory = initial_directory.parent
        directory = filedialog.askdirectory(
            parent=self,
            title="Chọn thư mục lưu kết quả Excel/PDF",
            initialdir=str(initial_directory),
            mustexist=True,
        )
        if directory:
            self.directory_var.set(directory)
        return directory

    def choose_output_path(self, file_format):
        """Xác định đường dẫn từ tên tệp và thư mục người dùng chọn."""
        name = self.filename_var.get().strip()
        if not name or name in (".", "..") or any(c in name for c in '<>:"/\\|?*'):
            raise ValueError("Tên tệp không hợp lệ. Chỉ nhập tên, không kèm đường dẫn.")
        directory = self.directory_var.get().strip()
        if not directory:
            raise ValueError("Chọn thư mục lưu tệp.")
        path = Path(name)
        if path.suffix.lower() in (".xlsx", ".pdf"):
            name = path.stem
        return Path(directory).expanduser() / f"{name}.{file_format}"

    def export_selected(self):
        if self.formatFile.get() == "pdf":
            return self.export_pdf()
        return self.export_excel()

    def export_excel(self):
        """Xuất bộ kết quả hiện tại thành Excel."""
        return self.export_file("xlsx")

    def export_pdf(self):
        """Xuất bộ kết quả hiện tại thành PDF."""
        return self.export_file("pdf")

    def export_file(self, file_format):
        if not self.app.current_results:
            self.app.show_error("Chưa có dữ liệu. Hãy tính kết quả trước khi xuất file.")
            return
        try:
            if not self.directory_var.get().strip() and not self.choose_directory():
                return
            path = self.choose_output_path(file_format)
            if path.exists() and not messagebox.askyesno("Ghi đè tệp", f"Tệp {path.name} đã tồn tại. Ghi đè?", parent=self):
                return
            path.parent.mkdir(parents=True, exist_ok=True)
            if file_format == "xlsx":
                from src.exporters.excel_export import export_excel
                writer = export_excel
            else:
                from src.exporters.pdf_export import export_pdf
                writer = export_pdf
            writer(self.app.current_results, path, requested_hosts=self.app.current_requested_hosts)
        except ImportError:
            self.app.show_error("Thiếu thư viện xuất file. Chạy: python -m pip install -r requirements.txt")
            return
        except Exception as error:
            self.app.show_error(f"Không thể xuất file: {error}")
            return
        self.satusData.set(f"Đã xuất: {path.name}")
        messagebox.showinfo("Xuất thành công", f"Đã lưu kết quả tại:\n{path.resolve()}", parent=self)
        return path

    def open_directory(self):
        try:
            directory = Path(self.directory_var.get().strip()).expanduser()
            if not directory.is_dir():
                raise ValueError("Thư mục chưa tồn tại. Hãy xuất file hoặc chọn thư mục có sẵn.")
            os.startfile(str(directory.resolve()))
        except (OSError, ValueError) as error:
            self.app.show_error(error)
