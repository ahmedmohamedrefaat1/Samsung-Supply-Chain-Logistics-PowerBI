# Samsung Supply Chain & Logistics Analytics — Power BI

### Five business functions. Ten connected tables. One audited end-to-end supply chain intelligence solution.

> **Where does supply chain performance slow down — at the supplier, on the production floor, in inventory, or during delivery?**
>
> An interactive **Power BI Business Intelligence** solution backed by a **Galaxy Schema (Fact Constellation)** data model and an automated **Python data-audit & KPI verification suite** — connecting procurement, manufacturing, inventory, logistics, and commercial sales across 2023–2024 (`24,617` records).

**Power BI** · **DAX** · **Power Query (M)** · **Galaxy Schema** · **Supply Chain Analytics** · **Python QA Automation**

![Verified Executive Scorecard](assets/kpi-executive-summary.svg)

<p align="center">
  <strong>Jump to:</strong>
  <a href="#executive-kpis-verified">Verified KPIs</a> ·
  <a href="#interactive-dashboard-pages">Dashboard Pages</a> ·
  <a href="#system-architecture--galaxy-schema">Architecture</a> ·
  <a href="#audited-data-quality--dax-governance">Data &amp; DAX Audit</a> ·
  <a href="#setup-usage--testing">Setup &amp; Testing</a> ·
  <a href="#documentation--reports">Docs &amp; Reports</a>
</p>

---

## Project Overview & Business Challenge

Supply chain performance cannot be managed through isolated KPIs. Upstream supplier lead times shape procurement planning; manufacturing yield and inventory thresholds govern stock readiness; carrier capacity and customs execution impact fulfillment; and sales channel mix determines net profitability.

**Objectives:**
1. Unify five operational domains (**Procurement, Production, Inventory, Shipments, Sales**) inside a single conformed **Galaxy Schema** without flattening multi-grain fact tables.
2. Deliver decision-focused executive and operational dashboards across six Power BI pages.
3. Provide **version-controlled DAX and Power Query (M)** scripts alongside an automated **zero-dependency Python QA suite** that verifies schema integrity, primary keys, referential integrity, and KPI reconciliation.

> **Analytical Scope:** All figures reflect the included 2023–2024 CSV dataset (`2023-01-01` to `2024-12-31`, 731 days) in its native reporting units. This is an independent Business Intelligence portfolio project with no official Samsung affiliation.

---

## Executive KPIs (Verified)

All headline metrics below are independently reconciled against the 10 source CSV files via [`scripts/analyze_supply_chain.py`](scripts/analyze_supply_chain.py):

| Sales & Profitability (`fact_sales` · 8,500 orders) | Supply Chain & Fulfillment (`23,852` fact rows) |
|:--|:--|
| **`176.95M`** Net Revenue (`186.86M` Gross · `9.92M` Discounts) | **`7,500`** Shipments (`19.42M` total freight spend) |
| **`48.56M`** Net Profit (**`27.44%`** Profit Margin) | **`75.29%`** Delivered Shipment Share (`5,647` delivered) |
| **`81.80%`** Revenue from Online (`41.39%`) + Retailer (`40.41%`) | **`573`** Delayed Shipments (`7.64%`; `29.3%` Capacity + Docs) |
| **`187,130`** Total Units Sold across 5 global accounts | **`11.53 days`** Avg Procurement Lead Time (`2,200` POs) |
| **`0.63%`** Audited Weighted Defect Rate (`24,102 / 3,830,447`) | **`39.8%`** Inventory Logs Below Reorder (`2.2%` below safety) |

---

## Key Business Insights

1. **Channel Concentration vs. Margin Stability:** **Online (`73.24M`, `41.39%`)** and **Retailer (`71.51M`, `40.41%`)** generate **81.80%** of net revenue, while **Direct (`32.20M`, `18.20%`)** maintains a nearly identical margin (`27.49%` vs. `27.51%` Online and `27.35%` Retailer).
2. **Actionable Delay Drivers:** Out of `573` delayed shipments, **Carrier Capacity (`90`)** and **Documentation Issues (`78`)** drive **`29.3%` (`168 / 573`)** of recorded delays — making carrier allocation and pre-shipment documentation checks the highest-leverage operational priorities.
3. **Regional Sourcing Lead-Time Gap:** Suppliers in **Vietnam (`9.39d`)** and **India (`9.46d`)** outperform East Asian suppliers (**China `12.47d`**, **Japan `12.42d`**, **South Korea `12.38d`**, **Taiwan `12.37d`**) by roughly **3.0 days**, creating a clear sourcing trade-off against Tier-1 quality baselines (`97.8`–`99.2` vs. `95.9`–`96.8`).
4. **Seasonal Inventory Swings & Threshold Pressure:** Monthly aggregated stock peaks in **October (`19,419`)** and **December (`19,175`)** versus **June (`10,430`)**, with **`39.8%`** of inventory observations sitting below their reorder point and **`2.2%`** below safety stock.

Full supporting breakdowns and prioritized recommendations are in [`docs/business-insights.md`](docs/business-insights.md).

---

## Interactive Dashboard Pages

The Power BI report ([`dashboard/Samsung.pbix`](dashboard/Samsung.pbix)) contains a **Home navigation screen** and **five analytical views**:

### 1. Executive Overview
High-level revenue, profit, margin, procurement, inventory, and logistics KPIs with direct navigation into each operational view.

![Executive Overview](screenshots/overview.png)

### 2. Supplier & Procurement Analysis
Supplier lead times by country and vendor, monthly purchasing cost/order quantity toggle (`Cost_Qty_Supplier` field parameter), and quality scores.

![Supplier Analysis](screenshots/suppliers.png)

### 3. Inventory & Production Performance
Monthly inventory trajectories, safety stock and reorder point comparisons, and manufacturing defect analysis by product.

![Inventory and Production](screenshots/inventory-production.png)

### 4. Shipment & Logistics Execution
Carrier-level delivery vs. delay breakdowns, status share, monthly freight spend (`19.42M`), and root-cause delay reasons.

![Shipment Analysis](screenshots/shipments.png)

### 5. Customer & Sales Performance
Revenue, profit, and MoM growth trends, channel distribution, category scatter analysis, and product-level discounting.

![Customer and Sales Analysis](screenshots/customers-sales.png)

<details>
<summary><strong>View Home / Navigation Screen &amp; Power BI Model View</strong></summary>

#### Home / Navigation Page
![Home Navigation](screenshots/home.png)

#### Power BI Model View (Galaxy Schema)
![Power BI Data Model](screenshots/data-model.png)

</details>

---

## System Architecture & Galaxy Schema

![Galaxy Schema Architecture](assets/galaxy-schema-architecture.svg)

| Layer | Components | Details |
|:--|:--|:--|
| **Source Data (`data/`)** | 5 Dimensions + 5 Facts (`10` CSVs) | `24,617` rows spanning `2023-01-01` to `2024-12-31` |
| **Ingestion (`powerquery/`)** | [`load_tables.m`](powerquery/load_tables.m) | Parameterized `DataFolderPath` loader + SKU disambiguation |
| **Semantic Model (`dashboard/`, `dax/`)** | [`Samsung.pbix`](dashboard/Samsung.pbix) + [`corrected_measures.dax`](dax/corrected_measures.dax) | Galaxy Schema (`1:*`), `MeasuresTable`, `Cost_Qty_Supplier` |
| **QA & Verification (`scripts/`, `tests/`)** | [`analyze_supply_chain.py`](scripts/analyze_supply_chain.py) + [`test_data_and_kpis.py`](tests/test_data_and_kpis.py) | Zero-dependency Python 3 audit & unittest suite (`< 0.3s`) |

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), [`docs/data-dictionary.md`](docs/data-dictionary.md), and [`docs/model-and-kpis.md`](docs/model-and-kpis.md) for complete technical specifications.

---

## Audited Data Quality & DAX Governance

A rigorous technical audit (documented in [`reports/PROJECT_AUDIT.md`](reports/PROJECT_AUDIT.md)) verified all source data and `.pbix` internals and surfaced concrete findings transparently:

- **15 / 18 Foreign Key Checks Pass 100%:** `fact_sales`, `fact_procurement`, `fact_production`, and `fact_inventory` have zero orphan keys and zero primary key duplicates; all `8,500` sales rows pass exact `gross - discount = net` and `net - cost = profit` formula checks.
- **Identified `fact_shipment` Orphan Keys:** `fact_shipment.csv` contains synthetic IDs exceeding the trimmed dimension tables (`55.23%` orphan `product_id`, `100%` orphan `facility_id`, `70.60%` orphan `customer_id`). Original CSVs are preserved untouched for PBIX parity, and the issue is explicitly flagged in the audit and test suite.
- **Ready-to-Apply DAX Corrections ([`dax/corrected_measures.dax`](dax/corrected_measures.dax)):** Provides corrected DAX formulas for six audited PBIX metric/labeling discrepancies (`Weighted Defect Rate % = 0.63%` vs. raw defective count, `Weighted Procurement Unit Cost = 604.67` vs. catalog average `880.71`, `Delivered Shipment Quantity = 2,148,375` vs. sales units `187K`, `Total Stock Units` vs. `Estimated Inventory Value`, `Annualized Inventory Turnover`, and `Delivered Shipment Share %` vs. SLA "Perfect Order").

---

## Project Structure

```text
Samsung-Supply-Chain-Logistics-PowerBI/
├── README.md
├── LICENSE
├── .gitignore
├── dashboard/
│   └── Samsung.pbix                         # Interactive Power BI report (6 pages)
├── data/                                    # 10 CSV source tables (5 dims + 5 facts)
├── dax/
│   └── corrected_measures.dax               # Audited, ready-to-apply DAX measure library
├── powerquery/
│   └── load_tables.m                        # Parameterized Power Query (M) ingestion script
├── scripts/
│   ├── analyze_supply_chain.py              # Zero-dependency Python KPI & data audit engine
│   └── generate_diagrams.py                 # Generates SVG architecture & scorecard assets
├── tests/
│   └── test_data_and_kpis.py                # Automated unittest verification suite
├── assets/
│   ├── galaxy-schema-architecture.svg       # Vector Galaxy Schema architecture diagram
│   └── kpi-executive-summary.svg            # Vector verified executive KPI scorecard
├── screenshots/                             # 7 real Power BI report & model screenshots
├── docs/
│   ├── ARCHITECTURE.md                      # End-to-end system & semantic architecture
│   ├── data-dictionary.md                   # Complete 10-table schema & column dictionary
│   ├── model-and-kpis.md                    # Galaxy Schema & PBIX vs. audited KPI guide
│   ├── business-insights.md                 # Verified analytical insights & roadmap
│   ├── GITHUB_PUBLICATION.md                # GitHub metadata, topics & release checklist
│   ├── LINKEDIN_PUBLICATION.md              # LinkedIn project entry & announcement post
│   └── INTERVIEW_PREP.md                    # Technical interview Q&A grounded in the project
├── reports/
│   ├── PROJECT_AUDIT.md                     # Comprehensive technical, BI, data & UX audit
│   ├── IMPLEMENTATION_REPORT.md             # Log of all fixes, scripts & assets delivered
│   ├── PERFORMANCE_REPORT.md                # Measured runtime benchmarks & BI tuning guide
│   ├── SECURITY_REVIEW.md                   # Security, PII, external URL & PBIX review
│   ├── TESTING_REPORT.md                    # Automated verification results & coverage
│   └── FINAL_DELIVERY_REPORT.md             # Quality gates & publication readiness sign-off
└── Samsung_Supply_Chain_Analytics_Presentation.pptx
```

---

## Setup, Usage & Testing

### 1. Explore the Power BI Dashboard
1. Clone or download this repository.
2. Open [`dashboard/Samsung.pbix`](dashboard/Samsung.pbix) in **Microsoft Power BI Desktop**.
3. Navigate from the **Home** page into the five analytical views.
4. To refresh locally from [`data/`](data/), apply the `DataFolderPath` parameter in [`powerquery/load_tables.m`](powerquery/load_tables.m) and optionally paste the audited measures from [`dax/corrected_measures.dax`](dax/corrected_measures.dax).

### 2. Run the Automated Python KPI & Audit Engine
Requires **Python 3.10+** (no third-party packages required):

```bash
python scripts/analyze_supply_chain.py
```

Export full JSON output:

```bash
python scripts/analyze_supply_chain.py --json-out outputs/kpi_audit.json
```

### 3. Run the Automated Verification Test Suite

```bash
python -m unittest discover -s tests -v
```

---

## Documentation & Reports

| Document | Purpose |
|:--|:--|
| [`docs/data-dictionary.md`](docs/data-dictionary.md) | Verified 10-table schema, row counts, keys, and data notes |
| [`docs/model-and-kpis.md`](docs/model-and-kpis.md) | Galaxy Schema relationships & PBIX vs. audited KPI reconciliation |
| [`docs/business-insights.md`](docs/business-insights.md) | Descriptive findings across all 5 functions + action roadmap |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | End-to-end BI & QA architecture diagram and constraints |
| [`reports/PROJECT_AUDIT.md`](reports/PROJECT_AUDIT.md) | Full technical, BI, visual UX, and data-integrity audit |
| [`reports/TESTING_REPORT.md`](reports/TESTING_REPORT.md) | Automated test execution results and limitations |
| [`reports/SECURITY_REVIEW.md`](reports/SECURITY_REVIEW.md) | Privacy, PII, external URL, and PBIX metadata review |

---

## Limitations & Future Improvements

- **Binary `.pbix` Recompilation:** Applying the audited DAX measures (`dax/corrected_measures.dax`) and visual UX fixes (removing the duplicate lead-time chart, fixing the `"Saftey"` typo, formatting `Discount %`, and differentiating Shipment titles) inside `dashboard/Samsung.pbix` requires Microsoft Power BI Desktop.
- **Upstream `fact_shipment` Key Alignment:** Generating or mapping consistent dimension IDs for `fact_shipment` will enable full cross-filtering by `dim_facility`, `dim_product`, and `dim_customer`.
- **Self-Hosted Product Thumbnails:** Replacing third-party `i.ibb.co` URLs in `dim_product.csv` with repository-hosted or Azure Blob assets eliminates external link rot.
- **Time-Intelligence & SLA Tracking:** Adding promised-delivery-date columns enables true On-Time-In-Full (OTIF) SLA measurement beyond snapshot `status`.

---

## Author

**Ahmed Mohamed Refaat**

- GitHub: [https://github.com/ahmedmohamedrefaat1](https://github.com/ahmedmohamedrefaat1)
- LinkedIn: [https://www.linkedin.com/in/ahmedmohamedrefaat1/](https://www.linkedin.com/in/ahmedmohamedrefaat1/)

Licensed under the [MIT License](LICENSE).
