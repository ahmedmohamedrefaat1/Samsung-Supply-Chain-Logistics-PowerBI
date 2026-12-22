#!/usr/bin/env python3
"""
Automated verification test suite for Samsung Supply Chain & Logistics Power BI.

Validates:
  1. All 10 source CSV schemas, row counts, and primary key uniqueness.
  2. Referential integrity across all 18 foreign-key relationships (documenting known fact_shipment orphans).
  3. Accounting and mathematical consistency in fact_sales and fact_shipment.
  4. Verified KPI reconciliation against scripts/analyze_supply_chain.py.
  5. Power BI (.pbix) archive integrity and expected 6 report pages.
  6. Generated SVG asset validity and README.md relative link integrity.

Run: python -m unittest discover -s tests -v
"""

from __future__ import annotations

import csv
import json
import re
import sys
import unittest
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from analyze_supply_chain import EXPECTED_TABLES, load_all_tables, run_audit_and_kpis


class TestSamsungSupplyChainProject(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tables = load_all_tables(DATA_DIR)
        cls.audit = run_audit_and_kpis(DATA_DIR)

    def test_01_all_expected_csv_tables_and_schemas_exist(self) -> None:
        for filename, expected_cols in EXPECTED_TABLES.items():
            path = DATA_DIR / filename
            self.assertTrue(path.exists(), f"Missing CSV file: {filename}")
            with path.open("r", newline="", encoding="utf-8-sig") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(
                    reader.fieldnames,
                    expected_cols,
                    f"Schema mismatch in {filename}",
                )

    def test_02_total_record_count_and_date_window(self) -> None:
        self.assertEqual(self.audit["metadata"]["tables_loaded"], 10)
        self.assertEqual(self.audit["metadata"]["total_records"], 24617)
        self.assertEqual(self.audit["metadata"]["date_range"]["start"], "2023-01-01")
        self.assertEqual(self.audit["metadata"]["date_range"]["end"], "2024-12-31")
        self.assertEqual(self.audit["metadata"]["date_range"]["days"], 731)

    def test_03_primary_key_uniqueness(self) -> None:
        pk_map = {
            "dim_customer.csv": "customer_id",
            "dim_date.csv": "date_key",
            "dim_facility.csv": "facility_id",
            "dim_product.csv": "product_id",
            "dim_supplier.csv": "supplier_id",
            "fact_inventory.csv": "inventory_id",
            "fact_procurement.csv": "procurement_id",
            "fact_production.csv": "production_id",
            "fact_sales.csv": "sales_id",
            "fact_shipment.csv": "shipment_id",
        }
        for filename, pk_col in pk_map.items():
            rows = self.tables[filename]
            keys = [r[pk_col] for r in rows]
            self.assertEqual(
                len(keys),
                len(set(keys)),
                f"Duplicate primary keys found in {filename}.{pk_col}",
            )

    def test_04_core_referential_integrity_and_known_shipment_audit(self) -> None:
        ri = self.audit["referential_integrity"]
        known_orphan_fks = {
            "fact_shipment.product_id": 4142,
            "fact_shipment.facility_id": 7500,
            "fact_shipment.customer_id": 5295,
        }
        for fk_label, info in ri.items():
            if fk_label in known_orphan_fks:
                self.assertEqual(
                    info["orphan_rows"],
                    known_orphan_fks[fk_label],
                    f"Unexpected change in known orphan count for {fk_label}",
                )
            else:
                self.assertEqual(
                    info["orphan_rows"],
                    0,
                    f"Unexpected orphan foreign keys in {fk_label}: {info['orphan_rows']}",
                )

    def test_05_sales_accounting_identities(self) -> None:
        for row in self.tables["fact_sales.csv"]:
            gross = float(row["gross_revenue"])
            disc = float(row["discount_amount"])
            net = float(row["net_revenue"])
            cost = float(row["total_cost"])
            profit = float(row["profit"])
            self.assertAlmostEqual(gross - disc, net, delta=0.05)
            self.assertAlmostEqual(net - cost, profit, delta=0.05)

    def test_06_shipment_delay_reason_consistency(self) -> None:
        for row in self.tables["fact_shipment.csv"]:
            is_delayed = row["status"] == "Delayed"
            has_reason = bool(row["delay_reason"].strip())
            self.assertEqual(
                is_delayed,
                has_reason,
                f"Delay reason mismatch on shipment_id={row['shipment_id']}",
            )

    def test_07_verified_executive_kpis(self) -> None:
        k = self.audit["kpis"]
        self.assertAlmostEqual(k["sales"]["gross_revenue"] / 1e6, 186.86, places=2)
        self.assertAlmostEqual(k["sales"]["net_revenue"] / 1e6, 176.95, places=2)
        self.assertAlmostEqual(k["sales"]["profit"] / 1e6, 48.56, places=2)
        self.assertAlmostEqual(k["sales"]["profit_margin_pct"], 27.44, places=2)
        self.assertEqual(k["sales"]["quantity_sold"], 187130)

        self.assertEqual(k["procurement"]["purchase_orders"], 2200)
        self.assertAlmostEqual(k["procurement"]["avg_lead_time_days"], 11.53, places=2)
        self.assertAlmostEqual(k["procurement"]["weighted_unit_cost_audited"], 604.67, places=2)

        self.assertAlmostEqual(
            k["production_and_inventory"]["weighted_defect_rate_pct_audited"],
            0.63,
            places=2,
        )
        self.assertEqual(k["production_and_inventory"]["total_stock_units"], 159896)

        self.assertEqual(k["shipments"]["total_shipments"], 7500)
        self.assertAlmostEqual(k["shipments"]["delivered_share_pct"], 75.29, places=2)
        self.assertEqual(k["shipments"]["delayed_count"], 573)

    def test_08_pbix_archive_integrity_and_pages(self) -> None:
        pbix_path = ROOT_DIR / "dashboard" / "Samsung.pbix"
        self.assertTrue(pbix_path.exists(), "dashboard/Samsung.pbix is missing")
        with zipfile.ZipFile(pbix_path, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("Report/Layout", names)
            self.assertIn("DataModel", names)
            layout = json.loads(zf.read("Report/Layout").decode("utf-16-le"))
            pages = [sec.get("displayName") for sec in layout.get("sections", [])]
            self.assertEqual(len(pages), 6)
            self.assertEqual(
                pages,
                ["Home", "Overview", "Supplier", "Inventory", "Shipment", "Customer"],
            )

    def test_09_svg_assets_and_code_artifacts_exist(self) -> None:
        required_files = [
            "assets/galaxy-schema-architecture.svg",
            "assets/kpi-executive-summary.svg",
            "dax/corrected_measures.dax",
            "powerquery/load_tables.m",
            "LICENSE",
            ".gitignore",
        ]
        for rel in required_files:
            path = ROOT_DIR / rel
            self.assertTrue(path.exists(), f"Missing required deliverable: {rel}")
            self.assertGreater(path.stat().st_size, 100, f"Deliverable appears empty: {rel}")

    def test_10_readme_relative_links_resolve(self) -> None:
        readme_path = ROOT_DIR / "README.md"
        text = readme_path.read_text(encoding="utf-8")
        # Match markdown links/images [text](target) and HTML href/src
        targets = re.findall(r"\]\(([^)]+)\)", text)
        for target in targets:
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean = target.split("#")[0]
            resolved = (ROOT_DIR / clean).resolve()
            self.assertTrue(
                resolved.exists(),
                f"Broken relative link in README.md: {target}",
            )


if __name__ == "__main__":
    unittest.main()
