# Security & Privacy Review

**Project:** Samsung Supply Chain & Logistics Analytics (Power BI)  
**Date:** 2026-12-22

---

## 1. Automated Scan Scope

All workspace text files (`.md`, `.csv`, `.py`, `.dax`, `.m`), Power BI archive internals (`dashboard/Samsung.pbix`), and PowerPoint XML slides (`Samsung_Supply_Chain_Analytics_Presentation.pptx`) were scanned for:
- Hardcoded credentials, API keys, and tokens
- Personal Identifiable Information (PII): phone numbers, personal emails
- Hardcoded local filesystem paths (`C:\...`, `D:\...`)
- External third-party URLs and cloud workspace identifiers

---

## 2. Findings & Risk Assessment

| ID | Severity | Location | Finding | Status / Remediation |
|:--|:--|:--|:--|:--|
| **SEC-01** | **High (Privacy)** | `Samsung_Supply_Chain_Analytics_Presentation.pptx` (Slide 13) | Contains a personal phone/WhatsApp number (redacted from this report) and an outdated LinkedIn profile slug (`ahmed-mohamed-refaat-642064330`). | **Action Required by Owner:** Redact phone number and update LinkedIn URL to `https://www.linkedin.com/in/ahmedmohamedrefaat1/` before committing `.pptx` to a public GitHub repo (also flagged in `docs/GITHUB_PUBLICATION.md`). |
| **SEC-02** | Low | `dashboard/Samsung.pbix` (`Connections`) | Contains Power BI Service `DatasetId` and `ReportId` GUIDs from a cloud export. No credentials, tokens, or connection strings are stored. | Acceptable for portfolio use; republishing or saving a clean local copy in Power BI Desktop clears cloud artifact IDs. |
| **SEC-03** | Low | `data/dim_product.csv` (`Img` column) | Links to external third-party image host (`https://i.ibb.co/...`). | Availability/supply-chain risk (external link rot); documented in `README.md` under Future Improvements. |
| **SEC-04** | Info | Baseline `README.md` | Previously linked to an external Google Drive folder. | Removed redundant external link in updated `README.md` since all 10 CSVs are self-contained in `data/`. |

---

## 3. Security Controls Verified

- **Zero Secrets Found:** No API keys, passwords, OAuth tokens, `.env` files, or private keys exist anywhere in the repository.
- **No Sensitive Customer/Employee PII in Datasets:** All 10 CSV datasets contain synthetic/aggregate supply chain records (`Amazon.com Inc.`, `Best Buy Co. Inc.`, etc.) with no personal names, emails, addresses, or payment data.
- **Safe `.gitignore` Added:** Prevents accidental commits of `.env`, Power BI backup/lock files (`~$*.pbix`), and temporary logs.
- **Safe Python Execution:** `scripts/analyze_supply_chain.py` and `scripts/generate_diagrams.py` perform local read-only CSV analysis and local SVG generation with zero network calls, zero `eval`/`exec`, and zero third-party dependency attack surface.
