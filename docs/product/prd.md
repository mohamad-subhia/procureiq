# ProcureIQ — Product Requirements Document (PRD)

| Field | Value |
|---|---|
| Document ID | P1-001 |
| Product | ProcureIQ — Intelligent Procurement & Digitalization Platform |
| Positioning | Procurement Integration & Intelligence Layer |
| Owner | chief-product-officer (VHQ-005) |
| Independent reviewers | senior-business-analyst (round 1: APPROVE WITH CHANGES, `evidence/phase-1/review-P1-001-ba.md`; round 2 on v1.1: APPROVE WITH CHANGES, `evidence/phase-1/review-P1-001-P1-007-ba-2026-12-03.md`; re-check of v1.2 in `evidence/phase-1/recheck-round2-d8dd652.md`: PASS WITH CONDITIONS, round-3 fixes committed in `ec1cd0c`; round-3 re-check `evidence/phase-1/recheck-round3-ec1cd0c.md`: PASS WITH CONDITIONS, M-1 fixed); qa-lead (review pending) |
| Phase | 1 — Product Design & Design System (branch `phase-1/product-design`) |
| Version / date | 1.2 (revision 2) · 2026-12-04. Previous: 1.1 (revision 1) · 2026-12-03, committed in `8d65eb1`; 1.0 (draft for review) · 2026-12-02 |
| State | v1.0 and v1.1: IMPLEMENTED (authored and committed; v1.1 in `8d65eb1`). v1.2: committed in `d8dd652` (v1.2 content); revision 2026-12-04 adds round-3 wording fixes, committed in `ec1cd0c`. Not INDEPENDENTLY VERIFIED; not ACCEPTED. Per-defect changes: Section 10. |

**Reading guide.** Section 1–3 explain *why* and *for whom* (Section 3.12 is the canonical role catalogue). Section 4 is the functional contract per capability. Section 5 is the non-functional contract. Section 6 contains enterprise use cases with testable acceptance criteria. Section 7 defines the public website and its boundary. Section 8 covers release scope, metrics, assumptions, constraints, exclusions and open questions. Section 10 is the revision history.

**Honesty statement.** As of this document, **no ProcureIQ capability is LIVE and no capability is an INTERACTIVE DEMO**: Phase 1 produces specifications and static HTML mockups only, which are neither. All market figures and value numbers in this document are **hypotheses or estimates** and are labelled as such. No price has been validated with customers. All data examples use the fictional demo tenant **Nordic Marine Industries GmbH** and synthetic data.


---

## 1. Vision, mission and positioning

### 1.1 Vision
Every manufacturing company can run procurement on trusted, connected data — and act on it — without replacing the ERP it already depends on.

### 1.2 Mission
ProcureIQ connects the fragmented procurement landscape of mid-market and enterprise manufacturers (ERP, spreadsheets, supplier data, BI and workflow tools), turns it into one governed, auditable procurement data layer, and adds workflow, analytics and AI on top so that procurement teams make faster, better-documented decisions.

### 1.3 Positioning statement
> **For** procurement leaders and their teams in DACH and Nordic manufacturing companies with €100 M–5 B revenue
> **who** run SAP or another ERP but still steer procurement through spreadsheets, disconnected tools and manual reconciliation,
> **ProcureIQ is** a Procurement Integration & Intelligence Layer
> **that** sits on top of the existing ERP, integrates procurement data from all sources with transparent data quality, and adds governed workflows, spend and supplier intelligence, KPI management and explainable AI.
> **Unlike** full procurement suites that ask the customer to move transactional processes onto a new system of record, and unlike point solutions that solve one slice (e.g. only analytics or only supplier onboarding),
> **ProcureIQ** keeps the ERP as the financial system of record, is live on the customer's own data quickly, and covers the integration-to-insight-to-action loop in one tenant-isolated, audit-ready platform with German and English from day one.

### 1.4 System-of-record principle (binding product rule)
| Data / process | System of record | ProcureIQ role |
|---|---|---|
| Purchase orders, goods receipts, invoices, payments, vendor financial master (company-code data, bank data) | Customer ERP (e.g. SAP) | Mirror (read), enrich, analyse; optional hand-over of new documents to ERP via adapter |
| Requisition intake, approval workflow metadata, approval evidence | ProcureIQ | Owns; hands approved demand to ERP or creates native POs for tenants without ERP purchasing |
| Supplier qualification, certificates, performance evaluations, risk assessments, development actions | ProcureIQ | Owns |
| KPI definitions, targets, data quality rules, spend taxonomy mappings, AI classification decisions | ProcureIQ | Owns |
| RFQs, supplier quotations, quotation comparisons and award decisions (v1.2) | ProcureIQ | Owns; the award hands over to the ERP as purchase requisition/PO in Integrated mode or creates a native PO |
| Contract records: metadata, ceilings, consumption tracking, expiry/notice alerts, contract documents (v1.2) | ProcureIQ; in Integrated mode the ERP outline agreement/conditions stay SoR for ERP call-off pricing | Owns the contract record; mirrors the ERP outline-agreement number and ERP-side consumption |
| Procurement projects, change requests, requirements, UAT and training records (v1.2) | ProcureIQ | Owns; does not replace the customer's enterprise project-portfolio or ALM tools |
| Dashboards in the customer's BI tool | Customer BI (e.g. Power BI) | Supplies certified datasets |

Two operating modes per tenant, configurable by Tenant Admin: **Integrated mode** (ERP is SoR for PO/GR/invoice; ProcureIQ mirrors and hands over) and **Native mode** (ProcureIQ runs the full requisition → PO → GR → invoice flow, for tenants or plants without an ERP purchasing module). The demo tenant runs Integrated mode against a MOCK SAP adapter.

### 1.5 Differentiation (by category, neutral)
| Alternative category | What it typically does well | Where ProcureIQ differs |
|---|---|---|
| Full source-to-pay suites | Broad transactional coverage | ProcureIQ does not require migrating transactions off the ERP; shorter path to value on existing data; integration and data quality are first-class, visible capabilities |
| ERP-native procurement modules | Tight financial integration | ProcureIQ adds cross-source analytics, supplier intelligence, KPI governance and AI across multiple ERPs/plants and non-ERP data |
| Spend analytics point tools | Deep analysis | ProcureIQ closes the loop from insight to action (workflow, supplier actions, initiatives) with an audit trail |
| Supplier management point tools | Onboarding and compliance | ProcureIQ links supplier data to spend, KPIs and purchasing activity |
| Generic BI / self-built data warehouses | Flexibility | ProcureIQ ships a procurement data model, KPI catalogue, DQ rules and taxonomy mappings out of the box and feeds the customer's BI rather than competing with it |
| Generic workflow / RPA tools | Automation | ProcureIQ provides procurement-specific, auditable workflows and exposes events to the customer's automation tools |

Differentiating principles: (1) ERP stays; (2) data quality is visible, never hidden; (3) every state change is audited; (4) AI is explainable, human-in-the-loop and opt-in for external models; (5) status labels (LIVE / INTERACTIVE DEMO / PLANNED / FUTURE) are shown honestly in product and marketing; (6) German and English as equal first-class languages; (7) white-label ready for consultancies and shared-service centres.

---

## 2. Target customers, buying centre, value and packaging

### 2.1 Ideal customer profile (ICP)
| Attribute | ICP definition |
|---|---|
| Region | DACH (DE, AT, CH) primary; Nordics (SE, DK, NO, FI) secondary; adjacent Baltic/Polish plants of these groups in scope |
| Industry | Discrete manufacturing: machinery and plant engineering, marine and shipbuilding, automotive suppliers, electrical equipment, metal processing |
| Revenue | €100 M – €5 B |
| Employees | roughly 500 – 20,000 (estimate derived from revenue band; not a qualifying criterion) |
| Procurement team | 5 – 150 procurement FTE (estimate) |
| IT landscape | SAP ECC or S/4HANA (most common expected), sometimes multiple ERPs after acquisitions; Microsoft 365 with Power BI and Power Automate present |
| Pain trigger | ERP migration or harmonisation, new CPO, cost-reduction programme, supply-chain due-diligence obligations, audit findings, M&A integration |
| Disqualifiers | Requirement to replace ERP purchasing entirely in year 1; no willingness to share ERP extracts; data residency outside the EU required |

Segments: **S1 Mid-market** (€100–500 M, single ERP, 1–5 plants; demo tenant Nordic Marine Industries GmbH at €480 M is S1); **S2 Upper mid-market** (€500 M–1.5 B, multi-plant, often multi-ERP); **S3 Enterprise** (€1.5–5 B, multi-country, shared-service centre, strict security review).

### 2.2 Buying centre
| Role | Typical title | Interest | Decision weight (hypothesis) |
|---|---|---|---|
| Economic buyer | CPO / Head of Procurement | Savings, transparency, team productivity | Decides |
| Co-sponsor | CFO / Finance Controller | Spend control, compliance, working capital | Strong influence / budget |
| Technical gate | CIO / IT architect / SAP CoE lead | ERP safety, integration effort, security | Veto |
| Security & privacy gate | CISO, Data Protection Officer | ISO 27001-aligned controls, GDPR, data residency | Veto |
| Works council (DE/AT) | Betriebsrat | Employee monitoring concerns (user analytics, AI) | Co-determination; can delay |
| Users / champions | Category managers, buyers | Daily usability, less spreadsheet work | Influence |
| Procurement of the software | Indirect procurement buyer | Contract terms, DPA, exit | Process gate |

Product implications: Trust Centre (Section 7), works-council-friendly defaults (no individual performance ranking of employees; user analytics aggregated), audit exports, and EU-only data processing are sales prerequisites, not extras.

### 2.3 Business value — quantified hypotheses
All values below are **hypotheses** to be validated in pilots; none is a measured result. Baselines are measured per tenant during onboarding.

| ID | Value hypothesis | Mechanism | Measurement method |
|---|---|---|---|
| VH-01 | Spend visibility: ≥ 90 % of addressable spend classified to taxonomy level 2 within 8 weeks of first data load | ETL + DQ + AI classification | Classified spend / total spend in cube |
| VH-02 | Maverick spend reduced by 20–40 % (relative) within 12 months | Maverick detection, contract coverage, guided requisitions | Maverick spend % KPI, before/after |
| VH-03 | Requisition-to-PO cycle time reduced by 25–50 % | Configurable approvals, mobile approvals, delegation | PO cycle time KPI median |
| VH-04 | Invoice first-time-match rate improved by 10–20 percentage points | 3-way match visibility, exception queue, duplicate detection | First-time-match % KPI |
| VH-05 | 30–60 % less analyst time on monthly procurement reporting | Certified datasets, KPI catalogue, Power BI feed | Time survey before/after (self-reported, labelled as such) |
| VH-06 | Identified savings potential of 1–3 % of addressable spend in year 1 | Consolidation, price variance, tail spend analysis | Savings initiative pipeline (identified vs realised) |
| VH-07 | Supplier onboarding lead time reduced by 30–50 % | Self-service onboarding, document expiry tracking | Onboarding lead time median |
| VH-08 | Audit preparation effort reduced by ≥ 50 % | Append-only audit trail, exports | Hours per audit request (self-reported) |

Illustrative example only (not a forecast): for Nordic Marine Industries GmbH (€480 M revenue), if addressable external spend were 55 % of revenue (assumption), a 1 % realised saving would equal ≈ €2.6 M per year.

### 2.4 Pricing and packaging hypothesis
No price point has been validated. Tiers and value metric are hypotheses to test in at least five discovery interviews (see Q-01).

| Tier (hypothesis) | Target segment | Included capabilities | Value metric hypothesis |
|---|---|---|---|
| **Insight** | S1 starting with analytics | Data Integration Center (file/API), ETL & DQ, Spend Analytics, KPI Management, Power BI dataset export, Enterprise Security & Administration (base) | Annual platform fee by band of spend under analysis |
| **Professional** | S1–S2 | Insight + Procurement Management, Supplier Management, Power Automate events, AI classification and anomaly detection, Project & Change Management | Platform fee + named-user bands |
| **Enterprise** | S2–S3 | Professional + SAP Integration adapter, SSO/SCIM, advanced audit exports, white-label, multiple ERPs, sandbox tenant, AI assistant, premium support | Custom; platform fee + spend band + user bands |
| Add-ons | All | Additional ERP connectors, additional sandbox tenants, extended data retention, partner white-label | Per add-on |

Packaging rules: status labels apply on pricing pages (a tier may not advertise a PLANNED capability as available); integrations to external systems are sold only once LIVE for that tenant or clearly as INTERACTIVE DEMO in pilots.

---

## 3. Personas

Exact permissions per role are defined in the RBAC matrix (P1-006). The "primary role" maps each persona to a default role; the canonical role codes are listed in Section 3.12. Names below are fictional demo users of Nordic Marine Industries GmbH (dataset users U-001–U-010).

### P-01 Procurement Manager / CPO — "Dr. Katrin Albers, CPO"
- **Primary role:** `procurement_head`. Location: Kiel HQ.
- **Goals:** reduce cost and risk; demonstrate procurement's contribution to EBIT; steer team and categories by KPIs.
- **Pains:** monthly numbers assembled manually from SAP extracts and spreadsheets; conflicting KPI definitions between plants; little early warning on supplier risk.
- **Top tasks:** review KPI cockpit; approve high-value requisitions; approve KPI definitions and targets; review savings pipeline; prepare board reporting.
- **Key screens:** Executive/Procurement cockpit, KPI catalogue and detail, Savings initiatives, Approvals inbox, Supplier risk overview.

### P-02 Strategic Buyer — "Jonas Wendt, Strategic Buyer Steel & Plates"
- **Primary role:** `buyer_strategic`.
- **Goals:** negotiate frame contracts; consolidate suppliers; secure capacity for steel plates and profiles.
- **Pains:** contract coverage unknown; price history scattered across plants; tender preparation by spreadsheet.
- **Top tasks:** analyse category spend and price variance; check contract coverage; run RFQs and compare supplier quotations; maintain framework contracts and react to expiry alerts; create savings initiatives; evaluate supplier performance before negotiations.
- **Key screens:** Spend explorer (category drill-down), Price variance analysis, Supplier 360, Contracts coverage view, RFQ and quotation comparison, Contract record, Initiatives board.

### P-03 Operational Buyer — "Marta Kowalska, Operational Buyer, Gdańsk plant"
- **Primary role:** `buyer_operational`.
- **Goals:** convert demand into orders fast and correctly; keep deliveries on time.
- **Pains:** incomplete requisitions; chasing approvals; handing data manually into SAP; resolving invoice mismatches.
- **Top tasks:** process requisition queue; create/hand over POs; record or verify goods receipts; resolve match exceptions; expedite late deliveries.
- **Key screens:** Requisition worklist, PO detail and timeline, Goods receipt, Match exceptions queue, Late deliveries list.

### P-04 Category Manager — "Henrik Sørensen, Category Manager Electrical & Automation"
- **Primary role:** `category_manager`.
- **Goals:** own category strategy; classify spend correctly; identify savings and risk per category.
- **Pains:** wrong or missing material groups in ERP; tail spend invisible; no single taxonomy across plants.
- **Top tasks:** review spend by category; review AI classification suggestions; maintain taxonomy mapping; segment suppliers (Kraljic); publish category KPIs.
- **Key screens:** Spend explorer, Taxonomy mapping, AI classification review queue, Supplier segmentation matrix, Category scorecard.

### P-05 Supplier Manager — "Lea Hoffmann, Supplier Quality & Development"
- **Primary role:** `supplier_manager`.
- **Goals:** qualified, compliant and performing supply base; no expired certificates; documented due-diligence.
- **Pains:** certificates tracked in e-mail folders; performance discussed without data; bank-data change requests by e-mail (fraud risk).
- **Top tasks:** onboard and qualify suppliers; track certificate expiry; run quarterly scorecards; manage development actions; assess supply-chain risk.
- **Key screens:** Supplier list and 360, Onboarding workflow, Documents and expiries, Scorecards, Risk assessment, Development actions.

### P-06 Requester — "Tobias Krüger, Production Engineer, Rostock plant"
- **Primary role:** `requester`. Occasional user, often on tablet or phone on the shop floor.
- **Goals:** get what is needed quickly without learning procurement rules.
- **Pains:** does not know which supplier or contract to use; no status visibility; rejected requests for formal errors.
- **Top tasks:** create requisition (guided, from catalogue or free text); attach quotes; track status; confirm receipt.
- **Key screens:** Request wizard, My requests, Request detail timeline, Notifications.

### P-07 Finance Controller — "Sabine Reuter, Head of Controlling"
- **Primary role:** `finance_controller`.
- **Goals:** spend in budget; accruals correct; payment terms adhered to; compliant approvals.
- **Pains:** commitments visible too late; inconsistent cost-centre assignment; duplicate payments risk.
- **Top tasks:** budget/commitment view by cost centre; co-approve requisitions above €250,000 (band D, in parallel with the Procurement Manager) and budget overruns in any band; accept invoice variances with reason (never on a PO she created, SOD-03); act as checker for supplier bank-data changes; review duplicate-invoice alerts; validate financial KPIs; review payment-term compliance.
- **Key screens:** Commitments by cost centre, Approvals inbox, Anomalies (duplicates), Payment-term compliance KPI, Exports.

### P-08 Tenant Admin — "Felix Brandt, IT Business Partner Procurement"
- **Primary role:** `tenant_admin`.
- **Goals:** secure, correctly configured tenant; working integrations; low support effort.
- **Pains:** manual user management; unclear integration failures; audit questions about who can do what.
- **Top tasks:** manage users, roles, org units; configure SSO; configure connectors and schedules; monitor data loads and DQ; apply branding; manage API keys and retention policies.
- **Key screens:** Admin: users and roles, Org structure, Data Integration Center, Connection detail and run history, Branding, Security settings, Audit log.

### P-09 Auditor / Compliance Officer — "Ingrid Lund, Internal Audit"
- **Primary role:** `auditor` (read-only, time-boxed access).
- **Goals:** verify segregation of duties, approval compliance and data integrity.
- **Pains:** evidence collected manually; approvals not traceable; system changes undocumented.
- **Top tasks:** search audit log; export evidence packages; review SoD violations; review configuration change history; verify AI decision logs.
- **Key screens:** Audit log explorer, SoD report, Evidence export, Configuration history, AI register.

### P-10 Executive — "Michael Jansen, CFO / Managing Director"
- **Primary role:** `executive` (read-only dashboards). May additionally carry the `board_approver` attribute, which allows approval of band E requisitions (> €1,000,000) routed to him and nothing else (RBAC §5.3, CISO decision 2026-12-02). Tenants that do not assign the attribute use the ODR-003 D1 fallback (a Finance Controller with a board-level band-E limit approves; the Executive receives an FYI notification).
- **Goals:** procurement contribution to margin and risk position at a glance.
- **Pains:** reports arrive late and inconsistent; no drill-down.
- **Top tasks:** view executive cockpit on desktop or phone; read top risks and savings; open a drill-down (aggregate level); receive monthly digest; approve band E commitments if he holds `board_approver`.
- **Key screens:** Executive cockpit (responsive), KPI detail (read-only), Top risks, Savings summary.

### P-11 Supplier Contact (external, secondary) — "Supplier sales coordinator"
- **Primary role:** `supplier_external` (separate external identity type, scope = own supplier record only; RBAC §3.8). Phase 5; Should; depends on open CEO question Q-09.
- **Goals:** complete onboarding quickly; upload certificates; see own scorecard.
- **Top tasks:** fill onboarding questionnaire; upload documents; submit a bank-data change *request* (never view or edit active bank data); acknowledge scorecard.
- **Key screens:** Supplier portal: onboarding form, documents, scorecard (read-only).

### 3.12 Role catalogue (canonical role codes)
The machine codes below are the canonical identifiers for API, permission tests, audit records and the acceptance criteria in Section 6 (architect review of P1-006 D-07; RBAC §1 uses them as machine codes). Permissions, scopes and the MFA requirement are defined **only** in `docs/security/rbac-matrix.md` §1 (single source of truth); the MFA column below is a copy for reading convenience and the RBAC matrix wins on any difference. German display names follow `docs/product/glossary.md` §I.

| Code | Display name (en / de) | Persona | RBAC short | MFA (RBAC §1) | May carry approval attributes |
|---|---|---|---|---|---|
| `requester` | Requester / Bedarfsanforderer(in) | P-06 | REQ | tenant policy | `cost_center_approver` |
| `buyer_operational` | Operational Buyer / Operative(r) Einkäufer(in) | P-03 | OPB | tenant policy | `cost_center_approver` |
| `buyer_strategic` | Strategic Buyer / Strategische(r) Einkäufer(in) | P-02 | STB | yes | `cost_center_approver` |
| `category_manager` | Category Manager / Warengruppenmanager(in) | P-04 | CAT | yes | `cost_center_approver`; approves band B for own categories by role |
| `supplier_manager` | Supplier Manager / Lieferantenmanager(in) | P-05 | SUP | yes | `cost_center_approver` |
| `procurement_head` | Procurement Manager / Head of Procurement / Einkaufsleiter(in) | P-01 | PM | yes | approves band C by role |
| `finance_controller` | Finance Controller / Controller(in) | P-07 | FIN | yes | approves band D and budget overruns by role; band-E limit only under the ODR-003 fallback |
| `tenant_admin` | Tenant Admin / Mandantenadministrator(in) | P-08 | TA | yes | none (TA cannot approve) |
| `auditor` | Auditor / Prüfer(in) (Interne Revision) | P-09 | AUD | yes | none (read-only, time-boxed) |
| `executive` | Executive / Geschäftsführung | P-10 | EXE | yes | `board_approver` (band E only, RBAC §5.3) |
| `supplier_external` | Supplier Contact / Lieferantenkontakt (extern) | P-11 | SXT | yes | none (external identity type) |
| `ap_clerk` | AP clerk / Kreditorenbuchhalter(in) | supporting | APC | tenant policy | none |
| `warehouse_clerk` | Warehouse clerk / Lagermitarbeiter(in) | supporting | WHC | tenant policy | `cost_center_approver` |
| `quality_inspector` | Quality inspector / Qualitätsprüfer(in) | supporting | QIN | tenant policy | `cost_center_approver` |
| `data_steward` | Data steward / Data Steward (Datenverantwortliche(r)) | supporting | DST | yes | none |
| `integration_service` | Integration service account / Integrationsdienstkonto | non-human | ISA | n/a (secret-store credential) | none; holds no approve permission (SOD-13) |
| `platform_operator` | Platform operator / Plattformbetreiber(in) | platform scope, tenant-less | POP | yes, plus step-up on every state change | none; no tenant business-data access (RBAC §1.3) |


---

## 4. Capability map and functional requirements

### 4.1 Status conventions
- **LIVE** — works with real customer data in the released product.
- **INTERACTIVE DEMO** — works in the product against synthetic data or MOCK adapters.
- **PLANNED** — scheduled in roadmap phases 2–12.
- **FUTURE** — vision, not scheduled.

Three status columns are used: **Current status** (as of 2026-12-04; unchanged since v1.0 except Project & Change Management FUTURE → PLANNED in v1.2 per CEO directive 2026-12-03), **Phase** (roadmap phase that delivers it, from `project-management/roadmap.md`), and **Target status at Commercial Release (Phase 12)**. A target of LIVE is a goal, not a commitment, and requires Phase 12 go/no-go by the CEO. Every integration with an external system (SAP, Power BI, Power Automate, external AI model providers, e-mail delivery) is **INTERACTIVE DEMO (MOCK adapter)** until the CEO approves a real connection via a Decision Request; the target column shows this as "INTERACTIVE DEMO → LIVE on DR".

MoSCoW priorities refer to Commercial Release 1.0 (MVP): **M** = must for release, **S** = should, **C** = could, **W** = won't in 1.0.

### 4.2 Capability overview
| # | Capability | Code | Delivering phase(s) | Current status | Target status at Commercial Release (Phase 12) |
|---|---|---|---|---|---|
| 1 | Procurement Management | PROC | 4 (core incl. RFQ / supplier quotations / quotation comparison and contract management, scope per CEO directive 2026-12-03 §6 A), 8 (configurable workflow) | PLANNED | LIVE |
| 2 | Supplier Management | SUP | 5 | PLANNED | LIVE |
| 3 | Spend Analytics | SPND | 7 | PLANNED | LIVE |
| 4 | KPI Management | KPI | 7 | PLANNED | LIVE |
| 5 | Data Integration Center | DIC | 6 | PLANNED | LIVE (file and inbound API); external connectors per their own capability |
| 6 | ETL & Data Quality | ETL | 6 | PLANNED | LIVE |
| 7 | Power BI Integration | PBI | 7 (MOCK), 11 (live with DR) | PLANNED | INTERACTIVE DEMO (MOCK) → LIVE on DR; file-based dataset export LIVE |
| 8 | Power Automate Integration | PAU | 8 (MOCK), 11 (live with DR) | PLANNED | INTERACTIVE DEMO (MOCK) → LIVE on DR; generic signed webhooks LIVE |
| 9 | SAP Integration | SAP | 6 (file extracts), 11 (sandbox adapter) | PLANNED | INTERACTIVE DEMO (MOCK) → LIVE on DR; SAP-format file import LIVE |
| 10 | AI Procurement Intelligence | AI | 9 | PLANNED | LIVE for in-platform models (classification, anomaly); assistant with external model INTERACTIVE DEMO → LIVE on DR + tenant opt-in |
| 11 | Project & Change Management | PCM | 8 (scope per CEO directive 2026-12-03 §6 K; Q-02 closed) | PLANNED | LIVE |
| 12 | Enterprise Security & Administration | ADM | 2 (auth, tenancy, RBAC, audit), 3 (org, white-label), 10 (SSO, GDPR, exports) | PLANNED | LIVE |

Note on "Phase" for SAP file extracts: roadmap Phase 6 delivers "file/API ingest"; SAP-format extract files (e.g. EKKO/EKPO exports) are treated as file ingest and therefore Phase 6. The SAP adapter (system-to-system) is Phase 11.

### 4.3 Procurement Management (PROC)
**Purpose:** Govern operational purchasing from demand to invoice — including RFQs, supplier quotations, quotation comparison and contract management (CEO directive 2026-12-03 §6 A) — with compliant, auditable approvals, in Integrated mode (ERP as SoR) or Native mode. **Primary personas:** P-06, P-03, P-02, P-01, P-07. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-PROC-001 | Requester can create a requisition with one or more lines (free text or catalogue item), quantity, unit, needed-by date, delivery plant, cost centre / internal order, GL account, suggested supplier, currency and attachments. | M | 4 | LIVE |
| FR-PROC-002 | Guided request wizard proposes category, preferred supplier and existing contract based on description and category; requester may override with justification. Phase 4 proposals are rule-based (keyword and material-group rules); AI suggestions are added in Phase 9 (FR-AI-001) and labelled "AI suggestion". | S | 4 (rules), 9 (AI) | LIVE |
| FR-PROC-003 | Requisition validation rejects submission with missing mandatory fields, inactive cost centre, blocked supplier or needed-by date in the past, with field-level messages in de/en. | M | 4 | LIVE |
| FR-PROC-004 | Approval routing by rules on amount (net, tenant base currency), category, org unit, cost centre and plant; multi-level and parallel steps; every route stores the matrix version used. **Default value bands (cumulative, upper bounds inclusive; ODR-003 D1, RBAC §5.2):** A ≤ €5,000 cost-centre / org-unit approver (`cost_center_approver`; WBS owner for project account assignment), auto-approval allowed when all lines are catalogue or framework-contract items, the supplier is qualified and budget is available; B €5,000.01–€25,000 + `category_manager` (own categories); C €25,000.01–€250,000 + `procurement_head`; D > €250,000 + `finance_controller` **in parallel** with `procurement_head`; E > €1,000,000 + `executive` holding `board_approver` (fallback per ODR-003 D1 if the attribute is not assigned). A budget overrun adds `finance_controller` in any band (from Phase 8, FR-PROC-017). The buyer's commercial review is a sourcing check at PO creation, not an approval step. Matrix changes: `procurement_head` proposes, `finance_controller` co-approves (SOD-09; Phase 8). | M | 4 (fixed default bands), 8 (configurable matrix) | LIVE |
| FR-PROC-005 | Segregation of duties, enforced server-side: no user approves a requisition they raised, that was raised on their behalf, or of which they are the named recipient (SOD-01); each approval slot in one route is filled by a different person (SOD-16); if an approver is excluded, the deputy or next higher approver is assigned and the substitution is audited. | M | 4 | LIVE |
| FR-PROC-006 | Approver can approve, reject (reason mandatory) or return for clarification from the approvals inbox, the detail page and mobile. | M | 4 | LIVE |
| FR-PROC-007 | Approval delegation (absence substitute) with start/end date; delegated decisions record both delegate and original approver. | M | 8 | LIVE |
| FR-PROC-008 | Reminders and escalation for open approval steps, measured in business days of the tenant working calendar (ODR-003 D6): default reminder after 2 business days without decision; escalation to the deputy or next approver after 4 business days. Both values configurable. | S | 8 | LIVE |
| FR-PROC-009 | Buyer worklist of approved requisitions; buyer converts one or several requisitions into a PO (Native mode) or hands over to ERP as purchase requisition/PO via adapter (Integrated mode). | M | 4 | LIVE (Native); hand-over to SAP per SAP capability |
| FR-PROC-010 | PO change management with versioning. Approved documents are immutable (SOD-08). **Re-approval default (ODR-003 D5):** required when the PO value increases by > 10 % or > €5,000, whichever is reached first, measured **cumulatively against the last approved value**; when an increase moves the total into a higher band (only the missing approvers are added); and on any supplier or currency change. Decreases need no re-approval. Applies to any change after approval, not only after supplier confirmation. Thresholds configurable. | M | 4 | LIVE |
| FR-PROC-011 | Goods receipt (full/partial, rejection with reason) recorded in Native mode; mirrored from ERP in Integrated mode. | M | 4 | LIVE |
| FR-PROC-012 | Invoice capture (manual/structured file in Native mode; mirrored in Integrated mode) and 3-way match (PO–GR–invoice). **Default tolerances (ODR-003 D2):** price — invoice unit price ≤ PO net price + 2 % **and** line overrun ≤ €100 (both must hold; only unfavourable variances block, favourable ones are recorded); quantity — invoiced ≤ received − previously invoiced (0 %); header rounding ≤ €5. Configurable per tenant, supplier or category within 0–10 % and €0–€5,000; changes audited and co-approved by `finance_controller`. | M | 4 | LIVE |
| FR-PROC-013 | Match exception queue with reason codes (price, quantity, missing GR, missing PO, duplicate suspicion), assignment and resolution actions. **Variance acceptance (ODR-003 D2, SOD-03, SOD-18):** only `finance_controller` accepts a variance or releases an exception, with mandatory reason; for a variance > €1,000 a documented commercial justification by the buyer must exist first (two different persons). The buyer proposes and never accepts; the creator of the PO never accepts a variance on that PO, even if they hold `finance_controller`. | M | 4 | LIVE |
| FR-PROC-014 | Document timeline per requisition/PO showing all state transitions, actor, timestamp and comments from the audit log. | M | 4 | LIVE |
| FR-PROC-015 | Maverick flag: PO without approved requisition, PO to non-preferred supplier where a contract exists, or after-the-fact PO (invoice date before PO date). | M | 4 | LIVE |
| FR-PROC-016 | Contract reference: requisitions/POs can reference a contract record (FR-PROC-024; number, supplier, validity, ceiling); remaining ceiling shown (FR-PROC-025). *(v1.2: re-prioritised S → M; contract records are now managed in ProcureIQ, no longer reference-only.)* | M | 4 | LIVE |
| FR-PROC-017 | Budget/commitment check against cost-centre budget imported via Data Integration Center; warning (not block) by default, block configurable. | S | 8 | LIVE |
| FR-PROC-018 | In-app and e-mail notifications for state changes; e-mail delivery via MOCK outbox until an e-mail provider DR is approved. | M | 4 | INTERACTIVE DEMO (MOCK) for e-mail → LIVE on DR; in-app LIVE |
| FR-PROC-019 | RFQ (request for quotation), single round: created from one or more approved requisitions or by `buyer_strategic` / `category_manager` for own categories; lines, quantities, needed-by date, closing date, invited suppliers (qualified or conditional status only; blocked suppliers rejected), attachments. **CPO default (not set by the CEO directive; configurable):** at least 3 invited suppliers when the expected value is in band C or higher (> €25,000); fewer only with recorded justification. States draft → open → closed → evaluated → awarded / cancelled; every transition audited (`rfq.<verb>`). *(v1.2: FUTURE/C → PLANNED/M; RFQ is in scope per CEO directive 2026-12-03 §6 A ("RFQs."). The directive sets scope only; the minimum-supplier default above is a CPO default.)* | M | 4 | LIVE |
| FR-PROC-021 | Supplier quotations: per invited supplier and line, unit price, currency, lead time, validity date, Incoterms, payment terms, deviations and attachments. Phase 4: the buyer records quotations received from suppliers; supplier self-submission via portal from Phase 5, subject to Q-09. Quotations are sealed until the RFQ closing date (no price visible to anyone before closing); late quotations are marked and included only with justification. | M | 4 (buyer entry), 5 (portal) | LIVE |
| FR-PROC-022 | Quotation comparison: side-by-side per line and total, converted to tenant base currency (FR-SPND-003 rate table), with lead time, payment terms, deviations, supplier status and — from Phase 5 — supplier scorecard class and risk score (before Phase 5 shown as "not available"); configurable weighted scoring (price 60 %, lead time 20 %, supplier performance 20 % — CPO default (not set by the CEO directive; configurable)); scores by holders of the `evaluator` attribute, never by a contact of a bidding supplier. | M | 4 | LIVE |
| FR-PROC-023 | Award: whole RFQ or per line to one or more suppliers; awarding a quotation that is not the best-scored needs a recorded justification; the award value is routed through the approval bands of FR-PROC-004 (SoD per FR-PROC-005; the RFQ creator never fills an approval slot of the award). After approval: native PO (Native mode) or hand-over to ERP (Integrated mode, per SAP capability); optional creation of a contract draft from the award (FR-PROC-024). Unsuccessful bidders are marked; audit events `rfq.awarded`, `quotation.selected`. | M | 4 | LIVE |
| FR-PROC-024 | Contract records: number, type (framework, service, freight), supplier, categories, start/end date, notice period, auto-renewal, currency, ceiling / total value, price-adjustment clause, payment terms, owner, mirrored ERP outline-agreement number (Integrated mode). Lifecycle draft → in approval → active → expiring → expired / terminated / renewed. Create/edit/approve per RBAC contract row (`buyer_strategic`, `category_manager` for own categories; `procurement_head` approves and archives); approver ≠ author (SOD-05). | M | 4 | LIVE |
| FR-PROC-025 | Ceilings and consumption: consumption from linked POs (native or mirrored) against the ceiling, as amount and %; alerts to the contract owner at 80 % and 100 % consumption (CPO default (not set by the CEO directive; configurable)); a requisition or PO that would exceed the remaining ceiling is flagged to the approver (warning, not block, by default). | M | 4 | LIVE |
| FR-PROC-026 | Expiry and notice alerts: in-app alerts to contract owner and responsible `category_manager` at 90, 30 and 0 days before end date and 30 days before the notice deadline (end date − notice period) (CPO default (not set by the CEO directive; configurable)); for auto-renewal contracts the notice-deadline alert states that the contract renews unless terminated. E-mail via MOCK outbox until DR (FR-PROC-018). Status becomes "expiring" at the first alert. | M | 4 | LIVE (in-app); e-mail INTERACTIVE DEMO (MOCK) → LIVE on DR |
| FR-PROC-027 | Contract documents: versioned upload of signed contract documents and amendments (PDF) with document type, version, validity and confidentiality class; access follows the RBAC contract row (`supplier_manager` sees supplier-linked contracts without prices). No authoring, clause library or e-signature (Section 8.5). | M | 4 | LIVE |
| FR-PROC-020 | Catalogue management (internal catalogues, punch-out) | W | after 12 | FUTURE |

### 4.4 Supplier Management (SUP)
**Purpose:** One qualified, compliant and performance-measured supplier base linked to spend and purchasing activity. **Personas:** P-05, P-02, P-04, P-11. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-SUP-001 | Supplier master in ProcureIQ with legal name, addresses, tax/VAT ID, DUNS-like external IDs (optional), ERP vendor numbers per company code (mirrored), categories supplied, contacts, status (prospect, onboarding, qualified, conditional, blocked, exited). | M | 5 | LIVE |
| FR-SUP-002 | Supplier 360 page: master data, spend (12/36 months), open POs, performance, risk, documents, actions, contracts, audit history. | M | 5 | LIVE |
| FR-SUP-003 | Onboarding workflow: request → questionnaire → document collection → qualification decision → ERP vendor creation hand-over (Integrated mode via adapter). | M | 5 | LIVE (hand-over per SAP capability) |
| FR-SUP-004 | External supplier portal (`supplier_external`) for onboarding questionnaire and document upload via time-limited, single-use invitation, scoped to the supplier's own record (RBAC §3.8). Subject to open CEO question Q-09; the label stays PLANNED and Q-09 must be answered before Phase 5 build starts. | S | 5 | LIVE |
| FR-SUP-005 | Bank-data changes follow four-eyes per SOD-02: the **maker** (`supplier_manager`) initiates the change and records a mandatory out-of-band call-back attestation (who was called, number taken from existing master data — never from the change request — and date); the **checker** (`finance_controller`, ≠ maker) approves after step-up. Until approved the change stays pending and is never used for payment release or handed to the ERP. Supplier-entered and inbound ERP bank changes land as pending requests. Before/after values shown masked; both steps audited. | M | 5 | LIVE |
| FR-SUP-006 | Document management with type (e.g. ISO 9001, ISO 14001, classification-society approval, insurance certificate, code-of-conduct acknowledgement), validity date and automatic expiry alerts at 90/30/0 days. | M | 5 | LIVE |
| FR-SUP-007 | Performance scorecard per period (quarter default) for suppliers with > €50,000 12-month spend. **Default criteria, normalisation and weights** (tenant-configurable, versioned; scores clamped to 0–100; same as P1-002 P-04): on-time delivery % (KPI-009 definition) 30 %, score = (OTD − 50) × 2; quality ppm (KPI-010) 30 %, score = 100 − ppm ÷ 100; price adherence % (invoice lines without a price block ÷ invoice lines) 20 %, score = (adherence − 80) × 5; collaboration rating 1–5 20 %, score = (rating − 1) × 25. Weighted total → class A ≥ 85, B 70–84.9, C 50–69.9, D < 50. Missing rating after 10 days: its weight is redistributed proportionally and the scorecard is flagged; fewer than 5 deliveries in 12 months: "not rated". The scorecard shows input, score function, weight and KPI definition version per criterion. | M | 5 | LIVE |
| FR-SUP-008 | Risk score (0–100) combining configurable factors: single/sole source, spend concentration, country risk (tenant-maintained table), certificate status, performance trend, financial risk input (manual or imported). Each factor contribution shown. | M | 5 | LIVE |
| FR-SUP-009 | Duplicate supplier detection (name similarity, VAT ID, bank account hash, address) with merge proposal; merge requires approval and preserves ERP vendor IDs. | M | 5 | LIVE |
| FR-SUP-010 | Segmentation (Kraljic: strategic, leverage, bottleneck, non-critical) per supplier-category pair, with history. | S | 5 | LIVE |
| FR-SUP-011 | Development actions (corrective/preventive) with owner, due date, status and link to scorecard findings. | S | 5 | LIVE |
| FR-SUP-012 | Supply-chain due-diligence support (e.g. German LkSG risk analysis): risk questionnaire, prioritisation and documentation of measures; legal sufficiency not claimed. | S | 5 | LIVE |
| FR-SUP-013 | Supplier blocking/exit with reason, effective date and hand-over of block flag to ERP (Integrated mode). `supplier_manager` sets the block (including an immediate provisional block on a confirmed sanctions hit); unblocking is a `procurement_head` override with reason (RBAC §3.2). | M | 5 | LIVE (ERP hand-over per SAP capability) |
| FR-SUP-014 | External risk-data feeds (credit, sanctions, news) | C | after 12 | FUTURE |

### 4.5 Spend Analytics (SPND)
**Purpose:** Trusted, explorable, multi-source spend cube for categories, suppliers, organisation and time. **Personas:** P-04, P-02, P-01, P-07. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-SPND-001 | Spend cube from curated SpendFact with dimensions: supplier (normalised parent/child), category (tenant taxonomy levels 1–4), org unit, company code, plant, cost centre, material, GL account, document type, time (day→year, fiscal calendar), currency. | M | 7 | LIVE |
| FR-SPND-002 | Measures: spend in document and reporting currency, PO count, line count, invoice count, supplier count, average price, quantity. | M | 7 | LIVE |
| FR-SPND-003 | Currency conversion with tenant rate table (monthly average and closing rate selectable), base currency EUR for demo tenant; rates source shown. | M | 7 | LIVE |
| FR-SPND-004 | Interactive explorer: filter, pivot, drill-down to document line, breadcrumb, saved views (private/shared), CSV/XLSX export respecting RBAC. | M | 7 | LIVE |
| FR-SPND-005 | Taxonomy support: tenant taxonomy with mappings to UNSPSC and eCl@ss; mapping versioned; re-classification recomputes cube. | M | 6–7 | LIVE |
| FR-SPND-006 | Data quality indicator on every analytics view (share of spend with DQ issues, unclassified share, last load time). | M | 7 | LIVE |
| FR-SPND-007 | Tail spend analysis (suppliers covering the bottom X % of spend, default 20 %) with consolidation candidates. | S | 7 | LIVE |
| FR-SPND-008 | Maverick spend analysis using FR-PROC-015 flags and mirrored ERP data. | M | 7 | LIVE |
| FR-SPND-009 | Price variance analysis per material/supplier/plant over time, with outlier highlight. | S | 7 | LIVE |
| FR-SPND-010 | Contract coverage analysis (spend on suppliers/categories with valid contract reference vs total). | S | 7 | LIVE |
| FR-SPND-011 | Row-level data visibility by org unit/company code according to the user's role scope. | M | 7 | LIVE |
| FR-SPND-012 | Savings tracking link: create savings initiative (PCM) directly from an analysis with the filter context attached. | S | 7 (link active once PCM ships in Phase 8) | LIVE |

### 4.6 KPI Management (KPI)
**Purpose:** One governed KPI catalogue with definitions, targets and accountable owners, replacing conflicting spreadsheet KPIs. **Personas:** P-01, P-04, P-10, P-07. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-KPI-001 | KPI catalogue with, per KPI: ID, name de/en, definition, formula, data source, unit, aggregation, direction (higher/lower is better), owner, refresh frequency, version. Seed set (formulas per P1-007 `kpi-definitions.md`): spend under management, maverick spend %, savings realised vs negotiated (catalogued as an amount, KPI-006, and a rate, KPI-007; a cockpit may show both in one tile), PO cycle time, on-time delivery %, supplier quality ppm, contract coverage %, invoice first-time-match %, payment-term compliance %. | M | 7 | LIVE |
| FR-KPI-002 | KPI definition lifecycle draft → in review → approved → retired. Drafts may be created by `procurement_head`, by `category_manager` for own categories (proposal) and by `finance_controller` for financial KPIs (RBAC §3.10). Approval by `procurement_head` who is **not** the author of that draft. Financial KPIs (realised savings, savings realisation rate, payment-term compliance, cash discount) require validation by `finance_controller` before approval. Changes create a new version with an activation date; historical values keep the version used. | M | 7 | LIVE |
| FR-KPI-003 | Targets and thresholds (green/amber/red) per KPI, period and org unit/category. | M | 7 | LIVE |
| FR-KPI-004 | KPI detail page with time series, target line, breakdown by org unit/plant/category and drill-through to spend explorer or document list. | M | 7 | LIVE |
| FR-KPI-005 | Persona cockpits (CPO, category, executive) configurable from catalogue KPIs; each tile shows value, trend, RAG, last refresh and DQ indicator. | M | 7 | LIVE |
| FR-KPI-006 | Threshold alerts to KPI owner (in-app; e-mail via MOCK outbox until DR). | S | 7 | LIVE (in-app) |
| FR-KPI-007 | Commentary per KPI and period (who/when, audited) for management reporting. | S | 7 | LIVE |
| FR-KPI-008 | Plant-to-plant internal benchmarking (e.g. Kiel vs Rostock vs Gdańsk). | S | 7 | LIVE |
| FR-KPI-009 | Custom KPI builder from cube measures with formula validation. | C | after 12 | FUTURE |
| FR-KPI-010 | No KPI measures individual employee performance by default (works-council-friendly); user-level breakdown requires explicit tenant configuration and is audited. | M | 7 | LIVE |

**Seed KPI definition rules (product decisions; resolve `kpi-definitions.md` §6 M-01–M-05).** These are product defaults, tenant-configurable and versioned. Where the synthetic demo dataset cannot yet follow a rule, the deviation is shown in the KPI detail as "demo approximation", never hidden.
- **M-01 On-time delivery % (KPI-009):** reference date = supplier-confirmed delivery date; if no confirmation exists, the requested date. Tolerance configurable per tenant, **default 0 days** (early deliveries count as on time unless the tenant sets an early-delivery window). Demo approximation until the generator has confirmation dates: requested date + 2 days (owner data-ai-lead).
- **M-02 PO cycle time (KPI-008):** start = requisition submission; end = PO **release** timestamp. PO creation date is used only for documents without a release step (e.g. mirrored ERP POs without release strategy), and those documents are flagged in the KPI detail. Median, calendar days (VH-03).
- **M-03 Realised savings (KPI-006):** counts toward the KPI only after `finance_controller` validation once a validation workflow exists (FR-PCM-002). Until that workflow is built (Project & Change Management, Phase 8; Q-02 closed by CEO directive 2026-12-03), the value is computed from contract price deltas and every tile, export and drill-down labels it "calculated, not finance-validated" (de: „berechnet, nicht vom Controlling validiert“).
- **M-04 Payment-term compliance % (KPI-012):** default = paid on or before the due date (early payment counts as compliant). A tenant may configure an early-payment window (e.g. not earlier than due date − N days, default off) to steer working capital; early payment without cash discount is shown as a secondary indicator in the KPI detail, not as non-compliance. Hypothesis to validate with finance users in discovery interviews.
- **M-05 Savings realised vs negotiated:** kept as two catalogue KPIs (amount and rate), see FR-KPI-001.

### 4.7 Data Integration Center (DIC)
**Purpose:** One place to connect, schedule, monitor and troubleshoot every data source, with honest connector status. **Personas:** P-08, P-04. **Current:** PLANNED. **Target @P12:** LIVE for file and inbound API.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-DIC-001 | Connector catalogue listing every connector type with its status label (LIVE / INTERACTIVE DEMO / PLANNED / FUTURE) and a visible `MOCK` badge for MOCK adapters. | M | 6 | LIVE |
| FR-DIC-002 | File ingest: CSV (UTF-8, configurable delimiter) and XLSX up to 200 MB per file; templates downloadable for supplier, PO header/line, GR, invoice, cost centre, budget, exchange rate. | M | 6 | LIVE |
| FR-DIC-003 | Inbound REST ingest API per entity, authenticated with tenant-scoped API keys (hashed at rest, shown once, expiry, scopes). | M | 6 | LIVE |
| FR-DIC-004 | Connection configuration stores only references to secrets (vault/credential store); secret values never displayed after save and never logged. | M | 6 | LIVE |
| FR-DIC-005 | Mapping editor: source field → canonical field with transformation (trim, case, date format, unit conversion, lookup); mapping templates per source type (incl. SAP-format extracts EKKO/EKPO, EBAN, LFA1/LFB1, MSEG, RBKP/RSEG). | M | 6 | LIVE |
| FR-DIC-006 | Scheduling (manual, cron-style, event-triggered), with full and delta loads. | M | 6 | LIVE |
| FR-DIC-007 | Run history with status (queued, running, succeeded, succeeded with warnings, failed), row counts per stage, duration, error samples (with sensitive fields masked) and re-run. | M | 6 | LIVE |
| FR-DIC-008 | Health dashboard: last successful load per source, freshness SLA breach, failure trend. | M | 6 | LIVE |
| FR-DIC-009 | Sandbox vs production load target per tenant (Enterprise tier). | S | 6 | LIVE |
| FR-DIC-010 | Outbound generic webhooks (signed HMAC-SHA256, retry with exponential back-off, dead-letter view). | S | 8 | LIVE |
| FR-DIC-011 | Additional ERP connectors beyond SAP (e.g. other mid-market ERPs) | C | after 12 | FUTURE |

### 4.8 ETL & Data Quality (ETL)
**Purpose:** Turn raw source data into curated, trusted procurement data with transparent quality and lineage. **Personas:** P-08, P-04, P-09. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-ETL-001 | Layered pipeline raw → staged → validated → curated per tenant; raw retained per retention policy for reprocessing. | M | 6 | LIVE |
| FR-ETL-002 | DQ rule library by dimension: completeness, validity (formats, reference values), uniqueness, consistency (e.g. PO currency vs company code), timeliness; severity (error blocks curation of record, warning passes). | M | 6 | LIVE |
| FR-ETL-003 | Tenant-configurable rules (enable/disable, threshold, severity) with versioning and audit. | M | 6 | LIVE |
| FR-ETL-004 | DQ score 0–100 per entity, source and load; trend over time; shown in DIC and analytics (FR-SPND-006). | M | 6 | LIVE |
| FR-ETL-005 | DQ issue queue: grouped issues, assignee, status (open, in progress, fixed at source, accepted exception), bulk actions. | M | 6 | LIVE |
| FR-ETL-006 | Quarantine of error records with reason; release after correction or reprocessing. | M | 6 | LIVE |
| FR-ETL-007 | Record-level lineage: curated record → staged → raw file/API call/run ID and source system key. | M | 6 | LIVE |
| FR-ETL-008 | Supplier name normalisation and parent-child grouping (rule-based, AI-assisted in Phase 9). | M | 6 | LIVE |
| FR-ETL-009 | Reference data management: units of measure, currencies, country codes, plants, company codes, taxonomy. | M | 6 | LIVE |
| FR-ETL-010 | Idempotent reprocessing of a load without duplicating curated records. | M | 6 | LIVE |
| FR-ETL-011 | **Batch hold (ODR-003 D3):** if quarantined records exceed 2 % of rows read in a batch (warnings excluded), or any rule marked *critical* fails, the batch goes ON_HOLD (event `import.held`; de: „Ladelauf angehalten“). No record of a held batch reaches curated data or analytics until it is fixed and reprocessed, or released with written justification by a second person different from the uploader (SOD-07; release rights per RBAC §3.5). Threshold configurable 0.5–10 % per tenant and source; default critical rules: currency missing, company code unknown, duplicate document key. | M | 6 | LIVE |

### 4.9 Power BI Integration (PBI)
**Purpose:** Feed the customer's existing Power BI with a certified, documented procurement dataset instead of competing with it. **Personas:** P-08, P-04, P-01. **Current:** PLANNED. **Target @P12:** INTERACTIVE DEMO (MOCK) → LIVE on DR for service connection; file-based export LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-PBI-001 | Certified star-schema dataset (SpendFact, PO, Invoice, Supplier, Category, OrgUnit, Date, KPI values) with documented fields de/en. | M | 7 | LIVE (export) |
| FR-PBI-002 | Export as files (Parquet and CSV) and as read-only OData/REST feed with tenant-scoped credentials. | M | 7 | LIVE |
| FR-PBI-003 | Power BI template file (report + model) consuming the feed, with sample pages matching ProcureIQ KPI definitions. | S | 7 | LIVE |
| FR-PBI-004 | Row-level-security mapping: export of user/org-unit scope table so the customer can mirror ProcureIQ data scope in Power BI. | S | 7 | LIVE |
| FR-PBI-005 | Direct publish/refresh to a customer Power BI workspace via the vendor API. MOCK adapter simulates publish/refresh with logged requests and a `MOCK` badge until DR. | S | 7 (MOCK), 11 (live with DR) | INTERACTIVE DEMO (MOCK) → LIVE on DR |
| FR-PBI-006 | Embedded Power BI reports inside ProcureIQ. | C | after 12 | FUTURE |

### 4.10 Power Automate Integration (PAU)
**Purpose:** Let customers automate around procurement events in the automation tool they already use, with auditable inbound actions. **Personas:** P-08, P-03. **Current:** PLANNED. **Target @P12:** INTERACTIVE DEMO (MOCK) → LIVE on DR; generic webhooks LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-PAU-001 | Event catalogue for subscriptions: requisition submitted/approved/rejected, PO created/changed, GR posted, match exception raised, supplier status/risk changed, certificate expiring, DQ threshold breached, KPI threshold breached. | M | 8 | LIVE (via generic webhooks) |
| FR-PAU-002 | Event payloads minimal by default (IDs, type, timestamp, tenant-scoped URL); full payload opt-in per subscription. | M | 8 | LIVE |
| FR-PAU-003 | Inbound actions via signed, idempotent requests. **Decisions (approve/reject)** are applied only on behalf of a mapped human user (e.g. UPN mapping) who is the authorised approver of the open step, with the same RBAC, SoD and audit as in-app (source `adapter:power_automate`); the `integration_service` identity itself never approves (SOD-13). Other inbound actions run with the `integration_service` permissions defined in RBAC. | S | 8 | LIVE |
| FR-PAU-004 | OpenAPI description usable to build a custom connector in the customer's automation tool. | S | 8 | LIVE |
| FR-PAU-005 | Certified connector / direct connection to the customer's Power Automate environment. MOCK adapter shows triggered flows and payloads in a sandbox log with `MOCK` badge until DR. | S | 8 (MOCK), 11 (live with DR) | INTERACTIVE DEMO (MOCK) → LIVE on DR |

### 4.11 SAP Integration (SAP)
**Purpose:** Read procurement data from SAP and hand approved documents back, without modifying SAP standard. **Personas:** P-08, P-03, P-05. **Current:** PLANNED. **Target @P12:** INTERACTIVE DEMO (MOCK) → LIVE on DR; SAP-format file import LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-SAP-001 | Import of SAP-format extracts as files: vendor (LFA1/LFB1), purchase requisitions (EBAN), PO header/items (EKKO/EKPO), material documents/GR (MSEG), invoice header/items (RBKP/RSEG); delivered mapping templates. | M | 6 | LIVE |
| FR-SAP-002 | Mapping of SAP organisational structure (company code, plant, purchasing organisation, purchasing group) to ProcureIQ org units. | M | 6 | LIVE |
| FR-SAP-003 | System-to-system adapter (read) for S/4HANA via its standard APIs and for ECC via extract interfaces, with delta synchronisation. MOCK adapter serves synthetic SAP-shaped data for the demo tenant. | M | 11 (sandbox); MOCK from 6 | INTERACTIVE DEMO (MOCK) → LIVE on DR |
| FR-SAP-004 | Write-back: hand-over of approved requisitions/POs and supplier block flags to SAP; idempotent with correlation IDs; confirmation status shown on the ProcureIQ document. | S | 11 | INTERACTIVE DEMO (MOCK) → LIVE on DR |
| FR-SAP-005 | Reconciliation report: record counts and value totals ProcureIQ vs SAP per entity and period; differences listed. | M | 6 (files), 11 (adapter) | LIVE (files) |
| FR-SAP-006 | No modification of SAP standard objects required; any customer-side configuration documented as prerequisites. | M | 11 | LIVE (design rule) |
| FR-SAP-007 | Every screen, API response and log entry originating from the MOCK adapter carries `MOCK` marking. | M | 6 | LIVE (rule) |

### 4.12 AI Procurement Intelligence (AI)
**Purpose:** Explainable, human-in-the-loop AI that classifies, detects anomalies and answers questions over the tenant's own data. **Personas:** P-04, P-07, P-01, P-09. **Current:** PLANNED. **Target @P12:** LIVE (in-platform models); external-model assistant INTERACTIVE DEMO → LIVE on DR + tenant opt-in.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-AI-001 | Spend classification of lines to tenant taxonomy with top-3 suggestions, confidence and rationale. **Default policy (ODR-003 D4): no AI classification takes effect without a human decision.** Confidence bands: ≥ 0.90 pre-selected in the review list for bulk confirmation by a human, with a sampling prompt before bulk accept; 0.60–0.89 individual review; < 0.60 no suggestion shown (manual classification; suggestion logged for evaluation only). | M | 9 | LIVE |
| FR-AI-002 | Review queue: accept, correct (feeds tenant-specific learning), reject to manual, bulk confirm; every decision audited with model version and the human actor. Reviewers per RBAC §3.6: `category_manager`, `buyer_strategic` and `buyer_operational` for assigned categories, `supplier_manager` for supplier data, `requester` for own requisition lines only. | M | 9 | LIVE |
| FR-AI-003 | Anomaly detection: duplicate invoice suspicion, split-PO patterns below approval thresholds, price outliers, unusual supplier bank changes; each alert with explanation of contributing signals. | M | 9 | LIVE |
| FR-AI-004 | Supplier risk signals feeding FR-SUP-008 with factor attribution. | S | 9 | LIVE |
| FR-AI-005 | Natural-language assistant answering questions over the user's permitted data scope, citing source records/KPIs; refuses outside scope; no actions executed without explicit user confirmation. | S | 9 | INTERACTIVE DEMO → LIVE on DR + opt-in |
| FR-AI-006 | AI register (per tenant and platform): model, purpose, data used, data flow, provider, version, evaluation results, owner. | M | 9 | LIVE |
| FR-AI-007 | External model providers used only with tenant opt-in and a DPA; default is in-platform models; no tenant data used to train cross-tenant models without explicit consent. | M | 9 | LIVE (rule) |
| FR-AI-008 | Evaluation harness with labelled synthetic test sets; release thresholds: classification macro-F1 ≥ 0.85 at level 2 on the demo set; duplicate-invoice recall ≥ 0.90 at precision ≥ 0.70. | M | 9 | LIVE |
| FR-AI-009 | AI outputs are visibly marked as AI-generated with confidence/explanation; users can report a wrong output. | M | 9 | LIVE |
| FR-AI-010 | Opportunity recommendations (consolidation, contract candidates; AI register AI-004 "Savings opportunities"). **Status FUTURE confirmed** (CPO, 2026-12-03): not in R1.0 and not scheduled for Phase 9, because its output pipeline (savings initiatives, FR-PCM-001) was unscheduled when this was decided. IA route `B/ai/recommendations` and the 11 AI-004 demo placeholders may appear in mockups only with the FUTURE label (de: VISION). *(v1.2: PCM is now PLANNED for Phase 8 and CEO directive §6 J lists "Savings opportunities"; the CPO re-assessment of moving FR-AI-010 into Phase 9 is open, due before Phase 9 planning — status stays FUTURE until then.)* | C | after 12 | FUTURE |
| FR-AI-011 | **Optional tenant auto-apply mode (ODR-003 D4, SOD-11a):** "auto-apply ≥ threshold" for historical / ETL spend lines only — never requisition lines, approvals, payments or bank data. Enabled by `tenant_admin` initiation with step-up plus `procurement_head` approval (two persons); applied lines are recorded with source `ai`, labelled "AI-applied" and reversible; each month a random sample of ≥ 2 % of auto-applied lines (minimum 50) goes to human review. | S | 9 | LIVE |
| FR-AI-012 | **Drift control (ODR-003 D4):** monthly evaluation per confidence band; if precision of the ≥ 0.90 band falls below 95 %, the system raises the threshold by 0.02 (upward only, max 0.99), suspends auto-apply if enabled, and alerts `tenant_admin` and `procurement_head`. The system never lowers the threshold; lowering is a governed configuration change by two persons. | M | 9 | LIVE |

### 4.13 Project & Change Management (PCM)

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-PCM-001 | Savings initiatives pipeline: idea → validated → negotiated → implemented → realised, with baseline, expected and realised savings, owner, category, supplier and evidence attachments. | S | 8 | LIVE |
| FR-PCM-002 | Savings calculation methods (price reduction, cost avoidance, demand reduction) configurable; realised savings validated by `finance_controller` before counting in KPI (M-03). | S | 8 | LIVE |
| FR-PCM-003 | Project portfolio and procurement projects (e.g. category strategy rollout, ERP harmonisation, ProcureIQ roll-out): portfolio view with status/RAG, roadmap (timeline) view, tasks with owner and due date, milestones, RACI; project budget (planned vs actual, actual from linked POs or cost-centre data) only where the tenant enables budgets. *(v1.2: C → M, scope extended per directive §6 K.)* | M | 8 | LIVE |
| FR-PCM-004 | Change requests for governed objects (taxonomy, KPI definitions, approval rules, DQ rules, org structure) with impact note, approval, flag "UAT required", scheduled activation and rollback note; all audited (`change_request.<verb>`). A change request flagged "UAT required" cannot be activated before UAT sign-off (FR-PCM-009). *(v1.2: S → M.)* | M | 8 | LIVE |
| FR-PCM-005 | Adoption tracker: aggregated usage per org unit and capability (no individual ranking, FR-KPI-010) to steer change management. *(v1.2: C → S.)* | S | 8 | LIVE |
| FR-PCM-006 | Stakeholder register per project: internal users or external contacts (by reference), role, influence/interest, communication plan entries. | S | 8 | LIVE |
| FR-PCM-007 | Requirements and use cases per project: ID, description, MoSCoW, acceptance criteria (Given/When/Then), status; traceability requirement ↔ use case ↔ change request ↔ UAT case. | S | 8 | LIVE |
| FR-PCM-008 | Project risk register: probability, impact, score, owner, mitigation, status, review date. | S | 8 | LIVE |
| FR-PCM-009 | UAT: test cases linked to requirements or change requests; test runs with result (passed / failed / blocked), evidence attachment and linked defects; sign-off by a named business approver who is neither the implementer nor a tester of that change (new SoD rule, CISO to add to RBAC §5); sign-off refused while any mandatory case is failed or blocked. Audit events `uat.run_recorded`, `uat.signed_off`. | M | 8 | LIVE |
| FR-PCM-010 | Training: training items per role and per change (material links, due date), assignment to users or roles, completion status; reporting aggregated per org unit by default, individual completion visible only to the assignee and to roles the tenant configures (works-council-friendly). | S | 8 | LIVE |

### 4.14 Enterprise Security & Administration (ADM)
**Purpose:** Secure, tenant-isolated, auditable and brandable platform administration. **Personas:** P-08, P-09. **Current:** PLANNED. **Target @P12:** LIVE.

| ID | Requirement | MoSCoW | Phase | Target @P12 |
|---|---|---|---|---|
| FR-ADM-001 | Tenant provisioning by `platform_operator` (tenant-less platform role, no access to tenant business data; RBAC §1.3, §3.9): create, suspend and reactivate tenant; set base currency, fiscal calendar, default locale, data region (changeable only before tenant go-live), tier, operating mode; invite the first Tenant Admin. Every state change with step-up and a platform audit record. Channel per ADR-004 (CLI-only provisioning in Phases 2–3; decided by the chief-software-architect, cto review pending). | M | 2–3 | LIVE |
| FR-ADM-002 | Org structure: legal entities/company codes, plants, org units, cost centres; hierarchy with validity dates. | M | 3 | LIVE |
| FR-ADM-003 | User management: invite, activate, deactivate (never hard-delete when audit references exist), role assignment with data scope (org units/company codes/categories). | M | 3 | LIVE |
| FR-ADM-004 | Role-based access control with the predefined roles and attributes of Section 3.12 (permissions per P1-006 RBAC matrix) and tenant custom roles composed from permissions; custom roles that form a toxic combination or a maker/checker pair are rejected at save (SOD-17); deny by default; server-side enforcement on every endpoint. Granting privileged roles or attributes needs a second Tenant Admin (SOD-06). | M | 2–3 | LIVE |
| FR-ADM-005 | Authentication with MFA for the roles marked in RBAC §1 (NFR-SEC-003); SSO via OIDC and SAML 2.0 in Phase 10; SCIM 2.0 provisioning (Should, Phase 10). Whether Phase 2 builds local authentication with MFA (TOTP) or a loopback-only development stub labelled MOCK is an open architecture decision (cto / chief-software-architect; P1-006 review D-20); until real authentication exists, no MFA claim is made. | M (SSO), S (SCIM) | 2, 10 | LIVE |
| FR-ADM-006 | Append-only audit log of every state-changing action: tenant, actor (user / `integration_service` / delegate with original approver), actor role, source (`ui`, `api`, `adapter:<name>`, `ai`, `scheduler`), action, object, timestamp (UTC), source IP, before/after hash, correlation ID, reason where required; event names follow `<entity>.<past_tense_verb>` (P1-002 §0.2); viewer with filters; export (CSV/JSON, signed). Source IP is personal data: it is kept only in audit and security records as a documented exception to NFR-PRV-004 (security and accountability purpose, retention per NFR-AUD-003); the legal basis is recorded in the Art. 30 register (NFR-PRV-002), DPO confirmation pending. | M | 2 (log), 10 (exports) | LIVE |
| FR-ADM-007 | SoD rule set (RBAC §5, SOD-01–SOD-19, toxic combinations §5.1) with violation report, e.g. same user initiates and approves a bank-data change (SOD-02); creates and approves a requisition (SOD-01); creates a PO and accepts an invoice variance on it (SOD-03); uploads and releases a held batch (SOD-07). | M | 3, 10 | LIVE |
| FR-ADM-008 | White-label per tenant: logo, colour tokens (validated for WCAG AA contrast before save), product display name, e-mail templates, login page, custom domain (Enterprise, requires DR for DNS/certificates in operation). | M (theme), S (domain) | 3 | LIVE |
| FR-ADM-009 | Locale settings per tenant and user: UI language (de/en), date/number/currency formats, time zone. | M | 2–3 | LIVE |
| FR-ADM-010 | Data retention policies per data class with legal-hold override; deletion/anonymisation jobs logged. | M | 10 | LIVE |
| FR-ADM-011 | GDPR tooling: personal-data inventory, data subject access export, rectification, erasure/anonymisation where no retention obligation applies. | M | 10 | LIVE |
| FR-ADM-012 | API key and `integration_service` account management with scopes, expiry, rotation and last-used timestamp; keys shown once (step-up for create/rotate, RBAC §6.3). | M | 6 | LIVE |
| FR-ADM-013 | Session management (aligned with SR-15): idle timeout default 30 min; for privileged roles (`tenant_admin`, `finance_controller`, `platform_operator`) default 15 min, which is also a **maximum cap**. The tenant may configure idle timeout within 5–120 min but never above the cap for privileged roles (shorten, never lengthen beyond it); absolute timeout 12 h; warning 2 min before expiry; revoke sessions per user. | M | 2 | LIVE |
| FR-ADM-014 | Environment and data markers: persistent "Demo data" banner on demo/sandbox tenants; `MOCK` badges on mock adapters; capability status labels visible in admin. | M | 2 | LIVE |
| FR-ADM-015 | Tenant feature configuration: enable/disable capabilities per tier and per tenant, with status labels. | M | 3 | LIVE |

---

## 5. Non-functional requirements

Reference environment for performance targets: production-like deployment, tenant with 10 M SpendFact rows, 50,000 suppliers, 1,000 named users, 200 concurrent active users; client = mid-range business laptop, current Chromium-based browser, 50 Mbit/s, 40 ms RTT. Targets are design targets until measured; measurements go to `evidence/`.

| ID | Area | Requirement | Measurable target / verification |
|---|---|---|---|
| NFR-PERF-001 | Performance | API read latency | p95 ≤ 300 ms, p99 ≤ 800 ms at reference load (load test) |
| NFR-PERF-002 | Performance | API write latency (state change incl. audit write) | p95 ≤ 500 ms |
| NFR-PERF-003 | Performance | Web vitals on key pages | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (p75, lab + field) |
| NFR-PERF-004 | Performance | Spend explorer aggregation on 10 M rows | p95 ≤ 3 s for any single drill/filter step |
| NFR-PERF-005 | Performance | Global search | p95 ≤ 1 s |
| NFR-PERF-006 | Performance | Large export (≤ 1 M rows) | asynchronous; completes ≤ 5 min; user notified |
| NFR-PERF-007 | Performance | File ingest throughput | ≥ 1 M rows / 10 min per tenant job |
| NFR-PERF-008 | Performance | Initial JS payload per route | ≤ 250 KB gzipped (customer platform) |
| NFR-AVL-001 | Availability | Monthly availability, customer platform | ≥ 99.5 % (Insight/Professional), ≥ 99.9 % target (Enterprise); excludes announced maintenance ≤ 4 h/month outside 06:00–20:00 CET |
| NFR-AVL-002 | Availability | Recovery objectives | RPO ≤ 15 min, RTO ≤ 4 h; restore test each quarter with evidence |
| NFR-AVL-003 | Availability | Graceful degradation | Failure of any integration adapter does not block requisition/approval flows; analytics show staleness |
| NFR-SCL-001 | Scalability | Per-tenant volume | 10 M SpendFact rows, 50 k suppliers, 1 k named users without design change; 50 M rows with documented scaling steps |
| NFR-SCL-002 | Scalability | Tenants per deployment | ≥ 200 tenants on shared infrastructure; noisy-neighbour limits per tenant (API rate limit default 600 req/min, ingest job concurrency 2) |
| NFR-SEC-001 | Security | Verification standard | OWASP ASVS 4.x Level 2 controls mapped and tested before Phase 12 |
| NFR-SEC-002 | Security | Transport and storage encryption | TLS 1.2+ (1.3 preferred), HSTS; data at rest AES-256; backups encrypted |
| NFR-SEC-003 | Security | Authentication | MFA mandatory for every role marked "MFA required" in `docs/security/rbac-matrix.md` §1 (single source of truth; as of RBAC v1: `buyer_strategic`, `category_manager`, `supplier_manager`, `procurement_head`, `finance_controller`, `data_steward`, `tenant_admin`, `auditor`, `executive`, `supplier_external`, and `platform_operator` with step-up on every state change); for `requester`, `buyer_operational`, `ap_clerk`, `warehouse_clerk` and `quality_inspector` per tenant policy. Step-up re-authentication for the actions in RBAC §6.3 (e.g. bank-data reveal/approval, band D/E approvals). SSO OIDC/SAML; passwords per NIST SP 800-63B (min 12 chars, breached-password check) |
| NFR-SEC-004 | Security | Vulnerabilities | 0 open critical/high findings at release (SAST, dependency audit, DAST, pen-test checklist); `npm audit`/`pip-audit` each phase with evidence |
| NFR-SEC-005 | Security | Secrets | No secrets in source, logs, events or exports; automated secret scanning in CI (once CI exists, DR-001) |
| NFR-SEC-006 | Security | Input/file safety | All uploads type-checked, size-limited, malware-scanned before processing; formula injection neutralised in CSV/XLSX exports |
| NFR-PRV-001 | Privacy/GDPR | Data residency | All customer data processed and stored in the EU/EEA; sub-processors listed in Trust Centre |
| NFR-PRV-002 | Privacy/GDPR | Records and DPA | Art. 30 records of processing maintained; standard DPA available; TOMs documented |
| NFR-PRV-003 | Privacy/GDPR | Data subject rights | DSAR export for a user/contact producible within 1 business day by Tenant Admin tooling; erasure/anonymisation where no retention obligation |
| NFR-PRV-004 | Privacy/GDPR | Minimisation | Personal data in procurement objects limited to business contact data; no personal data in application logs and telemetry beyond pseudonymous user ID. Documented exception: audit and security records may hold source IP (FR-ADM-006) |
| NFR-TEN-001 | Multi-tenancy | Isolation | `tenant_id` on every tenant-owned table + PostgreSQL RLS + repository-layer filter; automated cross-tenant access tests for 100 % of endpoints; 0 cross-tenant leaks tolerated |
| NFR-TEN-002 | Multi-tenancy | Tenant-scoped artefacts | Exports, files, caches, search indexes, AI contexts and event streams are tenant-partitioned |
| NFR-RBAC-001 | RBAC | Enforcement | Server-side permission check on 100 % of endpoints (automated test enumerates routes); UI hiding is cosmetic only |
| NFR-RBAC-002 | RBAC | Least privilege and SoD | Deny by default; SoD rules of RBAC §5 (incl. FR-PROC-005, FR-PROC-013, FR-SUP-005, FR-ETL-011, FR-ADM-007) enforced server-side with an automated test per rule; auditor role strictly read-only and time-boxed |
| NFR-AUD-001 | Auditability | Coverage | 100 % of state-changing actions produce an audit event (verified by test per command handler) |
| NFR-AUD-002 | Auditability | Integrity | Append-only store; hash-chained entries; tamper check job daily; no update/delete permission for application role |
| NFR-AUD-003 | Auditability | Retention | Audit events retained ≥ 10 years for accounting-relevant objects (German commercial/tax retention assumption, legal confirmation pending), ≥ 3 years otherwise, configurable upward |
| NFR-I18N-001 | i18n | Languages at launch | German and English complete (100 % of UI keys, e-mails, exports headers, help); no hard-coded strings (lint check) |
| NFR-I18N-002 | i18n | 15-locale readiness | Message catalogues per locale; ICU plural/select; CLDR formats; text expansion +35 % tolerated by layouts; proposed locale set: de-DE, de-AT, de-CH, en-GB, en-US, sv-SE, da-DK, nb-NO, fi-FI, nl-NL, fr-FR, it-IT, es-ES, pl-PL, cs-CZ (formatting for the 5 de/en locales at launch; other 10 need translation only) |
| NFR-I18N-003 | i18n | Data formats | Dates, numbers, currencies per user locale; storage in UTC and ISO 4217; tenant fiscal calendar supported |
| NFR-I18N-004 | i18n | Bilingual master data | Taxonomy, KPI names and DQ rule messages stored with de/en labels |
| NFR-A11Y-001 | Accessibility | Standard | WCAG 2.2 Level AA for public website and customer platform (EN 301 549 alignment); automated axe checks with 0 serious/critical violations on key pages + manual keyboard and screen-reader test (NVDA + Chrome, VoiceOver + Safari) |
| NFR-A11Y-002 | Accessibility | Charts and data | Every chart has a table alternative and text summary; colour never sole carrier of meaning (RAG uses icon + text) |
| NFR-A11Y-003 | Accessibility | White-label | Custom tenant colours rejected if contrast < 4.5:1 (text) / 3:1 (UI components) |
| NFR-BRW-001 | Browser support | Supported | Latest two major versions of Chrome, Edge, Firefox and Safari (macOS, iPadOS, iOS); no Internet Explorer |
| NFR-RSP-001 | Responsive | Breakpoints | Desktop ≥ 1280 px full functionality; tablet 768–1279 px full functionality with adapted layouts; mobile 360–767 px for defined task set: approvals, requisition create/track, notifications, supplier lookup, executive cockpit (read) |
| NFR-RSP-002 | Responsive | Touch | Touch targets ≥ 24×24 CSS px (WCAG 2.5.8), 44×44 preferred on mobile |
| NFR-OBS-001 | Observability | Telemetry | Structured JSON logs, OpenTelemetry traces and metrics with correlation ID across web, API, jobs; tenant ID as attribute; no personal data or secrets in telemetry |
| NFR-OBS-002 | Observability | SLOs and alerting | SLO dashboards for availability, latency, ingest freshness; alert to on-call on SLO burn rate |
| NFR-OBS-003 | Observability | Customer-visible health | Integration run status and data freshness visible to Tenant Admin (FR-DIC-008); public status page at release |
| NFR-RET-001 | Data retention | Policy | Per data class (P1-006 classification): transactional procurement data default 10 years; raw ingest files 90 days; DQ issue history 3 years; application logs 30 days; security logs 1 year; all configurable within legal bounds |
| NFR-RET-002 | Data retention | Offboarding | On contract end: full tenant export within 10 business days; deletion within 30 days after export confirmation, with deletion certificate (backups expire ≤ 35 days) |
| NFR-WL-001 | White-label | Theming | Per-tenant branding applied via design tokens without code change; switching tenant theme takes effect ≤ 1 min; light and dark mode supported |
| NFR-WL-002 | White-label | Brand separation | No cross-tenant brand leakage in UI, e-mails, exports or PDFs; "Powered by ProcureIQ" mandatory on Insight/Professional, optional on Enterprise |
| NFR-MNT-001 | Maintainability | Quality gates | TypeScript strict, ruff + mypy, ≥ 80 % coverage on domain modules, E2E for every use case in Section 6 |
| NFR-DEMO-001 | Honesty | Demo and mock marking | 100 % of demo-tenant screens show the "Demo data" marker; 100 % of MOCK adapter outputs carry `MOCK` in UI, API and logs |

---

## 6. Enterprise use cases

Conventions for all acceptance criteria: tenant = `nordic-marine` (Nordic Marine Industries GmbH, fictional, base currency EUR; company codes `NM01` DE with plants `KI01` Kiel and `RO01` Rostock, `NM02` PL with plant `GD01` Gdańsk, as in the P1-007 dataset). "An audit event is written" means an append-only entry with the fields of FR-ADM-006; event names follow `<entity>.<past_tense_verb>` (P1-002 §0.2). Roles are the canonical codes of Section 3.12; criteria name roles, not permission keys, so tests can be generated from the RBAC matrix. Product defaults (bands, tolerances, hold threshold, AI policy) are those of ODR-003 as stated in Section 4. Requests from another tenant (`tenant-b`) are used in negative tests. Detailed process models and process-level use cases (BA `UC-0nn`) are in P1-002; the PRD use cases (`UC-nn`) are authoritative for scope and acceptance.

### UC-01 Create and submit a requisition
- **Actor:** Requester (P-06, Tobias Krüger, Rostock). **Capabilities:** PROC.
- **Preconditions:** user active with role `requester`, scope plant Rostock; cost centre 4711-ROS-PROD active; category taxonomy loaded.
- **Main flow:** 1) open request wizard; 2) enter "Hydraulic hose assemblies DN25, 40 pcs", needed-by date; 3) system proposes category "Hydraulics > Hoses & Fittings" and a preferred supplier with valid contract; 4) user accepts, adds quote PDF; 5) submits; 6) system validates and routes to approval.
- **Acceptance criteria:**
  - **Given** Tobias with role `requester` in tenant `nordic-marine` **When** he submits a complete requisition of €8,400 **Then** the requisition gets status "In approval", an ID is shown, the route shows band B (cost-centre approver, then `category_manager` for Hydraulics), and audit events `requisition.submitted` and `approval.route_determined` are written.
  - **Given** the cost centre is inactive **When** he submits **Then** submission is rejected with a field-level message in his UI language and no `requisition.submitted` event is created.
  - **Given** a user of `tenant-b` **When** they request this requisition by ID via API **Then** the response is 404 (no existence disclosure) and a security log entry is written.

### UC-02 Approve a requisition with segregation of duties
- **Actor:** approvers per the default bands of FR-PROC-004: cost-centre approver, Category Manager, Procurement Manager (P-01), Finance Controller (P-07), Executive with `board_approver` (P-10). **Capabilities:** PROC, ADM.
- **Preconditions:** default value bands of FR-PROC-004 (ODR-003 D1) active as matrix version 1; budget available unless stated.
- **Main flow:** 1) approver opens inbox (desktop or mobile); 2) reviews lines, band, contract reference, supplier risk (budget indicator from Phase 8); 3) approves, rejects with reason or returns for clarification; 4) next step routed or requisition released to the buyer work queue.
- **Acceptance criteria:**
  - **Given** a €62,000 requisition with budget available **When** the route is determined **Then** it contains the cost-centre approver, the `category_manager` and the `procurement_head` (band C) and **no** `finance_controller` step; **When** the `category_manager` approves **Then** status stays "In approval", the next step is assigned to `procurement_head`, and `approval.step_approved` is written with step number, role and matrix version id.
  - **Given** a €346,000 requisition **When** the `category_manager` step is approved **Then** the `procurement_head` and `finance_controller` steps open **in parallel** (band D), and the requisition is approved only after both have approved.
  - **Given** a €1,240,000 requisition and Michael Jansen holds `executive` with `board_approver` **When** bands A–D are approved **Then** a band E step is assigned to him; **When** he approves **Then** step-up re-authentication is required first; **Given** an `executive` user without `board_approver` **Then** no approve action exists and the API returns 403.
  - **Given** Sabine Reuter raised a €300,000 requisition (band D, so the route contains a `finance_controller` step) **When** she tries to approve it **Then** the server returns 403 with reason "segregation of duties" (SOD-01), the UI shows no approve action, the deputy or next higher approver is assigned, and `approval.sod_substituted` is written.
  - **Given** an approver rejects **When** no reason is entered **Then** rejection is not possible; **When** a reason is entered **Then** status becomes "Rejected", the requester is notified, and `approval.step_rejected` records the reason.

### UC-03 Convert approved requisition to PO and hand over to SAP (MOCK)
- **Actor:** Operational Buyer (P-03, Marta Kowalska, Gdańsk). **Capabilities:** PROC, SAP.
- **Preconditions:** tenant in Integrated mode; SAP adapter configured in MOCK mode; requisition approved; buyer scope includes plant Gdańsk.
- **Main flow:** 1) buyer opens worklist; 2) bundles two requisitions for the same supplier; 3) checks contract price; 4) triggers hand-over; 5) MOCK adapter returns a simulated SAP document number; 6) PO timeline shows confirmation.
- **Acceptance criteria:**
  - **Given** two approved requisitions in scope **When** Marta triggers hand-over **Then** one hand-over request with correlation ID is created, the returned document number is displayed with a `MOCK` badge, and audit events `integration.sync_requested` and `integration.sync_succeeded` (source `adapter:sap`, mode MOCK) are written.
  - **Given** the adapter returns an error **When** hand-over fails **Then** status is "Hand-over failed", the error (without secrets) is shown, retry is available, and no duplicate document is created on retry (idempotency by correlation ID).
  - **Given** a buyer with scope plant Kiel only **When** opening the Gdańsk worklist **Then** the requisitions are not listed and direct access returns 403.

### UC-04 Resolve a 3-way match exception
- **Actor:** Operational Buyer (P-03, Marta Kowalska, creator of the PO), Finance Controller (P-07, Sabine Reuter). **Capabilities:** PROC.
- **Preconditions:** PO, GR and invoice present (mirrored or native); default tolerances of FR-PROC-012: price + 2 % **and** ≤ €100 overrun per line (stricter applies), quantity 0 %, header ≤ €5. Synthetic example: PO line 100 pcs at €400.00 (€40,000), GR 100 pcs, invoice line 100 pcs at €418.00 (+4.5 %, overrun €1,800).
- **Main flow:** 1) matching blocks the invoice with reason code `PRICE`; 2) a resolution task is assigned to the PO's buyer; 3) the buyer either obtains a supplier credit memo, or records a commercial justification for accepting the variance; 4) the Finance Controller accepts the variance with reason (the buyer proposes, never accepts; > €1,000 needs the buyer's justification first, FR-PROC-013).
- **Acceptance criteria:**
  - **Given** the invoice line 4.5 % (€1,800) above the PO price **When** matching runs **Then** the invoice is blocked with reason code `PRICE` and the variance amount, a task is assigned to the PO's buyer, and `invoice.blocked` is written.
  - **Given** a variance of €80 on a line (within + 2 % and ≤ €100) **When** matching runs **Then** the line is not blocked.
  - **Given** the €1,800 variance and no buyer justification **When** Sabine tries to accept it **Then** the action is refused with a message naming the missing justification; **When** Marta records a justification (`invoice.variance_justified`) and Sabine accepts with reason **Then** the invoice is released, `invoice.variance_accepted` is written, and both persons appear in the audit trail.
  - **Given** Marta (`buyer_operational`) **When** she calls the accept-variance endpoint **Then** the API returns 403.
  - **Given** a `finance_controller` user who created the PO **When** she tries to accept a variance on that PO's invoice **Then** the action is refused (SOD-03) and `security.sod_violation_prevented` is written.
  - **Given** the exception is resolved **When** the KPI invoice first-time-match % is recalculated **Then** this invoice still counts as not first-time-matched.

### UC-05 Onboard a new supplier with 4-eyes bank data
- **Actor:** Supplier Manager (P-05, Lea Hoffmann), Finance Controller (P-07), Supplier contact (P-11). **Capabilities:** SUP, SAP.
- **Preconditions:** supplier onboarding enabled; portal invitations allowed (supplier portal is Should, Phase 5, subject to CEO question Q-09; without the portal the Supplier Manager enters the questionnaire data).
- **Main flow:** 1) create prospect "Baltic Cable Systems Sp. z o.o. (fictional)"; 2) duplicate check; 3) invite supplier contact; 4) supplier completes questionnaire, uploads ISO 9001 certificate and submits bank data as a pending change request; 5) Lea reviews and qualifies (activation by an approver other than the creator, SOD-04); 6) bank data per SOD-02: Lea (maker) records the call-back attestation using a phone number from existing master data or an independent source, Sabine (checker) approves after step-up; 7) vendor creation handed to SAP (MOCK).
- **Acceptance criteria:**
  - **Given** a prospect with a VAT ID matching an existing supplier **When** Lea saves **Then** a duplicate warning lists the match and saving requires a justification recorded in the audit log.
  - **Given** bank data submitted by the supplier as a pending request **When** Lea tries to forward it without a call-back attestation **Then** the action is refused; **When** Lea records the attestation **Then** status is "Awaiting checker" and `supplier.bank_change_requested` is written; **When** Lea tries to approve **Then** the server refuses (SOD-02) and writes `security.sod_violation_prevented`; **When** Sabine (`finance_controller`) approves after step-up **Then** the bank data becomes active, values are shown masked, and `supplier.bank_details_verified` and `supplier.bank_details_changed` are written.
  - **Given** the bank change is still pending **When** a payment release or ERP hand-over for this supplier runs **Then** the pending account is not used and not exported.
  - **Given** the supplier portal user **When** they request any other supplier's record **Then** the request is denied (404) and logged.
  - **Given** the certificate validity ends in 85 days **When** the nightly job runs **Then** a 90-day expiry alert exists for Lea.

### UC-06 Quarterly supplier performance review
- **Actor:** Supplier Manager (P-05), Strategic Buyer (P-02). **Capabilities:** SUP, KPI.
- **Preconditions:** GR, invoice and quality notification data for Q3 2026 loaded; default normalisation and weights of FR-SUP-007 (30/30/20/20) for category "Hydraulics" (`HYD`).
- **Main flow:** 1) generate Q3 scorecards; 2) review Ankerfeld Hydraulik GmbH (`SUP-0013` in the P1-007 dataset, fictional; Q3 2026 scenario inputs OTD 78 %, ppm 4,200, price adherence 98 % — test-fixture values that deliberately differ from the dataset's LTM values OTD 83.3 %, ppm 467); 3) Strategic Buyer adds collaboration rating 3/5; 4) Supplier Manager creates development action; 5) publish scorecard (PDF, or supplier portal from Phase 5 if Q-09 allows).
- **Acceptance criteria:**
  - **Given** Ankerfeld Hydraulik GmbH (`SUP-0013`) with Q3 scenario inputs OTD 78 %, ppm 4,200, price adherence 98 % and collaboration 3/5 **When** scorecards are generated **Then** the criterion scores are 56, 58, 90 and 50, the weighted total is 62.2 (0.30 × 56 + 0.30 × 58 + 0.20 × 90 + 0.20 × 50), the class is C, each criterion shows its input, score function, weight and KPI definition version, and `scorecard.computed` is written.
  - **Given** a class C or D scorecard **When** Lea publishes it **Then** publishing requires a linked development action and `scorecard.published` is written.
  - **Given** role `buyer_operational` **When** they open the scorecard **Then** it is read-only and edit endpoints return 403.

### UC-07 Analyse category spend and maverick spend
- **Actor:** Category Manager (P-04, Henrik Sørensen). **Capabilities:** SPND, KPI.
- **Preconditions:** curated spend for last 24 months; scope categories "Electrical & Automation".
- **Main flow:** 1) open spend explorer; 2) filter category, last 12 months; 3) pivot by supplier and plant; 4) open maverick view; 5) drill to PO lines; 6) save view and export.
- **Acceptance criteria:**
  - **Given** Henrik's scope **When** he opens the explorer **Then** only spend in his categories is visible and totals equal the sum of visible document lines (reconciliation within €1 rounding).
  - **Given** the view shows a DQ indicator of 7 % unclassified spend **When** he clicks it **Then** he is taken to the filtered DQ issue/classification queue.
  - **Given** he exports **When** the export completes **Then** the file contains only in-scope rows, is labelled "Demo data" in the demo tenant, and an audit event `report.exported` with row count is written.

### UC-08 Define, approve and target a KPI
- **Actor:** Category Manager (P-04, Henrik Sørensen; drafts a proposal for a KPI he owns), Procurement Manager / CPO (P-01, Dr. Katrin Albers; approver, not the author), Finance Controller (P-07; validation of financial KPIs). **Capabilities:** KPI, ADM.
- **Preconditions:** KPI-003 "Contract coverage %" exists in version 1 (owner P-04, P1-007).
- **Main flow:** 1) Henrik drafts version 2 (illustrative change: count only contracts with a ceiling; the spend basis already excludes intercompany spend per `kpi-definitions.md` §1); 2) submits for review; 3) Dr. Albers approves with activation date (non-financial KPI, so no Finance validation); 4) targets per plant set by the Procurement Manager; 5) cockpit tiles show version 2 from the activation date.
- **Acceptance criteria:**
  - **Given** a draft KPI version **When** a user with role `category_manager` (or any role other than `procurement_head`) tries to approve it **Then** 403 is returned.
  - **Given** Dr. Albers authored a draft herself **When** she tries to approve it **Then** the action is refused (FR-KPI-002, RBAC §3.10 "not own draft").
  - **Given** a draft of financial KPI-006 "Realised savings" without `finance_controller` validation **When** the `procurement_head` tries to approve it **Then** the action is refused with a message naming the missing validation.
  - **Given** version 2 approved with activation 2027-01-01 **When** viewing December 2026 values **Then** they are calculated with version 1 and labelled with the version.
  - **Given** any change to definition or target **When** saved **Then** an audit event (`kpi.definition_published`, `kpi.target_set`) with before/after hash is written and the change history is visible to `auditor`.

### UC-09 Load a spend file and resolve data quality issues
- **Actor:** Data steward (`data_steward`, Mats Dünenberg, dataset user U-020), Procurement Manager (P-01; second person for held-batch release), Category Manager (P-04; classification follow-up). Tenant Admin (P-08) only configured the connection and mapping template; TA uploads technical/test loads only (RBAC §3.5). **Capabilities:** DIC, ETL.
- **Preconditions:** mapping template "SAP EKKO/EKPO extract" configured; DQ rules active with the default critical rules of FR-ETL-011.
- **Main flow:** 1) upload `po_lines_2026Q3.csv` (synthetic, 182,000 rows); 2) validation runs; 3) 1,240 rows (0.68 %, below the 2 % hold threshold) fail the error rule "unknown plant code"; 4) rows quarantined, batch READY_FOR_REVIEW; 5) data steward adds the plant mapping (reference data); 6) reprocess; 7) records released from quarantine, DQ score rises.
- **Acceptance criteria:**
  - **Given** the upload **When** processing finishes **Then** run history shows rows read/staged/validated/curated/quarantined, duration and DQ score, and audit events `import.started`, `dq.run_completed` and `import.ready_for_review` are written.
  - **Given** a batch in which 2.2 % of rows read are quarantined (or a critical rule such as "company code unknown" fails) **When** DQ rules finish **Then** the batch is ON_HOLD, `import.held` is written, and no record reaches curated data; **When** the uploader tries to release it **Then** the release is refused (SOD-07); **When** the `procurement_head` releases it with written justification **Then** `import.released` is written with the justification.
  - **Given** the same file is uploaded again **When** processed **Then** no duplicate curated records are created (idempotency) and the run is marked "No changes".
  - **Given** a file containing a CSV formula payload in a text field **When** later exported **Then** the value is neutralised.
  - **Given** a user holding only `requester` **When** they try to upload **Then** the action is unavailable and the API returns 403.

### UC-10 Configure SAP connection in MOCK mode and run delta sync
- **Actor:** Tenant Admin (P-08). **Capabilities:** SAP, DIC, ADM.
- **Preconditions:** no real SAP connection approved (no DR); MOCK adapter available.
- **Main flow:** 1) open connector catalogue; 2) select SAP (status INTERACTIVE DEMO, `MOCK` badge); 3) map company codes `NM01` (DE) and `NM02` (PL) and plants `KI01`, `RO01`, `GD01` to ProcureIQ org units; 4) run initial load; 5) run delta; 6) open reconciliation report.
- **Acceptance criteria:**
  - **Given** the SAP connector **When** viewed anywhere (catalogue, run history, records, API) **Then** it is marked `MOCK` and INTERACTIVE DEMO; it is never labelled LIVE.
  - **Given** an attempt to enter a real SAP host or switch the mode to SANDBOX/LIVE **When** the tenant has no approved real-connection flag **Then** the configuration cannot be saved and the message states that a mode switch needs `tenant_admin` initiation, `procurement_head` approval (SOD-10) and an approved Decision Request.
  - **Given** a delta run **When** it completes **Then** the reconciliation report shows counts and value totals per entity with differences = 0 for synthetic data, and audit events exist for the configuration change and each run (`integration.sync_run_completed`).

### UC-11 Publish the procurement dataset to Power BI (MOCK)
- **Actor:** Tenant Admin (P-08; connection and feed credentials), Procurement Manager (P-01; dataset content, RBAC §3.3), Category Manager (consumer). **Capabilities:** PBI.
- **Preconditions:** curated data available; Power BI direct publish not approved (MOCK).
- **Main flow:** 1) open Power BI integration; 2) download template and generate feed credentials; 3) trigger "Publish to workspace" (MOCK); 4) view simulated refresh log.
- **Acceptance criteria:**
  - **Given** feed credentials are generated **When** displayed **Then** the secret is shown once, stored hashed, and an audit event `api_key.created` (without secret) is written.
  - **Given** the feed is queried with credentials scoped to org unit Kiel **When** data is returned **Then** it contains only Kiel rows of tenant `nordic-marine`.
  - **Given** "Publish to workspace" **When** executed **Then** no external call is made, the log entry is marked `MOCK`, and the UI states the action is simulated.

### UC-12 Trigger an automation on requisition approval (Power Automate MOCK)
- **Actor:** Tenant Admin (P-08). **Capabilities:** PAU, PROC.
- **Preconditions:** event subscription "requisition.approved" configured to the MOCK Power Automate target.
- **Main flow:** 1) create subscription with minimal payload; 2) approve a requisition; 3) event delivered to MOCK target; 4) admin inspects delivery log; 5) simulate a failed delivery and retry.
- **Acceptance criteria:**
  - **Given** a subscription **When** a requisition is approved **Then** exactly one event with HMAC signature, event ID and tenant-scoped URL is delivered and logged with `MOCK`.
  - **Given** the target fails 3 times **When** retries are exhausted **Then** the event moves to dead-letter, visible to Tenant Admin, and requisition processing is unaffected (NFR-AVL-003).
  - **Given** a validly signed inbound "approve" action that carries no mapped human approver (i.e. it would be executed as the `integration_service` identity) **When** received **Then** it is rejected with 403, `integration.callback_rejected` is written, and the approval step stays open (SOD-13, FR-PAU-003).
  - **Given** a validly signed inbound "approve" action mapped to a user who is not the approver of the open step **When** received **Then** it is rejected and the step stays open.

### UC-13 Review AI spend classification
- **Actor:** Category Manager (P-04, Henrik Sørensen); buyers may review for their assigned categories (FR-AI-002). **Capabilities:** AI, SPND.
- **Preconditions:** in-platform classification model registered in AI register; default confidence policy of FR-AI-001 (threshold 0.90); optional auto-apply mode (FR-AI-011) **not** enabled.
- **Main flow:** 1) open review queue with 3,410 unclassified lines in his categories, grouped by confidence band (≥ 0.90 pre-selected for bulk confirmation; 0.60–0.89 individual review; < 0.60 manual classification); 2) the system prompts him to sample pre-selected lines; he inspects suggestions with explanation (keywords, supplier history) and bulk-confirms; 3) reviews 0.60–0.89 lines individually (accept or correct); 4) classifies < 0.60 lines manually; 5) spend cube updates.
- **Acceptance criteria:**
  - **Given** a suggestion **When** displayed **Then** it shows "AI-generated", confidence, model version and contributing signals in the user's language.
  - **Given** auto-apply is not enabled and the model returns 0.97 for a line **When** no human has decided **Then** the line stays unclassified and no classification event without a human actor exists.
  - **Given** pre-selected lines ≥ 0.90 **When** Henrik bulk-confirms after the sampling prompt **Then** each line gets `ai.suggestion_accepted` with model id/version and Henrik as actor.
  - **Given** a suggestion below 0.60 **When** the queue is displayed **Then** no suggestion is shown for that line and it is offered for manual classification.
  - **Given** Henrik corrects a classification **When** saved **Then** `ai.suggestion_overridden` records old/new category, model version and user; the correction is used only within tenant `nordic-marine`.
  - **Given** the monthly precision of the ≥ 0.90 band is 93 % **When** the evaluation job runs **Then** the threshold rises from 0.90 to 0.92, `tenant_admin` and `procurement_head` are alerted, `ai.threshold_adjusted` is written with source `scheduler`, and the job never lowers the threshold (FR-AI-012).
  - **Given** tenant has not opted in to external models **When** classification runs **Then** no data leaves the platform (verified by egress log showing no external AI calls).

### UC-14 Detect and handle a suspected duplicate invoice
- **Actor:** Finance Controller (P-07). **Capabilities:** AI, PROC.
- **Preconditions:** invoices mirrored; anomaly detection active.
- **Main flow:** 1) two invoices from the same supplier, same amount €18,960.00, invoice numbers "RE-2026-0815" and "RE2026815", dates 3 days apart; 2) alert raised; 3) controller reviews side-by-side; 4) confirms duplicate (blocks in Native mode / flags for ERP in Integrated mode) or dismisses.
- **Acceptance criteria:**
  - **Given** the two invoices **When** detection runs **Then** an alert with score and explanation (amount equal, normalised invoice number equal, supplier equal, date delta 3 days) is created.
  - **Given** the controller dismisses the alert **When** no reason is entered **Then** dismissal is not possible; with reason, the decision is audited and fed back to evaluation data.
  - **Given** role `auditor` **When** viewing the alert **Then** it is visible read-only, confirm/dismiss actions are not offered, and the confirm/dismiss API returns 403.

### UC-15 Auditor reviews approvals and exports an evidence package
- **Actor:** Auditor (P-09, Ingrid Lund). **Capabilities:** ADM.
- **Preconditions:** Tenant Admin granted the `auditor` role valid 2026-12-01 to 2026-12-31, confirmed by a second Tenant Admin (privileged role, SOD-06).
- **Main flow:** 1) open audit log explorer; 2) filter: requisitions > €50,000, Q3 2026; 3) open SoD report; 4) export evidence package (audit events + approval records + configuration history).
- **Acceptance criteria:**
  - **Given** the auditor role **When** she attempts any state-changing action **Then** it is unavailable and the API returns 403.
  - **Given** the export **When** generated **Then** it is a signed archive with manifest, hash-chain verification result and row counts, and the export itself is audited.
  - **Given** 2027-01-01 **When** she signs in **Then** access is denied because the role assignment has expired.

### UC-16 Tenant Admin applies white-label branding and invites users
- **Actor:** Tenant Admin (P-08). **Capabilities:** ADM.
- **Preconditions:** Enterprise tier; logo and brand colours available.
- **Main flow:** 1) upload logo (SVG/PNG ≤ 1 MB); 2) set primary colour; 3) system checks contrast in light and dark mode; 4) preview; 5) publish; 6) invite 25 users via CSV with roles and scopes.
- **Acceptance criteria:**
  - **Given** a primary colour with 3.1:1 contrast on white text **When** saving **Then** save is blocked with a contrast message and an accessible alternative suggestion.
  - **Given** a published theme **When** users of `tenant-b` sign in **Then** they never see Nordic Marine branding (including e-mails and exports).
  - **Given** the invite CSV includes a role not existing in the tenant **When** imported **Then** that row is rejected with reason; valid rows are invited; each invitation is audited.

### UC-17 Executive checks procurement cockpit on mobile
- **Actor:** Executive (P-10). **Capabilities:** KPI, SPND.
- **Preconditions:** executive cockpit configured; SSO active (Phase 10) or local sign-in with MFA (mandatory for `executive`, NFR-SEC-003).
- **Main flow:** 1) open cockpit on phone (390 px width); 2) view spend YTD, savings realised, top 5 supplier risks, OTD; 3) open KPI detail; 4) switch language to English.
- **Acceptance criteria:**
  - **Given** a 390 px viewport **When** the cockpit loads **Then** all tiles are readable without horizontal scrolling, LCP ≤ 2.5 s on reference network, and each chart offers a text/table alternative.
  - **Given** the `executive` role **When** viewing the cockpit **Then** no edit actions exist and drill-down stops at aggregate level; document-level views exist only for band E requisitions routed to a `board_approver` (UC-02, RBAC §5.3).
  - **Given** a language switch **When** applied **Then** all labels, numbers and dates render in the en-GB format without page errors.

### UC-18 Track a savings initiative from analysis to realisation
- **Actor:** Strategic Buyer (P-02), Finance Controller (P-07). **Capabilities:** PCM, SPND, KPI. **Note:** PCM is PLANNED for Phase 8 (Q-02 closed by CEO directive 2026-12-03).
- **Main flow:** 1) from price variance analysis on steel plates, create initiative with filter context; 2) set baseline €3.2 M, expected saving 4 %; 3) progress to "implemented" after contract; 4) controller validates realised saving after 6 months.
- **Acceptance criteria:**
  - **Given** an initiative **When** status changes **Then** an audit event is written and the pipeline totals update.
  - **Given** realised savings entered by the buyer **When** not yet validated by `finance_controller` **Then** they do not count in the "savings realised" KPI.

### UC-19 Cross-tenant isolation (negative, platform-wide)
- **Actor:** any authenticated user of `tenant-b`. **Capabilities:** ADM (all).
- **Acceptance criteria:**
  - **Given** valid credentials for `tenant-b` **When** calling any endpoint with an object ID belonging to `nordic-marine` **Then** the response is 404, no data is returned, and a security event is logged — verified by the automated cross-tenant test suite covering 100 % of endpoints (NFR-TEN-001).
  - **Given** search, export, AI assistant and event subscription features **When** used by `tenant-b` **Then** no `nordic-marine` record appears in results, files, answers or events.

### UC-20 Compare supplier quotations and award an RFQ
- **Actor:** Strategic Buyer (P-02, Jonas Wendt, `buyer_strategic`, categories Steel & plates), approvers per FR-PROC-004. **Capabilities:** PROC, SAP. **Phase:** 4.
- **Preconditions:** approved requisition for steel plates, expected value €48,000 (band C); suppliers `SUP-0001` Brinewald Stahlhandel GmbH, `SUP-0002` Seagrift Steel AB (quotes in SEK), `SUP-0003` Kowalwave Stal Sp. z o.o., each with `status` `ACTIVE` and primary category `STL` in the P1-007 dataset (for this use case "qualified" in FR-PROC-019 / FR-SUP-001 = dataset status `ACTIVE` + supplies the RFQ category); tenant in Integrated mode with SAP adapter in MOCK mode. Quotation amounts below are test-fixture values.
- **Main flow:** 1) Jonas creates an RFQ from the requisition and invites three suppliers; 2) records the three quotations received before the closing date; 3) after closing, opens the comparison; 4) awards; 5) award is approved per band; 6) PO is handed over to SAP (MOCK).
- **Acceptance criteria:**
  - **Given** an RFQ with expected value €48,000 and only two invited suppliers **When** Jonas opens it without a justification **Then** opening is refused with a message naming the minimum of 3; **When** he adds a justification **Then** the RFQ opens and `rfq.opened` records the justification.
  - **Given** the RFQ is open and its closing date is in the future **When** any user, including Jonas and `procurement_head`, opens the comparison or calls the quotation API **Then** no quotation price is returned ("sealed until closing").
  - **Given** the RFQ is closed with quotations of €47,200 (lead time 35 days), SEK equivalent of €45,900 (56 days) and €46,500 (42 days) **When** the comparison opens **Then** all totals are shown in EUR with the rate and rate date used, lead time, payment terms and deviations per supplier, the weighted score per criterion is shown, and supplier performance shows "not available" until Phase 5 data exists.
  - **Given** Jonas selects a quotation that is not the best-scored **When** he awards without justification **Then** the award is refused; **When** he records a justification **Then** the €46,500 award is routed to the band C approvers (cost-centre approver, `category_manager`, `procurement_head`), Jonas has no approve action on it, and `rfq.awarded` and `quotation.selected` are written.
  - **Given** the award is fully approved **When** the hand-over runs **Then** one PO hand-over with correlation ID is created, the returned document number carries a `MOCK` badge, and the two other quotations are marked unsuccessful.
  - **Given** a user of `tenant-b` **When** they request the RFQ or a quotation by ID **Then** the response is 404 and a security event is logged.

### UC-21 Manage a framework contract through approval, consumption and expiry alerts
- **Actor:** contract author (`buyer_strategic`), contract owner (`category_manager` for Hydraulics), Procurement Manager (P-01, `procurement_head`), Supplier Manager (P-05). **Capabilities:** PROC, SUP. **Phase:** 4.
- **Preconditions:** P1-007 contract `CTR-2025-001` "Hydraulics - framework agreement 2025-2027" with `SUP-0013` Ankerfeld Hydraulik GmbH: start 2025-01-01, end 2027-01-31, notice period 90 days (notice deadline 2026-11-02), auto-renewal yes, total value €9,137,979, consumed €9,731,284 (106.5 %).
- **Main flow:** 1) author creates the contract record and uploads the signed PDF; 2) submits for approval; 3) `procurement_head` approves; 4) consumption is tracked from linked POs; 5) nightly job raises consumption, notice and expiry alerts; 6) owner decides on renewal or termination.
- **Acceptance criteria:**
  - **Given** a contract draft authored by a `buyer_strategic` user **When** that user tries to approve it **Then** the server returns 403 (SOD-05) and `security.sod_violation_prevented` is written; **When** `procurement_head` approves **Then** the status becomes "active" and `contract.approved` is written.
  - **Given** `CTR-2025-001` active **When** the nightly job runs on 2026-10-03 (notice deadline − 30 days) **Then** an in-app alert for the contract owner and the Hydraulics `category_manager` states that the contract renews automatically unless terminated by 2026-11-02, the status becomes "expiring", and `contract.expiry_alert_raised` is written; e-mail copies go to the MOCK outbox only.
  - **Given** the end date 2027-01-31 **When** the nightly job runs on 2026-11-02, 2027-01-01 and 2027-01-31 **Then** the 90-, 30- and 0-day alerts exist exactly once each.
  - **Given** consumption of €9,731,284 against €9,137,979 **When** consumption is recalculated **Then** the 80 % and 100 % alerts exist, the contract shows 106.5 %, and a new requisition referencing `CTR-2025-001` shows a "ceiling exceeded" warning to its approvers without being blocked (default).
  - **Given** a `supplier_manager` user **When** opening the contract **Then** dates, status and documents are visible and ceiling, consumption and prices are absent from UI and API.

### UC-22 Activate a governed change only after UAT sign-off
- **Actor:** Tenant Admin (P-08, Felix Brandt, implementer), `data_steward` (tester), Procurement Manager (P-01, Dr. Katrin Albers, approver). **Capabilities:** PCM, ETL, ADM. **Phase:** 8.
- **Preconditions:** project "ProcureIQ roll-out Gdańsk" exists; change request CR "new critical DQ rule: material group missing" (technical object) flagged "UAT required", scheduled activation date set; three mandatory UAT cases linked to requirement REQ-1 of the project.
- **Main flow:** 1) Felix creates the change request with impact note; 2) Dr. Albers approves it; 3) the data steward executes the UAT cases on the sandbox load and records results; 4) a defect is fixed and the case re-run; 5) Dr. Albers signs off UAT; 6) the change activates on the scheduled date.
- **Acceptance criteria:**
  - **Given** the change request is approved and UAT is not signed off **When** the scheduled activation date is reached **Then** the rule is not activated, the status is "Awaiting UAT", and the requester and approver are notified.
  - **Given** one mandatory UAT case is "failed" **When** Dr. Albers tries to sign off **Then** sign-off is refused with the failing case listed and its linked defect shown.
  - **Given** all mandatory cases "passed" with evidence **When** Felix (implementer) tries to sign off **Then** the server refuses (SoD) and `security.sod_violation_prevented` is written; **When** Dr. Albers signs off **Then** `uat.signed_off` is written with the test-run references and the status becomes "Ready for activation".
  - **Given** UAT is signed off **When** the activation date is reached **Then** a new DQ rule version is active from that date, `change_request.activated` is written, and the requirement shows the trace REQ-1 → CR → UAT cases → sign-off.
  - **Given** a `buyer_operational` user **When** calling the create-change-request endpoint **Then** the API returns 403 (RBAC change-request row).

---

## 7. Public website scope and separation from the platform

### 7.1 Purpose
The public website explains ProcureIQ, earns trust with security- and compliance-minded buyers, and converts qualified visitors into demo requests. It never shows customer data and never claims a capability status higher than the product's actual status.

### 7.2 Sections
| Section | Content | Must/Should |
|---|---|---|
| Home | Positioning ("Procurement Integration & Intelligence Layer — on top of your ERP"), value pillars (Integrate, Trust, Analyse, Act), demo CTA | M |
| Product | One page per capability (12) with status label, screenshots from demo tenant marked "Demo data" | M |
| Integrations | SAP, Power BI, Power Automate, file/API — each with honest status (e.g. "INTERACTIVE DEMO — MOCK adapter; live connection on request") | M |
| Solutions | By role (CPO, category management, finance, IT) and by industry (machinery, marine, automotive suppliers) | S |
| Pricing | Tier packaging (Section 2.4) without validated prices; "Talk to us" | S |
| Trust Centre | Security overview (TOMs), privacy and GDPR, EU data residency, sub-processor list, AI transparency (AI register summary, opt-in policy), accessibility statement, status label policy, responsible disclosure contact, document requests (DPA, security questionnaire) | M |
| Resources | Guides, glossary de/en, release notes | C |
| Company | About and contact; no careers or team pages until they reflect real facts | S |
| Demo request | Form (Section 7.3) | M |
| Legal | Impressum, privacy policy (Datenschutzerklärung), cookie information, terms | M |

### 7.3 Demo request
- Fields: first name, last name, business e-mail, company, country, company size band, ERP in use (select), interest (multi-select capabilities), message (optional), consent checkbox (privacy policy), no pre-ticked marketing consent.
- Validation client- and server-side; bot protection without third-party tracking (e.g. honeypot + rate limit).
- Until an e-mail/CRM integration is approved by DR, submissions are stored locally and shown in an internal inbox; delivery to external services is MOCK and labelled as such internally.
- Retention of demo-request data: 12 months unless a customer relationship follows (to be confirmed by DPO, Q-08).
- Acceptance: **Given** a visitor submits without consent **When** posting **Then** the submission is rejected with an accessible error; **Given** a valid submission **When** stored **Then** a confirmation page in the visitor's language is shown and no data is sent to third parties.

- ProcureIQ is **one product application, `web`** = public website + customer platform. The second app `hq` of ADR-002 D2 (CEO answer to DR-003) is superseded by ADR-003 (CEO-directed 2026-12-02); its removal from the repository is a separate, reviewed change, and the ADR-002 amendment (A-1) is PROPOSED pending CEO confirmation.
- Within `web`: public routes are unauthenticated, statically renderable, and contain no tenant data; platform routes require authentication and are tenant-scoped. Session cookies are scoped to platform paths/host; public pages do not read them. No analytics cookies without consent.

---

## 8. Release scope, metrics, assumptions, constraints, exclusions, open questions

### 8.1 Release scope matrix
MVP = Commercial Release 1.0 at Phase 12 (subject to CEO go/no-go). R1.x = first releases after commercial release. "DR" = requires an approved Decision Request for a real external connection.

| Capability | MVP (R1.0) | R1.x | Future |
|---|---|---|---|
| Procurement Management | Requisition, approvals (configurable), SoD, delegation, PO (native) / hand-over, GR, invoice, 3-way match, exceptions, maverick flags, timeline, in-app notifications; RFQ, supplier quotations (buyer entry; portal per Q-09), quotation comparison and award; contract records, ceilings/consumption alerts, expiry/notice alerts, contract documents (v1.2) | Budget block mode refinements | Reverse/e-auctions, multi-round sourcing events, catalogues/punch-out, contract authoring/e-signature |
| Supplier Management | Master, 360, onboarding, portal, 4-eyes bank data, documents/expiry, scorecards, risk score, duplicates, blocking | Kraljic history analytics, due-diligence reporting packs | External risk-data feeds |
| Spend Analytics | Cube, explorer, currency, taxonomy mapping, DQ indicator, maverick, scope security | Tail spend, price variance, contract coverage (if not in MVP) | Predictive spend forecasting |
| KPI Management | Catalogue, lifecycle, targets, KPI detail, cockpits, no individual ranking | Commentary, alerts by e-mail (DR), benchmarking | Custom KPI builder |
| Data Integration Center | Catalogue with status labels, file + API ingest, mapping, scheduling, run history, health | Sandbox targets, outbound webhooks hardening | More ERP connectors |
| ETL & Data Quality | Layers, rule library, configurable rules, DQ score, issue queue, record quarantine, batch hold (ON_HOLD), lineage, normalisation, idempotency | AI-assisted normalisation | — |
| Power BI Integration | Dataset export + feed + RLS scope table; direct publish MOCK | Template file; direct publish LIVE on DR | Embedded reports |
| Power Automate Integration | Event catalogue via signed webhooks; MOCK connector | Inbound actions; direct connection LIVE on DR | — |
| SAP Integration | SAP-format file import, org mapping, reconciliation; adapter MOCK | Adapter read LIVE on DR; write-back on DR | — |
| AI Procurement Intelligence | Classification with human review (bulk confirmation, no silent auto-accept), drift control, anomaly detection, AI register, eval harness, AI marking | Assistant (DR + opt-in), supplier risk signals, optional ETL auto-apply mode | Opportunity recommendations |
| Project & Change Management | Phase 8 (v1.2, CEO directive 2026-12-03): project portfolio, roadmap, tasks, milestones, budgets where configured, change requests, UAT with sign-off (M); savings initiatives, stakeholders, requirements/use cases, risks, training, adoption tracker (S) | — | — |
| Enterprise Security & Admin | Tenancy/RLS, RBAC, MFA, SSO, audit log + exports, SoD report, white-label theme, locale, retention, GDPR tooling, API keys, demo markers | SCIM, custom domain | — |
| Public website | Home, Product, Integrations, Trust Centre, Demo request, Legal | Solutions, Pricing, Resources | — |

### 8.2 Product success metrics (targets are hypotheses until baselined)
| ID | Metric | Definition | Target |
|---|---|---|---|
| SM-01 | Time to first insight | Days from tenant provisioning to first curated spend cube with DQ score | ≤ 15 business days |
| SM-02 | Classified spend coverage | Share of spend classified to level 2 | ≥ 90 % within 8 weeks (VH-01) |
| SM-03 | Data quality score | Tenant average DQ score | ≥ 85 after 8 weeks |
| SM-04 | Weekly active users | WAU / named users (aggregate, no individual tracking beyond consent rules) | ≥ 60 % |
| SM-05 | Approval cycle time | Median requisition submit → final approval | −30 % vs baseline after 6 months |
| SM-06 | Mobile approvals share | Approvals done on mobile/tablet | tracked, no target in R1.0 |
| SM-07 | AI acceptance rate | Share of AI classifications accepted without correction | ≥ 80 % after 3 months |
| SM-08 | Integration reliability | Successful scheduled runs / all scheduled runs | ≥ 99 % |
| SM-09 | Customer satisfaction | In-product survey score (1–5) | ≥ 4.0 |
| SM-10 | Security posture | Open critical/high vulnerabilities at any release | 0 |
| SM-11 | Requirement quality (CPO KPI) | Share of FRs with measurable acceptance criteria in their epic/stories | 100 % of M items before build phase starts |
| SM-12 | Demo conversion (website) | Demo requests → qualified opportunities | tracked; target set after 3 months of data |

### 8.3 Assumptions
- A-PRD-01: ICP customers can provide ERP extracts (files) during pilots before any system-to-system connection is approved.
- A-PRD-02: ICP customers predominantly use Microsoft 365 including Power BI and Power Automate (assumption, to validate in discovery).
- A-PRD-03: EU-only hosting is acceptable to all target segments; Swiss customers accept EU hosting (to validate).
- A-PRD-04: German and English cover launch needs for DACH and Nordic customers (Nordic users accept English UI).
- A-PRD-05: The fictional demo tenant and synthetic data are sufficient for sales demos and mockups.
- A-PRD-06: Value hypotheses VH-01…VH-08 can be measured with in-product KPIs plus limited self-reported surveys.
- A-PRD-07: Phase delivery order follows `roadmap.md`; RFQ/quotations and contract management are delivered in Phase 4 and Project & Change Management in Phase 8 (roadmap rows updated 2026-12-04, scope per CEO directive 2026-12-03). Phase 4 scope grows accordingly (planning risk for the Phase 4 lead).

### 8.4 Constraints
- Technology per ADR-001 (provisionally approved via DR-003): Next.js/React/TypeScript/Tailwind, FastAPI modular monolith, PostgreSQL 16 with RLS, Redis 7 (non-SoR), SSE for one-way updates, next-intl.
- No external services, paid services, real data or external connections without an approved Decision Request (governance.md); all external integrations remain MOCK until then.
- Development host resources limited (RAID R-01); performance targets must be verified on suitable infrastructure later.
- No production deployment or commercial release without CEO go/no-go (Phase 12).
- AI: no customer data to external models without tenant opt-in and DPA (security.md).

### 8.5 Out of scope (R1.0)
- Replacing ERP financial processes (payment runs, accounting postings, vendor payments).
- Contract authoring, clause library, redlining and e-signature (contract records, ceilings/consumption, expiry alerts and documents are in scope since v1.2: FR-PROC-024–027).
- Reverse/e-auctions and multi-round sourcing events; catalogues and punch-out (single-round RFQ, quotations, comparison and award are in scope since v1.2: FR-PROC-019, -021–023).
- Replacing the customer's enterprise project-portfolio or ALM tools (PCM covers procurement transformation only).
- Supplier network/marketplace, supplier payments, supply-chain financing.
- Direct materials planning (MRP), inventory management, logistics/transport management.
- E-invoicing format generation/reception as a certified channel (e.g. XRechnung/ZUGFeRD) — see Q-07.
- Native mobile apps (responsive web only).
- On-premises deployment.

### 8.6 Open questions for the CEO
| ID | Question | Why it matters | Proposed default |
|---|---|---|---|
| Q-01 | Approve the pricing/packaging hypothesis (3 tiers, spend-band value metric) as the basis for discovery interviews? | Drives tier gating of features | Yes, as hypothesis only |
| Q-02 | ~~Schedule Project & Change Management in `roadmap.md` (proposed: Phase 8) or keep it FUTURE?~~ **CLOSED 2026-12-04 by CEO directive 2026-12-03.** §6 states "The product scope includes the following modules." and lists "K. Project and Change Management" ("Project portfolio.", "Roadmaps.", "Tasks.", "Milestones.", "Budgets where configured.", "Stakeholders.", "Requirements.", "Use cases.", "Risks.", "Change requests.", "UAT.", "Training.", "Adoption.") and, under "A. Procurement Management", "RFQs.", "Supplier quotations.", "Quotation comparison." and "Contract management." | §8 does not assign modules to phases; the phase assignment is the CPO's, consistent with §8 ("Phase 4 – Procurement Core … Implement the actual procurement workflows.") and the earlier roadmap proposal | PCM → Phase 8 (FR-PCM-001–010); RFQ/quotations/contracts → Phase 4 (FR-PROC-016, -019, -021–027); `roadmap.md` rows 4 and 8 updated |
| Q-03 | Which SAP generation is the first adapter target (S/4HANA, ECC, both)? | Phase 11 adapter design | S/4HANA first; ECC via file extracts |
| Q-04 | Is Native mode (full P2P without ERP) required in R1.0, or Integrated mode only? | Large scope driver in Phase 4 | Both, Native limited to single company code |
| Q-05 | Confirm the proposed 15-locale set and whether Nordic languages are needed before R1.0. | Translation budget and layout testing | Locale set as in NFR-I18N-002; translations after R1.0 |
| Q-06 | Preferred AI approach for the assistant: in-platform only, or external model provider (needs DR, DPA, tenant opt-in)? | Phase 9 architecture and cost | In-platform first; external via DR |
| Q-07 | Include e-invoicing (XRechnung/ZUGFeRD) ingestion in R1.0? | German B2B e-invoicing obligations are a likely buyer question | Ingestion as structured file in R1.x |
| Q-08 | Retention period for website demo requests and approval of legal texts (Impressum, privacy policy) by a qualified person? | Legal compliance of the public website | 12 months; legal review before publishing |
| Q-09 | Is an external supplier portal (external users) acceptable in R1.0 from a security-review perspective? | Increases attack surface; needs P1-006 coverage | Yes, invitation-only, Should priority |
| Q-10 | Target availability commitments (99.5 % / 99.9 %) — acceptable for sales materials before hosting is chosen? | Must not over-promise | Publish only after hosting decision |

---

## 9. Traceability and acceptance of this PRD
- Phase 1 gate criterion 1 mapping: vision/positioning (Section 1), target customers (2.1–2.2), ≥ 9 personas (Section 3: 10 core + 1 external; role catalogue 3.12), business value (2.3), FRs for all 12 capabilities (4.3–4.14), NFRs (Section 5), enterprise use cases with Given/When/Then (Section 6: 22 use cases since v1.2), status label for every capability (4.2 and per section).
- Each FR ID is traced to process-level use cases in P1-002 (`use-cases.md` index "PRD FR IDs" column and "PRD use cases ↔ BA use cases" table), and will be traced to screens (P1-008) and tests (Phase 2+). Known gap: PRD UC-07 (spend and maverick analysis) has no BA use case yet; to be detailed with the P1-008 screen specs (owner senior-business-analyst). Mockups (P1-008) must show the status label and "Demo data" marker defined here and must use the ODR-003 defaults stated in Section 4.
- v1.0, v1.1 and v1.2 are IMPLEMENTED and committed (v1.1 in `8d65eb1`, v1.2 in `d8dd652`); revision 2026-12-04 adds round-3 wording fixes, committed in `ec1cd0c` (stale statement corrected per re-check M-1, `evidence/phase-1/recheck-round3-ec1cd0c.md`). The document becomes INDEPENDENTLY VERIFIED only after the senior-business-analyst re-check of v1.2 and the qa-lead review are recorded, and ACCEPTED only with CEO approval quoted verbatim.

---

## 10. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | 2026-12-02 | chief-product-officer | Initial draft for review (P1-001) |
| 1.2 | 2026-12-04 | chief-product-officer | Revision 2: BA round 2 (`evidence/phase-1/review-P1-001-P1-007-ba-2026-12-03.md`) BA-1, BA-2, BA-4. Scope per CEO directive 2026-12-03 §6 A/K: RFQ, supplier quotations, quotation comparison/award and contract management PLANNED in Phase 4 (FR-PROC-019 rewritten, FR-PROC-016 S → M, new FR-PROC-021–027); Project & Change Management FUTURE → PLANNED in Phase 8 (FR-PCM-003/004 → M, FR-PCM-005 → S, new FR-PCM-006–010); new UC-20, UC-21, UC-22; Q-02 closed; system-of-record table, §8.1/8.3/8.5 aligned; stale "not committed" statements fixed; UC-06 uses dataset supplier `SUP-0013`. v1.2 committed `d8dd652`; rev 2026-12-04 adds round-3 wording fixes (re-check `evidence/phase-1/recheck-round2-d8dd652.md`: RFQ ≥ 3 suppliers, scoring 60/20/20, ceiling alerts 80/100 % and expiry alerts 90/30/0 labelled CPO defaults; FR-PROC-019 attributes only scope to the directive; UC-20 "qualified" = dataset `ACTIVE` + category; BA-3 closed), committed in `ec1cd0c`; round-3 re-check M-1 (stale "not yet committed") corrected. |

Status meanings: RESOLVED = fixed in this document (**reported** by the author; becomes **verified** only after the BA re-check). PARTIAL = fixed here, remaining step owned by someone else. OPEN = not fixed.

### 10.5 BA review round 2 (v1.1 re-check, 2026-12-03)
| ID | Sev. | Resolution in v1.2 | Status |
|---|---|---|---|
| BA-1 | Major | CEO directive 2026-12-03 applied: capability table rows 1 and 11; 4.3 purpose, FR-PROC-016 (S → M), FR-PROC-019 (C/FUTURE → M/PLANNED Phase 4), new FR-PROC-021–027; 4.13 rewritten (PLANNED Phase 8, FR-PCM-001–010); M-03 and FR-SPND-012 no longer conditional; FR-AI-010 re-assessment recorded as open CPO item; UC-18 note; new UC-20 (quotation comparison/award), UC-21 (contract lifecycle with expiry alert), UC-22 (change request with UAT sign-off); §1.4, §8.1, §8.3, §8.5 aligned; Q-02 closed quoting directive §6; `roadmap.md` rows 4 and 8 updated | RESOLVED (PRD); follow-ups: RBAC rows for RFQ/quotation, `evaluator` status and FR-PCM-003/-005–010 plus UAT sign-off SoD rule (owner CISO); IA routes for RFQ, contracts and PCM (owner P1-004 author); P1-002 process/BA use cases (owner senior-business-analyst); demo data for RFQs/quotations/projects (owner data-ai-lead) |
| BA-2 | Minor | Header State, §9 and §10 v1.1 row state v1.1 committed in `8d65eb1`; round 3: header, §9 and §10 v1.2 row state v1.2 committed in `d8dd652` (rev 2026-12-04 round-3 wording fixes committed in `ec1cd0c`; re-check M-1 fixed) | RESOLVED |
| BA-3 | Minor | `project-management/phases/phase-1.md` line 10 now marks `hq` as superseded (ADR-003); confirmed in re-check `evidence/phase-1/recheck-round2-d8dd652.md` | CLOSED |
| BA-4 | Note | UC-06 uses dataset supplier `SUP-0013` Ankerfeld Hydraulik GmbH (category `HYD`); scorecard inputs labelled as Q3 test-fixture values differing from dataset LTM values | RESOLVED |

### 10.1 BA review of P1-001 (round 1)
| ID | Sev. | Resolution in v1.1 | Status |
|---|---|---|---|
| D-01 | Major | FR-PROC-004 states the ODR-003 D1 bands A–E; UC-02 preconditions and criteria rewritten (€62,000 → band C, no FIN step; €346,000 → PM ∥ FIN; €1,240,000 → band E with `board_approver` and step-up); "plant procurement lead" removed; P-07 top tasks corrected | RESOLVED |
| D-02 | Major | FR-PROC-012 tolerances (+2 % and ≤ €100, stricter applies); FR-PROC-013 variance acceptance by FIN only, buyer justification > €1,000, PO creator never accepts; UC-04 rewritten with concrete synthetic numbers and positive/negative criteria | RESOLVED |
| D-03 | Major | FR-AI-001 rewritten to the ODR-003 D4 policy (no AI decision without a human; bands ≥ 0.90 / 0.60–0.89 / < 0.60); new FR-AI-011 (optional ETL-only auto-apply, Should) and FR-AI-012 (upward-only drift control); UC-13 flow and criteria rewritten | RESOLVED |
| D-04 | Major | FR-PROC-010 rewritten per ODR-003 D5 (cumulative against last approved value, band crossing, supplier/currency change, any change after approval) | RESOLVED |
| D-05 | Major | FR-SUP-005 rewritten per SOD-02 (maker SUP with call-back attestation, checker FIN after step-up, pending never used); UC-05 flow and AC2 rewritten; new criterion for pending data not used | RESOLVED |
| D-06 | Major | NFR-SEC-003 references the RBAC §1 MFA column as single source of truth (copy of the v1 list for reading); FR-ADM-005 aligned; Phase 2 auth decision D-20 recorded as open (other owner) | RESOLVED |
| D-07 | Major | New Section 3.12 role catalogue: code, display names en/de, persona, RBAC short, MFA, attribute eligibility; adds `platform_operator`, `integration_service` (CISO's choice), `supplier_external`, `ap_clerk`, `warehouse_clerk`, `quality_inspector`, `data_steward`; `board_approver` on P-10 with ODR-003 fallback | RESOLVED |
| D-08 | Minor | UC-10 maps company codes `NM01`/`NM02` and plants `KI01`/`RO01`/`GD01`; Section 6 conventions state them | RESOLVED |
| D-09 | Minor | RBAC v1 §3.10 now lets CAT draft (propose) KPI definitions and requires PM approval "not own draft"; FR-KPI-002 and UC-08 aligned; financial KPIs need FIN validation (FR-KPI-002, UC-08 AC3) | RESOLVED |
| D-10 | Minor | UC-09 actor is `data_steward` (RBAC v1 §3.11); TA limited to connection/template and technical loads | RESOLVED |
| D-11 | Minor | New FR-ETL-011 batch ON_HOLD; UC-09 hold and second-person release criterion | RESOLVED |
| D-12 | Minor | Permission keys (`kpi.approve`, `integration.manage`, `requisition.approve`) replaced by role-based criteria in UC-08, UC-09, UC-12; Section 6 convention "criteria name roles, not permission keys" | RESOLVED |
| D-13 | Minor | Event names aligned to `<entity>.<past_tense_verb>`: `integration.sync_requested` / `integration.sync_succeeded` (UC-03), `invoice.blocked` (UC-04), `report.exported` (UC-07), `import.*` / `dq.run_completed` (UC-09), `api_key.created` (UC-11); convention stated in FR-ADM-006 and Section 6 | RESOLVED |
| D-14 | Minor | FR-ADM-013 aligned with SR-15: 30 min default, 15 min default and maximum cap for TA, FIN, POP; tenant may shorten, not lengthen beyond the cap | RESOLVED |
| D-15 | Minor | FR-SUP-007 defines the default normalisation, weights, classes and missing-rating rule; UC-06 AC1 reproducible (56 / 58 / 90 / 50 → 62.2, class C). Copying the normalisation into `kpi-definitions.md` is a P1-007 follow-up (BA review F-2) | RESOLVED |
| D-16 | Minor | FR-PROC-008: reminder 2 business days, escalation 4 business days (tenant calendar) | RESOLVED |
| D-18 | Minor | UC-14 AC3 rewritten with a role whose read-only access is explicit in RBAC (`auditor`); "unless granted" removed | RESOLVED |
| D-19 | Minor | UC-12 renamed "on requisition approval" | RESOLVED |
| D-20 | Minor | FR-AI-002 lists reviewer roles per RBAC §3.6 (CAT, STB, OPB for assigned categories, SUP, REQ own lines); UC-13 actor note | RESOLVED |
| N-01 | Note | FR-ADM-006 documents source IP as personal data and an audit-record exception; NFR-PRV-004 states the exception; legal basis to the Art. 30 register (DPO confirmation pending) | RESOLVED |
| N-02 | Note | PRD UC-07 has no BA use case; recorded in Section 9 as a P1-002/P1-008 action (owner senior-business-analyst) | OPEN (owner senior-business-analyst; not a PRD defect) |
| N-03 | Note | FR-SUP-004 and UC-05 reference Q-09; label stays PLANNED | RESOLVED |

### 10.2 Architect note N-3 (P1-006 review)
| Item | Source | Resolution in v1.1 | Status |
|---|---|---|---|
| Role codes | D-07 | Section 3.12 mirrors the RBAC v1 machine codes, incl. `integration_service`, `platform_operator`, `supplier_external` and the CPO F-2 roles | RESOLVED |
| AI auto-accept | D-10 | FR-AI-001 / FR-AI-011 / FR-AI-012, UC-13 | RESOLVED |
| MFA scope | D-11 | NFR-SEC-003 references RBAC §1 | RESOLVED |
| Session timeout | D-21 | FR-ADM-013 per SR-15 | RESOLVED |

### 10.3 KPI mismatches (`kpi-definitions.md` §6) and AI register
| ID | Resolution in v1.1 | Status |
|---|---|---|
| M-01 | OTD reference date = confirmed date, fallback requested date, tolerance default 0 days; demo approximation labelled (FR-KPI rules) | RESOLVED (PRD); P1-007 generator/definition follow-up, owner data-ai-lead |
| M-02 | PO cycle time ends at PO release; creation date only for documents without release step, flagged | RESOLVED (PRD); P1-007 follow-up, owner data-ai-lead |
| M-03 | Realised savings labelled "calculated, not finance-validated" until a validation workflow exists (PCM, Q-02) | RESOLVED (PRD); P1-007 and P1-008 label follow-up |
| M-04 | Payment-term compliance default "paid on or before due date"; optional early-payment window; early payment without discount as secondary indicator; hypothesis for discovery | RESOLVED (product default) |
| M-05 | Two catalogue KPIs (amount + rate) confirmed in FR-KPI-001 | RESOLVED |
| AI-004 label (register O-1) | FR-AI-010 FUTURE confirmed with reasoning; IA route and demo placeholders only with FUTURE label; re-assessment tied to Q-02 | RESOLVED (PRD); IA route label follow-up, owner P1-004 author; register status text, owner data-ai-lead |
| FR-AI-001 auto-accept (register O-2) | See D-03 | RESOLVED |

### 10.4 CPO finding F-1 (review of P1-002)
| F-1 item | Resolution in v1.1 | Status |
|---|---|---|
| UC-02 bands | See D-01 | RESOLVED |
| UC-04 variance acceptance (SOD-03) | See D-02 | RESOLVED |
| FR-AI-001 auto-accept | See D-03 | RESOLVED |
| FR-PROC-010 wording | See D-04 | RESOLVED |
| UC-10 company codes | F-1 proposed 1000/2000; superseded by the committed dataset codes `NM01`/`NM02`, which the BA revision also uses (see D-08) | RESOLVED |
| Role code `procurement_head` vs RBAC name | RBAC v1 adopts `procurement_head` as machine code; Section 3.12 | RESOLVED |
| Audit event naming convention | See D-13 | RESOLVED |

Open CEO questions Q-01 and Q-03–Q-10 (Section 8.6) are unchanged and remain open; Q-02 is closed in v1.2 by the CEO directive 2026-12-03 (Section 10.5); no revision decides a reserved item.
