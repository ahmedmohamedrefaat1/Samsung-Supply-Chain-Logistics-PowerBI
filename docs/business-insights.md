# Business Insights & Analytical Findings

All figures below are **independently verified** against the 10 project CSV datasets (`2023-01-01` to `2024-12-31`, `24,617` total records) via [`scripts/analyze_supply_chain.py`](../scripts/analyze_supply_chain.py). Observations are strictly descriptive of the dataset and do not claim real-world operational interventions or official Samsung affiliation.

![Verified Executive Scorecard](../assets/kpi-executive-summary.svg)

---

## 1. Commercial & Sales Channel Performance (`fact_sales`, 8,500 orders)

| Channel | Net Revenue | Revenue Share | Profit | Profit Margin | Effective Discount % |
|:--|--:|--:|--:|--:|--:|
| **Online** (`Amazon.com Inc.`, `Flipkart`) | `73.24M` | `41.39%` | `20.15M` | `27.51%` | `5.25%` |
| **Retailer** (`Best Buy Co. Inc.`, `MediaMarkt Saturn`) | `71.51M` | `40.41%` | `19.56M` | `27.35%` | `5.41%` |
| **Direct** (`Samsung Direct Store`) | `32.20M` | `18.20%` | `8.85M` | `27.49%` | `5.23%` |
| **Total** | **`176.95M`** | **`100.00%`** | **`48.56M`** | **`27.44%`** | **`5.31%`** |

### Key Takeaways
- **Revenue Concentration:** Online and Retailer channels jointly generate **81.80%** (`144.75M`) of total net revenue.
- **Margin Stability:** Profit margins are tightly clustered across all three channels (`27.35%`–`27.51%`), with Retailer carrying a slightly higher effective discount rate (`5.41%` vs. `5.23%` Direct).
- **Recommended Investigation:** Evaluate product-mix profitability and discount elasticity within Online and Retailer accounts to protect margin while scaling volume.

---

## 2. Supplier & Procurement Performance (`fact_procurement`, 2,200 POs)

| Supplier Country | Purchase Orders | Avg Lead Time (Days) | Gap vs. Fastest |
|:--|--:|--:|--:|
| **China** | 310 | `12.47` | `+3.08 days` |
| **Japan** | 315 | `12.42` | `+3.03 days` |
| **South Korea** | 621 | `12.38` | `+2.99 days` |
| **Taiwan** | 308 | `12.37` | `+2.98 days` |
| **India** | 313 | `9.46` | `+0.07 days` |
| **Vietnam** | 333 | `9.39` | Baseline |
| **Overall** | **2,200** | **`11.53`** | — |

### Key Takeaways
- **Two-Tier Lead-Time Structure:** South/Southeast Asian suppliers (Vietnam `9.39d`, India `9.46d`) deliver roughly **3.0 days faster** than East Asian suppliers (`12.37d`–`12.47d`).
- **Quality & Cost Balance:** Overall average PO quality score is strong at `96.63`, and audited weighted procurement unit cost is **`604.67`** across `129,220` ordered units (`78.13M` total spend).
- **Recommended Investigation:** Benchmark total landed cost (unit cost + freight + quality yield) before reallocating volume toward Vietnam or India, since Tier-1 East Asian suppliers maintain slightly higher baseline quality scores (`97.8`–`99.2` vs. `95.9`–`96.8`).

---

## 3. Production Quality & Inventory Readiness (`fact_production` & `fact_inventory`)

- **Production Output & Yield:** Across `4,500` manufacturing batches, `3,830,447` units were produced with `24,102` defective units — an audited **weighted defect rate of `0.63%`** (`5.36` defective units per batch on average).
- **Seasonal Inventory Swings:** Monthly aggregated stock levels peak in **October (`19,419` units)** and **December (`19,175` units)**, nearly double the **June trough (`10,430` units)** across the combined 2023–2024 window.
- **Replenishment & Stockout Exposure:** Out of `1,152` inventory observations:
  - **`459` observations (`39.8%`)** fall below their `reorder_point`.
  - **`25` observations (`2.2%`)** fall below their `safety_stock_level`.
- **Recommended Investigation:** Audit SKU-facility pairs repeatedly breaching `reorder_point`, and disambiguate the two `Galaxy S24 Ultra` SKUs (512GB vs. 256GB) so replenishment buffers are calibrated per SKU rather than combined.

---

## 4. Shipment Execution & Delay Drivers (`fact_shipment`, 7,500 shipments)

| Status | Shipments | Share |
|:--|--:|--:|
| **Delivered** | `5,647` | `75.29%` |
| **In Transit** | `1,140` | `15.20%` |
| **Delayed** | `573` | `7.64%` |
| **Processing** | `140` | `1.87%` |

### Top Recorded Delay Reasons (out of 573 Delayed Shipments)
1. **Carrier Capacity:** `90` (`15.7%`)
2. **Documentation Issue:** `78` (`13.6%`)
3. **Port Congestion:** `73` (`12.7%`)
4. **Customs Clearance:** `71` (`12.4%`)
5. **Weather Disruption:** `68` (`11.9%`)

### Key Takeaways
- **Actionable Concentration:** **Carrier Capacity (90)** and **Documentation Issues (78)** account for **168 of 573 delays (`29.3%`)** — both are operationally controllable through carrier SLA allocation and pre-shipment documentation checklists.
- **Analytical Rigor Note:** `status = "Delivered"` (`75.29%`) is a point-in-time status classification, not an on-time-in-full (OTIF) delivery SLA. Total freight spend across all 7,500 shipments is **`19.42M`**.

---

## 5. Prioritized Action Roadmap (Proposed Next Steps)

| Priority | Domain | Recommended Action | Quantified Scope |
|:--|:--|:--|:--|
| **P1 · High** | Logistics Execution | Audit carrier capacity commitments & automate customs/shipping pre-clearance | Targets `168 / 573` (`29.3%`) of delays across `19.42M` freight spend |
| **P2 · High** | Data Governance | Remediate orphan `product_id`, `facility_id`, and `customer_id` keys in `fact_shipment` | Restores reliable cross-filtering on `7,500` shipment records |
| **P3 · Medium** | Inventory Control | Review recurring below-reorder-point SKU-facility pairs & separate S24 Ultra SKUs | Addresses `39.8%` below-reorder and `2.2%` below-safety observations |
| **P4 · Medium** | Sourcing Strategy | Run total-landed-cost comparison between Vietnam/India and East Asia suppliers | Evaluates `3.08-day` lead-time advantage alongside Tier-1 quality |
