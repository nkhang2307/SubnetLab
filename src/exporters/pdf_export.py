"""Xuất bộ kết quả dùng chung ra PDF có tiếng Việt.

Phụ trách: TV4. Đây là code khung, chưa triển khai.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet

DEFAULT_FONT_PATH = Path(__file__).resolve().parents[2] / "assets" / "fonts" / "DejaVuSans.ttf"

def register_vietnamese_font(font_path):
    """Đăng ký font TTF hỗ trợ tiếng Việt với ReportLab."""
    pdfmetrics.registerFont(
        TTFont(
            "DejaVuSans",
            str(font_path)
        )
    )


def build_pdf_table_data(results, requested_hosts=None):
    """Chuyển danh sách SubnetResult thành dữ liệu bảng PDF."""
    data = [[
       "Tên mạng",
       "Prefix",
       "Mask",
       "Network",
       "Broadcast",
       "IP đầu",
       "IP cuối",
       "Host khả dụng",
       "Wildcard",
   ]]

    if requested_hosts is not None:
        data[0].insert(1, "Host yêu cầu")
    for index, result in enumerate(results):
       row = [
           result.name,
           result.prefix,
           result.mask,
           result.network,
           result.broadcast,
           result.first_ip,
           result.last_ip,
           str(result.usable_hosts),
           result.wildcard,
       ]
       if requested_hosts is not None:
           row.insert(1, requested_hosts[index])
       data.append(row)

    return data


def export_pdf(results, output_path, font_path=DEFAULT_FONT_PATH, requested_hosts=None):
    """Xuất bảng PDF với font tiếng Việt."""
    register_vietnamese_font(font_path)

    doc = SimpleDocTemplate(str(output_path), pagesize=landscape(A4),
                            leftMargin=24, rightMargin=24, topMargin=30, bottomMargin=30)

    styles = getSampleStyleSheet()
    styles["Title"].fontName = "DejaVuSans"
    styles["BodyText"].fontName = "DejaVuSans"
    styles["BodyText"].fontSize = 7
    styles["BodyText"].leading = 10

    elements = []

    title = Paragraph("BÁO CÁO KẾT QUẢ SUBNET", styles["Title"])

    elements.append(title)
    elements.append(Spacer(1, 12))

    data = build_pdf_table_data(results, requested_hosts)
    data = [[Paragraph(escape(str(value)), styles["BodyText"]) for value in row] for row in data]

    widths = [100, 38, 85, 85, 85, 85, 85, 65, 85]
    if requested_hosts is not None:
        widths.insert(1, 65)
    widths = [width * doc.width / sum(widths) for width in widths]
    table = Table(data, colWidths=widths, repeatRows=1)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0),
         colors.lightblue),

        ('GRID', (0, 0), (-1, -1),
         1, colors.black),

        ('FONTNAME', (0, 0), (-1, -1), 'DejaVuSans'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
    ]))

    elements.append(table)

    doc.build(elements)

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
        ),

        FakeSubnetResult(
            "Ke toan",
            "/27",
            "255.255.255.224",
            "192.168.1.192",
            "192.168.1.223",
            "192.168.1.193",
            "192.168.1.222",
            30
        )
        ]

    output_dir = Path(__file__).resolve().parents[2] / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    export_pdf(results, output_dir / "ketqua.pdf")
    print("Xuat PDF thành công")
