"""Điểm khởi chạy ứng dụng SubnetLab.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""
import sys
from src.ui.app import SubnetLabApp

def WinHighDPI():
    if sys.platform.startswith("win"):
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

def main():
    """Khởi tạo cửa sổ chính và chạy vòng lặp giao diện."""
    WinHighDPI()
    app = SubnetLabApp()
    app.mainloop()
    pass


if __name__ == "__main__":
    main()
