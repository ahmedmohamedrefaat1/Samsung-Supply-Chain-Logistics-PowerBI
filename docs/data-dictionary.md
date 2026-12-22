# Data Dictionary

This document provides the verified schema, grain, row counts, key constraints, and known data-quality notes for all **10 source CSV tables** in [`data/`](../data/).

- **Reporting Window:** `2023-01-01` to `2024-12-31` (731 calendar days, including 2024 leap year)
- **Total Records:** `24,617` rows across 5 dimension tables (`765` rows) and 5 fact tables (`23,852` rows)
- **Encoding:** UTF-8 CSV with header row
- **Verification:** Reproducible via `python scripts/analyze_supply_chain.py` and `python -m unittest discover -s tests -v`

---

## Table Inventory

| Table | Role | Rows | Columns | Primary Key | Notes |
|:--|:--|--:|--:|:--|:--|
| `dim_date.csv` | Dimension | 731 | 11 | `date_key` | Daily calendar (2023–2024) |
| `dim_product.csv` | Dimension | 16 | 11 | `product_id` | 2 SKUs share `product_name = "Galaxy S24 Ultra"` |
| `dim_supplier.csv` | Dimension | 7 | 8 | `supplier_id` | 6 countries, Tier 1 & Tier 2 |
| `dim_facility.csv` | Dimension | 6 | 8 | `facility_id` | 3 Manufacturing plants + 3 Warehouses/DCs |
| `dim_customer.csv` | Dimension | 5 | 7 | `customer_id` | 3 channels: Online, Retailer, Direct |
| `fact_inventory.csv` | Fact | 1,152 | 7 | `inventory_id` | Periodic stock snapshots vs. safety & reorder points |
| `fact_procurement.csv` | Fact | 2,200 | 11 | `procurement_id` | Purchase orders, costs, lead times, quality scores |
| `fact_production.csv` | Fact | 4,500 | 8 | `production_id` | Manufacturing batches, output, defective units |
| `fact_shipment.csv` | Fact | 7,500 | 13 | `shipment_id` | Contains orphan `product_id`, `facility_id`, `customer_id` keys (see below) |
| `fact_sales.csv` | Fact | 8,500 | 14 | `sales_id` | Customer orders, discounts, revenue, COGS, profit |

---

## Dimension Tables

### 1. `dim_date.csv` (731 rows)
Daily conformed calendar dimension shared by all five fact tables.

| Column | Type | Description |
|:--|:--|:--|
| `date_key` | Integer (PK) | Surrogate integer key (`YYYYMMDD`, e.g., `20230101`) |
| `date` | Date | ISO calendar date (`YYYY-MM-DD`) |
| `year` | Integer | Calendar year (`2023` or `2024`) |
| `quarter` | Integer | Quarter number (`1`–`4`) |
| `month` | Integer | Month number (`1`–`12`) |
| `month_name` | Text | Full month name (`January`–`December`) |
| `week` | Integer | Week of year |
| `day` | Integer | Day of month (`1`–`31`) |
| `day_of_week` | Integer | Day of week index |
| `day_name` | Text | Day name (`Monday`–`Sunday`) |
| `is_weekend` | Boolean/Int | Weekend indicator |

### 2. `dim_product.csv` (16 rows)
Product catalog covering Smartphones, Tablets, Televisions, Appliances, and Wearables.

| Column | Type | Description |
|:--|:--|:--|
| `product_id` | Integer (PK) | Unique product surrogate key (`1`–`16`) |
| `product_key` | Text | Model/SKU code (e.g., `SM-S928UZKAXAA`) |
| `product_name` | Text | Marketing product name (**Note:** `product_id` 1 and 2 both use `"Galaxy S24 Ultra"` for 512GB vs. 256GB) |
| `category` | Text | Product category (`Smartphone`, `Tablet`, `Television`, `Appliance`, `Wearable`) |
| `product_line` | Text | Product family/line |
| `spec` | Text | Capacity, screen size, or variant specification |
| `color` | Text | Product finish/color |
| `unit_price` | Decimal | Catalog list selling price |
| `unit_cost` | Decimal | Catalog unit cost (mean across 16 SKUs = `880.71`) |
| `weight_kg` | Decimal | Unit weight in kilograms |
| `Img` | Text (URL) | External product image URL (`https://i.ibb.co/...`) |

### 3. `dim_supplier.csv` (7 rows)
Global component and manufacturing suppliers across South Korea, Taiwan, Japan, China, Vietnam, and India.

| Column | Type | Description |
|:--|:--|:--|
| `supplier_id` | Integer (PK) | Unique supplier key (`1`–`7`) |
| `supplier_key` | Text | Business code (e.g., `SUP-KR-SEC-001`) |
| `supplier_name` | Text | Supplier organization name |
| `country` | Text | Supplier country |
| `city` | Text | Supplier city |
| `specialty` | Text | Supplied component or product domain |
| `tier` | Text | Supplier tier (`Tier 1`, `Tier 2`) |
| `avg_quality_score` | Decimal | Baseline supplier quality rating (`95.9`–`99.2`) |

### 4. `dim_facility.csv` (6 rows)
Manufacturing plants (`facility_id` 1–3) and distribution centers (`facility_id` 4–6).

| Column | Type | Description |
|:--|:--|:--|
| `facility_id` | Integer (PK) | Unique facility key (`1`–`6`) |
| `facility_key` | Text | Facility code (`FAC-*` or `WH-*`) |
| `facility_name` | Text | Facility name |
| `country` | Text | Country (`South Korea`, `Vietnam`, `USA`, `Poland`, `India`) |
| `city` | Text | City |
| `facility_type` | Text | `Manufacturing` or `Warehouse` |
| `specialization` | Text | Functional specialization |
| `annual_capacity` | Integer | Rated annual throughput/capacity |

### 5. `dim_customer.csv` (5 rows)
Enterprise retail, e-commerce, and direct-to-consumer customer accounts.

| Column | Type | Description |
|:--|:--|:--|
| `customer_id` | Integer (PK) | Unique customer key (`1`–`5`) |
| `customer_key` | Text | Account code (e.g., `CUST-US-AMZ-001`) |
| `customer_name` | Text | Account name (`Amazon.com Inc.`, `Best Buy Co. Inc.`, `MediaMarkt Saturn`, `Flipkart`, `Samsung Direct Store`) |
| `country` | Text | Primary market (`USA`, `Germany`, `India`, `South Korea`) |
| `channel_type` | Text | Sales channel (`Online`, `Retailer`, `Direct`) |
| `size` | Text | Customer size classification |
| `annual_volume_usd` | Decimal | Reference annual account volume |

---

## Fact Tables

### 6. `fact_procurement.csv` (2,200 rows)
Purchase orders placed with upstream suppliers.

| Column | Type | Description |
|:--|:--|:--|
| `procurement_id` | Integer (PK) | Unique purchase order record ID |
| `order_date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `product_id` | Integer (FK) | References `dim_product.product_id` (100% valid) |
| `supplier_id` | Integer (FK) | References `dim_supplier.supplier_id` (100% valid) |
| `order_quantity` | Integer | Units ordered |
| `unit_cost` | Decimal | Purchase order unit cost (unweighted mean = `645.77`) |
| `total_cost` | Decimal | Total PO cost (`78.13M` across 2,200 POs) |
| `lead_time_days` | Decimal | Procurement lead time in days (mean = `11.53`) |
| `delivery_date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `quality_score` | Decimal | Order quality inspection score (mean = `96.63`) |
| `po_number` | Text | Purchase order reference number |

### 7. `fact_production.csv` (4,500 rows)
Manufacturing batch output and defect tracking.

| Column | Type | Description |
|:--|:--|:--|
| `production_id` | Integer (PK) | Unique batch record ID |
| `date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `product_id` | Integer (FK) | References `dim_product.product_id` (100% valid) |
| `facility_id` | Integer (FK) | References `dim_facility.facility_id` (100% valid) |
| `quantity_produced` | Integer | Total units produced (`3,830,447` total) |
| `defective_units` | Integer | Defective units detected (`24,102` total; `5.36` avg/batch) |
| `defect_rate_pct` | Decimal | Batch defect percentage (unweighted mean = `0.68%`; weighted = `0.63%`) |
| `batch_number` | Text | Production batch identifier |

### 8. `fact_inventory.csv` (1,152 rows)
Periodic inventory positions relative to safety-stock and reorder thresholds.

| Column | Type | Description |
|:--|:--|:--|
| `inventory_id` | Integer (PK) | Unique inventory observation ID |
| `date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `product_id` | Integer (FK) | References `dim_product.product_id` (100% valid) |
| `facility_id` | Integer (FK) | References `dim_facility.facility_id` (100% valid) |
| `stock_level` | Integer | On-hand units at observation (`159,896` sum across all snapshots) |
| `safety_stock_level` | Integer | Minimum safety buffer (`88,605` sum; `25` rows / `2.2%` below safety stock) |
| `reorder_point` | Integer | Replenishment trigger threshold (`148,314` sum; `459` rows / `39.8%` below reorder point) |

### 9. `fact_shipment.csv` (7,500 rows)
Outbound logistics shipments, carrier status, shipping costs, and delay reasons.

| Column | Type | Description |
|:--|:--|:--|
| `shipment_id` | Integer (PK) | Unique shipment record ID |
| `ship_date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `delivery_date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `product_id` | Integer (FK) | **Audit Warning:** Spans `1`–`36`; `4,142` rows (`55.23%`) are outside `dim_product` (`1`–`16`) |
| `facility_id` | Integer (FK) | **Audit Warning:** Spans `10`–`16`; all `7,500` rows (`100.0%`) are outside `dim_facility` (`1`–`6`) |
| `customer_id` | Integer (FK) | **Audit Warning:** Spans `1`–`17`; `5,295` rows (`70.60%`) are outside `dim_customer` (`1`–`5`) |
| `quantity` | Integer | Units shipped (`2,874,025` total; `2,148,375` delivered) |
| `carrier` | Text | Logistics carrier (9 carriers, e.g., Maersk Line, DHL Express, DB Schenker) |
| `status` | Text | Snapshot status (`Delivered`: 5,647; `In Transit`: 1,140; `Delayed`: 573; `Processing`: 140) |
| `shipping_cost` | Decimal | Shipment freight cost (`19.42M` total) |
| `total_weight_kg` | Decimal | Total shipment weight in kg |
| `tracking_number` | Text | Carrier tracking code |
| `delay_reason` | Text | Populated for all `573` Delayed rows (`0` missing); empty for all `6,927` non-delayed rows |

### 10. `fact_sales.csv` (8,500 rows)
Commercial sales orders with gross/net revenue, discounts, COGS, and profit.

| Column | Type | Description |
|:--|:--|:--|
| `sales_id` | Integer (PK) | Unique sales order line ID |
| `date_key` | Integer (FK) | References `dim_date.date_key` (100% valid) |
| `product_id` | Integer (FK) | References `dim_product.product_id` (100% valid) |
| `customer_id` | Integer (FK) | References `dim_customer.customer_id` (100% valid) |
| `quantity_sold` | Integer | Units sold (`187,130` total) |
| `unit_price` | Decimal | Transaction unit price |
| `discount_pct` | Decimal | Discount percentage (0–100 scale, e.g., `5.0` = 5%) |
| `discount_amount` | Decimal | Discount monetary value (`9.92M` total) |
| `gross_revenue` | Decimal | Pre-discount revenue (`186.86M` total) |
| `net_revenue` | Decimal | `gross_revenue - discount_amount` (`176.95M` total; 0 formula mismatches) |
| `total_cost` | Decimal | Cost of goods sold (`128.39M` total) |
| `profit` | Decimal | `net_revenue - total_cost` (`48.56M` total; 0 formula mismatches) |
| `profit_margin_pct` | Decimal | Order-level profit margin percentage (overall weighted margin = `27.44%`) |
| `order_number` | Text | Sales order identifier |

---

## Key Data Quality Notes

1. **Zero Primary Key Duplicates:** All 10 tables pass primary key uniqueness checks (`0` duplicates across `24,617` rows).
2. **Sales Formula Consistency:** `gross_revenue - discount_amount = net_revenue` and `net_revenue - total_cost = profit` hold across all `8,500` rows of `fact_sales.csv` with `0` exceptions.
3. **Shipment Referential Integrity Gap:** `fact_shipment.csv` contains synthetic IDs exceeding the cardinality of `dim_product`, `dim_facility`, and `dim_customer`. See [`reports/PROJECT_AUDIT.md`](../reports/PROJECT_AUDIT.md) for the full impact analysis and remediation strategy.
4. **Non-Unique `product_name`:** Two distinct SKUs (`product_id` 1 and 2) share `product_name = "Galaxy S24 Ultra"`. Use `product_key` or the `product_sku_label` column in [`powerquery/load_tables.m`](../powerquery/load_tables.m) when SKU-level disambiguation is required.
