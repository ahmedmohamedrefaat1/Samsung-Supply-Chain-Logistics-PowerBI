#!/usr/bin/env python3
"""
Generate clean, publication-grade SVG diagrams for the Samsung Supply Chain & Logistics project.

Outputs:
  - assets/galaxy-schema-architecture.svg
  - assets/kpi-executive-summary.svg

Zero external dependencies (Python 3 standard library only).
Author: Ahmed Mohamed Refaat (https://github.com/ahmedmohamedrefaat1)
"""

from __future__ import annotations

from pathlib import Path


def build_architecture_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" width="1200" height="680" font-family="Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0B132B"/>
      <stop offset="100%" stop-color="#1C2541"/>
    </linearGradient>
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1428A0"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000000" flood-opacity="0.35"/>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="1200" height="680" rx="16" fill="url(#bgGrad)"/>

  <!-- Header -->
  <rect x="32" y="24" width="1136" height="72" rx="12" fill="url(#headerGrad)" filter="url(#shadow)"/>
  <text x="56" y="56" fill="#FFFFFF" font-size="22" font-weight="700" letter-spacing="0.5">SAMSUNG SUPPLY CHAIN &amp; LOGISTICS — GALAXY SCHEMA ARCHITECTURE</text>
  <text x="56" y="80" fill="#DBEAFE" font-size="13" font-weight="400">Fact Constellation Data Model · 5 Conformed Dimensions · 5 Fact Tables · 24,617 Total Records (2023–2024)</text>

  <!-- Column 1: Dimensions -->
  <rect x="32" y="120" width="320" height="528" rx="12" fill="#131B36" stroke="#334155" stroke-width="1.5"/>
  <text x="52" y="150" fill="#60A5FA" font-size="14" font-weight="700" letter-spacing="1">CONFORMED DIMENSIONS (5)</text>

  <!-- Dim cards -->
  <g transform="translate(50, 170)">
    <rect width="284" height="76" rx="8" fill="#1E293B" stroke="#3B82F6" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">dim_date</text>
    <text x="270" y="25" fill="#93C5FD" font-size="12" text-anchor="end">731 rows</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">PK: date_key (2023-01-01 → 2024-12-31)</text>
    <text x="14" y="62" fill="#64748B" font-size="11">year, quarter, month, week, is_weekend</text>
  </g>

  <g transform="translate(50, 260)">
    <rect width="284" height="76" rx="8" fill="#1E293B" stroke="#3B82F6" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">dim_product</text>
    <text x="270" y="25" fill="#93C5FD" font-size="12" text-anchor="end">16 SKUs</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">PK: product_id · 5 product categories</text>
    <text x="14" y="62" fill="#64748B" font-size="11">unit_price, unit_cost, spec, color, weight</text>
  </g>

  <g transform="translate(50, 350)">
    <rect width="284" height="76" rx="8" fill="#1E293B" stroke="#3B82F6" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">dim_facility</text>
    <text x="270" y="25" fill="#93C5FD" font-size="12" text-anchor="end">6 sites</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">PK: facility_id · 3 Plants + 3 DCs</text>
    <text x="14" y="62" fill="#64748B" font-size="11">KR, VN, US, PL, IN · annual_capacity</text>
  </g>

  <g transform="translate(50, 440)">
    <rect width="284" height="76" rx="8" fill="#1E293B" stroke="#3B82F6" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">dim_supplier</text>
    <text x="270" y="25" fill="#93C5FD" font-size="12" text-anchor="end">7 vendors</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">PK: supplier_id · 6 countries · Tier 1/2</text>
    <text x="14" y="62" fill="#64748B" font-size="11">specialty, avg_quality_score (95.9–99.2)</text>
  </g>

  <g transform="translate(50, 530)">
    <rect width="284" height="76" rx="8" fill="#1E293B" stroke="#3B82F6" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">dim_customer</text>
    <text x="270" y="25" fill="#93C5FD" font-size="12" text-anchor="end">5 accounts</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">PK: customer_id · Online / Retailer / Direct</text>
    <text x="14" y="62" fill="#64748B" font-size="11">Amazon, Best Buy, MediaMarkt, Flipkart, Direct</text>
  </g>

  <!-- Connector arrows Col 1 -> Col 2 -->
  <g stroke="#475569" stroke-width="1.8" fill="none">
    <line x1="352" y1="208" x2="418" y2="208"/>
    <line x1="352" y1="298" x2="418" y2="298"/>
    <line x1="352" y1="388" x2="418" y2="388"/>
    <line x1="352" y1="478" x2="418" y2="478"/>
    <line x1="352" y1="568" x2="418" y2="568"/>
  </g>
  <text x="385" y="196" fill="#94A3B8" font-size="11" text-anchor="middle">1 : *</text>
  <text x="385" y="286" fill="#94A3B8" font-size="11" text-anchor="middle">1 : *</text>
  <text x="385" y="376" fill="#94A3B8" font-size="11" text-anchor="middle">1 : *</text>
  <text x="385" y="466" fill="#94A3B8" font-size="11" text-anchor="middle">1 : *</text>
  <text x="385" y="556" fill="#94A3B8" font-size="11" text-anchor="middle">1 : *</text>

  <!-- Column 2: Fact Tables -->
  <rect x="418" y="120" width="364" height="528" rx="12" fill="#131B36" stroke="#334155" stroke-width="1.5"/>
  <text x="438" y="150" fill="#34D399" font-size="14" font-weight="700" letter-spacing="1">FACT TABLES (5 · 23,852 RECORDS)</text>

  <g transform="translate(436, 170)">
    <rect width="328" height="76" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">fact_procurement</text>
    <text x="314" y="25" fill="#6EE7B7" font-size="12" text-anchor="end">2,200 POs</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">FKs: order_date, delivery_date, product, supplier</text>
    <text x="14" y="62" fill="#64748B" font-size="11">total_cost (78.13M), lead_time (11.53d), quality</text>
  </g>

  <g transform="translate(436, 260)">
    <rect width="328" height="76" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">fact_production</text>
    <text x="314" y="25" fill="#6EE7B7" font-size="12" text-anchor="end">4,500 batches</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">FKs: date_key, product_id, facility_id</text>
    <text x="14" y="62" fill="#64748B" font-size="11">3.83M produced · 24,102 defective (0.63% rate)</text>
  </g>

  <g transform="translate(436, 350)">
    <rect width="328" height="76" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">fact_inventory</text>
    <text x="314" y="25" fill="#6EE7B7" font-size="12" text-anchor="end">1,152 logs</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">FKs: date_key, product_id, facility_id</text>
    <text x="14" y="62" fill="#64748B" font-size="11">stock_level (159.9K), safety_stock, reorder_point</text>
  </g>

  <g transform="translate(436, 440)">
    <rect width="328" height="76" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.4"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">fact_shipment</text>
    <text x="314" y="25" fill="#FCD34D" font-size="12" text-anchor="end">7,500 rows ⚠</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">FKs: ship/delivery_date, product, facility, customer</text>
    <text x="14" y="62" fill="#FBBF24" font-size="11">Audit note: orphan product/facility/customer IDs</text>
  </g>

  <g transform="translate(436, 530)">
    <rect width="328" height="76" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.2"/>
    <text x="14" y="25" fill="#F8FAFC" font-size="14" font-weight="700">fact_sales</text>
    <text x="314" y="25" fill="#6EE7B7" font-size="12" text-anchor="end">8,500 orders</text>
    <text x="14" y="45" fill="#94A3B8" font-size="11.5">FKs: date_key, product_id, customer_id</text>
    <text x="14" y="62" fill="#64748B" font-size="11">net_rev (176.95M), profit (48.56M · 27.44%)</text>
  </g>

  <!-- Connector arrows Col 2 -> Col 3 -->
  <g stroke="#475569" stroke-width="1.8" fill="none">
    <line x1="782" y1="260" x2="848" y2="260"/>
    <line x1="782" y1="480" x2="848" y2="480"/>
  </g>

  <!-- Column 3: Semantic Layer & Presentation -->
  <rect x="848" y="120" width="320" height="250" rx="12" fill="#131B36" stroke="#334155" stroke-width="1.5"/>
  <text x="868" y="150" fill="#C084FC" font-size="14" font-weight="700" letter-spacing="1">POWER BI SEMANTIC LAYER</text>

  <g transform="translate(866, 168)">
    <rect width="284" height="84" rx="8" fill="#1E293B" stroke="#A855F7" stroke-width="1.2"/>
    <text x="14" y="24" fill="#F8FAFC" font-size="13.5" font-weight="700">DAX Measures &amp; Parameters</text>
    <text x="14" y="44" fill="#CBD5E1" font-size="11.5">• MeasuresTable + Cost_Qty_Supplier</text>
    <text x="14" y="62" fill="#94A3B8" font-size="11">• Audited fixes in dax/corrected_measures.dax</text>
    <text x="14" y="76" fill="#94A3B8" font-size="11">• Portable M in powerquery/load_tables.m</text>
  </g>

  <g transform="translate(866, 266)">
    <rect width="284" height="86" rx="8" fill="#1E293B" stroke="#A855F7" stroke-width="1.2"/>
    <text x="14" y="24" fill="#F8FAFC" font-size="13.5" font-weight="700">6 Interactive Report Pages</text>
    <text x="14" y="44" fill="#CBD5E1" font-size="11.5">1. Home Navigation · 2. Executive Overview</text>
    <text x="14" y="61" fill="#CBD5E1" font-size="11.5">3. Supplier Analysis · 4. Inventory &amp; Prod.</text>
    <text x="14" y="78" fill="#CBD5E1" font-size="11.5">5. Shipment Logistics · 6. Customer &amp; Sales</text>
  </g>

  <!-- Column 3 Bottom: Python QA & Governance -->
  <rect x="848" y="394" width="320" height="254" rx="12" fill="#131B36" stroke="#334155" stroke-width="1.5"/>
  <text x="868" y="424" fill="#38BDF8" font-size="14" font-weight="700" letter-spacing="1">AUTOMATED QA &amp; GOVERNANCE</text>

  <g transform="translate(866, 442)">
    <rect width="284" height="90" rx="8" fill="#1E293B" stroke="#0EA5E9" stroke-width="1.2"/>
    <text x="14" y="24" fill="#F8FAFC" font-size="13.5" font-weight="700">scripts/analyze_supply_chain.py</text>
    <text x="14" y="44" fill="#CBD5E1" font-size="11.5">• Zero-dependency Python 3 audit engine</text>
    <text x="14" y="61" fill="#94A3B8" font-size="11">• Reconciles PBIX vs. source CSV KPIs</text>
    <text x="14" y="78" fill="#94A3B8" font-size="11">• Validates 18 FK paths &amp; sales formulas</text>
  </g>

  <g transform="translate(866, 546)">
    <rect width="284" height="84" rx="8" fill="#1E293B" stroke="#0EA5E9" stroke-width="1.2"/>
    <text x="14" y="24" fill="#F8FAFC" font-size="13.5" font-weight="700">tests/test_data_and_kpis.py</text>
    <text x="14" y="44" fill="#CBD5E1" font-size="11.5">• Automated unittest verification suite</text>
    <text x="14" y="61" fill="#94A3B8" font-size="11">• Schema, PKs, KPI parity &amp; doc link checks</text>
    <text x="14" y="76" fill="#94A3B8" font-size="11">• Runs in &lt;0.3s in clean Python environments</text>
  </g>
</svg>
"""


def build_kpi_summary_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" font-family="Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif">
  <defs>
    <linearGradient id="kpiBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <linearGradient id="accentBlue" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1428A0"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="360" rx="16" fill="url(#kpiBg)"/>
  <rect x="0" y="0" width="1200" height="6" rx="3" fill="url(#accentBlue)"/>

  <text x="36" y="48" fill="#F8FAFC" font-size="20" font-weight="700">SAMSUNG SUPPLY CHAIN &amp; LOGISTICS — VERIFIED EXECUTIVE SCORECARD (2023–2024)</text>
  <text x="36" y="72" fill="#94A3B8" font-size="12.5">All figures independently reconciled against the 10 source CSV tables (24,617 total rows) via scripts/analyze_supply_chain.py</text>

  <!-- Row 1: 4 Primary KPI Cards -->
  <g transform="translate(36, 98)">
    <rect width="268" height="112" rx="10" fill="#1E293B" stroke="#334155" stroke-width="1.2"/>
    <rect width="5" height="112" rx="2" fill="#3B82F6"/>
    <text x="20" y="30" fill="#93C5FD" font-size="12" font-weight="700" letter-spacing="0.8">NET REVENUE</text>
    <text x="20" y="68" fill="#FFFFFF" font-size="32" font-weight="700">176.95M</text>
    <text x="20" y="94" fill="#94A3B8" font-size="11.5">Gross: 186.86M · Discounts: 9.92M (5.31%)</text>
  </g>

  <g transform="translate(322, 98)">
    <rect width="268" height="112" rx="10" fill="#1E293B" stroke="#334155" stroke-width="1.2"/>
    <rect width="5" height="112" rx="2" fill="#10B981"/>
    <text x="20" y="30" fill="#6EE7B7" font-size="12" font-weight="700" letter-spacing="0.8">PROFIT &amp; MARGIN</text>
    <text x="20" y="68" fill="#FFFFFF" font-size="32" font-weight="700">48.56M</text>
    <text x="20" y="94" fill="#94A3B8" font-size="11.5">27.44% margin across 8,500 orders</text>
  </g>

  <g transform="translate(608, 98)">
    <rect width="268" height="112" rx="10" fill="#1E293B" stroke="#334155" stroke-width="1.2"/>
    <rect width="5" height="112" rx="2" fill="#F59E0B"/>
    <text x="20" y="30" fill="#FCD34D" font-size="12" font-weight="700" letter-spacing="0.8">SHIPMENT EXECUTION</text>
    <text x="20" y="68" fill="#FFFFFF" font-size="32" font-weight="700">75.29%</text>
    <text x="20" y="94" fill="#94A3B8" font-size="11.5">5,647 delivered · 573 delayed (7.64%)</text>
  </g>

  <g transform="translate(894, 98)">
    <rect width="270" height="112" rx="10" fill="#1E293B" stroke="#334155" stroke-width="1.2"/>
    <rect width="5" height="112" rx="2" fill="#A855F7"/>
    <text x="20" y="30" fill="#D8B4FE" font-size="12" font-weight="700" letter-spacing="0.8">PROCUREMENT LEAD TIME</text>
    <text x="20" y="68" fill="#FFFFFF" font-size="32" font-weight="700">11.53d</text>
    <text x="20" y="94" fill="#94A3B8" font-size="11.5">Vietnam 9.39d vs. China 12.47d (2,200 POs)</text>
  </g>

  <!-- Row 2: 3 Audited Operational Insights -->
  <g transform="translate(36, 230)">
    <rect width="364" height="96" rx="10" fill="#172033" stroke="#334155" stroke-width="1"/>
    <text x="18" y="28" fill="#60A5FA" font-size="12" font-weight="700">CHANNEL CONCENTRATION</text>
    <text x="18" y="54" fill="#F8FAFC" font-size="18" font-weight="700">81.80% Online &amp; Retailer</text>
    <text x="18" y="78" fill="#94A3B8" font-size="11.5">Online 73.24M (41.39%) · Retailer 71.51M · Direct 32.20M</text>
  </g>

  <g transform="translate(418, 230)">
    <rect width="364" height="96" rx="10" fill="#172033" stroke="#334155" stroke-width="1"/>
    <text x="18" y="28" fill="#34D399" font-size="12" font-weight="700">AUDITED PRODUCTION QUALITY</text>
    <text x="18" y="54" fill="#F8FAFC" font-size="18" font-weight="700">0.63% Weighted Defect Rate</text>
    <text x="18" y="78" fill="#94A3B8" font-size="11.5">24,102 defective units out of 3,830,447 produced (4,500 batches)</text>
  </g>

  <g transform="translate(800, 230)">
    <rect width="364" height="96" rx="10" fill="#172033" stroke="#334155" stroke-width="1"/>
    <text x="18" y="28" fill="#FBBF24" font-size="12" font-weight="700">INVENTORY THRESHOLD RISK</text>
    <text x="18" y="54" fill="#F8FAFC" font-size="18" font-weight="700">39.8% Below Reorder Point</text>
    <text x="18" y="78" fill="#94A3B8" font-size="11.5">459 of 1,152 logs below reorder · 25 (2.2%) below safety stock</text>
  </g>
</svg>
"""


def main() -> int:
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "galaxy-schema-architecture.svg").write_text(
        build_architecture_svg(), encoding="utf-8"
    )
    (assets_dir / "kpi-executive-summary.svg").write_text(
        build_kpi_summary_svg(), encoding="utf-8"
    )
    print(f"Generated SVG assets in {assets_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
