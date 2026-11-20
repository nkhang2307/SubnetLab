"""Kiểm thử hồi quy cho đầu vào VLSM và bộ xuất file."""

import os
from ipaddress import IPv4Network
from pathlib import Path
import tempfile
import unittest

from src.core.models import HostRequirement
from src.core.vlsm import allocate_vlsm, calculate_required_block_size


class TestVLSMValidation(unittest.TestCase):
    def test_invalid_hosts_raise_value_error_before_sorting(self):
        for hosts in (True, False, 1.5, None, 0, -1, "abc", "1.5"):
            with self.subTest(hosts=hosts):
                with self.assertRaises(ValueError):
                    calculate_required_block_size(hosts)
                with self.assertRaises(ValueError):
                    allocate_vlsm(
                        IPv4Network("192.168.1.0/24"),
                        [HostRequirement("A", 50), HostRequirement("B", hosts)],
                    )

    def test_text_hosts_sort_numerically_without_mutating_input(self):
        requirements = [HostRequirement("A", "20"), HostRequirement("B", "100")]
        result = allocate_vlsm(IPv4Network("192.168.1.0/24"), requirements)
        self.assertEqual([s.name for s in result.allocated_subnets], ["B", "A"])
        self.assertEqual([s.prefix for s in result.allocated_subnets], [25, 27])
        self.assertEqual(requirements[0].hosts, "20")

    def test_sample_allocation_and_remaining_network(self):
        result = allocate_vlsm(
            IPv4Network("192.168.1.0/24"),
            [HostRequirement("A", 100), HostRequirement("B", 50), HostRequirement("C", 20)],
        )
        self.assertEqual(
            [(s.network, s.prefix) for s in result.allocated_subnets],
            [("192.168.1.0", 25), ("192.168.1.128", 26), ("192.168.1.192", 27)],
        )
        self.assertEqual(result.remaining_networks, ["192.168.1.224/27"])


class TestExportRegression(unittest.TestCase):
    def test_export_from_another_working_directory(self):
        from openpyxl import load_workbook
        from src.core.cidr import analyze_cidr
        from src.exporters.excel_export import export_excel
        from src.exporters.pdf_export import export_pdf

        result = analyze_cidr("192.168.1.0/24", name="Phòng Kế toán")
        original_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                export_excel([result], Path("result.xlsx"))
                workbook = load_workbook("result.xlsx", read_only=True)
                try:
                    self.assertEqual(workbook.active["A2"].value, result.name)
                finally:
                    workbook.close()
                export_pdf([result], Path("result.pdf"))
                pdf = Path("result.pdf").read_bytes()
                self.assertTrue(pdf.startswith(b"%PDF-"))
                self.assertIn(b"/FontFile2", pdf)
            finally:
                os.chdir(original_cwd)


if __name__ == "__main__":
    unittest.main()
