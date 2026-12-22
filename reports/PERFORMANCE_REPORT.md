# Performance Report

**Project:** Samsung Supply Chain & Logistics Analytics (Power BI)  
**Date:** 2026-12-22

---

## 1. Measured Python Audit & Verification Benchmarks

All measurements below were recorded directly in the workspace environment (`Python 3.12.10`, Windows) with zero external dependencies:

| Workload | Scope | Measured Time |
|:--|:--|--:|
| `scripts/analyze_supply_chain.py` (CSV ingestion) | 10 CSV files, `24,617` rows (`1.81 MB` total) | **`0.0998 s`** |
| `scripts/analyze_supply_chain.py` (End-to-end audit + KPIs) | 18 FK checks, all 5 domain KPIs, aggregations | **`0.1716 s`** |
| `tests/test_data_and_kpis.py` (Full 10-test suite) | Schema, PKs, FKs, 8,500 accounting checks, PBIX ZIP/JSON parse, link checks | **`~0.50 s`** |

### Why It Is Fast
- Uses Python standard-library `csv.DictReader` + O(1) `set` / `dict` lookups for all foreign-key and dimension joins instead of quadratic scans.
- Avoids heavy third-party import overhead (`pandas`/`numpy` cold-start alone typically exceeds `0.5s`–`1.2s`).

---

## 2. Power BI Model & Report Performance Assessment

### File Size & Storage Footprint
- `dashboard/Samsung.pbix`: **`1.51 MB`** (`DataModel` = `1.16 MB`, `Report/Layout` = `802 KB`, 6 embedded static images = `303 KB`).
- Total source CSV footprint: **`1.81 MB`** across 10 files (`24,617` rows).

### Power BI Optimization Observations & Recommendations
1. **Visual Count on `Overview` Page (`55` visual containers):**
   - `Report/Layout` inspection revealed **55 visual containers** on the `Overview` page (largely from individual card shapes, images, arrows, and text boxes). While lightweight at `24.6K` rows, consolidating decorative shapes and replacing separate textboxes + shapes with native Power BI **New Card visual** callouts reduces DOM/query overhead significantly.
2. **Avoid Row-by-Row Iterators Where Column Sums Suffice:**
   - All core sales and procurement measures in `dax/corrected_measures.dax` use vectorized `SUM()` and `DIVIDE()` rather than unnecessary `SUMX()`, reserving `SUMX()` strictly for `Estimated Inventory Value` (where `stock_level * RELATED(dim_product[unit_cost])` requires row context across `1,152` rows).
3. **Eliminate Unused Columns & Auto Date/Time:**
   - Disable Power BI **Auto Date/Time** (since a dedicated `dim_date` table with 731 rows already exists) to prevent hidden internal date tables from bloating VertiPaq memory.
4. **Power BI Desktop Profiling Limitation:**
   - Because Power BI Desktop is not installed in this environment, live DAX Studio / Performance Analyzer millisecond timings inside VertiPaq could not be executed and are not fabricated.
