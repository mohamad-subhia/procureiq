# ProcureIQ — Product Screen Specifications (P1-008)

| Field | Value |
|---|---|
| Task | P1-008 High-fidelity product mockups + screen specs |
| Owner | ux-ui-lead (VHQ-010) · independent reviewer: qa-lead (P1-011); security check: ciso (P1-012) |
| Version / date | v1 · 2026-12-03 · rev 2026-12-03: fixes P8-Q-1, P8-Q-6, P8-Q-7, P8-Q-8, P12-S-1, P12-S-2, P12-S-3, P12-S-4, P12-S-5 (see change notes in §1, §2, §4, §6) |
| Mockups | `design/mockups/product/*.html` (static, self-contained; open locally in a browser) |
| Data | Only `design/data/nordic-marine/*.json` (commit `853bd14`, tenant "Nordic Marine Industries GmbH (fictional)"). Traced values are checked by script: `evidence/phase-1/p1-008-data-trace.txt` |
| Screenshots | `evidence/phase-1/screenshots/p1-008-<screen>.png` (1440×1000 viewport) and `p1-008-<screen>-full.png` (full length) |

## 0. Conventions for all screens

**Honesty markers.** Every screen carries (a) the persistent "Demo data" marker in the top bar and as the first element in `main` (SR-01, key `common.demoData`); (b) a `MOCK` badge with text on every integration-sourced element, including the side-nav entries Power BI, Power Automate and SAP (SR-02, P8-Q-8); (c) the IA *target* capability label in the page header. The dashed annotation strip at the top of each mockup ("Static design mockup · P1-008 …") is a design annotation and is not product UI. Dashed `mk-note` boxes are also annotations (design notes, data defects).

**Implementation constraints (mockups).** No scripts, no `style=""` attributes, no `<style>` blocks, no external resources (SR-32/33/34). Charts are inline SVG whose colours come from data-viz tokens through classes in `design/mockups/product/product.css`. Production uses React + Tailwind mapped 1:1 to the same tokens. All strings go through i18n keys. The German variant is proven on the spend dashboard.

**Common shell.** `.piq-app` with `.piq-topbar` (logo, tenant, Demo-data marker, search `role="search"`, notifications, avatar with role in its accessible name, one-step Sign out per SR-16) and `.piq-sidenav` (IA §3.3 groups: Workspace, Source-to-Pay, Insights, Data & integrations, Administration). Hidden modules are removed, not disabled (SR-17). Skip link first. One `h1` per page. Breadcrumbs `nav[aria-label]`.

**Responsive (all screens).** Breakpoints follow design system rev 1.1: sm 640 / md 768 / lg 1024 / xl 1280. At ≥ xl (1280): content plus a 22–26 rem aside. Below xl the aside stacks under the main column. Below lg (1024) the side nav becomes an off-canvas drawer, `col-*` tiles become full width (base.css) and the 3-way-match, four-eyes and parallel-approval grids stack to one column. Tables scroll horizontally inside `.piq-table-wrap` and never truncate amounts or IDs.

**A11y (all screens).** Target WCAG 2.2 AA. Colour is never the only cue: status pills have a text label plus a shape, deltas carry their direction as a sign in the visible text ("+0.2 pp", "−0,5 Pp.") and the arrow glyph is decorative (CSS `content: "▲" / ""`, no alternative text; P8-Q-1), and RAG uses text ("Off target"). Every chart has a title, a text summary (`aria-labelledby`) and a table alternative. Disabled actions have a visible reason linked by `aria-describedby` (SR-18) and use `aria-disabled="true"` instead of `disabled`, so they stay focusable and the reason is announced (P8-Q-6). Errors are `role="alert"`; the live result count is `aria-live="polite"`. Focus order follows visual order; the sticky decision panel does not trap focus.

**Common states.** Loading = skeletons in `aria-busy` containers (no shimmer under reduced motion). Empty = `.piq-empty` with one action. Error = `.piq-alert--danger` with a correlation ID and no internals (SR-39). Permission denied = SR-19 page, or a per-action disabled state with a reason. Not found looks identical for missing and other-tenant records. MOCK = badge always visible without hover. Each mockup shows its states in a "Screen states" strip at the bottom.

**Binding notation.** `file.field` refers to `design/data/nordic-marine/<file>`; `[id]` selects a record. Values marked † carry `data-src` and are machine-checked.

---

## 1. Spend overview — `spend-dashboard.html` (en) · `spend-dashboard.de.html` (de)
Route `B/spend` · target label LIVE · persona shown: Dr. Katrin Albers (U-001, PM).

**Purpose.** Give procurement leadership the FY2026 YTD addressable-spend position, its structure by category and plant, and the KPIs that need action.

**Layout regions.** Page header (title, label, subtitle with period and basis; actions "Open in Power BI" `MOCK`, Export) → filter bar → KPI row (4 tiles, `col-3`) → spend by category × plant (`col-8`) + Needs attention (`col-4`) → monthly trend (`col-8`) + spend by plant (`col-4`) → second KPI row "Delivery, invoicing and cycle time" → category × plant table (chart alternative) → states.

**Components.** App shell, page header, capability label, filters bar with chips, KPI tile (with RAG status pill, delta, target, definition link), card, legend, SVG stacked bar chart, SVG column chart, bar rows, table (dense, caption, `th[scope]`, tfoot), alert, empty state, skeleton, Demo-data marker, `MOCK` badge.

**Data bindings.**
| Element | Binding |
|---|---|
| KPI tiles † | `kpis.json[KPI-001, 002, 003, 004, 009, 011, 012, 008]`: `.value`, `.unit`, `.display_format`, `.target`, `.delta` / `.comparison_period`, `.status` (RAG), `.polarity` (arrow colour), `.name_en` / `.name_de` |
| Needs attention † | `kpis.json[KPI-014]` value + `.secondary.value` (open value); `[KPI-015]` value + `.secondary.value` (pending count); `[KPI-016]` + `.secondary.value` (annual value); `[KPI-017]` |
| Category × plant chart and table | Σ `spend_monthly.json.rows[fiscal_year=2026].spend_eur` grouped by `category_l1` × `plant_id`; names from `categories.json.name_en/name_de`. The total equals `spend_monthly.json.fy_totals_eur.2026` and `kpis.json[KPI-001].value` (259,881,595) |
| Monthly trend | `kpis.json[KPI-001].trend[].month/value` (12 months) |
| Spend by plant | the same aggregation by `plant_id`; caption `kpis.json[KPI-001].by_plant` |
| Source line | `integration_runs.json.runs[integration_id=INT-SAP-PO]` latest `started_at`, `mode` = MOCK |

**States.** Loading (skeleton tiles and chart blocks); Empty ("No spend in this selection", Clear filters); Error (alert + retry + correlation ID); Permission denied (requesters: SR-10, no spend analytics); MOCK (source badge on the chart and the Power BI action).

**Interactions.** Filter chips open menus (period, plant, category, currency) and are reflected in the URL. A tile click drills to the KPI detail (`B/kpis/{kpiId}`). A bar click filters to the category. "View as table" jumps to the table. "Open in Power BI" opens the MOCK placeholder (SR-36). Export carries the classification footer (SR-11).

**Responsive.** 4 tiles → 3 per row below lg (base.css `col-3`) → 1 per row below md. The chart's label column widens to the longest localised category name (needed for the German "MRO (Instandhaltung, Reparatur & Betrieb)").

**A11y.** Each delta shows its sign in text (en "+0.2 pp" / "−0.5 pp", de "+0,2 Pp." / "−0,5 Pp."; minus is U+2212); the ▲/▼ glyph from base.css is decorative with empty alternative text, so a screen reader announces the direction once (P8-Q-1).

**German variant (text expansion).** Same layout with de catalog strings and `de-DE` formats (`259,9 Mio. €`, `75,6 %`, `30.11.2026`, "Pp."). The period chip reads "GJ 2026 bis heute" and the page title is localised (P8-Q-7). Mitigations proven in the screenshot: KPI meta lines wrap (`flex-wrap`); value and unit, and target and unit, are joined by no-break spaces; the long KPI label "Gesteuertes Einkaufsvolumen (Spend under Management)" wraps to 4 lines without truncating; the side-nav label "Sicherheit & Administration" wraps to 2 lines. Nothing is truncated.

**Acceptance criteria.**
- AC-1.1 Given the demo tenant, When the spend overview loads, Then the top bar and the first element of `main` show "Demo data" / "Demodaten", and the header shows the label LIVE as text.
- AC-1.2 Given `kpis.json`, When the tiles render, Then each value equals the JSON value at the displayed precision, with unit, target, RAG text and the delta direction in text (data trace: all PASS).
- AC-1.3 Given a lower-is-better KPI with a negative delta (KPI-004 −0.8 pp), When it renders, Then the arrow points down and the colour is success, not danger.
- AC-1.4 Given the category chart, When a screen-reader user reaches it, Then a title and summary are announced and a table with identical figures is available.
- AC-1.5 Given locale de-DE, When the page renders at 1440 px, Then no label, value or button is truncated and the numbers use German separators.
- AC-1.6 Given the Power BI action, When it is shown, Then a `MOCK` badge is visible without hover.

---

## 2. Requisition approval — `requisition-approval.html`
Route `B/procurement/requisitions/{reqId}` (from `B/procurement/approvals`) · LIVE · persona: Tomasz Wydmiński (U-012, CAT), the current approver.

**Purpose.** Let an approver see exactly what is being approved, where it sits in the ODR-003 D1 band route, and decide (SR-21).

**Layout regions.** Header (title, ID, status, band badge, SAP PR no. `MOCK`) → record tabs (Approval, Items, Attachments, History) → main column: "What you are approving", band ladder A–E, approval route, items, history → sticky aside: decision panel and "My approvals" queue → states.

**Components.** Page header, tabs-as-links, card, definition list, status pill, badge, band ladder, stepper with a parallel branch, table (dense), timeline, textarea with hint, buttons (primary / secondary / danger), note, disabled reason.

**Data bindings.**
| Element | Binding (`requisitions.json[PR-2026-04193]` unless stated) |
|---|---|
| Amount † | `.estimated_amount_eur` (€353,250.00), `.currency` |
| Requester, plant, cost centre, category | `.requester_id` → `tenant.json.users.display_name`; `.plant_id` → `tenant.json.plants`; `.cost_centre_id` → `tenant.json.cost_centres.name_en`; `.category_l1` → `categories.json` |
| Supplier | `.suggested_supplier_id` (null → "Not yet selected") |
| Dates | `.created_date`, `.submitted_date`, `.needed_by_date`, `.pending_since`, `.age_days` |
| Band ladder | `tenant.json.approval_policy.levels[].band/role/applies_above_eur/parallel_with_role`; current band `.approval_band` (D) |
| Route | `.approval_steps[].level/band/role/approver_id/status/decided_on/parallel_with_role` |
| Items | `.items[].line_no/item_text/material_group/quantity/uom`; group names from `categories.json` |
| Queue | `requisitions.json[status=PENDING_APPROVAL, current_approver_id=U-012]`: 5 records |
| SAP handover | `integration_runs.json.integrations[INT-SAP-POOUT].object`, latest run `started_at/status`, `MOCK` |

**States.** Loading; Error; Permission (requester sees Approve disabled: "You cannot approve your own requisition"); Permission (approver not yet active: "Requires Finance controller — enabled once level 2 is approved"); Empty queue ("No approvals waiting"); Approved / Rejected / Returned (read-only route with the decision and reason); MOCK on the SAP PR number and the handover.

**Interactions.** Approve (primary), Return for clarification (secondary) and Reject (danger) are visually distinct. Reject and Return need a comment (inline validation and an error summary). Approve opens a confirmation stating amount, band and next approvers. **Step-up (P12-S-5):** for band D or E (> €250,000) Approve requires step-up re-authentication — password + MFA within the last 5 minutes (SR-14, RBAC §6.3, NFR-SEC-003; band E additionally RBAC §5.3 condition 3). If the last step-up is older than 5 minutes, Approve opens the step-up dialog first; the decision is saved only after successful step-up, and a failed or cancelled step-up leaves the requisition unchanged and is audited. The requirement is stated next to the Approve button (`aria-describedby`). On mobile the same step-up applies (SR-14, Phase 4 test item). While the IdP is not decided, a MOCK login stub must not satisfy step-up: band D/E Approve is then disabled or labelled MOCK (defect D-20). After the decision: a toast, the route updates, the audit entry is added, and focus returns to the queue. Reminder after 2 business days and escalation after 4 (ODR-003 D6) are shown as route metadata once implemented.

**Responsive.** The aside stacks below xl, with the decision panel moving directly under "What you are approving". The parallel branch stacks below lg. The band ladder becomes 2 columns below lg.

**A11y.** The stepper is an `ol` with level, role, person and status in text. The parallel branch has a text label. The comment hint is linked by `aria-describedby`. Disabled Approve buttons use `aria-disabled="true"` (focusable) and `aria-describedby` pointing to the visible reason (P8-Q-6).

**Acceptance criteria.**
- AC-2.1 Given PR-2026-04193 (€353,250.00), When the band is computed from `approval_policy`, Then band D is highlighted, A–C show "Applies" and E "Not applicable".
- AC-2.2 Given band D, When the route renders, Then the Procurement manager and the Finance controller appear as a labelled parallel branch after the Category manager.
- AC-2.3 Given the viewer is U-012 and the requester is U-007, When the SoD check runs, Then "Passed" is shown with both IDs.
- AC-2.4 Given an empty comment, When Reject or Return is pressed, Then the action is blocked with an error that says how to fix it.
- AC-2.5 Given the viewer is the requester, When the page renders, Then Approve is disabled (`aria-disabled="true"`, still focusable) and its `aria-describedby` points to the visible reason "You cannot approve your own requisition".
- AC-2.6 Given any decision, When it is saved, Then the History tab gains an entry with who, what and when.
- AC-2.7 Given a band D or E requisition and an approver whose last step-up is older than 5 minutes, When they press Approve, Then a step-up re-authentication (password + MFA) is required before the decision is saved; a failed or cancelled step-up saves nothing and is audited (SR-14, RBAC §6.3, NFR-SEC-003).

---

## 3. Invoice exception — `invoice-exception.html`
Route `B/procurement/invoices/{invoiceId}` · LIVE · persona: Sabine Reuter (U-008, FIN).

**Purpose.** Resolve a 3-way-match price variance under ODR-003 D2: show the PO ↔ GR ↔ invoice comparison and the tolerance logic, and route acceptance to two persons.

**Layout regions.** Header (invoice, supplier, exception status, references `MOCK`, due date) → tabs → main: three-way match (3 columns + variance alert), tolerance check (rule rows + result), PO lines with goods receipt, history → aside: variance acceptance (2-step), "What the buyer sees" → data note → states.

**Components.** Match columns, alert (danger), rule rows (pass / fail / result), table, timeline, stepper, textarea, buttons with a disabled reason, notes, `MOCK` badge.

**Data bindings.**
| Element | Binding |
|---|---|
| Invoice † | `invoices.json[IV-100556]`: `.net_amount_eur`, `.tax_amount`, `.gross_amount_eur`, `.variance_eur` †, `.supplier_invoice_no`, `.sap_doc_no`, `.invoice_date`, `.received_date`, `.due_date`, `.match_status`, `.exception_type`, `.ap_clerk_id`, `.resolution` |
| PO † | `purchase_orders.json[4500018769]`: `.net_amount_eur`, `.created_by` (U-014, buyer), `.created_date`, `.incoterm`, `.contract_id`, `.lines[].quantity/delivered_quantity/uom/unit_price/net_amount_eur/delivery_date` |
| Contract context | `contracts.json[CTR-2024-001].price_adjustment` (STEEL_INDEX_QUARTERLY), `.payment_terms_code` |
| Tolerance rules | ODR-003 D2: +2 % and €100 per line, stricter wins; quantity 0 %; > €1,000 needs the buyer's justification plus FIN acceptance. Derived: 2,245.04 / 216,841.04 = 1.04 %; 2,245.04 / 4 lines ⇒ ≥ €561.26 on at least one line |
| Flow | `integration_runs.json[INT-PA-INVEXC]` latest run, `MOCK` |

**States.** Loading; Error; Permission denied (SR-19 with correlation ID); Awaiting buyer (Accept disabled with reason); Ready for acceptance (Accept enabled for a FIN user who is not the PO creator); Resolved (success alert with acceptor, reason and justification; payment block released); MOCK on the SAP document and the notification flow.

**Interactions.** "Request justification" notifies the buyer (no prices in the notification, SR-43). The buyer gets "Propose justification" and never Accept (SOD-03, SR-21). FIN Accept needs a reason and, for > €1,000, a recorded justification. "Reject, request credit note" needs a reason. All actions are audited.

**Responsive.** The match columns stack below lg. The aside stacks below xl. The lines table scrolls horizontally with the first column sticky.

**A11y.** Each rule row states the rule, the measured value and the verdict in text (icon plus pill). The variance alert is `role="status"`. The disabled Accept is linked to its reason.

**Acceptance criteria.**
- AC-3.1 Given IV-100556 and PO 4500018769, When the match renders, Then PO €216,841.04, invoice €219,086.08 and variance €2,245.04 equal the JSON values.
- AC-3.2 Given a header variance of 1.04 % (≤ 2 %) and > €100 overrun, When the tolerance check runs, Then the % rule shows "Within", the € rule "Exceeded" and the result "Blocked — stricter limit applies".
- AC-3.3 Given variance > €1,000 and no buyer justification, When FIN opens the case, Then Accept is disabled with a reason naming ODR-003 D2.
- AC-3.4 Given the viewer is the PO creator (U-014), When the case opens, Then no Accept control exists and "Propose justification" is shown with the SOD-03 explanation.
- AC-3.5 Given goods-receipt quantities equal ordered quantities, When the quantity rule runs, Then it shows "Within".

---

## 4. Supplier 360 — `supplier-360.html`
Route `B/suppliers/{supplierId}` (Overview tab; bank data from the Profile tab) · LIVE · persona: Lea Hoffmann (U-006, supplier manager). The mockup shows exactly what this role may see under `docs/security/rbac-matrix.md` §3.1/§3.2 (rev 2026-12-03, P12-S-1/2/3); other roles follow the field-visibility table below.

**Purpose.** One view of a supplier's commercial, performance, risk and ESG position, its contract, and the bank-data verification state under four-eyes control.

**Layout regions.** Header (name, status, preferred level, Kraljic, location, category rank, SAP vendor `MOCK`; actions) → record tabs (IA §3.6) → four-eyes warning banner → 4 KPI tiles → main: contract card, bank data and four-eyes panel, recent POs → aside: risk drivers, ESG and certificates, AI risk signal, contacts → states.

**Components.** KPI tile (compact), alert (warning), card, definition list, progress bar, masked field with "Show" (step-up), four-eyes 3-step panel, bar rows, badges, AI label, table.

**Data bindings.**
| Element | Binding |
|---|---|
| Header and tiles † | `suppliers.json[SUP-0044]`: `.name`, `.status`, `.preferred_level`, `.kraljic_segment`, `.city`, `.country`, `.primary_category_l1`, `.category_rank`, `.sap_vendor_id`, `.spend_ltm_eur` †, `.spend_share_ltm_pct`, `.spend_fy2025_eur`, `.otd_pct` † (+ `.otd_basis_lines`, target `kpis.json[KPI-009].target`), `.quality_ppm` † (null → "n/a"), `.risk_score` †, `.risk_level`, `.risk_assessed_on` |
| Risk drivers † | `.risk_drivers.financial/geopolitical/supply_dependency/compliance` |
| ESG † | `.esg_score`, `.esg_rating`, `.esg_assessed_on`, `.certifications`, `.class_society_approval` (null → "not recorded"); tenant reference `kpis.json[KPI-018]` |
| Bank data | `.iban_masked` (shown verbatim), `.bank_country`, `.vat_id_masked`, `.payment_terms_code/days`, `.currency` |
| Four-eyes state | `dq_issues.json.issues[DQI-0009]`: `.message_en`, `.severity`, `.suggested_action`, `.status`, `.assigned_role`, `.detected_at`; rule `dq_issues.json.rules[DQ-SUP-003]` |
| Contract † | `contracts.json[CTR-2024-010]`: dates, `.days_to_expiry`, `.notice_period_days`, `.auto_renewal`, values, `.price_adjustment`, `.payment_terms_code`, `.owner_user_id`, savings, `.consumed_eur`, `.consumption_pct` †. Values, savings and consumed amounts only for roles with contract-price access (see table); SUP sees "—" / "Restricted" |
| Recent POs | `purchase_orders.json[supplier_id=SUP-0044]` (14 in sample), latest 5; invoices `invoices.json[supplier_id=SUP-0044]` (14, of which 4 had resolved exceptions). Not shown to SUP (RBAC §3.1 PO "—"): the card shows a restricted note instead |
| AI signal | `ai_insights.json[AIX-0052]`: title, explanation, confidence, status, evidence_refs, method |

**Field visibility per role (RBAC §3.1, §3.2, §6.1; rev 2026-12-03).** The server omits restricted fields from the response; the UI shows "—" with a "Restricted" text, never a blurred value.

| Field / action | SUP | FIN | PM | STB / CAT | OPB | AUD | EXE |
|---|---|---|---|---|---|---|---|
| Bank data (IBAN, holder) | masked | masked | masked | — | — | masked | — |
| Reveal active IBAN (step-up, 60 s, audited) | — | **yes** (only role) | — | — | — | — | — |
| Reveal pending bank change | own request only | yes (checker) | — | — | — | — | — |
| Record call-back attestation (maker, SOD-02) | **yes** | — | — | — | — | — | — |
| Approve bank change (checker, step-up) | — (maker) | yes, ≠ maker | — | — | — | — | — |
| Contract terms (dates, notice, renewal) | yes | yes | yes | yes (c) | yes (c) | yes | — |
| Contract values, prices, savings, consumed € | — "Restricted" | yes | yes | yes (c) | yes (c) | yes | — |
| Consumption % | yes | yes | yes | yes | yes | yes | — |
| Recent POs incl. amounts | — (card restricted) | yes | yes | yes (c) | yes (c) | yes | — |
| Spend LTM, OTD, risk, ESG tiles | yes (supplier KPIs) | yes | yes | yes | yes | yes | aggregated only |

The data steward (DST) has no bank-data transactions (RBAC §3.11): the dataset value `DQI-0009.assigned_role = data steward` is DQ triage only and never makes DST the call-back maker.

**States.** Loading; Error; Not found / other tenant (identical, SR-19); Bank data hidden (masked only; Show of the active IBAN is Finance-only, shown to SUP as a disabled action with its reason); Four-eyes pending (shown); Change request pending (spec: banner, masked side-by-side diff old ↔ new, requester identity, call-back attestation, no approve button for the maker, SR-20/44); Reveal (SR-07: step-up, 60 s countdown, re-mask, history entry); MOCK on the SAP vendor ID.

**Interactions.** "Show" active IBAN (Finance controller only) → step-up modal (SR-14) → 60 s reveal; for SUP the control is `aria-disabled` with the visible reason "Requires Finance controller". A SUP may reveal only the pending change they requested themselves. "Record call-back" (maker = Supplier manager, SOD-02) → form with who, when and the number used from pre-change master data. Approve (checker; Finance controller, a different person, step-up). Accept or Dismiss on the AI signal (audited). Tabs are routes.

**Responsive.** Tiles reflow (4 → 2 → 1). The four-eyes steps stack below lg. The aside stacks below xl.

**A11y.** The masked IBAN uses monospace and has an accessible description "masked, last 4 digits 1834". Reveal countdown announced politely. Risk bars include numeric values.

**Acceptance criteria.**
- AC-4.1 Given SUP-0044, When the tiles render, Then spend LTM €3.89 M, OTD 73.7 %, risk 31 / 100 and ESG 61 equal the JSON values, and quality shows "n/a" because `quality_ppm` is null.
- AC-4.2 Given DQI-0009 is OPEN, When the supplier opens, Then a warning banner names the issue, the rule and the blocking consequence, and the four-eyes panel shows Detected (done), Call-back (pending) and Approval (not started).
- AC-4.3 Given any role, When bank data is shown in lists, cards or tooltips, Then only the masked value appears. Reveal of the active IBAN is available to the Finance controller only, requires step-up and lasts 60 s; a Supplier manager sees Show disabled with the reason and can reveal only their own pending change.
- AC-4.4 Given the Supplier manager who recorded the call-back (maker), When they view step 3, Then no approve control exists and the reason is shown; the checker is a Finance controller ≠ maker.
- AC-4.5 Given contract CTR-2024-010, When the card renders, Then consumption 63.0 % is shown as text and as a bar.
- AC-4.6 Given the viewer is a Supplier manager, When the supplier opens, Then contract values, savings, consumed amounts and PO amounts are not in the response and show "—" / "Restricted" (RBAC §3.1).
- AC-4.7 Given DQI-0009 is assigned to the data steward in the dataset, When the four-eyes panel renders, Then step 2 names the Supplier manager as maker (SOD-02).

---

## 5. Data Integration Center — `data-integration-center.html`
Route `B/integrations` · LIVE · persona: Felix Brandt (U-009, TA).

**Purpose.** Make integration health and data quality visible and honest: all adapters are MOCK, failures and DQ holds are not hidden.

**Layout regions.** Header → MOCK-only info alert → 4 KPI tiles → connector table → DQ run (rules + issues, `col-8`) + batch hold check (`col-4`) → failed and warning runs table → Power BI MOCK embed placeholders → states.

**Data bindings.**
| Element | Binding |
|---|---|
| Tiles † | `kpis.json[KPI-021]`, `count(integration_runs.json.runs)` (296), `count(runs[status=FAILED])` (3), `kpis.json[KPI-020]`; meta: counts by status, `dq_issues.json.run.records_failed/records_checked/open_issues` |
| Connectors | `integration_runs.json.integrations[]`: `system`, `object`, `direction`, `schedule_utc_hours`, `schedule_note`, `mode`, `capability_label`, `connection`; latest run per `integration_id`: `started_at`, `status`, `records_read/written/rejected` |
| DQ | `dq_issues.json.run` (`run_id`, `source`, `stages`, times, `rules_executed`); `rules[]` (`rule_id`, `name_en`, `pass_rate_pct`); issue counts by `issues[].status` |
| Hold check | run `dq_issues.json.run.integration_run_id` → read 63, rejected 3 → 4.8 % vs ODR-003 D3 > 2 % |
| Failed / warning runs | `runs[status≠SUCCESS]` (13), `message` |
| Power BI | `integrations[system=Power BI]` + latest run |

**States.** Loading; Empty (no connectors: "New connectors start in MOCK mode"); Error; Permission denied (read-only for PM/FC; settings TA only); MOCK (every row, badge plus INTERACTIVE DEMO label from data); On hold (spec: batch status "On hold" / "Ladelauf angehalten" with "Fix and reprocess" and "Release with justification — second person", SOD-07); invalid source counts shown as "— (src −1)".

**Interactions.** Row → connector detail (secrets write-only, SR-08; test connection; logs). Switching mode to LIVE requires an approved DR and typing `LIVE` (SR-24). Rule row → rule detail with failing records (quarantine view with masked bank fields, SR-38). Re-run a failed job (audited).

**Responsive.** The connector table scrolls horizontally with a sticky first column. The DQ and hold cards stack below lg.

**A11y.** Status as text. The pass-rate bars carry values. Messages are full text, not tooltips.

**Acceptance criteria.**
- AC-5.1 Given 11 integrations with `mode = MOCK`, When the overview renders, Then every row shows a visible `MOCK` badge and no row claims LIVE.
- AC-5.2 Given 296 runs (283 success, 10 warning, 3 failed), When the tiles render, Then the counts equal the JSON values and KPI-021 shows 99.0 %.
- AC-5.3 Given a batch whose quarantined share exceeds 2 %, When the hold rule is evaluated, Then the batch shows "On hold" and no record reaches analytics (ODR-003 D3). The current dataset violates this (defect D3).
- AC-5.4 Given a negative or inconsistent count in a run, When it is displayed, Then it is flagged, not shown as a number.
- AC-5.5 Given the Power BI tiles, When rendered in Phase 1, Then they are MOCK placeholders with the frame-src note (SR-36).

---

## 6. AI insights — `ai-insights.html`
Route `B/ai/classification` (with Anomalies and Recommendations preview) · INTERACTIVE DEMO · persona: Dr. Katrin Albers (U-001, PM), **view only** (rev 2026-12-03, P12-S-4). RBAC §3.6 gives PM `V` on classification/anomaly suggestions: every Confirm, Classify manually, Accept and Dismiss is shown `aria-disabled` with the visible reason. Decisions belong to OPB/STB/CAT for their own categories (CAT incl. bulk confirmation ≥ 0.90), FIN for invoice anomalies, SUP for supplier data and REQ for own requisition lines. The decision-enabled layout is the same for those roles, filtered to their scope.

**Purpose.** Human-in-the-loop review of AI classification suggestions by ODR-003 D4 confidence band, plus triage of anomalies and savings ideas. Nothing takes effect without a human decision.

**Layout regions.** Header → tabs → AI-generated info alert (method, in-platform only, external model off, placeholder evaluation) → 4 band tiles → main: HIGH band table with bulk toolbar and sampling prompt; MEDIUM cards with top suggestions; LOW empty state → aside: anomalies and recommendations cards; `_eval` note → states.

**Data bindings.**
| Element | Binding (`ai_insights.json.insights[]`) |
|---|---|
| Band tiles † | `count(confidence_band=HIGH)` 11, `=MEDIUM` 5, `=LOW` 0; open = status NEW or UNDER_REVIEW (7 / 4); `count(type=ANOMALY, status=NEW)` 14; Σ `estimated_impact_eur` of new savings opportunities |
| HIGH table | `type=CLASSIFICATION_SUGGESTION, confidence_band=HIGH, status∈{NEW, UNDER_REVIEW}`: `id`, `title_en`, `explanation_en`, `suggested_category_l2` (+ `categories.json` name), `confidence`, `evidence_refs`, `status` |
| MEDIUM cards | same for MEDIUM, plus `alternatives[].category_l2` as further options |
| Side cards | AIX-0036, AIX-0031, AIX-0037, AIX-0059: `type`, `title_en`, `explanation_en`, `confidence`, `estimated_impact_eur`, `evidence_refs`, `status` |
| Labels | `label` / `ai_generated`, `method`, `decision_policy`; evaluation `ai_insights.json.evaluation.classification_placeholder_accuracy`. `_eval` is never displayed |

**States.** Loading; Empty (nothing to review); Feature off (tenant has not enabled AI; external model needs opt-in and a DPA, SR-05); Permission denied; Sampling pending (bulk Confirm disabled until ≥ 1 random sample opened); LOW band empty (no suggestion shown); Auto-apply mode (spec only, Phase 9: "AI-applied" badge with Revert, two-person enablement, never for requisitions, approvals, payments or bank data).

**Interactions.** (Decision roles only, see persona note; PM is view only.) Bulk-confirm the pre-selected HIGH items after sampling. Deselect individual rows. MEDIUM items: choose among suggestions, Confirm, or Classify manually. Accept or Dismiss on anomalies and ideas. Every decision records reviewer and time.

**Responsive.** The MEDIUM cards become 1 column below lg. The aside stacks below xl. In the table, confidence sits in the first data column so it never scrolls out of view.

**A11y.** The confidence bar always carries the number. The "AI-generated" label is text. The selection count is announced. The sampling prompt is linked to the disabled Confirm.

**Acceptance criteria.**
- AC-6.1 Given any AI output, When it is displayed, Then it shows "AI-generated", a numeric confidence, source references, and Accept / Reject or Dismiss (SR-04).
- AC-6.2 Given 7 open HIGH suggestions, When the reviewer has not sampled, Then "Confirm 7 selected" is disabled with the sampling prompt as its reason.
- AC-6.3 Given a MEDIUM suggestion with alternatives (AIX-0007 → HYD-04 / ELA-02), When the card renders, Then all options are listed and none is applied until Confirm.
- AC-6.4 Given confidence < 0.60, When the line is reviewed, Then no suggestion is shown (0 in the current dataset).
- AC-6.5 Given the tenant's external-model setting is off, When the page renders, Then the alert states in-platform processing only.
- AC-6.6 Given the viewer is a Procurement manager, When the page renders, Then no AI decision can be made: Confirm, Classify manually, Accept and Dismiss are `aria-disabled` and linked to the "View only" reason (RBAC §3.6).

---

## 7. Spec only — mockup not produced in Phase 1

### 7.1 Purchase orders — `B/procurement/orders`, `B/procurement/orders/{poId}` (spec only — mockup not produced in Phase 1)
- **Purpose:** track POs, delivery and invoice status, and SAP sync.
- **Regions:** header (count, open value) → filters (status, plant, supplier, overdue, off-contract) → KPI strip → dense table → row drawer; detail page with lines, confirmations, GR/invoice status, SAP status `MOCK`, history.
- **Bindings:** `purchase_orders.json`: `po_number`, `created_date`, `supplier_name`, `plant_id`, `net_amount_eur`, `status`, `approval_status`, `is_overdue`, `off_contract`, `retroactive`, `split_order_suspect`, `contract_id`, `lines[]`; invoices via `invoices.json.po_number`.
- **States:** loading, empty, error, permission (requester: own POs, no negotiated prices, SR-10), MOCK.
- **Change rule:** PO change re-approval per ODR-003 D5 (> 10 % or > €5,000 cumulative, band crossing, supplier or currency change).
- **AC:** Given a PO flagged `split_order_suspect`, When listed, Then a text badge and a link to the AI anomaly (AIX-0037) appear. Given a value increase of more than €5,000 against the last approved value, When saved, Then re-approval starts and only the missing approvers are added.

### 7.2 KPI management — `B/kpis`, `B/kpis/{kpiId}`, `B/kpis/targets` (spec only — mockup not produced in Phase 1)
- **Purpose:** KPI catalogue with definition, owner, value and RAG; detail with formula, lineage and trend; target setting.
- **Bindings:** `kpis.json`: `id`, `name_en/de`, `unit`, `display_format`, `polarity`, `target`, `amber_tolerance`, `value`, `status`, `period`, `comparison_*`, `by_plant`, `trend`, `trend_note`, `owner_persona`, `source_files`; definitions from `docs/product/kpi-definitions.md`.
- **States:** snapshot KPIs show "no monthly history in the demo dataset" (`trend_note`) instead of an empty chart.
- **Targets:** editable by PM and FC only, audited, with before/after values.
- **AC:** Given KPI-021, When shown anywhere, Then its name includes "(MOCK)". Given a target edit, When saved, Then an audit entry with before and after values exists and RAG is recomputed with the `rag_rule`.

### 7.3 Admin roles — `B/admin/roles`, `B/admin/roles/{roleId}` (spec only — mockup not produced in Phase 1)
- **Purpose:** role catalogue and permissions from the RBAC matrix (P1-006), with assigned users.
- **Bindings:** roles and permissions from `docs/security/rbac-matrix.md`; users from `tenant.json.users[].rbac_role`, `approval_limit_eur`, `approver_attribute`.
- **Rules:** read-only for AU; no custom role may grant approve to the Tenant Admin (RBAC §1). Approval limits follow ODR-003 D1. Changes need step-up (SR-14) and are audited. SoD conflicts (e.g. PO creator plus invoice-exception approver, SOD-03) are flagged before saving.
- **States:** loading, empty, error, access denied (SR-19).
- **AC:** Given a change that gives one user both buyer and Finance-controller acceptance rights in the same scope, When saved, Then a blocking SoD warning names the rule. Given an AU user, When the page opens, Then no edit controls exist (SR-23).

---

## 8. Traceability
| Screen | FR / UC (PRD) | SR (P1-006) | ODR-003 |
|---|---|---|---|
| Spend overview (en/de) | FR spend analytics, KPI; FR-ADM-014 | SR-01, 02, 10, 11, 33, 34, 36 | — |
| Requisition approval | UC-02 approvals; NFR-SEC-003 | SR-01, 12, 14, 18, 21, 22 | D1, D6 |
| Invoice exception | UC-04 3-way match | SR-01, 02, 18, 21, 22, 43 | D2 |
| Supplier 360 | supplier management, risk/ESG | SR-01, 02, 04, 06, 07, 14, 19, 20, 22, 44 | D4 |
| Data Integration Center | FR-DIC-001, FR-ETL-006 | SR-02, 08, 24, 36, 38, 39 | D3 |
| AI insights | FR-AI-001, 008 | SR-04, 05 | D4 |

Open data and design defects found while building the mockups are listed in the P1-008 employee report (D1–D3, F1–F5).
