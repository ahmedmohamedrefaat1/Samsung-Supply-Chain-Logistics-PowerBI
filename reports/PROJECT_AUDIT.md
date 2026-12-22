# Comprehensive Technical & Business Intelligence Audit

**Project:** Samsung Supply Chain & Logistics Analytics (Power BI)  
**Audit Date:** 2026-12-22  
**Scope:** All 10 source CSV tables (`data/`), Power BI binary (`dashboard/Samsung.pbix`), 7 visual screenshots (`screenshots/`), `README.md`, and `Samsung_Supply_Chain_Analytics_Presentation.pptx`.

---

## 1. Verified Project Inventory (Baseline State)

| Component | Baseline Findings |
|:--|:--|
| `dashboard/Samsung.pbix` (`1.51 MB`) | 6 report pages (`Home`, `Overview`, `Supplier`, `Inventory`, `Shipment`, `Customer`), VertiPaq `DataModel`, `MeasuresTable`, `Cost_Qty_Supplier` field parameter |
| `data/*.csv` (`10` files, `24,617` rows) | 5 dimensions (`765` rows) + 5 facts (`23,852` rows), spanning `2023-01-01` to `2024-12-31` |
| `screenshots/*.png` (`7` files) | Real captures of all 6 report pages + Model View |
| `README.md` (`8.9 KB`) | Well-structured narrative, but referenced **3 non-existent files** in `docs/` and lacked author attribution, setup/test automation, and `.pptx` reference |
| `Samsung_Supply_Chain_Analytics_Presentation.pptx` (`6.3 MB`) | 13-slide executive case study deck; **Slide 13 contained personal phone number + outdated LinkedIn URL** |
| Engineering / QA Layer | Missing `.gitignore`, `LICENSE`, version-controlled DAX/M scripts, and automated tests |

---

## 2. Data Quality & Data Modeling Findings

### Critical Finding D-01: Referential Integrity Failures in `fact_shipment.csv`
- **`fact_shipment.product_id`** spans `1..36`, while `dim_product.product_id` spans `1..16` → **`4,142 / 7,500` (`55.23%`) orphan keys**.
- **`fact_shipment.facility_id`** spans `10..16`, while `dim_facility.facility_id` spans `1..6` → **`7,500 / 7,500` (`100.00%`) orphan keys**.
- **`fact_shipment.customer_id`** spans `1..17`, while `dim_customer.customer_id` spans `1..5` → **`5,295 / 7,500` (`70.60%`) orphan keys**.
- **Impact:** Cross-filtering `fact_shipment` via `dim_facility`, `dim_product`, or `dim_customer` in Power BI silently drops 55%–100% of shipment rows or maps them to `(Blank)`.
- **Positive Controls:** All 15 other foreign-key paths (`fact_sales`, `fact_procurement`, `fact_production`, `fact_inventory`, and both `fact_shipment` date keys) pass **100% with 0 orphans**. All 10 primary keys have **0 duplicates**, and all `8,500` `fact_sales` rows pass exact accounting identities (`gross - discount = net`, `net - cost = profit`).

### Medium Finding D-02: Non-Unique `product_name` in `dim_product.csv`
- `product_id = 1` (`SM-S928UZKAXAA`, 512GB) and `product_id = 2` (`SM-S928UZAAXAA`, 256GB) both share `product_name = "Galaxy S24 Ultra"`. Grouping charts by `product_name` silently merges two distinct SKUs.

### Medium Finding D-03: `MeasuresTable` Warning in Model View
- `screenshots/data-model.png` shows a red/amber warning icon (`⚠`) on `MeasuresTable`, indicating a broken or unresolved DAX column/measure inside the `.pbix` semantic model.

---

## 3. DAX & KPI Accuracy Findings

| ID | Severity | Page / Measure | Observed in PBIX | Audited Root Cause & Fix |
|:--|:--|:--|:--|:--|
| **K-01** | High | Inventory · `Defect_Rate` | Displays `4.3K`, `3.4K`, `2.9K` | Sums `defective_units` instead of computing a rate. True weighted defect rate = **`0.63%`** (`24,102 / 3,830,447`). |
| **K-02** | High | Supplier · `Avg_Unit_Cost` | Displays `880.71` | Averages static `dim_product[unit_cost]` (`880.71`) instead of `fact_procurement` (weighted = **`604.67`**, unweighted = **`645.77`**). |
| **K-03** | High | Overview · `Total_Delivered_Quantity` | Displays `187K` | Measures `SUM(fact_sales[quantity_sold])` (`187,130`) instead of delivered shipment units (**`2,148,375`**). |
| **K-04** | High | Inventory · `Turnover Rate` | Displays `1.35K` | Divides 2-year `SUM(quantity_sold)` (`187,130`) by single-row `AVERAGE(stock_level)` (`138.80`). |
| **K-05** | Medium | Inventory · `Inventory value` | Displays `160K` | Shows unit count (`159,896` units) under a monetary label. |
| **K-06** | Medium | Overview & Customer · `Perfect Order` | Displays `75.29%` | Equates snapshot `status = "Delivered"` share with an on-time-in-full (OTIF) SLA. |

---

## 4. UI / UX & Visual Design Audit (from PBIX Layout & Screenshots)

| ID | Page | Visual Defect | Evidence |
|:--|:--|:--|:--|
| **U-01** | Supplier | Duplicate chart | Two identical `clusteredBarChart` visuals side by side both plotting `AVG_lead_Time` by `supplier_name` |
| **U-02** | Shipment | Copy-paste titles | Four distinct visuals (clustered column, pie, carrier bar, delay-reason bar) are all titled `"Total_Delay Shipments"` |
| **U-03** | Inventory | Spelling typo | Chart titled `"Reorder_Point and Saftey Stock by product_name"` (`Saftey` → `Safety`); underlying query also plots `Inventory_Quantity` |
| **U-04** | Customer | Unformatted decimals & misuse of donut | `"Discount % by channel_type"` displays raw floats (`0.05412220... (34.07%)`) and uses a part-to-whole donut chart for averages |
| **U-05** | Customer | Stacked bar double-count | `"Total revenue by platform"` stacks `Profit` on top of `Total revenue` (~47M total bar instead of 37M) |
| **U-06** | Overview | Clipped donuts & overlay artifact | Right-hand donut rings are cropped; floating `...` menu icon and truncated `"Manufacturer Informat..."` appear |
| **U-07** | All pages | Raw snake_case labels & screenshot cropping | Field names (`Total_Unit_Cost`, `AVG_lead_Time`, `Total_Shipment`) used as display labels; Power BI Desktop ribbon clipped at top of Inventory/Shipment screenshots; floating `"Customer"` tab tooltip in Customer screenshot |

---

## 5. Documentation & Repository Hygiene Findings

- **Broken Links (Fixed):** Baseline `README.md` linked to `docs/business-insights.md`, `docs/data-dictionary.md`, and `docs/model-and-kpis.md`, none of which existed.
- **Missing Standard Files (Fixed):** No `.gitignore`, `LICENSE`, DAX/M source files, or automated tests.
- **Privacy Finding (Flagged):** Slide 13 of `Samsung_Supply_Chain_Analytics_Presentation.pptx` exposes a personal phone/WhatsApp number and an older LinkedIn slug.
