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
    WinHighDPI()
    app = SubnetLabApp()
    app.run()


if __name__ == "__main__":
    main()
