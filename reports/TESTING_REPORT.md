# Testing & Verification Report

**Project:** Samsung Supply Chain & Logistics Analytics (Power BI)  
**Test Suite:** `tests/test_data_and_kpis.py`  
**Analytics CLI:** `scripts/analyze_supply_chain.py`  
**Environment:** Python `3.12.10` (Windows, standard library only — zero external packages required)

---

## 1. Automated Test Suite Results

Command executed:

```powershell
python -m unittest discover -s tests -v
```

| # | Test Case | Target / Assertion | Result |
|--:|:--|:--|:--|
| 1 | `test_01_all_expected_csv_tables_and_schemas_exist` | All 10 CSVs exist with exact expected column headers | **PASS** |
| 2 | `test_02_total_record_count_and_date_window` | `24,617` total rows, `2023-01-01` to `2024-12-31` (`731` days) | **PASS** |
| 3 | `test_03_primary_key_uniqueness` | `0` duplicate primary keys across all 10 tables | **PASS** |
| 4 | `test_04_core_referential_integrity_and_known_shipment_audit` | `15/18` FK paths = `0` orphans; known `fact_shipment` orphan counts (`4,142`, `7,500`, `5,295`) tracked explicitly | **PASS** |
| 5 | `test_05_sales_accounting_identities` | `gross - discount = net` and `net - cost = profit` across all `8,500` sales rows | **PASS** |
| 6 | `test_06_shipment_delay_reason_consistency` | Every `Delayed` shipment (`573`) has a reason; every non-delayed (`6,927`) is empty | **PASS** |
| 7 | `test_07_verified_executive_kpis` | Reconciles Gross/Net Revenue, Profit, Margin, Lead Time, Weighted Unit Cost, Weighted Defect Rate, Stock, Shipments, Delivered %, Delays | **PASS** |
| 8 | `test_08_pbix_archive_integrity_and_pages` | Valid `.pbix` ZIP containing `DataModel`, `Report/Layout`, and all 6 expected pages | **PASS** |
| 9 | `test_09_svg_assets_and_code_artifacts_exist` | Verifies SVG assets, DAX, Power Query M, `LICENSE`, `.gitignore` exist and are non-empty | **PASS** |
| 10 | `test_10_readme_relative_links_resolve` | Every relative Markdown link and image path in `README.md` resolves to an existing file | **PASS** |

---

## 2. CLI Verification Results

- `python scripts/analyze_supply_chain.py`: **PASS** (exit code `0`, runtime `0.1716s`).
- `python scripts/generate_diagrams.py`: **PASS** (exit code `0`, generated both SVG files cleanly).

---

## 3. Testing Limitations (External Dependencies)

- **Power BI Desktop Interactive Refresh & DAX Runtime Testing:** `PBIDesktop.exe` is not installed in this environment. Consequently, pasting `dax/corrected_measures.dax` and `powerquery/load_tables.m` into `dashboard/Samsung.pbix` and visually re-verifying slicers inside Power BI Desktop could not be executed here and must be run on a workstation with Power BI Desktop installed.
