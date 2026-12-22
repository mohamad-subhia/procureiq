# ProcureIQ — Process Models & User Journeys

| Field | Value |
|---|---|
| Task | P1-002 (Phase 1 — Product Design & Design System) |
| Author | senior-business-analyst (VHQ-006) |
| Independent reviewer | chief-product-officer — review record `evidence/phase-1/review-P1-002-cpo.md` (round 1: APPROVE WITH CHANGES) |
| Document state | IMPLEMENTED, revision 1 (addresses review round 1). Awaiting CPO re-check (review condition 2). Not INDEPENDENTLY VERIFIED. |
| Related | `docs/product/use-cases.md`, `docs/product/glossary.md`, `docs/product/kpi-definitions.md` (P1-007), IA/route map (P1-004) |

> **Demo data.** Every organisation, person, supplier, document number and amount in this document is **synthetic** and belongs to the fictional demo tenant **Nordic Marine Industries GmbH**. Any similarity to real companies or people is unintended. All SAP, Power BI, Power Automate and e-mail delivery interactions are **MOCK** until a CEO-approved Decision Request allows a SANDBOX or LIVE connection.

---

## 0. Conventions

### 0.1 Notation (textual BPMN)
| Symbol | Meaning |
|---|---|
| `(S)` | Start event |
| `(E)` | End event |
| `[T]` | Task (user or system) |
| `<X>` | Exclusive gateway (exactly one path) |
| `<+>` | Parallel gateway (all paths) |
| `<O>` | Inclusive gateway (one or more paths) |
| `(Timer)` | Timer event (boundary or intermediate) |
| `(!)` | Error / exception event |
| `(Msg)` | Message event (inbound/outbound to an external system or person) |

Each process has: purpose, capability status, trigger, lanes, a step table (lane, step, system touchpoint, audit event), gateway rules, exceptions, and KPIs fed.

### 0.2 Audit events
Every state change writes one append-only audit record (engineering rule "Audit"). Event names follow `<entity>.<past_tense_verb>`. Every record carries:

`tenant_id`, `actor_id` (user, service account or `system`), `actor_role`, `source` (`ui` | `api` | `adapter:<name>` | `ai` | `scheduler`), `entity_type`, `entity_id`, `timestamp_utc`, `before_hash`, `after_hash`, `correlation_id`, `reason` (mandatory for rejections, overrides, waivers).

Read-only actions are not audited, except exports and access to restricted data (marked "audit: access").

### 0.3 Capability status
Labels follow the Phase 1 convention (PRD §4.1): **LIVE**, **INTERACTIVE DEMO**, **PLANNED** (scheduled in roadmap phases 2–12), **FUTURE** (vision, not scheduled). Today (Phase 1) nothing is built; every process below is a specification. Columns follow PRD §4.2.

| Process | Current status | Roadmap phase | Target status @ Phase 12 (PRD §4.2) |
|---|---|---|---|
| P-01 Requisition-to-PO | PLANNED | 4 (core, fixed rules), 8 (configurable approvals, delegation, reminders, budget check) | LIVE |
| P-02 Goods receipt & 3-way match | PLANNED | 4 | LIVE |
| P-03 Supplier onboarding & qualification | PLANNED | 5 | LIVE (external risk-data feeds FUTURE) |
| P-04 Supplier performance & risk escalation | PLANNED | 5 | LIVE |
| P-05 Sourcing event (RFQ) → award → contract | **FUTURE (vision, not scheduled)** | after 12 (PRD FR-PROC-019; excluded from R1.0 by PRD §8.5) | FUTURE |
| P-06 Spend import via Data Integration Center | PLANNED | 6 | LIVE |
| P-07 KPI definition & target cascade | PLANNED | 7 | LIVE |
| P-08 Power Automate approval hand-off | PLANNED | 8 (MOCK), 11 (live only after DR) | INTERACTIVE DEMO (MOCK) → LIVE on DR |
| P-09 SAP PO sync | PLANNED | 6 (MOCK), 11 (SANDBOX/LIVE only after DR) | INTERACTIVE DEMO (MOCK) → LIVE on DR |
| P-10 AI classification with human review | PLANNED | 9 | LIVE (in-platform model) |
| P-11 Change request (Project & Change Management) | **FUTURE (unscheduled), pending CEO answer to PRD Q-02 (proposed Phase 8)** | not in `roadmap.md` | LIVE only if scheduled |

### 0.4 Demo tenant context (Nordic Marine Industries GmbH)
| Item | Value (synthetic) |
|---|---|
| Business | Shipbuilding and marine equipment (ferries, offshore service vessels, deck machinery) |
| Sites | HQ Kiel; plants Kiel (`KI01`, shipyard & outfitting), Rostock (`RO01`, propulsion & hydraulics assembly), Gdańsk (`GD01`, hull block fabrication) |
| Company codes | `NM01` Nordic Marine Industries GmbH (DE; plants Kiel and Rostock), `NM02` Nordic Marine Polska Sp. z o.o. (PL; plant Gdańsk; local currency PLN, group reporting in EUR) — as in the committed P1-007 dataset (`design/data/nordic-marine/tenant.json`) |
| Purchasing organisation | `NM00` (central), purchasing groups `S01` Steel & Metals, `C01` Coatings & Chemicals, `H01` Deck Machinery & Hydraulics, `E01` Electrical, `I01` Indirect. Purchasing groups (SAP `EKGRP`) are buyer teams; spend categories come from the tenant taxonomy (P1-007). |
| Operating mode | **Integrated mode** (PRD §1.4): SAP (MOCK) is the system of record for PO, GR and invoice; ProcureIQ owns requisitions, approvals, supplier qualification, KPIs and DQ. Native mode steps are marked where they differ. |
| Size | 2,400 employees, €480 M revenue |
| Fictional suppliers used | Ostsee Grobblech AG (steel plates), Nordlicht Marine Coatings GmbH (marine paint), Hansewinde Hydraulik GmbH (hydraulic winches), Wisła Armatura Sp. z o.o. (valves), Förde Schweißtechnik KG (welding consumables), Skagen Kabel A/S (marine cables), Haff Industrieservice GmbH (on-site services) |

Plant codes `KI01`/`RO01`/`GD01` are SAP-style 4-character plant keys; the committed dataset uses the same values as `erp_plant_code` (internal ids `PL-KIE`/`PL-ROS`/`PL-GDN`), which closes CPO review finding F-3b.

### 0.5 Personas (PRD §3, authoritative) and role codes
Personas, names, jobs and plants are taken from PRD §3 and the P1-007 user list (`U-001`–`U-010`). Role codes are the PRD codes, which the CPO (review R-2) and the architect (P1-006 review D-07) recommend as canonical machine codes. The RBAC abbreviation is given for cross-reference to `rbac-matrix.md`.

| PRD ID | Persona | Demo person (fictional, dataset id) | Job, location | Role code | RBAC v0 |
|---|---|---|---|---|---|
| P-01 | Procurement Manager / CPO | Dr. Katrin Albers (U-001) | CPO / Head of Procurement, Kiel HQ | `procurement_head` | PM |
| P-02 | Strategic Buyer | Jonas Wendt (U-003) | Strategic Buyer Steel & Plates, Kiel | `buyer_strategic` | STB |
| P-03 | Operational Buyer | Marta Kowalska (U-004) | Operational Buyer, plant Gdańsk | `buyer_operational` | OPB |
| P-04 | Category Manager | Henrik Sørensen (U-005) | Category Manager Electrical & Automation (and Engineering services), Kiel | `category_manager` | CAT |
| P-05 | Supplier Manager | Lea Hoffmann (U-006) | Supplier Quality & Development, Kiel | `supplier_manager` | SUP |
| P-06 | Requester | Tobias Krüger (U-007) | Production Engineer, plant Rostock | `requester` | REQ |
| P-07 | Finance Controller | Sabine Reuter (U-008) | Head of Controlling, Kiel | `finance_controller` | FIN |
| P-08 | Tenant Admin | Felix Brandt (U-009) | IT Business Partner Procurement, Kiel | `tenant_admin` | TA |
| P-09 | Auditor | Ingrid Lund (U-010) | Internal Audit (read-only, time-boxed) | `auditor` | AUD |
| P-10 | Executive | Michael Jansen (U-002) | CFO / Managing Director | `executive` | EXE |
| P-11 | Supplier Contact (external, secondary) | Sales coordinator of a fictional supplier (unnamed) | External, own company data only | `supplier_external` | not in RBAC v0 |

**Supporting actors (not personas).** Named where the P1-007 dataset has a user; unnamed otherwise.

| Actor | Demo person (dataset id) | Role code / attribute | Status |
|---|---|---|---|
| Category Manager Steel & plates, Castings & forgings, Coatings & paints | Malin Kiesberg (U-011) | `category_manager` | in RBAC |
| Category Manager Propulsion, Hydraulics | Tomasz Wydmiński (U-012) | `category_manager` | in RBAC |
| Category Manager MRO, Logistics, IT & services | Svenja Möllerhoff (U-013) | `category_manager` | in RBAC |
| Operational Buyers Kiel, Rostock | Nils Reepschläger (U-014), Paula Ankerholt (U-015) | `buyer_operational` | in RBAC |
| Cost-centre / plant approvers (band A, limit €5,000) | Lars Tidemann (U-016, Kiel), Birte Wellhöft (U-017, Rostock), Piotr Bursztynowicz (U-018, Gdańsk) | approver attribute (org-unit approver) | attribute in RBAC §1; dataset role `plant_manager` |
| AP clerk | Greta Hafenmeyer (U-019) | `ap_clerk` (APC) | RBAC §1.1; dataset fixed 2026-12-03 (P12-S-8) |
| Data steward | Mats Dünenberg (U-020) | `data_steward` (DST) | RBAC §1.1; dataset fixed 2026-12-03 (P12-S-8) |
| Other requesters | U-021 to U-031 | `requester` | in RBAC |
| Warehouse clerk, quality inspector | unnamed | proposed `warehouse_clerk`, `quality_inspector` | pending CISO |
| WBS element owner, project controller, EHS officer, legal counsel, technical evaluator | unnamed | proposed approver/reviewer attributes | pending CISO |
| Deputy Head of Procurement (delegate) | unnamed | `procurement_head` with delegation | in RBAC (SOD-15) |

### 0.6 Role-code mismatches to resolve (input for the CISO's P1-006 revision)
The CISO is revising `rbac-matrix.md` in parallel. This list reflects the v0 file as read during this revision.

| # | Mismatch | Where | Proposed resolution |
|---|---|---|---|
| M-1 | RBAC v0 has abbreviations only (REQ, OPB, …); PRD, dataset and this document use `snake_case` codes | RBAC §1.1 | Add a machine-code column with the PRD codes (architect D-07) |
| M-2 | `supplier_external` (PRD P-11) missing | RBAC §1.1, §3.2 | Add (architect D-06) |
| M-3 | ISA has no machine code; architect suggests `integration_service`, CPO R-2 suggests `integration_service_account` | RBAC §1.1 | CISO to choose one; this document uses `integration_service_account` |
| M-4 | Category Manager limit €50,000 (RBAC v0 §5.2) vs €25,000 (ODR-003 D1). The committed dataset already uses ODR-003 D1 (bands 5k / 25k / 250k / 1M, `tenant.json` `approval_policy`) | RBAC §5.2 | Align RBAC §5.2 to ODR-003 D1 |
| M-5 | Executive cannot carry the approver attribute (RBAC §1); ODR-003 D1 band E needs it | RBAC §1 | CISO amendment limited to band E; otherwise ODR-003 fallback (Finance Controller with board-level limit, Executive FYI) |
| M-6 | ~~No roles for AP clerk, data steward~~ — resolved: RBAC §1.1 has APC and DST, dataset maps them (2026-12-03, P12-S-8). Still open: warehouse clerk, quality inspector | RBAC §1.1 | Add roles or define them as scoped attributes (CPO F-2c) |
| M-7 | No attributes for WBS owner / project controller, EHS officer, legal counsel, technical evaluator | RBAC §1 | Add as attributes |
| M-8 | Requester has no permission on AI suggestions for own requisition lines | RBAC §3.6 | Add `V:o A:o` for REQ on own lines (CPO D-28 recommendation), needed for UC-001 AC2 (Phase 9) |
| M-9 | No rows for KPI targets, dataset publication, approval-matrix simulation | RBAC §3.3, §3.5, §3.7 | Add rows (architect D-08) |
| M-10 | Executive is read-only, so cannot set group KPI targets | RBAC §1.1, §3.3 | This document now has the Procurement Manager record board-agreed targets (P-07). Optional: CISO adds an EXE "approve group targets" permission |

---

## P-01 Requisition-to-PO (with approval matrix)

**Purpose.** Turn an internal need into a released, supplier-confirmed purchase order with a compliant, auditable approval.
**Trigger.** A requester identifies a need (stock-out, project demand for hull NB-417, maintenance).
**Lanes.** Requester · Approvers (cost-centre manager or WBS element owner, project controller, Category Manager, Procurement Manager, Finance Controller; Executive for band E only if the CISO grants the band-E attribute) · Operational Buyer · Strategic Buyer (sourcing check above €50,000 without contract) · ProcureIQ (procurement module, workflow engine) · Power Automate adapter (MOCK, optional channel, see P-08) · SAP adapter (MOCK, see P-09) · Supplier (external).
**Operating mode.** In Integrated mode (demo tenant) the released PO is handed over to SAP (MOCK) and SAP is the PO record (PRD FR-PROC-009, FR-SAP-004). In Native mode the ProcureIQ PO is the record and step 16 (b) does not apply.

### Steps
| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | Requester | `(S)` Need identified | — | — |
| 2 | Requester | `[T]` Create requisition: catalogue item, framework-contract item or free text; quantity, need-by date, plant, account assignment (cost centre, WBS element or internal order) | Procurement › Requisitions › New | `requisition.created` (status DRAFT) |
| 3 | ProcureIQ | `[T]` Guided proposal for free-text lines: category, preferred supplier and valid framework contract. **Phase 4: rule-based** (keyword and material-group rules, FR-PROC-002). **From Phase 9:** AI suggestion (P-10), labelled "AI suggestion" | Inline proposal panel | `requisition.proposal_applied`; from Phase 9 also `ai.suggestion_generated` |
| 4 | ProcureIQ | `[T]` Validate: mandatory fields, account assignment valid for plant, supplier not blocked, need-by date ≥ supplier lead time (warning). **From Phase 8 (FR-PROC-017):** budget availability check; default **warning**, block only if the tenant enables block mode | Validation summary | — |
| 5 | ProcureIQ | `<X>` Validation passed? **No** → show errors, stay DRAFT, return to step 2. **Yes** → step 6 (budget warning does not stop submission in default mode) | — | — |
| 6 | Requester | `[T]` Submit | Submit button | `requisition.submitted` (DRAFT → SUBMITTED) |
| 7 | ProcureIQ | `[T]` Determine approval route from the active approval-matrix version (value band + category rules + SoD); a budget overrun adds the Finance Controller in any band (ODR-003 D1) | Approval route preview on the requisition | `approval.route_determined` (stores matrix version id and route reasons) |
| 8 | ProcureIQ | `<X>` Auto-approval eligible? (all lines are catalogue or framework-contract items, total ≤ €5,000, supplier qualified, and, once the budget check exists, budget available) **Yes** → step 11. **No** → step 9 | — | `approval.auto_approved` (actor `system`) |
| 9 | Approvers | `[T]` Approve / reject (reason mandatory) / return for clarification, for each step in sequence (parallel where the matrix says parallel) | My Approvals inbox; optional Teams approval via P-08 (MOCK) | `approval.step_approved` / `approval.step_rejected` / `approval.step_returned` |
| 9a | ProcureIQ | `(Timer)` **2 business days** without decision → reminder; **4 business days** → escalate to the deputy defined in delegation rules or the next approver (tenant working calendar; ODR-003 D6) | In-app notification; e-mail via MOCK outbox until an e-mail provider DR is approved | `approval.reminder_sent`, `approval.escalated` |
| 10 | ProcureIQ | `<X>` Outcome? **Rejected** → `(E)` requisition REJECTED, requester notified with reason. **Returned** → requester edits, new version, back to step 6. **All approved** → step 11 | — | `requisition.rejected` / `requisition.returned` / `requisition.approved` |
| 11 | ProcureIQ | `[T]` Route approved requisition to the responsible purchasing group's work queue | Buyer work queue | `requisition.assigned` |
| 12 | Operational Buyer | `<X>` **Sourcing check (not an approval step; ODR-003 D1).** **Framework contract exists** → step 13 (call-off). **No contract, ≤ €10,000** → one quotation sufficient. **€10,000.01–€50,000** → minimum three quotations, documented in a price comparison. **> €50,000 without contract** → three quotations plus a price comparison document prepared or confirmed by the Strategic Buyer of the category. (A structured sourcing event is P-05, FUTURE.) Thresholds are demo-tenant configuration. | Sourcing path assistant; quotation attachments | `requisition.sourcing_path_set` |
| 13 | Operational Buyer | `[T]` Create PO from requisition (supplier, prices, Incoterms, payment terms prefilled from contract or quotation; contract reference and ceiling consumption per FR-PROC-016) | Procurement › Purchase Orders › New from requisition | `purchase_order.created` |
| 14 | ProcureIQ | `<X>` Re-approval needed? (ODR-003 D5) Value increase **> 10 % or > €5,000**, whichever is reached first, **measured cumulatively against the last approved value**; or the increase moves the total into a higher band (only missing approvers are added); or supplier or currency changed (SOD-08). Decreases need no re-approval. **Yes** → re-approval via step 9. **No** → step 15 | — | `approval.reapproval_required` |
| 15 | Operational Buyer | `[T]` Release PO (the releaser must not be the requester of any included requisition) | Release button (permission `po.release`) | `purchase_order.released` |
| 16 | ProcureIQ | `<+>` In parallel: (a) send PO PDF to supplier by e-mail (**MOCK outbox until an e-mail provider DR is approved**, FR-PROC-018); (b) hand over PO to SAP via adapter (P-09, MOCK; Integrated mode); (c) update commitment (from Phase 8, with the budget check) | Outbox; Integrations › Sync runs | `purchase_order.sent`, `integration.sync_requested`, `budget.commitment_updated` |
| 17 | Supplier | `(Msg)` Order confirmation (Auftragsbestätigung) with confirmed date and price | Buyer enters or uploads confirmation (ordering via a supplier portal is not in scope) | `purchase_order.confirmed` |
| 18 | Operational Buyer | `<X>` Confirmation deviates (price or date)? **Yes** → negotiate or change PO (a price increase is checked at step 14). **No** → `(E)` PO OPEN for goods receipt (P-02) | PO detail › Confirmations | `purchase_order.changed` |
| 19 | ProcureIQ | `(Timer)` No confirmation 5 business days after release → reminder task to buyer | Buyer work queue | `purchase_order.confirmation_overdue` |

### Approval matrix — value bands (requisition total, net, tenant base currency; ODR-003 D1)
Approvers are cumulative. Band upper bounds are inclusive. The matrix is tenant configuration, versioned, and every route stores the version used. These are product defaults; the demo tenant uses them unchanged.

| Band | Net value | Approvers added | Notes |
|---|---|---|---|
| A | ≤ €5,000 | Cost-centre manager (org-unit approver attribute; WBS element owner for project account assignment) | Auto-approval allowed (step 8) |
| B | €5,000.01 – €25,000 | + Category Manager (own categories) | |
| C | €25,000.01 – €250,000 | + Procurement Manager | |
| D | > €250,000 | + Finance Controller, **in parallel** with the Procurement Manager | |
| E | > €1,000,000 | + Executive (Geschäftsführung) | Needs the CISO to allow the approver attribute for `executive`, limited to band E. **Fallback (decided in ODR-003):** a Finance Controller user with a board-level approval limit approves and the Executive receives an FYI notification. |

A budget overrun adds the Finance Controller in any band (from Phase 8, with the budget check). The Operational Buyer is **not** an approver (no approve right in RBAC §3.1); the commercial review is the sourcing check at step 12.

### Approval matrix — category rules (demo-tenant configuration examples, not product defaults)
| Category / condition | Additional rule |
|---|---|
| Steel & Metals (direct material for class-approved hulls) | Sourcing check (step 12): the buyer confirms the specification requires an inspection certificate EN 10204 3.2 and the supplier holds a valid classification-society approval for the grade. Not an approval step. |
| Coatings & Chemicals | New material (no SDS on file) → approval of the safety data sheet by an EHS officer (approver attribute) before PO release. |
| Deck Machinery & Hydraulics with WBS element (newbuild project) | Project controller of the WBS element approves (approver attribute; in addition to band A). |
| CAPEX (account assignment = investment order) | Finance Controller always approves, regardless of band. |
| IT hardware, software, cloud services | IT security and licence check by an approver-attribute holder in the IT function. Not the Tenant Admin role, which cannot approve (RBAC §1). |
| On-site services (contractors in plant) | EHS contractor-safety check; legal review (attribute holder) if the service could be classified as temporary agency work (Arbeitnehmerüberlassung). |
| Consulting, marketing, sponsoring | From €5,000.01 the Procurement Manager is added in addition to the Category Manager. |
| Supplier with status "Conditionally qualified" | Supplier Manager approval; blocked if the PO would exceed the supplier's spend cap. |

**Segregation-of-duties rules (enforced server-side):** a user never approves their own requisition, one raised on their behalf, or one where they are the recipient (SOD-01); the PO releaser cannot be the requester; the Procurement Manager who proposed an approval-matrix version cannot approve under that version for 30 days (rule configurable, default on); an approver holding two roles in the same route counts once and the next higher approver is added.

**Worked examples (synthetic).**
- Requisition PR-2026-118790 by Tobias Krüger, plant Rostock, cost centre `4711-ROS-PROD`: 40 spools welding wire G3Si1 from the Förde Schweißtechnik KG catalogue at €58.40 = **€2,336.00** → band A, catalogue, supplier qualified → auto-approved.
- Requisition PR-2026-118734 by Tobias Krüger, plant Rostock, WBS element `NB-417.03.HULL`: 4 × mooring winch 25 t, hydraulic, from Hansewinde Hydraulik GmbH under framework agreement CT-2025-0019 at €86,500 each = **€346,000** → bands A + B + C + D plus the WBS rule → route: WBS element owner → project controller → Category Manager Hydraulics (Tomasz Wydmiński) → Procurement Manager (Dr. Katrin Albers) ∥ Finance Controller (Sabine Reuter). Five approvers in four stages.

**KPIs fed.** PO cycle time and maverick spend % (seed catalogue); contract coverage % (seed catalogue); approval cycle time and auto-approval rate are *candidate KPIs (not in the seed catalogue; P1-007 KPI-015 "pending approval age" is related)*.

---

## P-02 Goods receipt & 3-way invoice match

**Purpose.** Confirm what was received, check quality, and release only correct invoices for payment. ProcureIQ does not execute payments; it releases invoices to the ERP (SAP, MOCK) for payment.
**Trigger.** Delivery arrives at a plant (goods) or a service is completed (services); an invoice arrives.
**Lanes.** Warehouse clerk · Quality inspector · Requester (service confirmation) · Operational Buyer · AP clerk / Finance Controller · Supplier (external) · ProcureIQ · SAP adapter (MOCK).
**Operating mode.** The steps describe **Native mode** (FR-PROC-011, FR-PROC-012). In **Integrated mode** (demo tenant) GR, inspection results, invoices and their match status are mirrored from SAP (MOCK, P-09 step 6); ProcureIQ shows match exceptions with reason codes and records the resolution decisions of steps 15–18 (FR-PROC-013), which are handed back as status to SAP (MOCK).

### Steps — goods receipt
| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | Warehouse | `(S)` Delivery arrives with delivery note | — | — |
| 2 | Warehouse | `[T]` Find PO by PO number on delivery note; enter received quantity per line, delivery note number, date | Receiving › Goods receipt (tablet-friendly) | — |
| 3 | ProcureIQ | `<X>` Over-delivery beyond tolerance (default 0 % for direct material, 5 % for bulk consumables)? **Yes** → reject excess quantity, warehouse documents refusal. **No** → step 4 | — | `goods_receipt.over_delivery_rejected` |
| 4 | ProcureIQ | `<X>` Inspection required? (material flagged for incoming inspection, e.g. class steel requiring certificate 3.2) **Yes** → post GR to quality-inspection stock, step 5. **No** → post GR to unrestricted stock, step 8 | GR posting, movement type 101 (SAP MOCK) | `goods_receipt.posted` |
| 5 | Quality | `[T]` Check certificate (EN 10204 3.2 with classification-society stamp), dimensions, heat number traceability | Quality › Inspection lots | — |
| 6 | Quality | `<X>` Inspection result? **Accepted** → release to unrestricted stock. **Rejected (all or partial)** → return delivery (movement type 122) and quality notification to supplier (feeds P-04) | Inspection decision | `quality.inspection_accepted` / `quality.inspection_rejected`, `goods_receipt.returned`, `quality.notification_created` |
| 7 | Requester | `[T]` (services only) Confirm service entry sheet against PO service lines | Receiving › Service confirmation | `service_entry.approved` |
| 8 | ProcureIQ | `(E)` GR available for matching; GR quantity updates PO open quantity; sync to SAP (MOCK) | — | `integration.sync_requested` |

### Steps — invoice and 3-way match
| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 9 | Supplier | `(Msg)` Invoice received as PDF or structured file. Structured e-invoice ingestion (XRechnung / ZUGFeRD) **depends on the CEO answer to PRD Q-07 (proposed R1.x)**; PRD §8.5 excludes certified e-invoicing from R1.0 | Inbound mailbox / upload | `invoice.received` |
| 10 | AP clerk | `[T]` Capture header and lines: AP clerk keys or verifies fields (AI field extraction would be Phase 9 at the earliest and always shown as a suggestion) | Finance › Invoices › Capture | `invoice.captured` |
| 11 | ProcureIQ | `<X>` Duplicate? (same supplier + invoice number, or same supplier + amount + invoice date ± 3 days) **Yes** → flag, AP clerk confirms duplicate → `(E)` rejected. **No** → step 12 | Duplicate warning | `invoice.duplicate_flagged`, `invoice.rejected` |
| 12 | ProcureIQ | `[T]` Match each invoice line to PO line and GR: price vs PO net price; quantity vs GR quantity (GR-based invoice verification) | Match workbench | — |
| 13 | ProcureIQ | `<X>` Within tolerance? (ODR-003 D2) Price: invoice unit price ≤ PO net price + 2 % **and** line overrun ≤ €100 (both must hold; only unfavourable variances block). Quantity: invoiced quantity ≤ received quantity − previously invoiced quantity. Header: total difference ≤ €5 (rounding). **All met** → step 14. **Any breached** → step 15 | — | — |
| 14 | ProcureIQ | `[T]` Mark matched, compute due date and cash-discount date from payment terms, release to SAP for posting and payment (MOCK) | Invoice status MATCHED | `invoice.matched`, `invoice.released_for_payment` |
| 15 | ProcureIQ | `[T]` Block invoice with reason code(s): `PRICE`, `QUANTITY`, `NO_GR`, `NO_PO`; assign resolution task (price → buyer, quantity / no GR → requester or warehouse) | Blocked invoices queue | `invoice.blocked` |
| 16 | Buyer / Warehouse / Finance Controller | `<X>` Resolution: **Supplier error** → buyer requests credit memo or corrected invoice. **PO price wrong** → PO change (re-approval if P-01 step 14 applies). **GR missing** → post GR. **Accept variance** (ODR-003 D2) → the **Finance Controller accepts with mandatory reason**; for a variance **> €1,000** a documented commercial justification from the buyer is required first (two different persons; the buyer proposes and never approves; SOD-03). The Procurement Manager is not involved. | Blocked invoice detail › Resolve | `invoice.variance_justified`, `invoice.variance_accepted`, `purchase_order.changed`, `invoice.credit_memo_requested` |
| 17 | ProcureIQ | `(Timer)` Blocked > 5 business days → escalate to Finance Controller; blocked within 3 days of cash-discount deadline → priority flag | Escalation banner | `invoice.escalated` |
| 18 | ProcureIQ | Re-run match after resolution → step 13 | — | `invoice.rematched` |

Tolerances are tenant-configurable (0–10 %, €0–€5,000), overridable per supplier or category; changes are audited and need Finance Controller co-approval (ODR-003 D2).

**Worked example (synthetic).** PO 4500012345 to Ostsee Grobblech AG, plant Gdańsk (`GD01`), under framework agreement CT-2024-0031: 120 t ship plate grade AH36, 20 mm, at €980/t = €117,600. GR: 118.5 t accepted after 3.2 certificate check. Invoice OG-2026-77812 (PDF): 120 t at €985/t = €118,200. Price variance €5/t = 0.51 % (within 2 %) but line overrun 120 × €5 = €600 (> €100) → `PRICE`; quantity 120 t > 118.5 t received → `QUANTITY`. Invoice blocked; Operational Buyer Marta Kowalska requests a credit memo of €2,070.00: 1.5 t not delivered (1.5 × €985 = €1,477.50) plus the price difference on the 118.5 t delivered (118.5 × €5 = €592.50). After the credit memo the invoice nets to €116,130.00 = 118.5 t × €980.

**KPIs fed.** Invoice first-time-match %, payment-term compliance, on-time delivery % (from GR date vs confirmed date), supplier quality ppm (from inspection results) — all seed catalogue. Average days blocked and cash discount captured are *candidate KPIs (not in the seed catalogue; P1-007 KPI-014 "open invoice exceptions" is related)*.

---

## P-03 Supplier onboarding & qualification

**Purpose.** Admit only verified, compliant and capable suppliers; create clean vendor master data once.
**Trigger.** A Strategic Buyer or Category Manager needs a supplier not yet in the master (new category, second source). (Requesting a supplier is `C (request)` for STB and CAT in RBAC §3.2.)
**Lanes.** Requesting Strategic Buyer / Category Manager · Supplier Manager · Supplier contact (external, `supplier_external`) · Quality · Legal (attribute) · Finance Controller (bank-data checker) · ProcureIQ · SAP adapter (MOCK).

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | Category Manager / Strategic Buyer | `(S)` Onboarding request: legal name, country, VAT ID, intended categories, expected annual spend, business justification | Suppliers › Onboarding › New request | `supplier.onboarding_requested` |
| 2 | ProcureIQ | `[T]` Duplicate check on VAT ID, name similarity, address, bank account hash (FR-SUP-009) | Duplicate candidates panel | — |
| 3 | Supplier Manager | `<X>` Duplicate? **Yes** → extend existing supplier (new category / plant) → `(E)`. **No** → step 4 | — | `supplier.onboarding_merged` |
| 4 | ProcureIQ | `(Msg)` Invite supplier contact to the **external supplier portal for onboarding and documents** (time-limited, single-use invitation, own record only; FR-SUP-004, **PLANNED, Phase 5**, Should; CEO Q-09 open). Invitation e-mail via MOCK outbox until an e-mail provider DR. | Questionnaire builder | `supplier.questionnaire_sent` |
| 5 | Supplier | `[T]` Complete self-disclosure: company data, ownership, bank details, certificates (ISO 9001, ISO 14001, ISO 45001), classification-society approvals, code-of-conduct acceptance, LkSG information | Supplier portal: onboarding form | `supplier.questionnaire_submitted` |
| 5a | ProcureIQ | `(Timer)` No response in 10 days → reminder; 20 days → invitation expires | — | `supplier.questionnaire_expired` |
| 6 | Supplier Manager / ProcureIQ | `<+>` Parallel checks: (a) **sanctions screening by manual attestation** (who checked, which list source, date; PLANNED, R1.0); (b) LkSG risk analysis by country and category (tenant-maintained country-risk table, FR-SUP-012; legal sufficiency not claimed); (c) certificate validity; (d) financial risk input entered manually or imported (FR-SUP-008). External screening and credit-risk **provider feeds are FUTURE** (FR-SUP-014) and, if shown in a demo, labelled FUTURE + MOCK. | Supplier › Checks tab | `supplier.screening_attested`, `supplier.checks_completed` |
| 7 | Supplier Manager → Finance Controller | `[T]` Bank details (SOD-02): supplier-entered bank data lands as **pending**. The Supplier Manager (maker) records a call-back attestation (who was called, number taken from an independent source, date); the Finance Controller (checker, ≠ maker) approves after step-up. Pending data is never used or handed to the ERP. | Bank verification task (four-eyes pattern) | `supplier.bank_change_requested`, `supplier.bank_details_verified` |
| 8 | Supplier Manager | `<X>` Risk class? **Low/medium** → step 10. **High** (sanctions hit, high LkSG country risk, missing certificate for critical category) → step 9 | Risk summary | — |
| 9 | Quality / Legal | `[T]` Additional measures: on-site or remote audit, legal review, preventive LkSG measures; result documented | Audit task | `supplier.audit_recorded` |
| 10 | Supplier Manager | `<X>` Qualification decision: **Qualified** (categories, plants) · **Conditionally qualified** (conditions, spend cap, expiry date) · **Rejected** (reason). The Category Manager may record the category qualification for own categories (RBAC §3.2 CAT `A:c`). Activation requires an approver other than the creator (SOD-04). | Decision dialog | `supplier.qualified` / `supplier.conditionally_qualified` / `supplier.rejected` |
| 11 | ProcureIQ | `[T]` Hand over vendor creation to SAP via adapter (MOCK): general data, company-code data, purchasing-org data | Integrations › Sync runs | `integration.sync_requested`, `supplier.erp_id_assigned` |
| 12 | ProcureIQ | `(E)` Supplier active for the approved categories and plants; requester notified | — | `supplier.activated` |

**Supplier lifecycle states.** PROSPECT → IN_ONBOARDING → QUALIFIED | CONDITIONALLY_QUALIFIED | REJECTED → (performance) → UNDER_REVIEW → BLOCKED → PHASED_OUT. Each transition is audited.

**Worked example (synthetic).** Category Manager Hydraulics Tomasz Wydmiński requests Wisła Armatura Sp. z o.o. (Gdańsk) as second source for butterfly valves DN 150–300; expected spend €420,000 p.a.; sanctions screening attested clean; ISO 9001 valid; classification-society approval pending. Supplier Manager Lea Hoffmann decides **conditionally qualified**: plant Gdańsk only, spend cap €150,000 until the approval is submitted, expiry 2027-06-30.

**KPIs fed.** Onboarding lead time (PRD VH-07 measurement), % suppliers with complete self-disclosure, % spend with qualified suppliers — all *candidate KPIs (not in the seed catalogue)*.

---

## P-04 Supplier performance review & risk escalation

**Purpose.** Measure suppliers objectively each quarter, react to risk signals and escalate in a controlled, auditable way.
**Trigger.** Quarter end (timer) or a risk signal (quality notification, late-delivery streak, confirmed sanctions hit from a screening re-check, manually entered financial-risk drop, LkSG complaint).
**Lanes.** ProcureIQ (scoring, signals) · Supplier Manager · Strategic Buyer / Category Manager · Procurement Manager · Supplier (external) · Quality.

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | ProcureIQ | `(Timer)` Quarter end: compute scorecards for suppliers with spend > €50,000 in the last 12 months | Scheduler | `scorecard.computed` |
| 2 | ProcureIQ | `[T]` Score each criterion 0–100 with the normalisation below, then weight: on-time delivery 30 %, quality 30 %, commercial 20 %, collaboration 20 % (weights configurable per category, FR-SUP-007). Class A ≥ 85, B 70–84.9, C 50–69.9, D < 50 (unrounded total) | Suppliers › Performance › Scorecards | — |
| 3 | Strategic Buyer / Category Manager | `[T]` Add collaboration rating (1–5) within 10 days | Survey task | `scorecard.rating_submitted` |
| 4 | Supplier Manager | `[T]` Review and publish scorecard; share with supplier (PDF, or read-only in the supplier portal from Phase 5) | Scorecard review | `scorecard.published` |
| 5 | ProcureIQ | `(!)` Risk signal recorded (internal events, manual entry; provider feeds FUTURE) | Risk cockpit | `supplier.risk_signal_recorded` |
| 6 | ProcureIQ | `<X>` Escalation needed? Class C or D, **or** risk signal severity high, **or** single-source supplier with OTD < 85 %. **No** → `(E)` monitor. **Yes** → step 7 | Risk cockpit | `supplier.escalated` (status UNDER_REVIEW) |
| 7 | Supplier Manager | `[T]` Agree development plan with supplier: root cause (8D for quality), measures, owners, due dates, target values (FR-SUP-011) | Supplier › Development plans | `supplier.development_plan_created` |
| 8 | ProcureIQ | `(Timer)` 90 days → re-evaluate against targets | — | — |
| 9 | Supplier Manager | `<X>` Improved? **Yes** → close plan, status QUALIFIED → `(E)`. **No** → step 10 | — | `supplier.development_plan_closed` |
| 10 | Procurement Manager | `<X>` Escalation-outcome decision (reason mandatory): **extend plan** (once, max 90 days) · **purchasing block** for new orders (open POs continue) · **phase-out** with second-source plan | Escalation decision dialog | `supplier.escalation_decided` |
| 11 | Supplier Manager / ProcureIQ | `[T]` Apply the decided purchasing block (Supplier Manager holds block/deactivate, RBAC §3.2 `D`); hand over block flag to SAP (MOCK; FR-SUP-013); requisitions for this supplier show a blocking message. **Unblocking** is a Procurement Manager override (RBAC §3.2 `A` unblock). | Supplier status | `supplier.blocked` / `supplier.phase_out_started`, `integration.sync_requested` |

**Immediate path:** on a confirmed sanctions hit the **Supplier Manager sets a provisional purchasing block immediately** with reason (skips steps 7–10). The Procurement Manager and Legal confirm or lift it within 2 business days; lifting is a Procurement Manager decision.

**Scorecard normalisation (product default; tenant-configurable; reproducible).**
| Criterion | Input (definition) | Score function (clamped to 0–100) |
|---|---|---|
| On-time delivery (30 %) | OTD % per P1-007 KPI-009 for the supplier, last quarter | linear: 50 % → 0, 100 % → 100; score = (OTD − 50) × 2 |
| Quality (30 %) | Supplier quality ppm per P1-007 KPI-010, last quarter | linear: 0 ppm → 100, 10,000 ppm → 0; score = 100 − ppm ÷ 100 |
| Commercial (20 %) | Price adherence % = invoice lines without a `PRICE` block ÷ invoice lines × 100 | linear: 80 % → 0, 100 % → 100; score = (adherence − 80) × 5 |
| Collaboration (20 %) | Average buyer rating 1–5 | linear: 1 → 0, 5 → 100; score = (rating − 1) × 25 |

Missing rating after 10 days: the collaboration weight is redistributed proportionally to the other criteria and the scorecard is flagged. Fewer than 5 deliveries in 12 months: "not rated", no class.

**Worked example (synthetic).** Hansewinde Hydraulik GmbH, Q3 2026: OTD 78 % → (78 − 50) × 2 = 56; ppm 4,200 → 100 − 42 = 58; price adherence 98 % → (98 − 80) × 5 = 90; collaboration 3/5 → (3 − 1) × 25 = 50. Total = 0.30 × 56 + 0.30 × 58 + 0.20 × 90 + 0.20 × 50 = 16.8 + 17.4 + 18.0 + 10.0 = **62.2 → class C** → escalation; 8D requested; development plan targets OTD ≥ 92 % and ppm ≤ 1,000 by 2027-01-31.

**KPIs fed.** On-time delivery %, supplier quality ppm (seed catalogue); % spend with class A/B suppliers and number of open escalations are *candidate KPIs (not in the seed catalogue)*.

---

## P-05 Sourcing event (RFQ) → award → contract — FUTURE (vision, not scheduled)

> **Status: FUTURE.** PRD FR-PROC-019 schedules a lightweight sourcing event after Phase 12, and PRD §8.5 excludes sourcing events and full contract lifecycle management from R1.0. This model is kept as **vision content** only. It is not a design input for P1-008 mockups of R1.0 screens. In-scope contract handling is FR-PROC-016 (contract reference and ceiling consumption on requisitions/POs; PLANNED, Phase 4). Above €50,000 without contract, P-01 step 12 uses quotations and a price comparison document instead.

**Purpose.** Run a transparent, comparable competition and turn the award into an active contract.
**Trigger.** Bundled demand > €50,000 without contract, contract expiry within 6 months, or category strategy.
**Lanes.** Category Manager / Strategic Buyer (event owner) · Technical evaluators (attribute) · Suppliers (external) · Approvers per P-01 bands · Legal · ProcureIQ · SAP adapter (MOCK).

| # | Lane | Step | Audit event |
|---|---|---|---|
| 1 | Event owner | `(S)` Create sourcing event from requisitions, contract renewal or blank | `sourcing_event.created` |
| 2 | Event owner | `[T]` Define lots, items, quantities, specifications, commercial terms, evaluation criteria and weights, timeline; record baseline price | `sourcing_event.updated` |
| 3 | ProcureIQ | `<X>` Invite list valid? At least 3 suppliers QUALIFIED (or CONDITIONALLY_QUALIFIED for the category); fewer requires written justification approved by the Procurement Manager | `sourcing_event.exception_approved` |
| 4 | Event owner | `[T]` Publish event; invitations sent | `sourcing_event.published` |
| 5 | Suppliers | `[T]` Ask questions (answers shared anonymously), submit sealed bids before deadline | `bid.submitted` |
| 6 | ProcureIQ | `(Timer)` Deadline: bids unsealed only after deadline; late bids rejected | `sourcing_event.closed`, `bid.unsealed` |
| 7 | ProcureIQ | `<X>` ≥ 2 compliant bids? **No** → extend once or cancel with reason. **Yes** → step 8 | `sourcing_event.extended` / `sourcing_event.cancelled` |
| 8 | Evaluators | `[T]` Technical evaluation, scored independently without price visibility | `bid.scored` |
| 9 | Event owner | `[T]` Commercial evaluation, TCO, optional negotiation round | `bid.revised` |
| 10 | Event owner | `[T]` Award recommendation with weighted ranking and savings vs baseline | `award.proposed` |
| 11 | Approvers | `[T]` Award approval by the P-01 value bands applied to total contract value (band A rule for awards open, see N-05) | `award.approved` / `award.rejected` |
| 12 | ProcureIQ | `(Msg)` Notify awarded and non-awarded suppliers | `award.notified` |
| 13 | Event owner / Legal | `[T]` Create contract from award; legal review for non-standard clauses | `contract.created`, `contract.legal_reviewed` |
| 14 | Event owner | `[T]` Upload signed contract (e-signature FUTURE); activate | `contract.activated` |
| 15 | ProcureIQ | `<+>` Publish contract items as buyable; record negotiated savings; sync outline agreement to SAP (MOCK) | `savings.recorded`, `integration.sync_requested` |
| 16 | ProcureIQ | `(Timer)` 180 / 90 days before expiry → renewal task | `contract.expiry_notified` |

**Vision example (synthetic).** RFQ-2026-0042 "Marine coatings framework 2027–2028", event owner Malin Kiesberg (Category Manager Coatings & paints). Baseline €1,842,000; award to Nordlicht Marine Coatings GmbH at €1,709,500 → negotiated savings €132,500 (7.19 %). Under ODR-003 D1 the award route would be bands B + C + D + E: Category Manager → Procurement Manager ∥ Finance Controller → Executive (or the band-E fallback).

---

## P-06 Spend data import (Data Integration Center → ETL → DQ review → publish)

**Purpose.** Load spend data from ERP extracts and files into a trusted, versioned spend cube with lineage.
**Trigger.** Scheduled extract (monthly) or manual upload.
**Lanes.** Data steward (DST, RBAC §1.1) · Tenant Admin (connection configuration only) · Category Manager / buyers (classification review) · Publisher (second person: Procurement Manager or delegate) · ProcureIQ ETL · AI classification (P-10, Phase 9) · SAP adapter (MOCK) · Power BI adapter (MOCK).

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | Data steward | `(S)` Start import: choose source (file upload CSV/XLSX, SAP-format extract file, SAP extract via MOCK adapter, inbound REST API) and mapping template | Data Integration Center › Imports › New | `import.started` |
| 2 | ProcureIQ | `[T]` Store raw file immutably in staging with SHA-256 checksum, row count, uploader | Import run detail | `import.file_staged` |
| 3 | ProcureIQ | `<X>` Schema matches mapping template? **No** → data steward maps new/changed columns, saves new template version → continue. **Yes** → step 4 | Column mapping | `mapping_template.versioned` |
| 4 | ProcureIQ | `[T]` Transform: currency conversion to EUR (tenant rate table, rate date = posting date), unit normalisation, supplier normalisation, material group → category mapping | ETL run log | — |
| 5 | ProcureIQ | `[T]` Unmapped categories → AI suggestions (P-10, from Phase 9) queued for review | Classification review queue | `ai.suggestion_generated` |
| 6 | ProcureIQ | `[T]` Run data-quality rules: completeness, validity, uniqueness, consistency (e.g. PO currency vs company code), timeliness. Severity **error** → the record is **quarantined** (kept with reason, reprocessable, never dropped; FR-ETL-006). Severity **warning** → record loads and is flagged | DQ report | `dq.run_completed`, `dq.records_quarantined` |
| 7 | ProcureIQ | `<X>` (ODR-003 D3) Quarantined records **> 2 % of rows read** (warnings excluded) **or** any rule marked *critical* failed? **Yes** → batch **ON_HOLD** („Ladelauf angehalten“): no record reaches curated data until fixed and reprocessed, or released with written justification by a second person (SOD-07). **No** → status READY_FOR_REVIEW | — | `import.held` / `import.ready_for_review` |
| 8 | Data steward | `[T]` Review DQ issues: fix in source and re-upload, correct mapping and reprocess (record released from quarantine), or accept the exception with justification (record stays quarantined and excluded) | DQ issues list | `dq.issue_resolved`, `dq.issue_accepted`, `dq.record_released` |
| 9 | Category Manager / buyers | `[T]` Confirm AI classification suggestions (P-10) | Classification review | `ai.suggestion_accepted` / `ai.suggestion_overridden` |
| 10 | Publisher | `<X>` Approve publication? Four-eyes: publisher ≠ uploader. **Reject** → back to step 8 with comment. **Approve** → step 11 | Publish dialog with DQ summary | `dataset.publish_rejected` / `dataset.published` |
| 11 | ProcureIQ | `[T]` Publish new spend-cube version; previous version retained; lineage (file → run → rules → version) stored; dashboards refreshed; Power BI dataset push (MOCK) | Spend Analytics; Data lineage view | `dataset.version_created`, `integration.sync_requested` |
| 12 | Publisher | `(!)` Optional rollback to previous version with reason | Dataset versions | `dataset.version_rolled_back` |

Hold threshold configurable 0.5 %–10 % per tenant and source; changes audited. Default critical rules: currency missing, company code unknown, duplicate document key.

**Worked example (synthetic).** File `NMI_spend_2026-Q3_SAP-export.xlsx`, 48,213 rows, €71.4 M, uploaded by data steward Mats Dünenberg. Result: 47,991 rows loaded (47,602 clean + 389 with warnings, e.g. missing contract reference), **222 records quarantined** (0.46 % of rows read, invalid cost centre; no critical rule failed) → READY_FOR_REVIEW; 1,136 lines unclassified → AI suggestions (Phase 9); published by Dr. Katrin Albers as version 2026-Q3-v1 after the data steward's review.

**KPIs fed.** Spend under management, maverick spend %, contract coverage % (seed catalogue). DQ score is P1-007 KPI-020 (proposed); % spend classified is PRD SM-02 (product metric, not a seed KPI).

---

## P-07 KPI definition & target cascade

**Purpose.** Agree one definition per KPI and cascade group targets to plants and categories so that everyone measures the same thing.
**Trigger.** Annual planning (October) or a new KPI request.
**Lanes.** Procurement Manager (KPI governance owner, `procurement_head`) · Finance Controller (validates financial KPIs) · Management board (agrees group targets outside ProcureIQ; Executive views them) · Category Managers and plant leads (target owners) · ProcureIQ.

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | Procurement Manager | `(S)` Draft KPI definition: name (de/en), formula, unit, direction, data source and filters, refresh frequency, owner, thresholds (green/amber/red) | KPI Management › Definitions › New | `kpi.definition_created` |
| 2 | ProcureIQ | `[T]` Preview KPI on the current published spend version; show sample calculation | Formula preview | — |
| 3 | Finance Controller | `<X>` Financial KPI (savings, cash discount, payment terms)? **Yes** → validate → approve or return. **No** → step 4 | Review task | `kpi.definition_validated` / `kpi.definition_returned` |
| 4 | Procurement Manager | `[T]` Approve and publish definition as version n (PRD FR-KPI-002 lifecycle draft → in review → approved); old versions kept | Publish | `kpi.definition_published` |
| 5 | Procurement Manager | `[T]` Record group targets for the fiscal year **as agreed by the management board**, with reference to the board resolution (the Executive role is read-only in RBAC; see §0.6 M-10) | Targets › Group | `kpi.target_set` |
| 6 | Procurement Manager | `[T]` Cascade to categories and plants | Targets › Cascade tree | `kpi.target_cascaded` |
| 7 | ProcureIQ | `<X>` Consistent? Additive KPIs: sum of children = parent. Ratio KPIs: spend-weighted average of children meets parent. **No** → highlight gap; negotiate (step 6). **Yes** → step 8 | Consistency check panel | — |
| 8 | Target owners | `[T]` Accept target | Acceptance task | `kpi.target_accepted` |
| 9 | Procurement Manager | `[T]` Lock targets | Lock | `kpi.targets_locked` |
| 10 | ProcureIQ | `(Timer)` Monthly after spend publication: compute actuals; deviation beyond amber threshold → in-app alert and action item to owner (e-mail via MOCK outbox until DR) | KPI dashboard, alert | `kpi.deviation_flagged` |
| 11 | Procurement Manager + Finance Controller | `(!)` Mid-year re-baseline (e.g. major newbuild contract cancelled): proposed by the Procurement Manager with board-resolution reference, co-approved by the Finance Controller (two persons) | Re-baseline dialog | `kpi.target_rebaselined` |

No KPI measures individual employee performance by default (PRD FR-KPI-010). Team, purchasing-group, plant and category breakdowns are the default; a user-level breakdown exists only if the tenant explicitly enables it, and enabling and viewing it is audited.

**Worked example (synthetic, illustrative weights).** FY2027 group targets agreed by the board: savings €6.5 M; maverick spend ≤ 4.0 % (P1-007 KPI-004 target). Savings cascade: Steel & Metals €2.6 M, Deck Machinery & Hydraulics €1.7 M, Indirect €1.2 M, Electrical €0.85 M, Coatings & Chemicals €0.15 M = €6.5 M (consistent). Maverick spend with spend weights Kiel 43 %, Rostock 30 %, Gdańsk 27 %: targets Kiel 3.5 %, Rostock 4.0 %, Gdańsk 5.0 % → 1.505 + 1.200 + 1.350 = 4.055 % → inconsistent; Gdańsk lowered to 4.7 % → 1.505 + 1.200 + 1.269 = 3.974 % ≈ 3.97 %, consistent.

---

## P-08 Power Automate approval hand-off (MOCK)

**Purpose.** Let approvers decide in Microsoft Teams/Outlook via Power Automate while ProcureIQ stays the system of record.
**Status.** PLANNED: INTERACTIVE DEMO with **MOCK** adapter in Phase 8. A LIVE connection requires a CEO-approved Decision Request (tenant connection, scopes, data flow, DPA) and is scheduled for Phase 11.
**Lanes.** ProcureIQ workflow engine · Power Automate adapter (MOCK) · Power Automate / Teams Approvals (external; simulated in MOCK mode) · Approver · Tenant Admin.

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | ProcureIQ | `(S)` Approval step reached; tenant setting "approval channel" = Power Automate for this step type | — | — |
| 2 | ProcureIQ | `[T]` Create outbound event with minimal payload: tenant reference, approval step id, correlation id, document type and number, amount, short summary, deep link. No attachments, no bank data. Payload signed (HMAC) | Outbox | `approval.external_requested` |
| 3 | Adapter | `<X>` Mode? **MOCK** → record payload; simulator console (Integrations › Power Automate › Simulator, MOCK badge) lets a demo user act as the external approver. **LIVE** (after DR) → POST to tenant's flow trigger URL | Integrations › Power Automate | `integration.message_sent` |
| 4 | External / Approver | `[T]` Approver approves or rejects in Teams (simulated in MOCK), optional comment | Teams approval card (external) / simulator | — |
| 5 | Adapter | `(Msg)` Callback to ProcureIQ API with correlation id, decision, comment, approver identity (UPN), idempotency key, signature | Inbound API | `integration.callback_received` |
| 6 | ProcureIQ | `<X>` Callback valid? Signature valid **and** idempotency key unused **and** step still open **and** UPN maps to a tenant user **and** that user is an authorised approver for this step (server-side RBAC and SoD). **No** → reject callback, step stays open, Tenant Admin alerted. **Yes** → step 7 | — | `integration.callback_rejected` |
| 7 | ProcureIQ | `[T]` Apply decision exactly as if made in-app; source recorded as `adapter:power_automate` | Approval history shows channel | `approval.step_approved` / `approval.step_rejected` |
| 8 | ProcureIQ | `(Timer)` No callback within 24 h → fallback: step also offered in-app; first valid decision wins, later one is rejected as stale | My Approvals | `approval.channel_fallback` |

**Rule.** A decision is valid only when recorded in ProcureIQ. E-mails or Teams messages alone are never evidence of approval.

---

## P-09 SAP PO sync (MOCK adapter)

**Purpose.** Keep released POs, changes and follow-on documents consistent between ProcureIQ and SAP S/4HANA.
**Status.** PLANNED: MOCK adapter (INTERACTIVE DEMO) from Phase 6; SANDBOX/LIVE require a CEO-approved Decision Request and the customer's middleware, scheduled Phase 11.
**Lanes.** ProcureIQ procurement module · SAP adapter (MOCK) · SAP S/4HANA (simulated in MOCK) · Operational Buyer · Tenant Admin (integration admin).

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | ProcureIQ | `(S)` PO released or changed (P-01) → outbox event written in the same transaction | — | `integration.sync_requested` |
| 2 | Adapter | `[T]` Map to SAP structures: header (EKKO: BUKRS, BSART = NB, EKORG, EKGRP, LIFNR, WAERS, ZTERM, INCO1), items (EKPO: EBELP, MATNR or TXZ01, MENGE, MEINS, NETPR, WERKS, MATKL, KNTTP), account assignment (EKKN: KOSTL / PS_PSP_PNR / AUFNR). ProcureIQ PO id carried in a reference field for idempotency (field choice to be confirmed with the customer SAP team) | Mapping profile (versioned) | — |
| 3 | Adapter | `<X>` Mode? **MOCK** → generate synthetic SAP PO number (45000xxxxx), simulated latency, configurable failure scenarios; response labelled MOCK. **SANDBOX/LIVE** (after DR) → call PO OData API or BAPI via customer middleware | Integrations › SAP › Mode badge | `integration.call_made` |
| 4 | Adapter | `<X>` Response? **Success** → store external number, sync status SYNCED. **Transient error** (timeout, 503) → retry 3× with exponential backoff (1, 5, 25 min). **Functional error** (vendor blocked for purchasing org, material not extended to plant, account assignment invalid) → SYNC_FAILED, task to buyer with SAP message text | PO detail › Integration status | `integration.sync_succeeded` / `integration.sync_retried` / `integration.sync_failed` |
| 5 | Operational Buyer | `[T]` Fix cause (e.g. ask master data to extend material to plant `GD01`) and trigger resync | Resync button | `integration.resync_requested` |
| 6 | Adapter | `(Timer)` Every 15 min: pull follow-on documents (GR, invoice status) and PO changes made directly in SAP | Sync run log | `integration.sync_run_completed` (records in / out / rejected, errors) |
| 7 | ProcureIQ | `<X>` Inbound change conflicts with ProcureIQ data (e.g. price changed in SAP)? **Yes** → conflict flag; system-of-record rule per tenant (default: SAP wins for follow-on documents, ProcureIQ wins for approval-relevant fields; a conflicting approval-relevant change triggers the P-01 step 14 check) → buyer resolves. **No** → apply | Conflict queue | `integration.conflict_detected`, `integration.conflict_resolved` |

**Rule.** No real SAP system is called in any phase before an approved Decision Request. The UI shows the adapter mode (MOCK / SANDBOX / LIVE) on every synced document. The adapter mode is distinct from the capability status label.

---

## P-10 AI classification suggestion with human review

**Purpose.** Classify free-text requisition lines and unclassified spend lines faster, with a named human accountable for every final classification by default.
**Status.** PLANNED, Phase 9.
**Preconditions.** AI feature enabled for the tenant by the Tenant Admin; model, purpose and data flow recorded in the AI governance register; if an external model provider is used, explicit tenant opt-in and a DPA exist (security rule "AI features"; SOD-11).
**Lanes.** ProcureIQ (requisition / ETL) · AI classification service · Reviewer (Category Manager, Strategic or Operational Buyer for assigned categories, Supplier Manager for supplier data — RBAC §3.6) · Tenant Admin and Procurement Manager (AI settings, two persons).
Requester review of suggestions on own requisition lines is **not** in RBAC v0 (§3.6); it is a proposal to the CISO (§0.6 M-8). Until it is granted, requisition-line suggestions are confirmed by the buyer at conversion.

| # | Lane | Step | System touchpoint | Audit event |
|---|---|---|---|---|
| 1 | ProcureIQ | `(S)` Unclassified line appears (free-text requisition line or ETL line without mapping) | — | — |
| 2 | AI service | `[T]` Produce top-3 category suggestions with confidence (0–1) and rationale (matched terms, supplier history, GL account) | — | `ai.suggestion_generated` (model id + version, input hash) |
| 3 | ProcureIQ | `<X>` Confidence band (ODR-003 D4)? **≥ 0.90** → pre-selected in the review list for **bulk confirmation by a human**; the UI prompts the reviewer to sample before bulk accept. **0.60–0.89** → individual review with top-3 and rationale. **< 0.60** → no suggestion shown; manual classification (suggestion still logged for evaluation) | Classification review queue; badge "AI suggestion" | — |
| 4 | Reviewer | `<X>` Decision per line or bulk: **accept** · **choose alternative / other category** · **reject** (send to manual) | Review screen with rationale | `ai.suggestion_accepted` / `ai.suggestion_overridden` / `ai.suggestion_rejected` |
| 5 | ProcureIQ | `[T]` Apply classification; record reviewer as accountable actor; store feedback for model evaluation | — | `spend_line.classified` |
| 6 | ProcureIQ | `(Timer)` Monthly evaluation of precision by band. If precision of the ≥ 0.90 band is **below 95 %**: raise the threshold by **0.02 (upward only, max 0.99)**, suspend auto-apply if enabled, alert Tenant Admin and Procurement Manager. The system never lowers the threshold; lowering is a governed configuration change (versioned, two persons) | AI governance › Model quality | `ai.threshold_adjusted`, `ai.auto_apply_suspended` |

**Rule (default).** No AI classification takes effect without a human decision. AI suggestions never approve, pay or change bank data (SOD-12).
**Optional tenant mode (Phase 9, Should; ODR-003 D4).** "Auto-apply ≥ threshold" for **historical / ETL spend lines only** — never for requisition lines, approvals, payments or bank data. Enabled by Tenant Admin initiation plus Procurement Manager approval (two persons); each applied line is recorded with source `ai`, labelled "AI-applied" and reversible. Each month a random sample of at least 2 % of auto-applied lines (minimum 50) goes to human review.

**Worked example (synthetic).** ETL line "Schiffskabel 3x95 mm² Skagen" → suggestion 1: Electrical & automation › Cables & wiring (0.96), 2: Electrical & automation › Switchboards & drives (0.02). Category Manager Henrik Sørensen samples 20 of 412 pre-selected lines ≥ 0.90, bulk-confirms the 412 lines and overrides 9 lines (e.g. "Radarkabel Brückenkonsole" → Navigation & communication instead of Cables & wiring).

---

## P-11 Change request in Project & Change Management — FUTURE (unscheduled)

> **Status: FUTURE (unscheduled), pending the CEO answer to PRD Q-02 (proposed Phase 8).** Project & Change Management is not in `roadmap.md` (PRD §4.2, §4.13). This model is kept as vision content. Configuration changes that are PLANNED do **not** depend on P-11: the approval matrix (FR-PROC-004, Phase 8) uses a versioned draft, simulation, Procurement Manager proposal and Finance Controller co-approval (SOD-09); see UC-023. AI threshold lowering, DQ rule and tolerance changes use the same draft-plus-second-person pattern.

**Purpose.** Change tenant configuration (approval matrix, DQ rules, KPI definitions, integration settings, AI thresholds) in a controlled, reversible, auditable way (FR-PCM-004).
**Trigger.** An internal user raises a change request.
**Lanes.** Change requester · Change owner (Procurement Manager for process changes, Tenant Admin for technical settings) · Change advisory board (Procurement Manager, Finance Controller, Tenant Admin, affected owners) · Implementer (Procurement Manager for approval-matrix drafts with Finance Controller co-approval; Tenant Admin for technical settings) · Testers (key users) · ProcureIQ.

| # | Lane | Step | Audit event |
|---|---|---|---|
| 1 | Requester | `(S)` Raise change request: title, reason, desired effective date, affected area, description | `change_request.created` |
| 2 | Change owner | `<X>` Complete and in scope? **No** → return with questions. **Yes** → step 3 | `change_request.returned` / `change_request.triaged` |
| 3 | Change owner | `[T]` Classify: **standard** (pre-approved template), **normal**, **emergency** | `change_request.classified` |
| 4 | ProcureIQ | `[T]` Impact analysis: affected configuration objects, open documents, dependent KPIs, integrations | — |
| 5 | Approvers | `<X>` **Standard** → auto-approved. **Normal** → CAB decision (majority, Finance Controller veto on financial controls). **Emergency** → Procurement Manager + Tenant Admin now, CAB review within 5 business days | `change_request.approved` / `change_request.rejected` |
| 6 | Implementer | `[T]` Implement as a draft configuration version (never edits the active version) | `configuration.draft_created` |
| 7 | Testers | `[T]` Test in draft (simulate sample documents); record result | `change_request.tested` |
| 8 | Change owner | `<X>` Test passed? **No** → back to step 6. **Yes** → schedule activation | — |
| 9 | ProcureIQ | `(Timer)` Activate configuration version at effective date; documents in flight keep their original version unless the CR says "re-route" | `configuration.version_activated` |
| 10 | Change owner | `[T]` Communicate; post-implementation review after 30 days; close | `change_request.closed` |
| 11 | Change owner | `(!)` Rollback: re-activate previous version with reason | `configuration.version_rolled_back` |

**Vision example (synthetic).** CR-2027-014 "Lower catalogue auto-approval limit in plant Gdańsk from €5,000 to €2,500" raised by Operational Buyer Marta Kowalska after a maverick-spend finding; normal change; CAB approves 2027-02-10; activation 2027-03-01; 37 in-flight requisitions keep the old route.

---

# User journeys

Each journey uses: stages · actions · touchpoints/screens · emotions & pain points (today, without ProcureIQ, and residual in ProcureIQ) · opportunities (design requirements for P1-008 mockups). Screen names are descriptive; final routes are defined by the IA (P1-004). Emotion scale: **+** positive, **0** neutral, **−** negative. Journeys J-01 to J-09, J-11 and J-12 cover the eleven PRD personas; J-13 is FUTURE vision; J-10 is superseded.

## J-01 Requester (P-06) — Tobias Krüger orders welding wire and winches for hull NB-417
**Goal.** Get the right material on time without learning procurement rules.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Discover need | Sees welding wire stock low; project plan for NB-417 needs 4 mooring winches | E-mail from project planner; shop-floor stock board | 0 — Today: does not know if a contract exists; phones the buyer | Home "What do you need?" search across catalogue and contracts |
| Create request | Creates two requisitions because the cost objects differ. Requisition 1: searches "Schweißdraht G3Si1", adds 40 spools from the catalogue on cost centre `4711-ROS-PROD` (40 × €58.40 = €2,336.00). Requisition 2: adds 4 mooring winches from framework agreement CT-2025-0019 (€346,000) on WBS `NB-417.03.HULL` | Request wizard; catalogue search; account-assignment picker | − Today: WBS codes copied from Excel, frequent typos. Residual: the category proposal must be understandable | Account-assignment picker filtered by plant; rule-based proposal with plain-language reason (Phase 4); "AI suggestion" label from Phase 9 |
| Submit | Submits both; sees the approval route preview (winches: five approvers in four stages) | Route preview | + Transparency of who approves; − long route for €346,000 | Show expected approval time from historical medians |
| Wait | Welding wire auto-approved instantly; winches in approval | In-app notifications; My requests | + Instant approval for catalogue; − Today: "black hole" waiting | Status timeline with current approver and business-day SLA |
| Respond to return | Category Manager Hydraulics (Tomasz Wydmiński) returns the winch request asking for the load specification | Request detail › comments | − Rework; but context kept in thread | Line-level comment thread; required-field hints per category |
| Receive | Sees PO delivery date; confirms receipt of the welding wire at the workshop | My requests › Delivery tracking; receipt confirmation | + Knows when the winches arrive | Notification on confirmation-date change |

## J-02 Operational Buyer (P-03) — Marta Kowalska converts steel requisitions to a PO and clears a blocked invoice
**Goal.** Process the queue fast, stay compliant, avoid payment problems with a key steel supplier.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Start day | Opens work queue: 14 approved requisitions, 3 blocked invoices, 2 overdue confirmations | Requisition worklist | − Today: three systems and Excel tracking | Single prioritised queue with due-date and cash-discount urgency |
| Bundle and order | Bundles 3 Gdańsk requisitions for AH36 plates under the Ostsee Grobblech framework agreement CT-2024-0031 into PO 4500012345 (€117,600, band C) | PO from requisitions; contract call-off | + Prices prefilled from contract; − unsure whether a price change needs re-approval | Show the band and whether re-approval is needed (> 10 % or > €5,000 cumulative, or band crossing) before release |
| Release and hand over | Releases PO; sees SAP status "SYNCED (MOCK)" | PO detail › Integration status | 0 — must trust sync; the MOCK badge must be clear in the demo | Integration status chip with mode badge and last sync time |
| Chase confirmation | Gets overdue-confirmation alert; sends reminder; uploads supplier AB | Confirmations tab | − Manual chasing | One-click reminder e-mail template (MOCK outbox until DR). Ordering via a supplier portal is not in scope |
| Resolve invoice block | Opens invoice OG-2026-77812 blocked PRICE + QUANTITY; requests a €2,070.00 credit memo | Match exceptions queue › Resolve | − Today: AP calls her days later; + she sees GR and contract price side by side | Side-by-side PO / GR / invoice view with variance highlighting and prefilled credit-memo request |
| Close | Marks tasks done; checks the purchasing-group view of PO cycle time for Gdańsk | Buyer dashboard (team view) | + Visible team progress | Team / purchasing-group KPI tiles with definitions from P-07. No personal KPI tiles; a user-level breakdown exists only if the tenant enables it, and it is audited (FR-KPI-010) |

## J-03 Category Manager (P-04) — Henrik Sørensen steers the Electrical & Automation category
**Goal.** Correctly classified category spend, visible savings and risk, one taxonomy across plants.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Analyse | Reviews Electrical & automation spend by plant, supplier and material group | Spend explorer (category drill-down) | + One view across plants; − Gdańsk data in PLN | Currency-normalised views with rate date shown; DQ indicator |
| Classify (Phase 9) | Opens the AI review queue: 412 lines ≥ 0.90 pre-selected; samples 20, bulk-confirms, overrides 9 | AI classification review queue | − Fear of rubber-stamping | Sampling prompt before bulk confirm; rationale per line |
| Map taxonomy | Maps a new SAP material group to the ProcureIQ category; sees the re-classification impact | Taxonomy mapping (versioned) | 0 — | Impact preview before saving a mapping version |
| Segment | Updates Kraljic segmentation for switchboard suppliers | Supplier segmentation matrix | + Shared view with Strategic Buyers | Segment history per supplier-category pair |
| Approve | Approves band B requisitions for his categories | My Approvals | − Context switching | Approval card with contract reference and budget indicator |
| Propose KPI change | Proposes that contract coverage % excludes intercompany spend; the Procurement Manager decides | KPI catalogue › Proposal | 0 — CAT has view-only rights on KPI definitions (RBAC §3.3) | Proposal button that creates a task for the KPI owner |

## J-04 Supplier Manager (P-05) — Lea Hoffmann onboards Wisła Armatura and escalates Hansewinde Hydraulik
**Goal.** Qualified supply base and early intervention before delivery problems hit newbuild schedules.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Intake | Receives onboarding request from Tomasz Wydmiński for Wisła Armatura; duplicate check shows no match | Onboarding workflow inbox | + Clean start | Duplicate check explained (which fields matched) |
| Collect data | Invites the supplier contact to the portal; supplier completes in 6 days | Questionnaire tracking | − Today: PDF forms by e-mail | Progress tracker per supplier and section |
| Check | Records sanctions-screening attestation (clean); LkSG risk medium; classification approval missing | Supplier › Checks | 0 — must interpret risk factors | Risk explanation with factor contributions and dates; provider feeds shown only as FUTURE |
| Verify bank data | Calls back on an independently sourced number and records the attestation; Sabine Reuter approves as checker | Bank verification task (four-eyes) | + Fraud risk visibly controlled | Masked IBAN, maker/checker shown side by side |
| Decide | Conditionally qualifies with €150,000 cap until 2027-06-30 | Qualification decision | + Can unblock the Gdańsk buyer while managing risk | Condition templates with automatic expiry reminders |
| Monitor | Q3 scorecards computed; Hansewinde class C (62.2) | Scorecards | − Today: scorecards once a year, too late | Scorecard shows each criterion's input, score function and weight |
| Escalate | Opens escalation; requests 8D; development plan with targets | Risk cockpit; Development actions | − Tension with a strategic supplier | Shared plan export for supplier meeting; clear timeline to decision |
| Follow-up | 90-day review: OTD 89 % (target 92 %); requests the Procurement Manager's decision to extend once | Escalation decision | 0 — | Decision dialog shows evidence and options |

## J-05 Procurement Manager / CPO (P-01) — Dr. Katrin Albers sets FY2027 targets and runs the monthly review
**Goal.** Steer the function with trusted numbers and accountable owners.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Define | Updates KPI "maverick spend %" definition (excludes intercompany) | KPI catalogue and detail | + One definition; − debate with Finance takes time | Formula preview with sample rows; version diff |
| Cascade | Records the board-agreed FY2027 targets (€6.5 M savings, maverick ≤ 4.0 %) and cascades them; consistency check flags Gdańsk | Targets › Cascade tree | − Negotiation with plants | Inline gap display and weighted-average simulation |
| Publish data | Approves the Q3 spend dataset as second person | Data Integration Center › Publish | 0 — needs DQ confidence | DQ summary with quarantine share vs hold threshold, lineage link |
| Monthly review | Reviews cockpit (P1-007 demo values): realised savings €4.56 M vs target €6.22 M (RED); maverick spend 4.2 % vs 4.0 % (AMBER) | Procurement cockpit | + Fast; − needs drill-down to explain amber | Drill from KPI to category, plant, supplier, document |
| Act | Proposes approval-matrix version 2 (Gdańsk auto-approval limit €2,500) for Finance co-approval; decides the Hansewinde extension | Approval matrix drafts; Escalations | + Decisions in one place | "Decisions waiting for me" widget |

## J-06 Finance Controller (P-07) — Sabine Reuter closes the month
**Goal.** Correct accruals, no missed cash discounts, clean GR/IR.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Monitor exceptions | Reviews 20 open invoice exceptions (gross €3.79 M; P1-007 KPI-014 demo value), sorted by cash-discount risk | Match exceptions queue | − Today: chases buyers by e-mail | Ageing and discount-at-risk sorting; owner shown per exception |
| Accept variance | Accepts a €48 freight variance with reason (single step, ≤ €1,000); for a €1,200 variance waits for the buyer's commercial justification, then accepts | Exception detail › Accept variance | + Clear rule: buyer proposes, controller decides | Reason codes, threshold explanation, justification shown before the accept button |
| Approve | Approves band D requisitions in parallel with the Procurement Manager; co-approves budget-overrun requisitions (Phase 8) | Approvals inbox | − Context switching | Approval card with budget impact and commitment |
| Verify bank data | Approves Lea Hoffmann's pending bank change as checker after step-up | Bank verification task | + Maker ≠ checker enforced | Callback attestation shown with the masked before/after values |
| Accruals | Exports GR-not-invoiced list for month-end accruals | GR/IR report | 0 — export only | Accrual proposal per cost centre (candidate feature, not in PRD) |
| Validate KPI | Validates the savings definition (realised = price delta × actual quantity) | KPI review task | + Finance owns financial truth | Side-by-side formula and accounting rule |

## J-07 Tenant Admin (P-08) — Felix Brandt configures Nordic Marine
**Goal.** Secure, correct tenant setup with integrations clearly marked as MOCK until approved.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Organisation | Creates company codes NM01/NM02, plants KI01/RO01/GD01, purchasing groups, cost-centre import | Admin › Organisation | − Large imports | CSV templates with validation preview |
| Users & roles | Assigns roles; SoD check **warns** for `buyer_operational` + `finance_controller` and **blocks** `supplier_manager` + `finance_controller` | Admin › Users & roles | + Conflict visible before it is a finding | SoD conflict matrix with rule ids and justification workflow |
| Branding | Uploads logo, picks primary colour; contrast check fails, chooses darker shade | Admin › Branding (white-label) | 0 — | Live AA contrast validation |
| Approval matrix | Views the active matrix (read-only for TA); configuration is proposed by the Procurement Manager and co-approved by Finance (SOD-09) | Approval matrix (view) | 0 — clear separation of duties | Read-only view with version history |
| Integrations | Sets SAP and Power Automate adapters to MOCK; reads that SANDBOX/LIVE need TA initiation, PM approval and a vendor DR | Integrations | 0 — clear expectations | Mode badge, sync-run log, test-connection only in SANDBOX/LIVE |
| AI settings | Enables in-platform AI classification; external-model opt-in would need TA initiation with step-up plus PM approval and a DPA reference (SOD-11) | Admin › AI governance | − Data-protection questions | Data-flow diagram and model card in-product |

## J-08 Auditor (P-09) — Ingrid Lund tests PO approvals above €100,000
**Goal.** Prove that approvals followed the matrix and SoD for FY2026.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Scope | Filters POs > €100,000 in 2026: 212 documents | Audit log explorer (read-only) | + Read-only role, no risk of changes | Saved audit queries |
| Sample | Draws a random sample of 25 | Sampling tool | − Today: IT extracts take weeks | Reproducible sampling with seed recorded |
| Inspect | For each PO: approval route, matrix version used, approvers, timestamps, before/after hashes | Audit trail view | + Complete chain; − hashes not human-readable | Hash verification indicator ("chain intact") |
| Find exception | Finds 1 PO released by a user who was also requester (pre-ProcureIQ migrated data) | SoD report | 0 — | SoD violation report including migrated-data flag |
| Export | Exports audit trail of sample (CSV + PDF), export itself audited | Evidence export | + Evidence for working papers | Signed export with checksum |

## J-09 Executive (P-10) — Michael Jansen prepares the quarterly board meeting
**Goal.** Understand procurement contribution to margin and supply risk for newbuild projects in 10 minutes.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Overview | Opens executive cockpit (P1-007 demo values): spend under management 75.6 %, realised savings €4.56 M, contract coverage 65.0 % | Executive cockpit | + Concise; − doubts on data freshness | Every number with source dataset version, definition version and timestamp |
| Risk | Sees escalated suppliers, one affecting the NB-417 schedule | Top risks | − Surprise risk | Link from risk to affected projects (aggregate level only) |
| Band E commitment | Receives a pending band E requisition (€1,240,000 hull-block gantry crane, CAPEX). Approve action only if the CISO grants the band-E attribute; otherwise an FYI notification while a Finance Controller with board-level limit approves (ODR-003 D1 fallback) | Approvals (mobile) or notification | + Board visibility; − dependency on RBAC decision | One-page commitment summary card |
| Share | Exports board slide (PDF) | Export | 0 — | Branded export with "Demo data" marker in the demo |

## J-11 Strategic Buyer (P-02) — Jonas Wendt prepares the steel-plate contract renewal
**Goal.** Secure capacity and price for steel plates; raise contract coverage.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Analyse prices | Compares ship-plate prices across Kiel, Rostock and Gdańsk over 24 months; spots Gdańsk paying 3 % more | Price variance analysis (FR-SPND-009) | − Today: price history scattered across plants | Outlier highlight with drill to PO lines |
| Check coverage | Checks contract coverage of steel spend and CT-2024-0031 ceiling consumption | Contracts coverage view; contract reference (FR-PROC-016) | + Sees ceiling at 82 % before renewal | Ceiling-consumption bar on the contract reference |
| Assess supplier | Reviews the Ostsee Grobblech scorecard and risk score before negotiating | Supplier 360 | + Fact-based negotiation | Scorecard trend and factor contributions |
| Collect offers | Collects three quotations and prepares the price comparison for a > €50,000 requisition without contract (P-01 step 12) | Quotation attachments; price comparison document | − No structured RFQ (FUTURE) | Price comparison template; structured sourcing event is FUTURE |
| Track savings | Notes the expected saving | Today: spreadsheet | − Not linked to spend | Savings initiative board — only if PCM is scheduled (CEO Q-02) |

## J-12 Supplier Contact (P-11, external) — sales coordinator of Wisła Armatura completes onboarding
**Status.** PLANNED, Phase 5, Should (FR-SUP-004); CEO question Q-09 (external portal in R1.0) is open. Invitation e-mails via MOCK outbox until an e-mail provider DR.
**Goal.** Get qualified quickly with as little paperwork as possible.

| Stage | Actions | Touchpoints / screens | Emotions / pain points | Opportunities |
|---|---|---|---|---|
| Invitation | Receives a time-limited, single-use invitation; sets up access (own company record only) | Supplier portal: sign-in | 0 — unfamiliar portal | Clear sender, expiry date and purpose on the invitation |
| Questionnaire | Fills in company data, ownership, code-of-conduct acceptance, LkSG information | Supplier portal: onboarding form | − Long form | Save and resume; progress per section; de/en/pl later (locale set per PRD Q-05) |
| Documents | Uploads ISO 9001 and classification-society application | Supplier portal: documents | + One place for all documents | Validity date captured on upload; expiry reminders |
| Bank details | Enters bank details; sees status "under verification" until the Supplier Manager's call-back and the Finance Controller's approval | Supplier portal: onboarding form | 0 — | Plain explanation why bank data is verified out of band |
| Scorecard | Later sees own quarterly scorecard read-only and acknowledges it | Supplier portal: scorecard | + Transparency on expectations | Criterion-level explanation; no other supplier's data, prices or internal comments |

## J-13 Sourcing event — marine coatings RFQ (FUTURE vision, not scheduled)
> **FUTURE.** Kept as vision content for P-05. Not a design input for R1.0 mockups.

Malin Kiesberg (Category Manager Coatings & paints) prepares RFQ-2026-0042 (3 lots, 46 items, weights 50/25/15/10, baseline €1,842,000), invites 4 qualified suppliers (the system blocks one with expired ISO 9001), answers questions anonymously, compares bids with TCO, and proposes Nordlicht Marine Coatings GmbH at €1,709,500 (savings €132,500 = 7.19 %). Under ODR-003 D1 the award would need bands B + C + D + E. Pain points today: Excel price comparison takes 2 days; specification documents scattered. Opportunities: auto-generated price comparison; executive-ready award summary.

---

## Open points (status after revision 1)
1. Persona names aligned with PRD §3 and the P1-007 user list — **resolved** (§0.5).
2. Approval bands and tolerances — **resolved** by ODR-003 D1–D6.

## Revision history
| Revision | Date | Author | Change |
|---|---|---|---|
| 0 | 2026-12-02 | senior-business-analyst | Initial draft (P1-002) |
| 1 | 2026-12-02 | senior-business-analyst | Addresses CPO review round 1 (`evidence/phase-1/review-P1-002-cpo.md`) and applies ODR-003 D1–D6. Per-defect resolution for all three P1-002 documents is in `docs/product/use-cases.md`, section "Revision history". Main changes here: personas and role codes (§0.5, §0.6); status columns (§0.3); P-01 bands, sourcing check, re-approval, reminders, budget warning, rule-based proposal, MOCK e-mail; P-02 variance acceptance and operating-mode note; P-03 manual screening, portal PLANNED, SOD-02 bank flow; P-04 scorecard normalisation and RBAC-aligned blocking; P-05 and P-11 relabelled FUTURE; P-06 record quarantine and batch ON_HOLD; P-07 board targets recorded by PM; P-10 confidence policy; journeys J-01 to J-09 realigned, J-11 to J-13 added, J-10 superseded. |
