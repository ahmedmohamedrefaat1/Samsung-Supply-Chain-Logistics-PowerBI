# Data Model & KPI Guide

This guide documents the **Galaxy Schema (Fact Constellation)** inside [`dashboard/Samsung.pbix`](../dashboard/Samsung.pbix), reconciles every displayed Power BI KPI against the source CSV tables, and maps audited DAX corrections available in [`dax/corrected_measures.dax`](../dax/corrected_measures.dax).

![Galaxy Schema Architecture](../assets/galaxy-schema-architecture.svg)

---

## 1. Galaxy Schema Design

Rather than flattening five operational domains into a single wide table, the model implements a **fact constellation**:

- **5 Conformed Dimensions:** `dim_date`, `dim_product`, `dim_facility`, `dim_supplier`, `dim_customer`
- **5 Fact Tables:** `fact_procurement`, `fact_production`, `fact_inventory`, `fact_shipment`, `fact_sales`
- **2 Supporting Semantic Tables:**
  - `MeasuresTable`: Dedicated calculation table centralizing DAX KPIs.
  - `Cost_Qty_Supplier`: Field parameter table enabling dynamic toggling between `Unit_Cost` and `Order Quantity` on the Supplier page.

### Relationship Matrix (`1 : *` Single-Direction)

| Dimension | Connected Fact Tables | Join Column(s) | Referential Integrity Status |
|:--|:--|:--|:--|
| `dim_date` | All 5 fact tables | `date_key`, `order_date_key`, `ship_date_key`, `delivery_date_key` | 100% valid across all 7 date foreign keys |
| `dim_product` | All 5 fact tables | `product_id` | 100% valid for 4 facts; **55.23% orphans in `fact_shipment`** |
| `dim_facility` | `fact_inventory`, `fact_production`, `fact_shipment` | `facility_id` | 100% valid for Inventory & Production; **100% orphans in `fact_shipment`** |
| `dim_supplier` | `fact_procurement` | `supplier_id` | 100% valid |
| `dim_customer` | `fact_sales`, `fact_shipment` | `customer_id` | 100% valid for Sales; **70.60% orphans in `fact_shipment`** |

> **Modeling Note:** Because `fact_procurement` and `fact_shipment` each have two date columns (`order_date_key`/`delivery_date_key` and `ship_date_key`/`delivery_date_key`), Power BI keeps one active relationship to `dim_date` and one inactive relationship (activatable via `USERELATIONSHIP()`).

---

## 2. KPI Reconciliation: Power BI Report vs. Audited Source Calculations

Every KPI displayed in `dashboard/Samsung.pbix` was independently verified against `data/*.csv` using [`scripts/analyze_supply_chain.py`](../scripts/analyze_supply_chain.py).

### Verified KPIs (Exact Match)

| Domain | KPI | PBIX Value | Audited CSV Value | Status |
|:--|:--|--:|--:|:--|
| Sales | Gross Revenue | `186.86M` | `186,861,918.70` | Verified |
| Sales | Net Revenue | `176.95M` | `176,946,645.88` | Verified |
| Sales | Discount Amount | `9.92M` | `9,915,272.82` | Verified |
| Sales | Profit | `48.56M` | `48,559,549.18` | Verified |
| Sales | Profit Margin % | `27.44%` | `27.44%` | Verified |
| Procurement | Total Procurement Cost | `78.13M` | `78,134,904.60` | Verified |
| Procurement | Order Quantity | `129K` | `129,220` | Verified |
| Procurement | Avg Lead Time | `11.53` days | `11.53` days | Verified |
| Procurement | Avg Quality Score | `96.63` | `96.63` | Verified |
| Procurement | Count of Suppliers | `7` | `7` | Verified |
| Inventory | Total Stock Units | `160K` | `159,896` | Verified (label issue — see below) |
| Inventory | Safety Stock Units | `89K` | `88,605` | Verified |
| Production | Defective Units | `24K` | `24,102` | Verified |
| Production | Avg Defective Units / Batch | `5.36` | `5.36` | Verified |
| Shipments | Total Shipments | `8K` (`7,500`) | `7,500` | Verified |
| Shipments | Shipping Cost | `19.42M` | `19,417,682.31` | Verified |
| Shipments | Delayed Shipments | `573` | `573` (`7.64%`) | Verified |
| Shipments | Delivered Share % | `75.29%` (`75.3%`) | `75.29%` (`5,647 / 7,500`) | Verified (naming nuance — see below) |
| Shipments | Total Shipment Quantity | `3M` | `2,874,025` | Verified |

### Audited Discrepancies & Ready-to-Apply DAX Fixes

During the Phase 2 technical audit, **six KPI definition/labeling issues** were discovered in the existing `.pbix` report. Because Power BI Desktop is not available in this build environment to recompile the binary `.pbix` file, corrected DAX definitions are provided in [`dax/corrected_measures.dax`](../dax/corrected_measures.dax):

| PBIX Visual / Measure | Displayed in PBIX | Root Cause Identified | Audited Value & Corrected Measure |
|:--|:--|:--|:--|
| `Avg_Unit_Cost` (Supplier) | `880.71` | Averages static `dim_product[unit_cost]` instead of `fact_procurement` | **`604.67`** (`Weighted Procurement Unit Cost`) or **`645.77`** (`Average PO Unit Cost`) |
| `Defect_Rate` (Inventory) | `4.3K`, `3.4K`, `2.9K` | Sums `fact_production[defective_units]` instead of computing a rate | **`0.63%`** (`Weighted Defect Rate %` = `24,102 / 3,830,447`) |
| `Turnover Rate` (Inventory) | `1.35K` | Divides 2-year total `quantity_sold` (`187,130`) by single-row `AVERAGE(stock_level)` (`138.80`) | Use `Annualized Inventory Turnover` (`Annualized COGS / Avg Monthly Inventory Value`) |
| `Inventory value` (Inventory) | `160K` | Displays `SUM(fact_inventory[stock_level])` (units) under a monetary label | Rename to **`Total Stock Units`** (`159,896`) and add `Estimated Inventory Value` |
| `Total_Delivered_Quantity` (Overview) | `187K` | Displays `SUM(fact_sales[quantity_sold])` (`187,130`) instead of delivered shipment quantity | **`2,148,375`** (`Delivered Shipment Quantity` where `status = "Delivered"`) |
| `Perfect Order` (Overview/Customer) | `75.29%` | Labels snapshot `Delivered` status share as "Perfect Order" SLA | Rename to **`Delivered Shipment Share %`** (snapshot status ≠ on-time-in-full SLA) |

---

## 3. Applying the Fixes in Power BI Desktop

1. Open [`dashboard/Samsung.pbix`](../dashboard/Samsung.pbix) in **Microsoft Power BI Desktop**.
2. Open **Transform Data (Power Query Editor)** and create a Text parameter `DataFolderPath` pointing to your local `data/` folder using [`powerquery/load_tables.m`](../powerquery/load_tables.m).
3. Inspect `MeasuresTable` (which currently shows a model warning icon in Model View) and replace/add measures from [`dax/corrected_measures.dax`](../dax/corrected_measures.dax).
4. Resolve the visual UX defects listed in [`reports/PROJECT_AUDIT.md`](../reports/PROJECT_AUDIT.md) (remove duplicate lead-time chart on Supplier page, fix `"Saftey"` typo on Inventory page, differentiate the four `"Total_Delay Shipments"` titles on Shipment page, and format `Discount %` as `0.00%`).
