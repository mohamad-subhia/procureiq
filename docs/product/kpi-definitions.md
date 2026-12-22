# ProcureIQ — KPI Definitions (Catalogue Seed v1)

| Field | Value |
|---|---|
| Task | P1-007 (Phase 1) |
| Author | data-ai-lead (VHQ-011) |
| Independent reviewer | senior-business-analyst — BA review 2026-12-03: APPROVE WITH CHANGES (`evidence/phase-1/review-P1-001-P1-007-ba-2026-12-03.md`); fixes rev2 (BA-5…BA-9) |
| Document state | IMPLEMENTED, rev2 (BA findings BA-5…BA-9 fixed 2026-12-04; re-check by reviewer pending); rev3 2026-12-04: KPI-006 source label FUTURE → PLANNED Phase 8 (round-3 re-check N-3, `evidence/phase-1/recheck-round3-ec1cd0c.md`). Validation evidence: `evidence/phase-1/p1-007-demo-data-validation-rev2.txt`. |
| Related | `docs/product/prd.md` (FR-KPI-001…010, VH-01…08), `docs/product/glossary.md` §G, `docs/product/data-requirements.md`, `design/data/nordic-marine/kpis.json` |
| Demo data | All demo values below are quoted from `design/data/nordic-marine/kpis.json` (generator `tools/gen_demo_data.py`, seed 20261202, as of 2026-11-30). They are **synthetic** values for the **fictional** tenant Nordic Marine Industries GmbH, not measurements. |

## 1. Conventions

- **Catalogue fields (FR-KPI-001):** ID, name EN/DE, definition, formula, data sources, unit, aggregation, polarity (direction), owner persona, refresh frequency, version. Every KPI below is **version 1** (draft). Approval of definitions is by `procurement_head` (FR-KPI-002) — that approval has not happened.
- **Names:** the German name follows `docs/product/glossary.md` where the glossary has the term (glossary is source of truth for UI copy). KPIs not in the glossary seed are listed in glossary §G as "proposed" (section 5).
- **Required value labels (PRD v1.1 M-01…M-03):** KPI-006 carries "calculated, not finance-validated" (de: „berechnet, nicht vom Controlling validiert“); KPI-008 and KPI-009 carry "demo approximation" (de: „Demo-Näherung“). In the demo API they are in `kpis.json → kpis[].value_label` (`code`, `rule`, `en`, `de`, `detail`); `null` for all other KPIs. Every tile, export and drill-down showing these KPIs must display the label.
- **Base currency:** EUR. Foreign-currency amounts are converted with the tenant rate table (FR-SPND-003); the demo uses fixed synthetic rates in `tenant.json → fx_rates`.
- **Spend basis:** "spend" always means **addressable external spend, net of VAT** (glossary #123): excludes intercompany, taxes/duties, payroll, donations and pass-through items. In the demo, `spend_monthly.json → spend_basis = ADDRESSABLE_EXTERNAL_SPEND_NET`.
- **Periods:** default period is fiscal year to date (demo: FY2026 = calendar year, YTD 2026-01-01…2026-11-30). Comparison = same period of the prior year. Snapshot KPIs show the state at the as-of date.
- **Polarity:** `higher_is_better`, `lower_is_better`, `neutral` (no RAG; status `INFO`).
- **RAG rule (FR-KPI-003)** — identical to `kpis.json → rag_rule`:
  - higher_is_better: GREEN if value ≥ target; AMBER if value ≥ target − tolerance; otherwise RED.
  - lower_is_better: GREEN if value ≤ target; AMBER if value ≤ target + tolerance; otherwise RED.
  - neutral: INFO. No data: NO_DATA (the tile shows "no data", never 0).
  - Trend direction: change ≤ 1 % of the comparison value → STABLE; otherwise IMPROVING/WORSENING according to polarity (UP/DOWN for neutral).
- **Target logic:** targets are tenant-configurable per KPI, period and org unit/category (FR-KPI-003). The demo targets are illustrative and are recorded in `kpis.json → target` and `amber_tolerance`.
- **Display formats** (`display_format` in `kpis.json`): `currency_compact` (e.g. € 259.9 M / 259,9 Mio. €), `percent_1` (75.6 % / 75,6 %), `percent_2`, `days_1` (12.0 days / 12,0 Tage), `integer`, `decimal_1`. Number and date formats follow the user's locale (`docs/architecture/i18n-a11y-architecture.md`).
- **Works-council rule (FR-KPI-010):** no KPI is broken down by individual employee by default. Breakdowns are by plant, org unit, category, supplier.
- **Owner persona:** PRD section 3 IDs (P-01 CPO, P-02 Strategic Buyer, P-03 Operational Buyer, P-04 Category Manager, P-05 Supplier Manager, P-07 Finance Controller, P-08 Tenant Admin, P-10 Executive).
- **DQ indicator (FR-KPI-005, FR-SPND-006):** every KPI tile shows the DQ score of its source data (KPI-020) and the last refresh time.

## 2. Catalogue overview

| ID | Name (EN) | Name (DE) | Unit | Polarity | Owner | Refresh | Demo value (FY2026 YTD or snapshot) | Demo target | Demo status | PRD seed (FR-KPI-001) |
|---|---|---|---|---|---|---|---|---|---|---|
| KPI-001 | Addressable spend | Beeinflussbares Einkaufsvolumen | EUR | neutral | P-10 | daily | 259,881,595 | 262,912,500 (budget pro rata) | INFO | context |
| KPI-002 | Spend under management | Gesteuertes Einkaufsvolumen (Spend under Management) | % | higher | P-01 | daily | 75.6 | 85 (±5) | RED | yes |
| KPI-003 | Contract coverage % | Vertragsabdeckung | % | higher | P-04 | daily | 65.0 | 70 (±5) | AMBER | yes |
| KPI-004 | Maverick spend % | Maverick-Buying-Quote | % | lower | P-01 | daily | 4.2 | 4.0 (±1.0) | AMBER | yes |
| KPI-005 | PO compliance | Bestellquote (Spend mit Bestellung) | % | higher | P-07 | daily | 93.2 | 95 (±2) | AMBER | proposed |
| KPI-006 | Realised savings | Realisierte Einsparungen | EUR | higher | P-01 | monthly | 4,560,161 | 6,216,160 (±621,616) | RED | yes (with KPI-007) |
| KPI-007 | Savings realisation rate | Realisierungsquote Einsparungen | % | higher | P-07 | monthly | 90.0 | 90 (±5) | GREEN | yes ("realised vs negotiated") |
| KPI-008 | PO cycle time | Bestelldurchlaufzeit | days | lower | P-03 | daily | 12.0 | 7 (±2) | RED | yes |
| KPI-009 | On-time delivery % | Liefertermintreue | % | higher | P-05 | daily | 91.4 | 92 (±3) | AMBER | yes |
| KPI-010 | Supplier quality ppm | Lieferantenqualität (ppm) | ppm | lower | P-05 | monthly | 371 | 400 (±100) | GREEN | yes |
| KPI-011 | Invoice first-time-match rate | First-Time-Match-Quote | % | higher | P-07 | daily | 78.5 | 85 (±5) | RED | yes |
| KPI-012 | Payment-term compliance % | Zahlungszieltreue | % | higher | P-07 | daily | 89.5 | 95 (±3) | RED | yes |
| KPI-013 | Invoice processing time | Rechnungsdurchlaufzeit | days | lower | P-07 | daily | 4.5 | 5 (±1.5) | GREEN | proposed |
| KPI-014 | Open invoice exceptions | Offene Rechnungsklärungsfälle | count | lower | P-03 | hourly | 20 (open gross value € 3,790,090) | 10 (±5) | RED | proposed |
| KPI-015 | Pending approval age | Durchschnittsalter offener Freigaben | days | lower | P-01 | hourly | 5.0 (28 pending) | 3 (±2) | AMBER | proposed |
| KPI-016 | Contracts expiring within 90 days | Auslaufende Verträge (90 Tage) | count | lower | P-04 | daily | 5 (annual value € 27,268,186) | 3 (±2) | AMBER | proposed |
| KPI-017 | High-risk supplier spend share | Spend-Anteil Hochrisiko-Lieferanten | % | lower | P-05 | weekly | 5.3 | 5 (±3) | AMBER | proposed |
| KPI-018 | ESG score (spend-weighted) | ESG-Score (spendgewichtet) | score 0–100 | higher | P-05 | monthly | 63.9 | 65 (±5) | AMBER | proposed |
| KPI-019 | ESG assessment coverage | ESG-Bewertungsabdeckung | % | higher | P-05 | monthly | 94.0 | 90 (±5) | GREEN | proposed |
| KPI-020 | Data quality score | Datenqualitätsindex | % | higher | P-08 | per load | 98.78 | 98 (±1) | GREEN | proposed (FR-ETL-004) |
| KPI-021 | Integration run success rate (MOCK) | Erfolgsquote Integrationsläufe (MOCK) | % | higher | P-08 | per run | 99.0 | 99 (±1) | GREEN | proposed |

All nine PRD seed KPIs (FR-KPI-001) are covered: spend under management (KPI-002), maverick spend % (KPI-004), savings realised vs negotiated (KPI-006 + KPI-007), PO cycle time (KPI-008), on-time delivery % (KPI-009), supplier quality ppm (KPI-010), contract coverage % (KPI-003), invoice first-time-match % (KPI-011), payment-term compliance % (KPI-012).

Plant breakdowns (FR-KPI-008) for the demo are in `kpis.json → by_plant` for KPI-001…009 and KPI-011…015; monthly trend series for the YTD KPIs are in `kpis.json → trend` (Dec 2025 … Nov 2026).

## 3. Definitions

Notation: Σ over the records selected by the period filter; "%" = ratio × 100, rounded to 1 decimal unless stated. Field names refer to the canonical model in `docs/product/data-requirements.md` and to the demo files.

### KPI-001 Addressable spend — Beeinflussbares Einkaufsvolumen
- **Definition:** total addressable external spend in the period.
- **Formula:** Σ `SpendFact.spend_eur` where month ∈ period.
- **Sources:** SpendFact (curated invoice/PO spend; SAP `RBKP/RSEG`, `EKKO/EKPO`, FI postings via DIC). Demo: `spend_monthly.json → rows[].spend_eur`.
- **Aggregation:** sum. **Unit/format:** EUR, `currency_compact`. **Polarity:** neutral (context KPI; status INFO).
- **Target logic:** budget for the fiscal year pro-rated by the seasonal profile of elapsed months. Demo: € 285 M FY2026 budget × Jan–Nov seasonal share = € 262,912,500.
- **Owner:** P-10 Executive. **Refresh:** daily (after curated load).
- **Demo value:** 259,881,595 EUR (FY2025 same period: 250,579,618; trend UP). By plant: Kiel 130,151,324 · Rostock 74,853,441 · Gdańsk 54,876,830.

### KPI-002 Spend under management — Gesteuertes Einkaufsvolumen (Spend under Management)
- **Definition (glossary #124):** share of addressable spend managed by procurement via contracts or sourcing.
- **Formula:** Σ `managed_spend_eur` ÷ Σ `spend_eur` × 100, where managed = spend under a valid contract **+** spend with STRATEGIC/PREFERRED suppliers placed through procurement **+** catalogue spend. Demo model: contract spend + preferred-supplier spend without contract + 30 % of tail spend (catalogue channel).
- **Sources:** SpendFact, Contract, Supplier (`preferred_level`). Demo: `spend_monthly.json → managed_spend_eur`.
- **Aggregation:** ratio of sums (never average of plant percentages). **Format:** `percent_1`. **Polarity:** higher is better.
- **Target logic:** tenant target, default 85 %, amber tolerance 5 pp.
- **Owner:** P-01 CPO. **Refresh:** daily.
- **Demo value:** 75.6 % (prior year 75.4 %, STABLE) → RED.

### KPI-003 Contract coverage % — Vertragsabdeckung
- **Definition (glossary #125):** share of spend covered by valid contracts.
- **Formula:** Σ spend with a contract reference valid on the document date ÷ Σ `spend_eur` × 100. Contracts with status `IN_NEGOTIATION` never count; `EXPIRED` count only for documents dated inside their validity.
- **Sources:** SpendFact, Contract (validity), PO `contract_id`. Demo: `spend_monthly.json → contract_spend_eur`; `contracts.json`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 70 %, tolerance 5 pp. UC-08 example: v2 excludes intercompany spend (already excluded by the spend basis).
- **Owner:** P-04 Category Manager. **Refresh:** daily.
- **Demo value:** 65.0 % (prior year 55.8 %, IMPROVING) → AMBER.

### KPI-004 Maverick spend % — Maverick-Buying-Quote
- **Definition (glossary #117, FR-PROC-015):** spend that bypasses agreed contracts or procurement processes: PO without approved requisition (where required), PO to a non-contract supplier while a contract exists for the category, after-the-fact PO (invoice date before PO date).
- **Formula:** Σ `maverick_spend_eur` ÷ Σ `spend_eur` × 100.
- **Sources:** SpendFact with maverick flags from PO (`off_contract`, `retroactive`, requisition link) and invoice dates. Demo: `spend_monthly.json → maverick_spend_eur`; flags on `purchase_orders.json`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** lower is better.
- **Target logic:** default ≤ 4.0 %, tolerance 1.0 pp. PRD VH-02 measures relative reduction against the onboarding baseline.
- **Owner:** P-01 CPO. **Refresh:** daily.
- **Demo value:** 4.2 % (prior year 5.0 %, IMPROVING) → AMBER.

### KPI-005 PO compliance — Bestellquote (Spend mit Bestellung)
- **Definition:** share of spend that was ordered with a purchase order (no-PO-no-pay compliance).
- **Formula:** Σ `po_spend_eur` ÷ Σ `spend_eur` × 100; non-PO spend = invoices with `match_type = NON_PO`.
- **Sources:** SpendFact, Invoice (`match_type`). Demo: `spend_monthly.json → po_spend_eur`, `non_po_spend_eur`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 95 %, tolerance 2 pp. Categories with legitimate non-PO spend (e.g. utilities) may be excluded by tenant rule (versioned).
- **Owner:** P-07 Finance Controller. **Refresh:** daily.
- **Demo value:** 93.2 % (prior year 91.8 %, IMPROVING) → AMBER.

### KPI-006 Realised savings — Realisierte Einsparungen
- **Definition (glossary #126):** price delta versus baseline × actual quantity purchased in the period.
- **Formula:** Σ over purchases referencing a savings-bearing contract or initiative of (baseline unit price − actual unit price) × actual quantity. PRD v1.1 M-03 (`prd.md:353`): once a validation workflow exists (FR-PCM-002/UC-18), only savings **validated by `finance_controller`** count; until then the value is computed from contract price deltas and labelled "calculated, not finance-validated".
- **Sources:** Contract (`negotiated_savings_pct`, baseline), PO/Invoice lines, SavingsInitiative (PCM, PLANNED Phase 8 per PRD v1.2 FR-PCM-001/002; no demo records, `data-requirements.md` G-13). Demo: `spend_monthly.json → savings_realised_eur`; per contract `contracts.json → realised_savings_fy2026_ytd_eur`.
- **Aggregation:** sum. **Format:** `currency_compact`. **Polarity:** higher.
- **Target logic:** default 2.5 % of prior-year addressable spend, pro-rated to the elapsed period (demo: 2.5 % × FY2025 spend × 11/12 = € 6,216,160); tolerance 10 % of target.
- **Owner:** P-01 CPO. **Refresh:** monthly (after finance validation).
- **Demo value:** 4,560,161 EUR (prior year 3,673,628, IMPROVING) → RED. Not validation-gated; `value_label` = CALCULATED_NOT_FINANCE_VALIDATED ("calculated, not finance-validated").

### KPI-007 Savings realisation rate — Realisierungsquote Einsparungen
- **Definition:** realised savings as a share of negotiated savings for the same period ("savings realised vs negotiated", FR-KPI-001).
- **Formula:** Σ `savings_realised_eur` ÷ Σ `savings_negotiated_prorata_eur` × 100. Negotiated (glossary #126) = agreed price reduction vs baseline × planned volume, pro-rated monthly over the contract term.
- **Sources:** Contract, SpendFact. Demo: `spend_monthly.json → savings_realised_eur`, `savings_negotiated_prorata_eur`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 90 %, tolerance 5 pp.
- **Owner:** P-07 Finance Controller. **Refresh:** monthly.
- **Demo value:** 90.0 % (prior year 86.3 %, IMPROVING) → GREEN.

### KPI-008 PO cycle time — Bestelldurchlaufzeit
- **Definition (glossary #127):** time from requisition submission to PO release.
- **Formula (PRD v1.1 M-02, `prd.md:352`):** **median** over requisitions converted to a PO in the period of (PO release timestamp − requisition submitted timestamp), in calendar days (median per PRD VH-03). Fallback: PO creation date, used **only** for documents without a release step (e.g. mirrored ERP POs without release strategy); those documents are flagged in the KPI detail. Demo: the demo PO has no release timestamp, so every document uses the flagged fallback (`created_date`; 62 converted requisitions in FY2026 YTD) and the KPI carries `value_label` = DEMO_APPROXIMATION.
- **Sources:** Requisition (`submitted_date`; SAP `EBAN`), PO (`created_date`/release; SAP `EKKO`). Demo: `requisitions.json` (status `CONVERTED_TO_PO`) joined to `purchase_orders.json`.
- **Aggregation:** median. **Format:** `days_1`. **Polarity:** lower.
- **Target logic:** default 7 days, tolerance 2 days. Approval routes follow ODR-003 D1 bands (A ≤ € 5k cost-centre manager with catalogue auto-approval; B + category manager ≤ € 25k; C + procurement manager ≤ € 250k; D + finance controller in parallel; E + executive > € 1 M); route length is the main driver of this KPI.
- **Owner:** P-03 Operational Buyer. **Refresh:** daily.
- **Demo value:** 12.0 days → RED. By plant: Kiel 12 · Rostock 12.0 · Gdańsk 10. No prior-year comparison (demo requisitions cover only ~6 months; `trend_direction = N/A`).

### KPI-009 On-time delivery % — Liefertermintreue
- **Definition (glossary #128):** share of deliveries received on or before the confirmed date.
- **Formula (PRD v1.1 M-01, `prd.md:351`):** count of delivered PO lines with GR date ≤ reference date + tolerance ÷ count of delivered PO lines with GR date in period × 100. Reference date = supplier-confirmed delivery date; if not confirmed, requested date. Tolerance configurable per tenant, **default 0 days**; early deliveries count as on time unless the tenant sets an early-delivery window. Demo approximation: the demo has no confirmation dates, so the confirmed date is approximated as requested date + 2 days (`OTD_CONFIRMED_PROXY_DAYS = 2`) with tolerance 0 days (`OTD_TOLERANCE_DAYS = 0`); `value_label` = DEMO_APPROXIMATION. The resulting test (GR ≤ requested + 2 days) is identical to the rev1 demo rule, so the demo value is unchanged.
- **Sources:** PO lines, GoodsReceipt (SAP `MSEG`/`MATDOC`), confirmations (SAP `EKES`). Demo: `purchase_orders.json → lines[].on_time`, `delivery_date`.
- **Aggregation:** ratio of counts (line level). **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 92 %, tolerance 3 pp; supplier scorecards (FR-SUP-007) use the same definition per supplier.
- **Owner:** P-05 Supplier Manager. **Refresh:** daily.
- **Demo value:** 91.4 % (prior year 90.1 %, IMPROVING) → AMBER.

### KPI-010 Supplier quality ppm — Lieferantenqualität (ppm)
- **Definition (glossary #129):** defective quantity per million delivered units.
- **Formula:** Σ rejected quantity ÷ Σ received quantity × 1,000,000 over goods suppliers (services excluded), last twelve months.
- **Sources:** GoodsReceipt quantities, quality notifications (SAP `QMEL`, type Q2). Demo: `suppliers.json → parts_rejected_ltm`, `parts_received_ltm` (simulated receipts).
- **Aggregation:** ratio of sums (never average of supplier ppm). **Format:** `integer`. **Polarity:** lower.
- **Target logic:** default 400 ppm, tolerance 100 ppm; category-specific targets recommended.
- **Owner:** P-05 Supplier Manager. **Refresh:** monthly.
- **Demo value:** 371 ppm (snapshot LTM) → GREEN.

### KPI-011 Invoice first-time-match rate — First-Time-Match-Quote
- **Definition (glossary #130):** share of invoices matched without manual intervention.
- **Formula:** count of PO-based invoices received in period with `first_time_match = true` ÷ count of PO-based invoices received in period × 100. Duplicate suspects count as not first-time-matched; an exception resolved later still counts as not first-time-matched (UC-04).
- **Sources:** Invoice (SAP `RBKP/RSEG`), match results. Demo: `invoices.json` where `match_type = THREE_WAY`.
- **Aggregation:** ratio of counts. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 85 %, tolerance 5 pp. PRD VH-04: +10–20 pp versus baseline. Match tolerances per ODR-003 D2: price + 2 % **and** ≤ € 100 overrun per line (stricter applies; only overbilling blocks), quantity 0 %, header rounding ≤ € 5. Variances are accepted by the Finance Controller, never by the buyer (SOD-03).
- **Owner:** P-07 Finance Controller. **Refresh:** daily.
- **Demo value:** 78.5 % (prior year 79.0 %, STABLE) → RED.

### KPI-012 Payment-term compliance % — Zahlungszieltreue
- **Definition (glossary #131):** share of invoices paid in line with agreed payment terms.
- **Formula (PRD v1.1 M-04, `prd.md:354`):** count of invoices paid in period with `paid_date ≤ due_date` ÷ count of invoices paid in period × 100; due date = invoice date + payment-term days (SAP `ZTERM`). Early payment counts as compliant by default; a tenant may configure an early-payment window (due date − N days, default off). Early payment without cash discount is a secondary indicator in the KPI detail, not non-compliance (not computed in the demo).
- **Sources:** Invoice, payment run data (FI). Demo: `invoices.json → paid_on_time`.
- **Aggregation:** ratio of counts. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 95 %, tolerance 3 pp.
- **Owner:** P-07 Finance Controller. **Refresh:** daily.
- **Demo value:** 89.5 % (prior year 91.3 %, WORSENING) → RED.

### KPI-013 Invoice processing time — Rechnungsdurchlaufzeit
- **Definition:** average time from invoice receipt to approval for payment.
- **Formula:** mean over invoices approved in period of (`approved_date` − `received_date`) in days.
- **Sources:** Invoice workflow. Demo: `invoices.json`.
- **Aggregation:** mean. **Format:** `days_1`. **Polarity:** lower.
- **Target logic:** default 5 days, tolerance 1.5 days.
- **Owner:** P-07. **Refresh:** daily.
- **Demo value:** 4.5 days (prior year 4.4, WORSENING) → GREEN.

### KPI-014 Open invoice exceptions — Offene Rechnungsklärungsfälle
- **Definition:** number of invoices currently blocked in a match exception (price, quantity, missing GR, missing PO reference, tax code, currency, duplicate suspicion; FR-PROC-013).
- **Formula:** count of invoices with `status = EXCEPTION` at the as-of time. Secondary value: Σ gross amount EUR of those invoices.
- **Sources:** Invoice exception queue. Demo: `invoices.json`.
- **Aggregation:** count (snapshot). **Format:** `integer`. **Polarity:** lower.
- **Target logic:** default ≤ 10, tolerance 5.
- **Owner:** P-03 Operational Buyer. **Refresh:** hourly.
- **Demo value:** 20 (open gross value € 3,790,090) → RED.

### KPI-015 Pending approval age — Durchschnittsalter offener Freigaben
- **Definition:** average age of requisitions waiting for approval.
- **Formula:** mean over requisitions with `status = PENDING_APPROVAL` of (as-of date − submitted date) in days. Secondary: count pending.
- **Sources:** Requisition approval workflow. Demo: `requisitions.json → age_days`.
- **Aggregation:** mean (snapshot). **Format:** `days_1`. **Polarity:** lower.
- **Target logic:** default 3 days (the PRD approval SLA is 2 business days, FR-PROC-008), tolerance 2 days.
- **Owner:** P-01 CPO. **Refresh:** hourly.
- **Demo value:** 5.0 days (28 pending) → AMBER.

### KPI-016 Contracts expiring within 90 days — Auslaufende Verträge (90 Tage)
- **Definition:** number of active contracts whose end date is within the next 90 days.
- **Formula:** count of contracts with status ACTIVE/EXPIRING and 0 ≤ `end_date` − as-of ≤ 90 days. Secondary: Σ annual value EUR.
- **Sources:** Contract. Demo: `contracts.json` (status `EXPIRING`).
- **Aggregation:** count (snapshot). **Format:** `integer`. **Polarity:** lower.
- **Target logic:** default ≤ 3 un-renewed contracts, tolerance 2.
- **Owner:** P-04 Category Manager. **Refresh:** daily.
- **Demo value:** 5 (annual value € 27,268,186) → AMBER.

### KPI-017 High-risk supplier spend share — Spend-Anteil Hochrisiko-Lieferanten
- **Definition:** share of last-twelve-months spend with suppliers whose risk level is HIGH (FR-SUP-008, score ≥ 60).
- **Formula:** Σ LTM spend of suppliers with `risk_level = HIGH` ÷ Σ LTM spend of all managed suppliers × 100.
- **Sources:** Supplier risk score, SpendFact. Demo: `suppliers.json → risk_level`, `spend_ltm_eur`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** lower.
- **Target logic:** default ≤ 5 %, tolerance 3 pp.
- **Owner:** P-05. **Refresh:** weekly.
- **Demo value:** 5.3 % → AMBER. Note: demo denominator = 60 managed suppliers (85 % of spend); aggregated tail excluded.

### KPI-018 ESG score (spend-weighted) — ESG-Score (spendgewichtet)
- **Definition:** average supplier ESG score weighted by LTM spend.
- **Formula:** Σ (`esg_score` × LTM spend) ÷ Σ LTM spend, over suppliers with an ESG assessment.
- **Sources:** Supplier ESG assessments (questionnaire/import). Demo: `suppliers.json → esg_score`.
- **Aggregation:** weighted mean. **Format:** `decimal_1`. **Polarity:** higher.
- **Target logic:** default 65, tolerance 5.
- **Owner:** P-05. **Refresh:** monthly.
- **Demo value:** 63.9 → AMBER.

### KPI-019 ESG assessment coverage — ESG-Bewertungsabdeckung
- **Definition:** share of LTM spend with suppliers holding an ESG assessment not older than 24 months.
- **Formula:** Σ LTM spend of suppliers with `esg_assessed_on` ≥ as-of − 24 months ÷ Σ LTM spend of managed suppliers × 100.
- **Sources:** Supplier. Demo: `suppliers.json`.
- **Aggregation:** ratio of sums. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 90 %, tolerance 5 pp.
- **Owner:** P-05. **Refresh:** monthly.
- **Demo value:** 94.0 % → GREEN.

### KPI-020 Data quality score — Datenqualitätsindex
- **Definition (FR-ETL-004):** share of checked records passing all DQ rules in the latest load.
- **Formula:** (records checked − records failed) ÷ records checked × 100 for the latest DQ run (2 decimals). Per entity/source variants use the same formula.
- **Sources:** DQ run results. Demo: `dq_issues.json → run.dq_score_pct` (12 rules, 4,114 records checked, 50 failed).
- **Aggregation:** ratio of sums. **Format:** `percent_2`. **Polarity:** higher.
- **Target logic:** default 98 %, tolerance 1 pp.
- **Owner:** P-08 Tenant Admin. **Refresh:** per load.
- **Demo value:** 98.78 % → GREEN.

### KPI-021 Integration run success rate (MOCK) — Erfolgsquote Integrationsläufe (MOCK)
- **Definition:** share of integration runs finishing SUCCESS or WARNING in the last 14 days.
- **Formula:** count of runs with status ∈ {SUCCESS, WARNING} ÷ count of runs × 100 (window: 14 days).
- **Sources:** Integration run log. Demo: `integration_runs.json` — **every run is `mode: MOCK`**; no external system was contacted. The KPI name carries "(MOCK)" in the demo and must keep the MOCK badge in the UI.
- **Aggregation:** ratio of counts. **Format:** `percent_1`. **Polarity:** higher.
- **Target logic:** default 99 %, tolerance 1 pp.
- **Owner:** P-08. **Refresh:** per run.
- **Demo value:** 99.0 % → GREEN.

## 4. Demo data quotation rule
Mockups (P1-008) and the PRD may quote only values that appear in `design/data/nordic-marine/kpis.json`. If the generator changes, values are regenerated, never edited by hand. Each quoted value must carry the "Demo data" marker.

## 5. Proposed glossary additions (for the glossary owner, senior-business-analyst)
Rev2: these names are now listed in `docs/product/glossary.md` §G with status "proposed" (pending glossary-owner confirmation).

KPI-005 PO compliance / Bestellquote; KPI-007 Savings realisation rate / Realisierungsquote Einsparungen; KPI-013 Invoice processing time / Rechnungsdurchlaufzeit; KPI-014 Open invoice exceptions / Offene Rechnungsklärungsfälle; KPI-015 Pending approval age / Durchschnittsalter offener Freigaben; KPI-016 Contracts expiring within 90 days / Auslaufende Verträge; KPI-017 High-risk supplier spend share; KPI-018/019 ESG score and coverage; KPI-020 Data quality score / Datenqualitätsindex (glossary §G has DQ terms but no KPI name); KPI-021 Integration run success rate.

## 6. Naming and definition mismatches

Resolved in this version (the generator was changed to match PRD/glossary):

| # | Item | Was (generator draft) | Now |
|---|---|---|---|
| R-01 | KPI-001 name | "Total spend" / "Einkaufsvolumen gesamt" | "Addressable spend" / "Beeinflussbares Einkaufsvolumen" (glossary #123) |
| R-02 | KPI-002 German name | "Spend under Management" | "Gesteuertes Einkaufsvolumen (Spend under Management)" (glossary #124) |
| R-03 | KPI-008 German name | "Durchlaufzeit Bedarfsanforderung bis Bestellung" | "Bestelldurchlaufzeit" (glossary #127) |
| R-04 | KPI-008 aggregation | mean | median (PRD VH-03) |
| R-05 | KPI-011 names | "Invoice first-time match" / "Erstabgleichsquote Rechnungen" | EN "Invoice first-time-match rate" (glossary #130). DE corrected in rev2 to "First-Time-Match-Quote" (glossary #130); the rev1 claim that "Erstabgleichquote (First-Time-Match-Quote)" matched the glossary was wrong (BA-5) — "Erstabgleichquote" is not an established term. |
| R-06 | EN names of PRD seed % KPIs | without "%" | "%" suffix as in FR-KPI-001 (KPI-003, 004, 009, 012) |
| R-07 | Required value labels (rev2) | `trend_note` null, no label for KPI-006/008/009 | `value_label` per PRD v1.1 M-01…M-03; checked by `--validate` |

Resolved by product decision in PRD v1.1 (`docs/product/prd.md` §4.6, "Seed KPI definition rules", bullets M-01…M-05; lines 350–355 as of 2026-12-04 — line numbers may shift while the PRD is edited, the bullet IDs are authoritative); formulas in section 3 updated accordingly:

| # | Item | Decision (PRD v1.1) | Implemented as |
|---|---|---|---|
| M-01 | KPI-009 OTD reference date | `prd.md:351`: confirmed date, fallback requested date; tolerance per tenant, default 0 days; demo approximation requested + 2 days until the generator has confirmation dates (owner data-ai-lead). | KPI-009 formula; generator `OTD_CONFIRMED_PROXY_DAYS = 2`, `OTD_TOLERANCE_DAYS = 0`; `value_label` DEMO_APPROXIMATION. Value unchanged (91.4 %). Open follow-up: add confirmation dates to the generator. |
| M-02 | KPI-008 end event | `prd.md:352`: PO release timestamp; creation date only for documents without release step, flagged. | KPI-008 formula; generator uses the flagged fallback for all demo POs; `value_label` DEMO_APPROXIMATION. Value unchanged (12.0 days). |
| M-03 | KPI-006 validation gate | `prd.md:353`: counts only after `finance_controller` validation once FR-PCM-002 exists; until then labelled "calculated, not finance-validated". | KPI-006 formula; `value_label` CALCULATED_NOT_FINANCE_VALIDATED. Value unchanged. |
| M-04 | KPI-012 early payment | `prd.md:354`: paid on or before due date (default); optional tenant early-payment window, default off; early payment without discount = secondary indicator. | KPI-012 formula (demo computes the default rule). Value unchanged. |
| M-05 | "Savings realised vs negotiated" | `prd.md:355`: kept as two catalogue KPIs (amount and rate). | KPI-006 + KPI-007 (unchanged). |

Still open (not product-rule decisions; acceptable for Phase 1):

| # | Item | Mismatch | Recommendation |
|---|---|---|---|
| M-06 | `kpis.json` lacks FR-KPI-001 fields `aggregation`, `refresh_frequency`, `version` | They exist only in this document. | Add to the generator in the next iteration so the demo API mirrors the catalogue. |
