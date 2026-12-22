# System Architecture

## 1. End-to-End Analytics Architecture

This project combines a **Power BI Business Intelligence semantic model** with a **zero-dependency Python QA & KPI verification pipeline** so that every executive metric is both interactively explorable and programmatically auditable.

```mermaid
flowchart LR
    subgraph Sources["1. Source Data Layer (data/)"]
        D["5 Conformed Dimensions\ndim_date · dim_product · dim_facility\ndim_supplier · dim_customer"]
        F["5 Fact Tables\nfact_procurement · fact_production\nfact_inventory · fact_shipment · fact_sales"]
    end

    subgraph Ingestion["2. Ingestion & Semantic Layer"]
        PQ["Power Query (M)\npowerquery/load_tables.m\nDataFolderPath parameter"]
        DM["Power BI Galaxy Schema\ndashboard/Samsung.pbix\n1:* Single-Direction Model"]
        DAX["DAX Semantic Layer\nMeasuresTable + Cost_Qty_Supplier\ndax/corrected_measures.dax"]
    end

    subgraph Presentation["3. Presentation Layer"]
        PBI["6 Power BI Pages\nHome · Overview · Supplier\nInventory · Shipment · Customer"]
        PPT["Executive Case Study Deck\nSamsung_Supply_Chain_Analytics_Presentation.pptx"]
    end

    subgraph Governance["4. Automated QA & Testing Layer"]
        PY["scripts/analyze_supply_chain.py\nKPI Reconciliation & FK Audit"]
        TEST["tests/test_data_and_kpis.py\nUnittest Verification Suite"]
    end

    D --> PQ
    F --> PQ
    PQ --> DM
    DM --> DAX
    DAX --> PBI
    PBI --> PPT
    D --> PY
    F --> PY
    PY --> TEST
```

---

## 2. Architectural Principles

1. **Galaxy Schema (Fact Constellation):** Five business processes operate at distinct grains (PO line, production batch, monthly inventory snapshot, shipment record, sales order) while sharing conformed dimensions (`dim_date`, `dim_product`, `dim_facility`, `dim_customer`, `dim_supplier`).
2. **Separation of Concerns:**
   - Raw CSV source datasets remain immutable in `data/`.
   - Power BI report binary lives in `dashboard/`.
   - Version-controlled DAX (`dax/`) and Power Query M (`powerquery/`) scripts decouple business logic from binary `.pbix` opacity.
   - Automated Python validation (`scripts/` and `tests/`) runs in `< 0.3s` without requiring Power BI Desktop or external Python packages.
3. **Reproducibility & Portability:** Using `DataFolderPath` in `powerquery/load_tables.m` eliminates hardcoded local Windows paths when refreshing the model on another machine.

---

## 3. Known Architectural Constraints

- **Binary `.pbix` Modification:** `dashboard/Samsung.pbix` stores its VertiPaq `DataModel` in a proprietary binary format that requires Microsoft Power BI Desktop to recompile. All audited DAX/M/UX fixes are therefore delivered as ready-to-apply source artifacts (`dax/corrected_measures.dax`, `powerquery/load_tables.m`, and `reports/PROJECT_AUDIT.md`).
- **Role-Playing Dates:** `fact_procurement` and `fact_shipment` contain dual date keys (order/ship date vs. delivery date). Only one relationship to `dim_date` can be active at a time; secondary date analysis requires `USERELATIONSHIP()`.
- **Shipment Dimension Alignment:** Upstream ETL remediation is required to align `fact_shipment` foreign keys with `dim_product`, `dim_facility`, and `dim_customer`.
