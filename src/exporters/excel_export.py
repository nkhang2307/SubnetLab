"""Xuất bộ kết quả dùng chung ra Excel.

Phụ trách: TV4. Đây là code khung, chưa triển khai.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

def build_excel_headers():
    """Xác định tiêu đề cột của bảng xuất."""
    return [
        "Tên mạng",
        "Prefix",
        "Subnet Mask",
        "Network",
        "Broadcast",
        "IP đầu",
        "IP cuối",
        "Host khả dụng",
        "Wildcard"
    ]


def format_worksheet(worksheet):
    """Định dạng tiêu đề, chiều rộng cột và dữ liệu."""
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="4F81BD"
    )

    for cell in worksheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    widths = [20, 10, 18, 18, 18, 18, 18, 15, 15]

    for column, width in zip(worksheet.columns, widths):
        worksheet.column_dimensions[column[0].column_letter].width = width


def export_excel(results, output_path, requested_hosts=None):
    """Xuất danh sách SubnetResult ra file .xlsx bằng openpyxl."""
    wb = Workbook()
    ws = wb.active

    ws.title = "Subnet Results"

    headers = build_excel_headers()
    if requested_hosts is not None:
        headers.insert(1, "Host yêu cầu")
    ws.append(headers)

    for index, result in enumerate(results):
        row = [
            result.name,
            result.prefix,
            result.mask,
            result.network,
            result.broadcast,
            result.first_ip,
            result.last_ip,
            result.usable_hosts,
            result.wildcard
        ]
        if requested_hosts is not None:
            row.insert(1, requested_hosts[index])
        ws.append(row)

    format_worksheet(ws)
    for column in ws.columns:
        ws.column_dimensions[column[0].column_letter].width = max(
            12, min(40, max(len(str(cell.value or "")) for cell in column) + 2)
        )
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(output_path)

#Dữ liệu mẫu chạy thử
class FakeSubnetResult:
    def __init__(
            self,
            name,
            prefix,
            mask,
            network,
            broadcast,
            first_ip,
            last_ip,
            usable_hosts,
            wildcard=""
        ):
            self.name = name
            self.prefix = prefix
            self.mask = mask
            self.network = network
            self.broadcast = broadcast
            self.first_ip = first_ip
            self.last_ip = last_ip
            self.usable_hosts = usable_hosts
            self.wildcard = wildcard

if __name__ == "__main__":
        results = [
            FakeSubnetResult(
            "Kinh doanh",
            "/25",
            "255.255.255.128",
            "192.168.1.0",
            "192.168.1.127",
            "192.168.1.1",
            "192.168.1.126",
            126
        ),

            FakeSubnetResult(
            "Ky thuat",
            "/26",
            "255.255.255.192",
            "192.168.1.128",
            "192.168.1.191",
            "192.168.1.129",
            "192.168.1.190",
            62
        )
    ]

        output_dir = Path(__file__).resolve().parents[2] / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        export_excel(results, output_dir / "ketqua.xlsx")
        print("Xuất excel thành công")
