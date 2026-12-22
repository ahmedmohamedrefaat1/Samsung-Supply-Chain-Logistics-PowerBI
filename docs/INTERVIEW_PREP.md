# Technical Interview Preparation Guide

Grounded strictly in the actual architecture, data model, DAX measures, and audit findings of **Samsung Supply Chain & Logistics Analytics**.

---

## 1. Data Modeling & Architecture Questions

### Q1: Why did you choose a Galaxy Schema (Fact Constellation) instead of merging the CSVs into one wide table or a single Star Schema?
**Model Answer:**
The five business processes operate at fundamentally different grains:
- `fact_procurement` (2,200 PO lines)
- `fact_production` (4,500 manufacturing batches)
- `fact_inventory` (1,152 periodic stock snapshots — semi-additive)
- `fact_shipment` (7,500 outbound logistics records)
- `fact_sales` (8,500 customer order lines)

Flattening them into a single table would cause severe fan-out (many-to-many duplication) and break aggregations like `SUM(net_revenue)` or `SUM(stock_level)`. A Galaxy Schema keeps each fact table at its native grain while conforming them through shared dimensions (`dim_date`, `dim_product`, `dim_facility`, `dim_supplier`, `dim_customer`) using `1:*` single-direction relationships.

### Q2: How does the model handle multiple date columns in `fact_procurement` and `fact_shipment`?
**Model Answer:**
`fact_procurement` has `order_date_key` and `delivery_date_key`; `fact_shipment` has `ship_date_key` and `delivery_date_key`. Power BI allows only one active relationship between two tables at a time, so the primary date key (`order_date_key` / `ship_date_key`) is active while the secondary key (`delivery_date_key`) remains inactive and can be activated inside specific DAX measures via `CALCULATE(..., USERELATIONSHIP(dim_date[date_key], fact_shipment[delivery_date_key]))`.

### Q3: What data quality issues did you discover when auditing the source tables?
**Model Answer:**
Our automated Python audit checked all 10 tables (`24,617` rows) across primary keys, 18 foreign-key paths, and accounting equations:
1. **`fact_shipment` orphan foreign keys:** While `fact_sales`, `fact_procurement`, `fact_production`, and `fact_inventory` passed 100% of FK checks, `fact_shipment` contained out-of-range synthetic IDs (`55.23%` orphan `product_id`, `100%` orphan `facility_id`, and `70.60%` orphan `customer_id`). In Power BI, filtering shipments by facility, product, or customer drops those rows or buckets them into `(Blank)`.
2. **Non-unique `product_name`:** `dim_product` has two distinct SKUs (`product_id` 1 = 512GB, `product_id` 2 = 256GB) both named `"Galaxy S24 Ultra"`. Grouping by `product_name` aggregates both SKUs together; we solved this in `powerquery/load_tables.m` by introducing `product_sku_label = [product_name] & " (" & [spec] & ")"`.

---

## 2. DAX & Business Logic Questions

### Q4: What KPI or DAX pitfalls did you catch during your audit, and how did you fix them?
**Model Answer:**
Six concrete DAX/labeling defects were identified and fixed in `dax/corrected_measures.dax`:
1. **Weighted vs. Summed Defect Rate:** The original `Defect_Rate` measure summed `defective_units` (`4.3K` for Galaxy S24 Ultra), whereas the true weighted defect rate is `DIVIDE(SUM(defective_units), SUM(quantity_produced))` = **`0.63%`**.
2. **Catalog vs. Procurement Unit Cost:** `Avg_Unit_Cost` showed `880.71` (`AVERAGE(dim_product[unit_cost])`) instead of actual PO weighted unit cost (`SUM(total_cost) / SUM(order_quantity)` = **`604.67`**).
3. **Inventory Turnover Distortion:** Dividing 2-year total `quantity_sold` (`187,130`) by single-row average stock (`138.80`) produced `1.35K`; standard turnover requires annualized COGS divided by average period inventory value.
4. **Delivered Quantity Mismatch:** Overview's `Total_Delivered_Quantity` (`187K`) summed `fact_sales[quantity_sold]` instead of delivered shipment quantity (`2,148,375`).
5. **Snapshot Status vs. SLA:** `75.29%` represents shipments currently in `status = "Delivered"`, not an on-time-in-full (OTIF) "Perfect Order" SLA.
6. **Inventory Units vs. Monetary Value:** `160K` (`159,896`) is total stock units, not monetary valuation (`SUMX(fact_inventory, stock_level * RELATED(dim_product[unit_cost]))`).

### Q5: Why is `fact_inventory[stock_level]` tricky to aggregate in BI?
**Model Answer:**
Inventory is a **semi-additive** measure: you can sum stock across products and facilities at a single point in time, but summing stock across multiple months double-counts the same physical inventory. When displaying monthly inventory trends across 2023–2024, aggregating by `Month_Short` alone combines 2023 and 2024; in production, semi-additive DAX patterns (`LASTDATE` / `LASTNONBLANK`) or year-month granularity should be used.

---

## 3. Power Query, Testing & Engineering Rigor Questions

### Q6: How did you make the Power BI project portable and testable for other engineers?
**Model Answer:**
Power BI `.pbix` files are opaque binary archives that often break on another machine due to hardcoded local CSV paths. To solve this:
- Extracted portable Power Query M ingestion code into `powerquery/load_tables.m` driven by a single `DataFolderPath` parameter.
- Extracted audited DAX measures into `dax/corrected_measures.dax` for version control and code review.
- Built a zero-dependency Python 3 audit engine (`scripts/analyze_supply_chain.py`) and automated `unittest` suite (`tests/test_data_and_kpis.py`) that verifies schemas, primary keys, referential integrity, accounting identities, KPI parity, PBIX archive integrity, and Markdown links in `< 0.3s`.

### Q7: What are the top business recommendations you would present to a VP of Supply Chain based on this dataset?
**Model Answer:**
1. **Logistics (Highest Immediate Leverage):** Focus on **Carrier Capacity (90 delays)** and **Documentation Issues (78 delays)** — together **29.3% of all 573 delays** — before spending capital on broader carrier network redesigns.
2. **Inventory Replenishment:** Investigate the **39.8%** of inventory observations below `reorder_point` and **2.2%** below `safety_stock_level`, separating the two `Galaxy S24 Ultra` SKUs.
3. **Sourcing Mix:** Evaluate total landed cost (unit cost + freight + defect yield) for Vietnam (`9.39d`) and India (`9.46d`) versus East Asia (`12.37d–12.47d`) rather than shifting volume on lead time alone.
4. **Channel Margin Defense:** Since Online + Retailer drive **81.80%** of revenue (`144.75M`) at ~`27.4%` margin, monitor Retailer discounting (`5.41%` effective discount) closely.

---

## 4. Key Areas to Review Before Presenting
- Be ready to explain **exact vs. descriptive causality** (why the report frames observations as hypotheses for investigation rather than proven operational outcomes).
- Know the difference between **star schema** and **galaxy schema** (fact constellation) and why single-direction `1:*` filtering avoids ambiguous paths.
- Be transparent about the **`fact_shipment` orphan keys** and **`MeasuresTable` warning** — owning an audit finding and showing how you tested and documented the fix is a major signal of senior BI maturity.
