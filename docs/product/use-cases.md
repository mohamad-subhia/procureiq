# ProcureIQ — Enterprise Use-Case Catalogue

| Field | Value |
|---|---|
| Task | P1-002 (Phase 1) |
| Author | senior-business-analyst (VHQ-006) |
| Independent reviewer | chief-product-officer — review record `evidence/phase-1/review-P1-002-cpo.md` (round 1: APPROVE WITH CHANGES) |
| Document state | IMPLEMENTED, revision 1 (addresses review round 1). Awaiting CPO re-check (review condition 2). Not INDEPENDENTLY VERIFIED. |
| Binding inputs | PRD P1-001 (`docs/product/prd.md`); ODR-003 D1–D6; RBAC matrix P1-006 v0 (under CISO revision); committed P1-007 dataset `design/data/nordic-marine/` and `docs/product/kpi-definitions.md` |
| Related | `docs/product/processes-and-journeys.md` (process IDs P-01 … P-11, personas §0.5, role mismatches §0.6), `docs/product/glossary.md` |

> **Demo data.** All names, suppliers, document numbers and amounts are **synthetic** and belong to the fictional tenant **Nordic Marine Industries GmbH** (Kiel, Rostock, Gdańsk). A second synthetic tenant, **Alpen Rail Components AG**, exists only to specify tenant-isolation criteria. SAP, Power BI, Power Automate and e-mail delivery are **MOCK** until a CEO-approved Decision Request.

## Conventions
- **IDs.** BA use cases use three digits (`UC-001`). PRD use cases use two digits (`UC-01`). PRD use cases are acceptance-level enterprise scenarios and are authoritative for scope, priority and acceptance; BA use cases are process-level detail for implementation. The mapping is in "Traceability".
- **Status** uses the Phase 1 labels (LIVE / INTERACTIVE DEMO / PLANNED / FUTURE) with the roadmap phase. Nothing is built in Phase 1. FUTURE use cases are vision content; their criteria are not R1.0 test obligations.
- **Personas and people** follow PRD §3 and the dataset users (processes document §0.5).
- **Roles** use the PRD `snake_case` codes (canonical per CPO review R-2 and architect review of P1-006, D-07); the RBAC v0 abbreviation is in processes §0.5. Roles not yet in RBAC v0 are marked "proposed, pending CISO". Negative RBAC criteria use roles whose lack of permission is already explicit in RBAC v0, so they are testable today.
- **Product defaults** (bands, tolerances, hold threshold, AI bands, re-approval, reminders) follow ODR-003 D1–D6.
- **Audit:** "audited" means an append-only record with `tenant_id`, actor, role, source, entity, timestamp (UTC), before/after hash, correlation id, and reason where required (processes §0.2). Event names are given in `code`.
- **Tenant isolation rule (applies to every UC):** a request for an object of another tenant returns *not found* (HTTP 404, never 403, to avoid enumeration) and writes `security.cross_tenant_denied`.
- **RBAC rule (applies to every UC):** the UI hides actions the user is not entitled to; the server enforces and returns *forbidden* (HTTP 403) and writes `security.permission_denied` if called anyway.
- **Data touched:** C = create, R = read, U = update.

## Index
| ID | Use case | Primary actor | Process | PRD FR IDs | Status |
|---|---|---|---|---|---|
| UC-001 | Create and submit a purchase requisition | Requester | P-01 | FR-PROC-001, -002, -003, -017; FR-AI-001 (A1) | PLANNED (4; budget check 8; AI 9) |
| UC-002 | Approve, reject or return a requisition | Approvers | P-01 | FR-PROC-004, -005, -006, -008 | PLANNED (4 fixed rules; 8 configurable, reminders) |
| UC-003 | Delegate approvals during absence | Approver | P-01 | FR-PROC-007 | PLANNED (8) |
| UC-004 | Convert requisition to PO, release and hand over | Operational Buyer | P-01 | FR-PROC-009, -010, -016, -018; FR-SAP-004 | PLANNED (4; hand-over MOCK) |
| UC-005 | Post goods receipt with incoming inspection | Warehouse clerk, Quality inspector | P-02 | FR-PROC-011 | PLANNED (4) |
| UC-006 | Capture invoice and run 3-way match | AP clerk / Finance Controller | P-02 | FR-PROC-012, -013 | PLANNED (4) |
| UC-007 | Resolve a blocked invoice | Operational Buyer, Finance Controller | P-02 | FR-PROC-013, -010 | PLANNED (4) |
| UC-008 | Onboard and qualify a new supplier | Supplier Manager | P-03 | FR-SUP-001, -003, -004, -006, -009, -012 | PLANNED (5) |
| UC-009 | Change supplier bank details safely | Supplier Manager (maker), Finance Controller (checker) | P-03 | FR-SUP-005 | PLANNED (5) |
| UC-010 | Compute and publish quarterly supplier scorecards | Supplier Manager | P-04 | FR-SUP-007; FR-KPI-001 (OTD, ppm) | PLANNED (5) |
| UC-011 | Escalate a supplier risk and block a supplier | Supplier Manager, Procurement Manager | P-04 | FR-SUP-008, -011, -013 | PLANNED (5) |
| UC-012 | Create and publish an RFQ | Category Manager | P-05 | FR-PROC-019 | **FUTURE** (vision, not scheduled) |
| UC-013 | Evaluate bids and award | Category Manager, approvers | P-05 | FR-PROC-019 | **FUTURE** |
| UC-014 | Create and activate a framework agreement from an award | Category Manager, Legal | P-05 | out of R1.0 (PRD §8.5); in-scope contract reference is FR-PROC-016 | **FUTURE** |
| UC-015 | Import a spend file via the Data Integration Center | Data steward | P-06 | FR-DIC-002, -005, -007; FR-ETL-001, -002, -006, -007; FR-SAP-001 | PLANNED (6) |
| UC-016 | Review data-quality issues and publish a spend dataset | Data steward, Procurement Manager | P-06 | FR-ETL-005, -006, -007; FR-PBI-005 (MOCK push) | PLANNED (6) |
| UC-017 | Review AI classification suggestions | Category Manager | P-10 | FR-AI-001, -002, -009 | PLANNED (9) |
| UC-018 | Define and publish a KPI | Procurement Manager, Finance Controller | P-07 | FR-KPI-001, -002 | PLANNED (7) |
| UC-019 | Cascade and lock KPI targets | Procurement Manager | P-07 | FR-KPI-003 | PLANNED (7) |
| UC-020 | Approve via Power Automate hand-off (MOCK) | Approver | P-08 | FR-PAU-003, -005 | PLANNED (8) as INTERACTIVE DEMO (MOCK) |
| UC-021 | Sync PO to SAP and handle sync failure (MOCK) | Operational Buyer, Tenant Admin | P-09 | FR-SAP-003, -004, -007 | PLANNED (6 MOCK; 11 SANDBOX/LIVE on DR) |
| UC-022 | Raise, approve and implement a change request | Any internal user, change owner | P-11 | FR-PCM-004 | **FUTURE** (pending CEO Q-02, proposed 8) |
| UC-023 | Configure the approval matrix | Procurement Manager (propose), Finance Controller (co-approve) | P-01 | FR-PROC-004 | PLANNED (8) — independent of P-11 |
| UC-024 | Sample approvals and export the audit trail | Auditor | all | FR-ADM-006, -007 | PLANNED (2 log; 10 export) |
| UC-025 | View executive spend and risk dashboard | Executive | P-06, P-07 | FR-KPI-004, -005; FR-ADM-014 | PLANNED (7) |
| UC-026 | Manage users, roles and SoD conflicts | Tenant Admin | all | FR-ADM-003, -004, -007 | PLANNED (3) |

---

## UC-001 Create and submit a purchase requisition
- **Actor:** Requester Tobias Krüger (`requester`, plant Rostock). Supporting: ProcureIQ.
- **Trigger:** Tobias needs 40 spools of welding wire G3Si1 1.2 mm, 15 kg.
- **Preconditions:** user authenticated in tenant Nordic Marine Industries GmbH with role `requester` for plant `RO01`; catalogue item from Förde Schweißtechnik KG (€58.40/spool) active; cost centre `4711-ROS-PROD` active; supplier qualified.
- **Main flow:**
  1. Requester opens the request wizard and searches "Schweißdraht".
  2. System shows the catalogue item with contract price and supplier.
  3. Requester enters quantity 40, need-by date 2026-12-14, cost centre `4711-ROS-PROD`.
  4. System validates (fields, account assignment, supplier status, lead time 5 days; from Phase 8 also budget).
  5. Requester submits; system determines the route (band A, catalogue, ≤ €5,000) and auto-approves.
  6. System assigns requisition PR-2026-118790 (€2,336.00) to purchasing group `I01`.
- **Alternate flows:**
  - A1 Free-text line "Schutzhandschuhe Schweißen Gr. 10, 50 Paar": Phase 4 rule-based proposal Indirect › PPE (FR-PROC-002); from Phase 9 an AI suggestion (0.93). Requester accepts or overrides with justification; route is computed without auto-approval.
  - A2 Save as draft and submit later; drafts older than 30 days are flagged to the requester (no auto-delete).
- **Exception flows:**
  - E1 (Phase 8) Budget insufficient: default **warning**; the Finance Controller is added to the route (ODR-003 D1). Only if the tenant enabled block mode is submission refused.
  - E2 Supplier blocked: catalogue item hidden; free-text lines naming a blocked supplier show a blocking error.
  - E3 Need-by date earlier than lead time: warning; submission allowed with mandatory urgency reason.
- **Postconditions:** requisition APPROVED (or SUBMITTED with route); audit trail complete.
- **Acceptance criteria:**
  - **AC1** Given Tobias has role `requester` in tenant Nordic Marine Industries GmbH and a valid catalogue item at €58.40, When he submits a requisition for 40 spools on cost centre `4711-ROS-PROD`, Then status becomes APPROVED with approver `system`, total €2,336.00 is shown, and audit events `requisition.submitted`, `approval.route_determined` and `approval.auto_approved` are written with his user id and tenant id.
  - **AC2** (Phase 9; depends on CISO granting REQ permission on own AI suggestions, processes §0.6 M-8) Given a free-text line, When the AI suggestion is displayed, Then it is labelled "AI suggestion", shows confidence and rationale, and the category is stored only after the requester confirms it (`ai.suggestion_accepted` or `ai.suggestion_overridden`).
  - **AC3** (Phase 8, default mode) Given remaining budget of €1,500 on the cost centre, When Tobias submits €2,336.00, Then submission succeeds with warning message key `requisition.warning.budget_exceeded` in the user's language (de/en), auto-approval is not applied, and the route contains the Finance Controller with route reason `budget_overrun` stored in `approval.route_determined`.
  - **AC4** (Phase 8, block mode) Given the tenant has enabled budget block mode and remaining budget is €1,500, When Tobias submits €2,336.00, Then submission is refused with message key `requisition.error.budget_insufficient` in de/en and status stays DRAFT.
  - **AC5** Given a user of Alpen Rail Components AG, When requesting PR-2026-118790 by id, Then the response is 404 and `security.cross_tenant_denied` is audited.
  - **AC6** Given a user with role `auditor` only, When opening the request wizard or calling the create API, Then the action is not shown and the API returns 403 with `security.permission_denied` audited.
- **Data touched:** Requisition (C/U), RequisitionLine (C), CatalogItem (R), Contract (R), CostCenter (R), Budget/Commitment (R/U, Phase 8), Supplier (R), ApprovalRoute (C), AuditEvent (C).

## UC-002 Approve, reject or return a requisition
- **Actor:** Approvers per ODR-003 D1: cost-centre manager / WBS element owner (approver attribute), project controller (attribute, WBS rule), Category Manager, Procurement Manager, Finance Controller; Executive in band E only if the CISO grants the attribute.
- **Trigger:** requisition PR-2026-118734 (4 mooring winches, Hansewinde Hydraulik GmbH, €346,000, WBS `NB-417.03.HULL`, raised by Tobias Krüger) reaches the approver's step.
- **Preconditions:** route determined (bands A–D + WBS rule): WBS element owner → project controller → Category Manager Hydraulics (Tomasz Wydmiński) → Procurement Manager (Dr. Katrin Albers) ∥ Finance Controller (Sabine Reuter).
- **Main flow:**
  1. Approver opens the approvals inbox; sees amount, band, contract reference, route history (budget impact from Phase 8).
  2. Approver approves with optional comment.
  3. System advances; at band D the Procurement Manager and Finance Controller steps are open in parallel.
  4. After the last approval, status APPROVED; requester notified.
- **Alternate flows:**
  - A1 Return: approver returns with mandatory comment ("load specification 25 t at 15 m/min missing"); requester edits; new version resubmitted; route recalculated; previous approvals invalidated if amount or supplier changed.
  - A2 Bulk approval of several band A/B items; each document gets its own audit event.
- **Exception flows:**
  - E1 Reject: mandatory reason; status REJECTED; terminal.
  - E2 (Phase 8) 2 business days without decision → reminder; 4 business days → escalation to deputy or next approver (tenant working calendar; ODR-003 D6).
  - E3 Approver is also requester (SOD-01) → step goes to deputy or next higher approver; event `approval.sod_substituted`.
- **Postconditions:** requisition APPROVED, REJECTED or RETURNED; full route history retained.
- **Acceptance criteria:**
  - **AC1** Given the requisition is at the Category Manager step and Tomasz Wydmiński holds `category_manager` for Hydraulics, When he approves, Then the step is APPROVED, the Procurement Manager and Finance Controller steps become open simultaneously, and `approval.step_approved` is audited with his id, role and the matrix version id.
  - **AC2** Given an approver rejects without a reason, When she clicks Reject, Then the action is refused with a validation message and no state change occurs.
  - **AC3** Given Tobias Krüger is also cost-centre manager of `4711-ROS-PROD`, When his own requisition is routed, Then he is not offered the approval, his deputy or the next higher approver is assigned, and `approval.sod_substituted` is audited.
  - **AC4** Given a €62,000 requisition with budget available, When the route is determined, Then it contains the cost-centre manager, the Category Manager and the Procurement Manager (band C) and no Finance Controller step.
  - **AC5** (Phase 8) Given an open step without decision, When 2 business days of the tenant calendar have passed, Then a reminder is sent and `approval.reminder_sent` is audited; When 4 business days have passed, Then the step is escalated and `approval.escalated` is audited.
  - **AC6** Given an approver of Alpen Rail Components AG, When calling the approve endpoint for this requisition, Then 404 is returned and `security.cross_tenant_denied` is audited.
- **Data touched:** Requisition (U), ApprovalStep (U), ApprovalRoute (R), ApprovalMatrixVersion (R), Notification (C), AuditEvent (C).

## UC-003 Delegate approvals during absence
- **Actor:** Approver Dr. Katrin Albers (`procurement_head`). Supporting: Tenant Admin (may set a delegation on behalf with reason).
- **Trigger:** planned absence 2026-12-21 to 2027-01-04.
- **Preconditions:** delegate holds an equal or higher approval authority for the same scope.
- **Main flow:** 1. Dr. Albers opens Profile › Delegation. 2. Selects delegate (Deputy Head of Procurement), period, scope (all or by band/category). 3. System validates authority and SoD (SOD-15). 4. Delegation active from start date; pending and new approvals routed to the delegate, showing "on behalf of Dr. Katrin Albers".
- **Alternate flows:** A1 Tenant Admin creates a delegation for a sick approver with reason. A2 Early return: Dr. Albers ends the delegation; open items return to her.
- **Exception flows:** E1 Delegate lacks authority → refused with message. E2 Delegate is requester of a routed item → that item goes to the next higher approver. E3 Re-delegation by the delegate → refused (SOD-15).
- **Postconditions:** delegation record active and time-bound.
- **Acceptance criteria:**
  - **AC1** Given a valid delegation, When a band D requisition reaches Dr. Albers' step during the period, Then it is assigned to the delegate, the approval history shows "approved by <delegate> on behalf of Dr. Katrin Albers", and `approval.delegated` plus `approval.step_approved` are audited.
  - **AC2** Given a delegate whose authority ends at band B, When Dr. Albers selects her for band C and above, Then the save is refused.
  - **AC3** Given the Tenant Admin sets a delegation for another user, When saving without a reason, Then the save is refused; When saving with a reason, Then `delegation.created` is audited with actor = Tenant Admin and subject = Dr. Albers.
- **Data touched:** Delegation (C/U), ApprovalStep (U), User (R), AuditEvent (C).

## UC-004 Convert requisition to PO, release and hand over
- **Actor:** Operational Buyer Marta Kowalska (`buyer_operational`, plant Gdańsk).
- **Trigger:** three approved Gdańsk requisitions for ship plate AH36 in her work queue.
- **Preconditions:** framework agreement CT-2024-0031 with Ostsee Grobblech AG active (AH36 20 mm €980/t; DAP Gdańsk; 30 days 2 % / 60 days net); supplier QUALIFIED; tenant in Integrated mode with SAP adapter in MOCK mode.
- **Main flow:** 1. Marta selects requisitions (40 t + 50 t + 30 t). 2. System proposes one PO (same supplier, plant, contract). 3. Marta checks prices, Incoterms and payment terms; contract ceiling consumption shown (FR-PROC-016). 4. System checks deviation vs approved amounts (none). 5. Marta releases PO 4500012345, €117,600 (120 t × €980). 6. System sends PDF via MOCK outbox, writes outbox event for SAP (MOCK).
- **Alternate flows:** A1 Different delivery dates → schedule lines on one PO. A2 No contract and €10,000.01–€50,000 → three quotations attached before release. A3 No contract and > €50,000 → three quotations plus price comparison confirmed by the Strategic Buyer.
- **Exception flows:** E1 Re-approval (ODR-003 D5): cumulative increase > 10 % or > €5,000 against the last approved value, band crossing, or supplier/currency change → re-approval. E2 Supplier blocked after approval → release refused.
- **Postconditions:** PO RELEASED; requisitions CONVERTED; hand-over requested.
- **Acceptance criteria:**
  - **AC1** Given three approved requisitions totalling €117,600 under contract CT-2024-0031, When Marta releases the PO, Then PO status is RELEASED, the requisitions are CONVERTED with a link to the PO, and `purchase_order.created`, `purchase_order.released` and `integration.sync_requested` are audited with her id and tenant id.
  - **AC2** Given Marta changes the price to €1,050/t (total €126,000, +€8,400 = +7.14 %), When she releases, Then release is blocked and re-approval for the change is started (`approval.reapproval_required`), because +€8,400 exceeds €5,000.
  - **AC3** Given Marta changes the price to €1,020/t (total €122,400, +€4,800 = +4.08 %), When she releases, Then no re-approval is required and the PO is RELEASED.
  - **AC4** Given an earlier approved increase of €4,800 on this PO, When Marta adds a further €400 (cumulative +€5,200 against the originally approved value), Then re-approval is required.
  - **AC5** Given Marta was the requester of one of the requisitions, When she tries to release, Then release is refused and `security.sod_violation_prevented` is audited.
  - **AC6** Given the SAP adapter is in MOCK mode, When the PO detail is opened, Then the integration status chip shows "MOCK".
- **Data touched:** Requisition (U), PurchaseOrder (C/U), POLine (C), Contract (R), Supplier (R), OutboxEvent (C), AuditEvent (C).

## UC-005 Post goods receipt with incoming inspection
- **Actor:** Warehouse clerk (proposed `warehouse_clerk`, pending CISO), Quality inspector (proposed `quality_inspector`, pending CISO).
- **Trigger:** truck delivers 118.5 t AH36 plates for PO 4500012345 to plant Gdańsk (`GD01`).
- **Preconditions:** PO RELEASED; material flagged "incoming inspection, certificate EN 10204 3.2".
- **Main flow (Native mode):** 1. Clerk scans PO number from delivery note LS-88412. 2. Enters 118.5 t across lines. 3. System posts GR to quality-inspection stock (movement type 101). 4. Inspector checks 3.2 certificate (heat numbers, class stamp), dimensions. 5. Inspector accepts; stock released to unrestricted.
- **Alternate flows:** A1 Partial acceptance: 3 plates (4.2 t) rejected for surface defects → return delivery (movement type 122) and quality notification. A2 Service PO: requester confirms service entry sheet. A3 **Integrated mode (demo tenant):** GR and inspection results are mirrored from SAP (MOCK) by the P-09 sync; ProcureIQ does not post.
- **Exception flows:** E1 Over-delivery above tolerance (0 % for direct material) → excess refused. E2 PO not found / not released → GR not possible; clerk creates "unplanned delivery" task to the buyer.
- **Postconditions:** GR posted or mirrored; PO open quantity reduced; inspection result available to supplier scorecards.
- **Acceptance criteria:**
  - **AC1** (Native) Given PO 4500012345 open for 120 t, When the clerk posts 118.5 t, Then a GR document is created, open quantity becomes 1.5 t, stock type is "quality inspection", and `goods_receipt.posted` is audited with the clerk's id, plant GD01 and tenant id.
  - **AC2** (Native) Given an inspector rejects 4.2 t, When she saves the decision with a defect code, Then a return delivery of 4.2 t is posted, a quality notification for Ostsee Grobblech AG is created, and `quality.inspection_rejected`, `goods_receipt.returned` and `quality.notification_created` are audited.
  - **AC3** Given a user whose data scope excludes plant GD01, When posting a GR for plant GD01, Then the request is refused with 403.
  - **AC4** (Integrated) Given the SAP adapter in MOCK mode, When the sync run delivers a GR of 118.5 t for PO 4500012345, Then the PO open quantity becomes 1.5 t, the GR shows source `adapter:sap` with a "MOCK" badge, and `integration.sync_run_completed` is audited.
- **Data touched:** PurchaseOrder/POLine (R/U), GoodsReceipt (C), InspectionLot (C/U), QualityNotification (C), Supplier (R), AuditEvent (C).

## UC-006 Capture invoice and run 3-way match
- **Actor:** AP clerk Greta Hafenmeyer (`ap_clerk` / APC per RBAC §1.1; dataset mapping fixed 2026-12-03, P12-S-8).
- **Trigger:** PDF invoice OG-2026-77812 from Ostsee Grobblech AG: 120 t × €985 = €118,200 net (company code NM02).
- **Preconditions:** PO and GR exist; tolerances per ODR-003 D2 (price +2 % and ≤ €100 overrun per line; quantity ≤ received − invoiced; header ≤ €5).
- **Main flow:** 1. Invoice uploaded; AP clerk keys or verifies fields. 2. System runs duplicate check (none). 3. System matches lines to PO and GR. 4. All within tolerance → MATCHED; due date and cash-discount date computed; released to SAP (MOCK).
- **Alternate flows:** A1 Partial invoice: invoiced quantity ≤ received → matched for that quantity. A2 Structured e-invoice ingestion (XRechnung/ZUGFeRD) depends on CEO Q-07 (proposed R1.x). A3 Integrated mode: invoice and match status mirrored from SAP (MOCK); exceptions shown in ProcureIQ.
- **Exception flows:** E1 Duplicate detected → flagged; AP clerk confirms → REJECTED. E2 Variance beyond tolerance → BLOCKED with reason codes (UC-007). E3 No GR yet → BLOCKED `NO_GR`.
- **Postconditions:** invoice MATCHED and released, or BLOCKED with assigned resolution tasks.
- **Acceptance criteria:**
  - **AC1** Given PO price €980/t and GR 118.5 t, When invoice OG-2026-77812 (120 t × €985) is matched, Then status is BLOCKED with reason codes `PRICE` (line overrun €600 > €100, although 0.51 % < 2 %) and `QUANTITY` (120 > 118.5), tasks are assigned to the buyer and warehouse, and `invoice.blocked` is audited with both reason codes.
  - **AC2** Given an invoice with the same supplier and invoice number as a posted one, When it is captured, Then `invoice.duplicate_flagged` is audited and it cannot be released.
  - **AC3** Given an invoice of another supplier with payment terms 14 days 2 % and all tolerances met, When matched, Then it is MATCHED, the cash-discount date is displayed, and `invoice.matched` and `invoice.released_for_payment` are audited.
  - **AC4** Given an invoice line 1.0 % below the PO price, When matched, Then it is not blocked and the favourable variance is recorded.
  - **AC5** Given the user has role `buyer_operational` only, When opening the invoice capture screen or calling the capture API, Then capture actions are hidden and the API returns 403.
- **Data touched:** Invoice (C/U), InvoiceLine (C), PurchaseOrder/POLine (R), GoodsReceipt (R), Supplier (R), PaymentTerms (R), AuditEvent (C).

## UC-007 Resolve a blocked invoice
- **Actor:** Operational Buyer Marta Kowalska (resolution, commercial justification); Finance Controller Sabine Reuter (variance acceptance; ODR-003 D2).
- **Trigger:** invoice OG-2026-77812 BLOCKED (`PRICE`, `QUANTITY`).
- **Preconditions:** resolution tasks assigned.
- **Main flow:** 1. Marta opens the side-by-side view PO / GR / invoice. 2. Confirms contract price €980/t is correct. 3. Sends a credit-memo request: 1.5 t not delivered = €1,477.50; price difference 118.5 t × €5 = €592.50; total €2,070.00. 4. Credit memo received and captured. 5. System re-matches the invoice net of the credit memo (€116,130.00) → MATCHED.
- **Alternate flows:** A1 Variance ≤ €1,000 (e.g. €48 agreed freight) → Finance Controller accepts with reason (single step, one person). A2 Variance > €1,000 → buyer records a commercial justification, then the Finance Controller accepts (two different persons; the buyer never approves; SOD-03). A3 PO price wrong → PO change, re-approval per ODR-003 D5, re-match.
- **Exception flows:** E1 Blocked > 5 business days → escalation to Finance Controller. E2 Cash-discount deadline within 3 days → priority flag.
- **Postconditions:** invoice MATCHED or REJECTED; resolution documented.
- **Acceptance criteria:**
  - **AC1** Given a captured credit memo of €2,070.00 linked to the invoice, When the system re-matches, Then the invoice status becomes MATCHED and `invoice.rematched` and `invoice.matched` are audited.
  - **AC2** Given a variance of €48 and the user Sabine Reuter (`finance_controller`), When she accepts the variance with reason "agreed freight surcharge", Then the invoice is released and `invoice.variance_accepted` is audited with the reason.
  - **AC3** Given a variance of €1,200 without a buyer justification, When Sabine tries to accept it, Then the action is refused with a message naming the missing justification; When Marta has recorded a justification (`invoice.variance_justified`) and Sabine accepts, Then the invoice is released and both persons appear in the audit trail.
  - **AC4** Given Marta (`buyer_operational`), When she calls the accept-variance endpoint, Then the API returns 403.
  - **AC5** Given the Finance Controller user created the PO, When she tries to accept a variance on that PO's invoice, Then the action is refused (SOD-03) and `security.sod_violation_prevented` is audited.
- **Data touched:** Invoice (U), CreditMemo (C), PurchaseOrder (R/U), Task (U), AuditEvent (C).

## UC-008 Onboard and qualify a new supplier
- **Actor:** Supplier Manager Lea Hoffmann (`supplier_manager`). Supporting: Category Manager Hydraulics Tomasz Wydmiński (requester), supplier contact (`supplier_external`, portal Phase 5), Finance Controller (bank checker), SAP adapter (MOCK).
- **Trigger:** request to onboard Wisła Armatura Sp. z o.o. (Gdańsk) as second source for butterfly valves DN 150–300, expected €420,000 p.a.
- **Preconditions:** supplier not in master (duplicate check).
- **Main flow:** 1. Request created with VAT ID (synthetic), categories, plants. 2. Duplicate check: none. 3. Supplier contact invited to the portal; completes self-disclosure in 6 days. 4. Checks: sanctions screening attested by Lea (clean), LkSG risk medium, ISO 9001 valid, classification approval pending. 5. Bank details verified per SOD-02 (UC-009). 6. Lea conditionally qualifies (plant GD01, cap €150,000, expiry 2027-06-30). 7. Vendor creation handed to SAP (MOCK); supplier activated.
- **Alternate flows:** A1 Duplicate found → extend existing supplier. A2 High risk → audit required before decision.
- **Exception flows:** E1 Invitation expired after 20 days → request closed, requester notified. E2 Sanctions hit → onboarding stopped, legal task.
- **Postconditions:** supplier CONDITIONALLY_QUALIFIED with conditions; ERP id stored (MOCK).
- **Acceptance criteria:**
  - **AC1** Given all checks complete, When Lea conditionally qualifies with cap €150,000 and expiry 2027-06-30, Then status becomes CONDITIONALLY_QUALIFIED, the conditions are visible on requisition and PO screens, and `supplier.conditionally_qualified` is audited with conditions in the after-state.
  - **AC2** Given a PO to Wisła Armatura would raise 12-month spend above €150,000, When a buyer releases it, Then release is blocked pending Supplier Manager approval.
  - **AC3** Given the sanctions check, When Lea saves the screening attestation without list source or date, Then the save is refused; When complete, Then `supplier.screening_attested` is audited and no provider-feed result is shown (provider feeds are FUTURE).
  - **AC4** Given a `buyer_operational` user, When trying to set a qualification decision, Then the server returns 403.
  - **AC5** Given the supplier portal user of Wisła Armatura, When requesting another supplier's record, Then the response is 404 and the attempt is logged.
- **Data touched:** Supplier (C/U), SupplierContact (C), Questionnaire (C/U), Certificate (C), ScreeningAttestation (C), BankAccount (C, pending), SupplierCondition (C), AuditEvent (C).

## UC-009 Change supplier bank details safely
- **Actor:** Supplier Manager Lea Hoffmann (maker); Finance Controller Sabine Reuter (checker) — SOD-02, FR-SUP-005.
- **Trigger:** e-mail apparently from Skagen Kabel A/S announcing a new bank account.
- **Preconditions:** supplier active.
- **Main flow:** 1. Lea enters the new IBAN as a *pending change* with the source document. 2. System keeps the pending account out of payment release and ERP hand-over. 3. Lea calls back on a number from the existing master data (not from the e-mail) and records the attestation (who was called, number source, date). 4. Sabine (≠ maker) approves after step-up. 5. New account active; old one retained historically.
- **Alternate flows:** A1 Call-back does not confirm → change rejected; Supplier Manager and Finance Controller alerted for possible fraud. A2 Inbound ERP bank change → lands as pending (unless ERP is declared bank-data master).
- **Exception flows:** E1 Checker = maker → refused.
- **Postconditions:** bank details changed with verified evidence, or rejected.
- **Acceptance criteria:**
  - **AC1** Given a pending bank change entered by Lea, When Lea calls the approve endpoint, Then the system refuses and audits `security.sod_violation_prevented`.
  - **AC2** Given Lea submits the change without a call-back attestation, When she saves, Then the submission is refused.
  - **AC3** Given a recorded attestation, When Sabine approves after step-up, Then the new IBAN becomes active and `supplier.bank_details_verified` and `supplier.bank_details_changed` are audited with masked IBAN values (last 4 digits only).
  - **AC4** Given a user with role `auditor`, When viewing the change, Then the full history is readable, IBANs are masked, and the access is audited (`audit: access`).
- **Data touched:** BankAccount (C/U), Supplier (R), PendingChange (C/U), AuditEvent (C).

## UC-010 Compute and publish quarterly supplier scorecards
- **Actor:** Supplier Manager Lea Hoffmann. Supporting: Strategic Buyers and Category Managers (collaboration rating), scheduler.
- **Trigger:** quarter end Q3 2026.
- **Preconditions:** GR, invoice and quality data for the quarter; scorecard normalisation and weights per processes P-04 (default 30/30/20/20).
- **Main flow:** 1. Scheduler computes scores for suppliers with > €50,000 12-month spend. 2. Raters submit collaboration ratings within 10 days. 3. Lea reviews and publishes; PDF or portal view for the supplier.
- **Alternate flows:** A1 Missing rating after 10 days → collaboration weight redistributed proportionally, flagged.
- **Exception flows:** E1 Fewer than 5 deliveries in 12 months → "not rated", no class.
- **Postconditions:** scorecards PUBLISHED; classes updated; escalation candidates listed (UC-011).
- **Acceptance criteria:**
  - **AC1** Given Hansewinde Hydraulik OTD 78 %, ppm 4,200, price adherence 98 % and collaboration 3/5, When scores are computed, Then the criterion scores are 56, 58, 90 and 50, the total is 62.2, the class is C, the supplier appears in the escalation candidates list, and `scorecard.computed` is audited with `source = scheduler`.
  - **AC2** Given the same supplier without a collaboration rating after 10 days, When scores are recomputed, Then the weights become 37.5 / 37.5 / 25 and the total is 0.375 × 56 + 0.375 × 58 + 0.25 × 90 = 65.25, flagged "rating missing".
  - **AC3** Given a supplier with 3 deliveries in 12 months, When scores are computed, Then the scorecard shows "not rated" and no class.
  - **AC4** Given the user is a `requester`, When opening Suppliers › Performance or calling its API, Then the menu is hidden and the API returns 403.
- **Data touched:** Scorecard (C/U), GoodsReceipt (R), InvoiceLine (R), QualityNotification (R), Rating (C), AuditEvent (C).

## UC-011 Escalate a supplier risk and block a supplier
- **Actor:** Supplier Manager Lea Hoffmann; Procurement Manager Dr. Katrin Albers (escalation-outcome decision, unblock).
- **Trigger:** class C scorecard for Hansewinde Hydraulik GmbH (single source for 25 t mooring winches).
- **Preconditions:** supplier QUALIFIED.
- **Main flow:** 1. Lea opens escalation (UNDER_REVIEW). 2. Requests 8D; creates development plan (OTD ≥ 92 %, ppm ≤ 1,000 by 2027-01-31). 3. After 90 days, targets missed (OTD 89 %). 4. Dr. Albers decides: extend once by 60 days. 5. After the extension, still below → Dr. Albers decides purchasing block; Lea applies it; open POs continue; block flag handed to SAP (MOCK).
- **Alternate flows:** A1 Targets met → plan closed, status QUALIFIED. A2 Phase-out decision with second-source plan.
- **Exception flows:** E1 Confirmed sanctions hit → Lea sets a provisional purchasing block immediately; Procurement Manager and Legal confirm or lift within 2 business days.
- **Postconditions:** supplier status reflects decision; requisitions to the supplier show a block.
- **Acceptance criteria:**
  - **AC1** Given Dr. Albers (`procurement_head`) records the decision "purchasing block" with reason, When Lea applies the block, Then the supplier status is BLOCKED, new POs to the supplier cannot be released, existing open POs remain, and `supplier.escalation_decided` and `supplier.blocked` are audited with reason and evidence links.
  - **AC2** Given a confirmed sanctions hit, When Lea (`supplier_manager`) sets a provisional block with reason, Then status becomes BLOCKED (provisional) immediately and a confirmation task for the Procurement Manager and Legal due in 2 business days is created.
  - **AC3** Given a BLOCKED supplier, When Lea tries to lift the block, Then the server returns 403; When Dr. Albers lifts it with reason, Then status changes and `supplier.unblocked` is audited.
  - **AC4** Given a `buyer_operational` user, When calling the block endpoint, Then the server returns 403.
  - **AC5** Given one extension has been granted, When a second extension is requested, Then the system refuses (maximum one extension).
- **Data touched:** Supplier (U), Escalation (C/U), DevelopmentPlan (C/U), PurchaseOrder (R), OutboxEvent (C), AuditEvent (C).

## UC-012 Create and publish an RFQ — FUTURE (vision, not scheduled)
> FUTURE per PRD FR-PROC-019 and §8.5. Vision content; not an R1.0 test obligation.
- **Actor:** Category Manager Malin Kiesberg (Coatings & paints).
- **Trigger:** marine coatings contract expires 2026-12-31; 2-year demand €1,842,000 (baseline).
- **Main flow:** create RFQ-2026-0042 with 3 lots and 46 items; upload specifications; weights 50/25/15/10; deadline; invite 4 qualified suppliers; publish.
- **Acceptance criteria (vision):**
  - **AC1** Given 4 qualified invitees and weights summing to 100 %, When Malin publishes, Then status PUBLISHED and `sourcing_event.published` is audited with the invite list.
  - **AC2** Given only 2 qualified invitees and no approved justification, When Malin publishes, Then publish is refused.
  - **AC3** Given any internal user before the deadline, When opening the event, Then bid prices are not visible (sealed), including to the event owner and Tenant Admin.

## UC-013 Evaluate bids and award — FUTURE (vision, not scheduled)
> FUTURE. Vision content.
- **Actor:** Category Manager; technical evaluators (proposed attribute); approvers per ODR-003 D1 on total contract value.
- **Main flow:** bids unsealed; technical scoring without prices; commercial comparison; award proposal Nordlicht Marine Coatings GmbH €1,709,500 (savings €132,500 = 7.19 %); approval bands B + C + D + E.
- **Acceptance criteria (vision):**
  - **AC1** Given an evaluator assigned to this event, When scoring, Then price columns are hidden and `bid.scored` is audited per criterion.
  - **AC2** Given award value €1,709,500, When the route is determined, Then it contains Category Manager, Procurement Manager ∥ Finance Controller, and Executive (or the ODR-003 band-E fallback), per matrix version id stored on the award.
  - **AC3** Given the award is approved, When savings are recorded, Then negotiated savings €132,500 are recorded against baseline €1,842,000 and `savings.recorded` is audited.

## UC-014 Create and activate a framework agreement from an award — FUTURE (vision, not scheduled)
> FUTURE: full contract lifecycle management is excluded from R1.0 (PRD §8.5). The in-scope capability is FR-PROC-016 (contract reference with ceiling consumption on requisitions/POs, PLANNED Phase 4), used in UC-004.
- **Acceptance criteria (vision):**
  - **AC1** Given a signed document is attached and legal review is done, When the owner activates CT-2027-0007, Then status ACTIVE, items are buyable from the start date, and `contract.activated` is audited.
  - **AC2** Given no signed document, When the owner activates, Then activation is refused.
  - **AC3** Given a requester in tenant Alpen Rail Components AG, When searching or opening CT-2027-0007 by id, Then no item appears and direct access returns 404.

## UC-015 Import a spend file via the Data Integration Center
- **Actor:** Data steward Mats Dünenberg (`data_steward` / DST per RBAC §1.1; dataset mapping fixed 2026-12-03, P12-S-8).
- **Trigger:** monthly extract `NMI_spend_2026-Q3_SAP-export.xlsx` (48,213 rows, €71.4 M).
- **Preconditions:** mapping template "SAP spend extract v3" exists; rate table includes Q3 rates for PLN.
- **Main flow:** 1. Upload file, choose template. 2. System stages raw file with SHA-256 checksum. 3. Schema check passes. 4. Transform (EUR conversion, units, supplier normalisation, category mapping). 5. DQ rules run: 222 records quarantined (0.46 %), 389 warnings. 6. 1,136 unclassified lines sent to AI suggestions (Phase 9). 7. Status READY_FOR_REVIEW.
- **Alternate flows:** A1 Schema changed → steward updates mapping, new template version. A2 Source = SAP extract via MOCK adapter.
- **Exception flows:** E1 Quarantined records > 2 % of rows read, or a critical rule failed → batch ON_HOLD (ODR-003 D3). E2 File > 200 MB → refused with message (FR-DIC-002).
- **Postconditions:** import run with DQ report; raw file immutable; quarantined records kept and reprocessable.
- **Acceptance criteria:**
  - **AC1** Given a valid file, When imported, Then the run shows rows read 48,213 / loaded 47,991 (incl. 389 with warnings) / quarantined 222, the checksum, and `import.started`, `import.file_staged` and `dq.run_completed` are audited with the steward's id and tenant id.
  - **AC2** Given a batch in which quarantined records are 3.1 % of rows read, When DQ rules finish, Then status is ON_HOLD, `import.held` is audited, and publishing is disabled.
  - **AC3** Given a batch with 0.4 % quarantined records and a failed critical rule "company code unknown", When DQ rules finish, Then status is ON_HOLD.
  - **AC4** Given a quarantined record, When the steward corrects the mapping and reprocesses, Then the record is released from quarantine and loaded, and `dq.record_released` is audited; no quarantined record is ever deleted by the run.
  - **AC5** Given a user holding only `requester`, When opening Data Integration Center › Imports › New or calling the upload API, Then it is hidden and the API returns 403.
- **Data touched:** ImportRun (C/U), RawFile (C), MappingTemplate (R/C), StagingRow (C), QuarantineRecord (C/U), DQResult (C), RateTable (R), Supplier (R), Category (R), AuditEvent (C).

## UC-016 Review data-quality issues and publish a spend dataset
- **Actor:** Data steward Mats Dünenberg; Publisher Dr. Katrin Albers (`procurement_head`) or delegate. (RBAC v0 has no "dataset publication" row; processes §0.6 M-9.)
- **Trigger:** import READY_FOR_REVIEW (or ON_HOLD to be resolved).
- **Preconditions:** AI suggestions reviewed (UC-017) or explicitly deferred (lines stay "unclassified").
- **Main flow:** 1. Steward reviews 222 quarantined records (invalid cost centre): fixes the mapping for 180 (reprocessed and released), accepts 42 as exceptions with justification (they stay quarantined and excluded). 2. Requests publication. 3. Dr. Albers reviews the DQ summary and approves. 4. Version 2026-Q3-v1 published; lineage stored; dashboards refreshed; Power BI push (MOCK).
- **Alternate flows:** A1 Publisher rejects with comment → back to steward. A2 Rollback to previous version with reason. A3 ON_HOLD batch released without full fix → second person with written justification (SOD-07).
- **Exception flows:** E1 Publisher = uploader → refused (four-eyes).
- **Postconditions:** new dataset version ACTIVE; previous version retained.
- **Acceptance criteria:**
  - **AC1** Given Mats uploaded the file, When Mats tries to publish, Then publish is refused and `security.sod_violation_prevented` is audited.
  - **AC2** Given Dr. Albers approves, When publication completes, Then version 2026-Q3-v1 is active, `dataset.published` and `dataset.version_created` are audited, and lineage shows file checksum → run → rules → version.
  - **AC3** Given an exception acceptance without justification, When the steward saves it, Then the save is refused.
  - **AC4** Given an ON_HOLD batch, When the uploader tries to release it, Then the release is refused; When a second person releases it with written justification, Then `import.released` is audited with the justification.
  - **AC5** Given the Power BI adapter in MOCK mode, When the version is published, Then the dataset push is logged with "MOCK" and no external call is made.
- **Data touched:** DQIssue (U), QuarantineRecord (U), DatasetVersion (C), SpendFact (C), Lineage (C), AuditEvent (C).

## UC-017 Review AI classification suggestions
- **Actor:** Category Manager Henrik Sørensen (reviewer for Electrical & automation and Engineering services).
- **Trigger:** unclassified lines from UC-015.
- **Preconditions:** AI enabled by the Tenant Admin; AI register entry exists; in-platform model (no external provider); optional auto-apply mode **not** enabled (default).
- **Main flow:** 1. Open review queue filtered to his categories. 2. 412 lines ≥ 0.90 pre-selected; system prompts for sampling; Henrik samples 20 and bulk-confirms. 3. 9 lines overridden. 4. Lines 0.60–0.89 reviewed individually; < 0.60 classified manually.
- **Alternate flows:** A1 Reject suggestion → line goes to manual classification. A2 Tenant enables auto-apply for ETL lines (TA initiation + PM approval; ODR-003 D4) → applied lines labelled "AI-applied", reversible, monthly sample ≥ 2 % (min 50) to human review.
- **Exception flows:** E1 AI service unavailable → lines remain unclassified; import not blocked; banner shown.
- **Postconditions:** lines classified with human reviewer recorded.
- **Acceptance criteria:**
  - **AC1** Given 412 suggestions ≥ 0.90, When Henrik bulk-confirms after the sampling prompt, Then each line gets `ai.suggestion_accepted` with model id/version and Henrik as actor.
  - **AC2** Given auto-apply is not enabled and the model returns 0.97 for a line, When no human has decided, Then the line stays unclassified and no `spend_line.classified` event exists without a human actor.
  - **AC3** Given a suggestion below 0.60, When the queue is displayed, Then no suggestion is shown for that line and it is offered for manual classification.
  - **AC4** Given the monthly precision of the ≥ 0.90 band is 93 %, When the evaluation job runs, Then the threshold changes from 0.90 to 0.92, auto-apply is suspended if enabled, the Tenant Admin and Procurement Manager are alerted, and `ai.threshold_adjusted` is audited with `source = scheduler`; the job never lowers the threshold.
  - **AC5** Given AI is disabled for the tenant, When unclassified lines arrive, Then no suggestions are generated and the queue shows manual classification only.
  - **AC6** Given any suggestion, When it is displayed, Then it shows the "AI suggestion" label, confidence and rationale in de/en.
- **Data touched:** AISuggestion (C/U), SpendLine (U), Category (R), ModelRegistryEntry (R), AuditEvent (C).

## UC-018 Define and publish a KPI
- **Actor:** Procurement Manager Dr. Katrin Albers (owner, approver per FR-KPI-002); Finance Controller Sabine Reuter (validation of financial KPIs).
- **Trigger:** need to exclude intercompany spend from "maverick spend %" (P1-007 KPI-004).
- **Preconditions:** KPI-004 v1 published.
- **Main flow:** 1. Dr. Albers creates v2: formula per KPI-004, excluding intercompany suppliers; unit %; lower is better; daily refresh; thresholds green ≤ 4.0 %, amber > 4.0 % to ≤ 5.0 %, red > 5.0 % (target 4.0 % ± 1.0). 2. Preview on 2026-Q3-v1 shows 4.2 % (AMBER). 3. Publish v2 (non-financial; Finance validation not required).
- **Alternate flows:** A1 Financial KPI (realised savings, KPI-006) → Finance Controller validation step.
- **Exception flows:** E1 Formula references unknown field → save refused.
- **Postconditions:** KPI v2 active; v1 retained for history.
- **Acceptance criteria:**
  - **AC1** Given a financial KPI, When Dr. Albers publishes without Finance validation, Then publish is refused.
  - **AC2** Given v2 is published, When a dashboard shows the KPI, Then it uses v2 with a "definition changed on <date>" note, and `kpi.definition_published` is audited with the formula diff.
  - **AC3** Given a KPI definition without a German or English name or description, When publishing, Then publish is refused.
  - **AC4** Given a user with `category_manager`, When calling the publish endpoint, Then the API returns 403 (RBAC §3.3: CAT view only).
- **Data touched:** KPIDefinition (C/U), DatasetVersion (R), AuditEvent (C).

## UC-019 Cascade and lock KPI targets
- **Actor:** Procurement Manager Dr. Katrin Albers (records board-agreed group targets, cascades, locks); target owners. The Executive views (RBAC: read-only; processes §0.6 M-10).
- **Trigger:** FY2027 planning.
- **Preconditions:** KPI definitions published; board resolution on group targets available.
- **Main flow:** 1. Dr. Albers records group targets agreed by the board: savings €6.5 M, maverick ≤ 4.0 %, with board-resolution reference. 2. Cascades savings to five purchasing areas (€2.6 M / €1.7 M / €1.2 M / €0.85 M / €0.15 M) and maverick to plants. 3. Consistency check flags maverick (Kiel 3.5 %, Rostock 4.0 %, Gdańsk 5.0 % with weights 43/30/27 → 4.055 %); Gdańsk reduced to 4.7 % → 3.974 %. 4. Owners accept. 5. Dr. Albers locks.
- **Alternate flows:** A1 Owner disputes target → comment thread; Dr. Albers adjusts.
- **Exception flows:** E1 Lock with inconsistent cascade → refused. E2 Mid-year re-baseline → Procurement Manager proposes with board reference, Finance Controller co-approves.
- **Postconditions:** targets LOCKED; monthly tracking active.
- **Acceptance criteria:**
  - **AC1** Given child savings targets summing to €6.4 M vs group €6.5 M, When Dr. Albers locks, Then lock is refused with the gap of €0.1 M shown.
  - **AC2** Given plant maverick targets producing a spend-weighted 4.055 % vs group 4.0 %, When the consistency check runs, Then the cascade is marked inconsistent; When Gdańsk is set to 4.7 % (3.974 %), Then it is marked consistent.
  - **AC3** Given consistent and accepted targets, When locked, Then `kpi.targets_locked` is audited and targets become read-only except via the re-baseline flow (PM proposal + FIN co-approval).
  - **AC4** Given a `category_manager`, When editing another category's target, Then the API returns 403.
- **Data touched:** KPITarget (C/U), KPIDefinition (R), SpendFact (R for weights), AuditEvent (C).

## UC-020 Approve via Power Automate hand-off (MOCK)
- **Actor:** Approver Sabine Reuter; Power Automate adapter (MOCK); Tenant Admin.
- **Trigger:** band D Finance Controller step for PR-2026-118734 with channel = Power Automate.
- **Preconditions:** adapter in MOCK mode; Sabine's UPN mapped to her ProcureIQ user.
- **Main flow:** 1. ProcureIQ emits signed minimal payload. 2. MOCK adapter records it; simulator shows a Teams-style card labelled MOCK. 3. Sabine (as simulated external approver) approves. 4. Callback validated (signature, idempotency, open step, authorised approver). 5. Decision applied, source `adapter:power_automate`.
- **Alternate flows:** A1 No callback in 24 h → step also offered in-app; first valid decision wins.
- **Exception flows:** E1 Invalid signature or unknown UPN → callback rejected, step stays open, Tenant Admin alerted. E2 Replayed callback (same idempotency key) → ignored.
- **Postconditions:** decision recorded in ProcureIQ (system of record).
- **Acceptance criteria:**
  - **AC1** Given a valid callback, When it is processed, Then `approval.step_approved` is audited with `source = adapter:power_automate`, the approver's user id, and the correlation id of the outbound message.
  - **AC2** Given a callback from a UPN mapped to a user who is not the step's approver, When it is processed, Then it is rejected with `integration.callback_rejected` and the step stays open.
  - **AC3** Given MOCK mode, When any screen showing this approval is opened, Then it displays the "MOCK" badge, and no network call to Microsoft endpoints is made.
  - **AC4** Given an outbound payload, When it is inspected in the simulator, Then it contains no attachments and no bank or personal data beyond approver identity.
- **Data touched:** ApprovalStep (U), OutboxEvent (C), IntegrationMessage (C), UserIdentityMapping (R), AuditEvent (C).

## UC-021 Sync PO to SAP and handle sync failure (MOCK)
- **Actor:** Operational Buyer Marta Kowalska; Tenant Admin Felix Brandt (integration admin); SAP adapter (MOCK).
- **Trigger:** PO 4500012390 (valves from Wisła Armatura, plant GD01) released.
- **Preconditions:** SAP adapter mode MOCK; failure scenario "material not extended to plant" enabled in MOCK settings for the demo.
- **Main flow:** 1. Outbox event created. 2. Adapter maps to EKKO/EKPO/EKKN structures. 3. MOCK returns functional error "Material NMI-VLV-200 not maintained in plant GD01". 4. Status SYNC_FAILED; task to buyer. 5. After master-data fix, Marta triggers resync. 6. MOCK returns SAP number 4500087231 (synthetic) → SYNCED.
- **Alternate flows:** A1 Transient error → automatic retries (1, 5, 25 min).
- **Exception flows:** E1 Inbound change in SAP conflicts with an approval-relevant field → conflict flagged; re-approval check per ODR-003 D5.
- **Postconditions:** PO SYNCED with external number, run logged.
- **Acceptance criteria:**
  - **AC1** Given a functional error, When the sync attempt completes, Then the PO shows SYNC_FAILED with the SAP message text, a buyer task exists, and `integration.sync_failed` is audited with `source = adapter:sap` and mode MOCK.
  - **AC2** Given resync succeeds, When the run completes, Then the external number is stored, the sync-run log shows records in 1 / out 1 / rejected 0, and `integration.sync_succeeded` is audited.
  - **AC3** Given mode MOCK, When any sync runs, Then no outbound network connection to any SAP system is attempted and the UI shows "MOCK" next to the external number.
  - **AC4** Given Felix (`tenant_admin`) tries to switch mode to LIVE, When he opens the mode setting, Then the option is disabled with the explanation that LIVE needs TA initiation, Procurement Manager approval (SOD-10) and an approved vendor Decision Request.
- **Data touched:** PurchaseOrder (R/U), OutboxEvent (C/U), SyncRun (C), IntegrationMessage (C), Task (C), AuditEvent (C).

## UC-022 Raise, approve and implement a change request — FUTURE (unscheduled)
> FUTURE pending the CEO answer to PRD Q-02 (proposed Phase 8). Vision content; UC-023 does not depend on it.
- **Actor:** change requester Marta Kowalska; change owner Dr. Katrin Albers; CAB; implementer for approval-matrix drafts: Procurement Manager with Finance Controller co-approval (SOD-09); Tenant Admin only for technical settings.
- **Main flow:** CR-2027-014 "Lower catalogue auto-approval limit in GD01 from €5,000 to €2,500"; triage → normal; impact analysis (37 in-flight requisitions); CAB approves; draft version simulated; activation 2027-03-01; in-flight documents keep the old version; closure after 30-day review.
- **Acceptance criteria (vision):**
  - **AC1** Given CR approved and test passed, When the effective date is reached, Then the new matrix version is active, the 37 in-flight requisitions keep their stored version, and `configuration.version_activated` is audited with the CR id.
  - **AC2** Given the Finance Controller vetoes a change to a financial control in the CAB, When votes are counted, Then the CR is REJECTED regardless of majority.
  - **AC3** Given an `auditor`, When trying to create a CR, Then the action is hidden and the API returns 403.

## UC-023 Configure the approval matrix
- **Actor:** Procurement Manager Dr. Katrin Albers (proposes); Finance Controller Sabine Reuter (co-approves) — SOD-09, RBAC §3.7. Tenant Admin: view only.
- **Trigger:** tenant onboarding or a policy change (Phase 8; independent of P-11).
- **Preconditions:** organisation structure loaded (company codes, plants, purchasing groups, cost centres).
- **Main flow:** 1. Dr. Albers creates a draft with bands A–E (ODR-003 D1) and demo-tenant category rules. 2. Assigns approver attributes per org scope. 3. Simulates sample documents (€2,336 catalogue; €346,000 winches with WBS; €1,240,000 CAPEX gantry crane). 4. Submits for co-approval. 5. Sabine co-approves; version 1 activates.
- **Alternate flows:** A1 Import matrix from CSV template. A2 Band E approver attribute not granted by CISO → band E configured with the ODR-003 fallback (Finance Controller with board-level limit; Executive FYI).
- **Exception flows:** E1 Gap or overlap in bands → activation refused. E2 A band without any approver for some org unit → refused, list of uncovered units shown.
- **Postconditions:** active, versioned matrix.
- **Acceptance criteria:**
  - **AC1** Given bands with a boundary at €25,000 / €25,000.01, When validating, Then validation passes; Given a gap between €25,000 and €26,000, When activating, Then activation is refused naming the gap.
  - **AC2** Given simulation of the €346,000 WBS requisition, When the simulation runs, Then the route shown is WBS element owner → project controller → Category Manager Hydraulics → Procurement Manager ∥ Finance Controller.
  - **AC3** Given Dr. Albers proposed a version, When she tries to co-approve it herself, Then the action is refused (SOD-09).
  - **AC4** Given version 2 proposed by Dr. Albers was activated less than 30 days ago, When a requisition routed under version 2 reaches a Procurement Manager step, Then Dr. Albers is not offered the step, the deputy or next approver is assigned, and `approval.sod_substituted` is audited.
  - **AC5** Given Felix (`tenant_admin`), When calling the matrix edit endpoint, Then the API returns 403.
- **Data touched:** ApprovalMatrixVersion (C/U), OrgUnit (R), ApproverAttribute (R/U), AuditEvent (C).

## UC-024 Sample approvals and export the audit trail
- **Actor:** Auditor Ingrid Lund (`auditor`, read-only, time-boxed).
- **Trigger:** annual internal audit of PO approvals > €100,000.
- **Preconditions:** auditor role granted for FY2026 scope (time-boxed).
- **Main flow:** 1. Filter POs > €100,000 in 2026 (212). 2. Draw random sample of 25 with recorded seed. 3. Inspect route, matrix version, approvers, timestamps, hash-chain status. 4. Export sample trail (CSV + PDF with checksum).
- **Alternate flows:** A1 SoD violation report across all documents.
- **Exception flows:** E1 Hash chain broken for a record → flagged "integrity check failed"; Tenant Admin and security contact notified.
- **Postconditions:** export file created; export audited.
- **Acceptance criteria:**
  - **AC1** Given role `auditor`, When Ingrid opens any document or calls any write API, Then no state-changing action is available and every write API returns 403.
  - **AC2** Given an export of 25 POs, When the export completes, Then the file includes per event actor, role, timestamp (UTC) and before/after hash plus a file checksum, and `audit.exported` is audited with filter and seed.
  - **AC3** Given auditor scope FY2026, When Ingrid filters 2025, Then no results outside scope are returned.
- **Data touched:** AuditEvent (R), PurchaseOrder (R), ApprovalRoute (R), Export (C), AuditEvent (C for export).

## UC-025 View executive spend and risk dashboard
- **Actor:** Executive Michael Jansen (`executive`, read-only aggregates).
- **Trigger:** quarterly board preparation.
- **Preconditions:** published dataset; KPI targets locked.
- **Main flow:** 1. Open executive cockpit (P1-007 demo values): spend under management 75.6 % (RED vs 85 %), realised savings €4,560,161 (RED vs €6,216,160), contract coverage 65.0 % (AMBER), maverick spend 4.2 % (AMBER). 2. Drill into an amber KPI by plant (aggregate level). 3. Review escalated suppliers. 4. Export board PDF.
- **Alternate flows:** A1 Mobile view: KPI tiles; pending band E items only if the CISO grants the band-E attribute, otherwise FYI notifications.
- **Exception flows:** E1 Data older than 45 days → staleness banner on every KPI.
- **Postconditions:** none (read-only); export audited.
- **Acceptance criteria:**
  - **AC1** Given any KPI tile, When Michael hovers or focuses it, Then a tooltip shows source dataset version, KPI definition version and timestamp.
  - **AC2** Given the demo tenant, When any screen or export is shown, Then it carries the "Demo data" marker.
  - **AC3** Given an export, When it is generated, Then `report.exported` is audited; When a screen is only viewed, Then no audit event is written.
  - **AC4** Given role `executive`, When drilling down, Then drill-down stops at aggregate level and no document-level view is offered (RBAC §1.1).
- **Data touched:** SpendFact (R), KPIDefinition/KPITarget (R), Supplier/Escalation (R), Export (C), AuditEvent (C).

## UC-026 Manage users, roles and SoD conflicts
- **Actor:** Tenant Admin Felix Brandt; second Tenant Admin (privileged-role grants, SOD-06).
- **Trigger:** new buyer joins Rostock.
- **Preconditions:** local accounts with MFA until SSO (Phase 10).
- **Main flow:** 1. Create user, assign `buyer_operational` for plant RO01. 2. System checks SoD rules (RBAC §5, §5.1). 3. Save; user receives invitation.
- **Alternate flows:**
  - A1 `buyer_operational` + `finance_controller` → **warning** only; SOD-03 still enforced per transaction (RBAC §5.1).
  - A2 `tenant_admin` + `procurement_head` / `finance_controller` / `category_manager` → blocked by default; the tenant may allow it with written justification stored in the audit log, a second Tenant Admin grant, and quarterly Auditor review.
  - A3 `supplier_manager` + `finance_controller` → blocked, no override.
- **Exception flows:** E1 Tenant Admin tries to change own roles → refused (SOD-06).
- **Postconditions:** user active with scoped roles.
- **Acceptance criteria:**
  - **AC1** Given a role change, When saved, Then `user.role_assigned` is audited with before/after role sets.
  - **AC2** Given a user with `supplier_manager`, When Felix assigns `finance_controller`, Then the save is refused without override option.
  - **AC3** Given a user with `buyer_operational`, When Felix assigns `finance_controller`, Then the save succeeds after the warning is acknowledged and `user.sod_warning_acknowledged` is audited.
  - **AC4** Given Felix, When he tries to change his own role set, Then the API returns 403 (SOD-06).
  - **AC5** Given the Tenant Admin of Nordic Marine, When listing users, Then no user of Alpen Rail Components AG is returned.
- **Data touched:** User (C/U), RoleAssignment (C/U), SoDRule (R), AuditEvent (C).

## UC-027 CEO reviews a decision request — SUPERSEDED

---

## Traceability

### Processes → use cases
| Process | Use cases |
|---|---|
| P-01 | UC-001, UC-002, UC-003, UC-004, UC-023 |
| P-02 | UC-005, UC-006, UC-007 |
| P-03 | UC-008, UC-009 |
| P-04 | UC-010, UC-011 |
| P-05 (FUTURE) | UC-012, UC-013, UC-014 |
| P-06 | UC-015, UC-016 |
| P-07 | UC-018, UC-019, UC-025 |
| P-08 | UC-020 |
| P-09 | UC-021 |
| P-10 | UC-017 |
| P-11 (FUTURE) | UC-022 |
| Cross-cutting | UC-024, UC-026 |

### PRD use cases ↔ BA use cases
| PRD UC | Title (short) | BA UC / coverage |
|---|---|---|
| UC-01 | Create and submit a requisition | UC-001 |
| UC-02 | Approve with SoD | UC-002 (bands per ODR-003 D1; PRD UC-02 to be amended, see review of P1-001) |
| UC-03 | PO and hand-over to SAP (MOCK) | UC-004, UC-021 |
| UC-04 | Resolve a 3-way match exception | UC-006, UC-007 (variance acceptance per ODR-003 D2) |
| UC-05 | Onboard supplier, 4-eyes bank data | UC-008, UC-009 |
| UC-06 | Quarterly performance review | UC-010 |
| UC-07 | Analyse category and maverick spend | no BA UC; journeys J-03, J-11 — **gap**, to be detailed with P1-008 screen specs |
| UC-08 | Define, approve and target a KPI | UC-018, UC-019 |
| UC-09 | Load a spend file, resolve DQ issues | UC-015, UC-016 |
| UC-10 | SAP connection in MOCK, delta sync | UC-021 (partial: sync and failure, not connection set-up) |
| UC-11 | Publish dataset to Power BI (MOCK) | UC-016 AC5 (MOCK push only) — PRD UC-11 is the reference |
| UC-12 | Automation on approval (Power Automate MOCK) | UC-020 (approval hand-off; event subscription is PRD-only) |
| UC-13 | Review AI spend classification | UC-017 |
| UC-14 | Suspected duplicate invoice | UC-006 E1 / AC2 (rule-based duplicate check; AI anomaly detection is PRD-only) |
| UC-15 | Auditor evidence package | UC-024 |
| UC-16 | White-label branding, invite users | UC-026 (users); branding in J-07 |
| UC-17 | Executive cockpit on mobile | UC-025 |
| UC-18 | Savings initiative | none (PCM FUTURE, Q-02) |
| UC-19 | Cross-tenant isolation | Conventions (tenant isolation rule) + per-UC isolation criteria |

### Capability coverage (PRD §4.2)
| Capability | BA coverage |
|---|---|
| PROC | P-01, P-02; UC-001 to UC-007, UC-023 |
| SUP | P-03, P-04; UC-008 to UC-011 |
| SPND | J-03, J-11; UC-025 (no dedicated BA UC; PRD UC-07) |
| KPI | P-07; UC-018, UC-019, UC-025 |
| DIC | P-06; UC-015 |
| ETL | P-06; UC-015, UC-016 |
| PBI | P-06 step 11; UC-016 AC5; PRD UC-11 |
| PAU | P-08; UC-020 |
| SAP | P-09; UC-004, UC-005 A3, UC-021 |
| AI | P-10; UC-017 |
| PCM | P-11, UC-022 (FUTURE) |
| ADM | UC-024, UC-026; tenancy and RBAC rules in Conventions |

---

## Revision history

| Revision | Date | Author | Change |
|---|---|---|---|
| 0 | 2026-12-02 | senior-business-analyst | Initial draft (P1-002) |
| 1 | 2026-12-02/03 | senior-business-analyst | Addresses CPO review round 1 and applies ODR-003; aligned with the committed P1-007 dataset (commit 853bd14) and `kpi-definitions.md`. The run was interrupted once by the API usage limit and resumed; no section was lost (checked on resume). |

### Per-defect resolution (review `evidence/phase-1/review-P1-002-cpo.md`)
PJ = processes-and-journeys.md, UC = use-cases.md, GL = glossary.md. "RESOLVED" means fixed in the P1-002 documents; it is **reported** by the author and becomes **verified** only after the CPO re-check.

| ID | Sev. | Resolution | Status |
|---|---|---|---|
| D-01 | Major | Personas replaced by PRD P-01–P-11 with dataset user ids (PJ §0.5); supporting actors from dataset U-011–U-031; Buyer split into Operational (Marta Kowalska) and Strategic (Jonas Wendt); journeys J-11 (Strategic Buyer) and J-12 (Supplier Contact) added; all UCs re-cast. | RESOLVED |
| D-02 | Major | All ACs use PRD role codes (canonical per CPO R-2 / architect D-07); unsupported roles marked "proposed, pending CISO"; negative ACs use roles whose lack of permission is explicit in RBAC v0; mismatch list M-1–M-10 (PJ §0.6). RBAC v0 itself still lacks machine codes and several roles; the CISO is revising it. | PARTIAL — depends on CISO revision of P1-006 |
| D-03 | Major | ODR-003 D1 bands A–E applied (PJ P-01; UC-002, UC-013, UC-023; J-01, J-06, J-09). Buyer review is a sourcing check. €346k route recomputed (5 approvers, 4 stages); €1,709,500 award → B+C+D+E. Band E depends on CISO; ODR-003 fallback documented. | RESOLVED (band E attribute pending CISO) |
| D-04 | Major | P-05, UC-012–UC-014, J-03 (now J-13) relabelled FUTURE; P-01 step 12 PLANNED alternative (quotations + price comparison); FR-PROC-016 noted as in-scope. | RESOLVED |
| D-05 | Major | P-11, UC-022 relabelled FUTURE pending Q-02; UC-023 independent of P-11 (draft + SOD-09). | RESOLVED |
| D-06 | Major | ODR-003 D2 in P-02 step 16, UC-007 (AC2–AC5), J-06; PM removed; "four-eyes" label removed for ≤ €1,000. | RESOLVED |
| D-07 | Major | ODR-003 D4 in P-10, UC-017 (AC2–AC4): human confirmation default, upward-only drift (+0.02, max 0.99), optional ETL-only auto-apply mode. | RESOLVED |
| D-08 | Major | Record-level quarantine, batch ON_HOLD (`import.held`), "rejected 222" → "quarantined 222" (P-06, UC-015, UC-016); glossary terms added. | RESOLVED |
| D-09 | Major | Budget check Phase 8, warning default, FIN added on overrun; block mode as separate AC (UC-001 AC3/AC4; P-01 step 4). | RESOLVED |
| D-10 | Major | J-02 "Close" uses team / purchasing-group KPIs; FR-KPI-010 rule stated (P-07). | RESOLVED |
| D-11 | Major | ODR-003 D5 in P-01 step 14, UC-004 E1 and AC2–AC4 (€1,050/t → +€8,400; plus negative and cumulative cases). | RESOLVED |
| D-12 | Major | FR-ID column in index; PRD-UC ↔ BA-UC mapping; capability coverage table; ID convention stated. Gap: PRD UC-07 (spend analysis) has no BA UC. | RESOLVED (gap recorded) |
| D-13 | Major | GL section I "Roles and status labels" with de/en role names and status labels (proposals; UX may record deviations). | RESOLVED |
| D-14 | Major | Scorecard normalisation defined per criterion (PJ P-04); example recomputed: 56 / 58 / 90 / 50 → 62.2, class C (UC-010 AC1, AC2). Not yet in P1-007 KPI definitions. | RESOLVED |
| D-15 | Major | UC-009 and P-03 step 7 aligned with SOD-02 (maker SUP with call-back attestation, checker FIN). | RESOLVED |
| D-16 | Major | Aligned with RBAC §3.2: SUP applies/provisional block, PM decides outcome and unblocks (P-04 steps 10–11; UC-011 AC1–AC4). | RESOLVED |
| D-17 | Major | UC-023: PM proposes, FIN co-approves; TA view only (AC5); 30-day rule applies to the proposing PM (AC4); J-07 updated. | RESOLVED |
| D-18 | Minor | Every AC in this revision has an explicit Given, When and Then. | RESOLVED |
| D-19 | Minor | 2 / 4 business days (P-01 9a; UC-002 E2, AC5). | RESOLVED |
| D-20 | Minor | E-mail steps marked MOCK outbox; header notes include Power BI and e-mail. | RESOLVED |
| D-21 | Minor | Supplier portal for onboarding/documents PLANNED (5) (P-03 step 4, J-12); ordering via portal out of scope. | RESOLVED |
| D-22 | Minor | Structured e-invoice ingestion marked dependent on Q-07; demo uses PDF (P-02 step 9; UC-006). | RESOLVED (depends on Q-07) |
| D-23 | Minor | Manual screening attestation (PLANNED); provider feeds FUTURE (+ MOCK if demoed) (P-03 step 6; UC-008 AC3; J-04). | RESOLVED |
| D-24 | Minor | PJ §0.3 columns: Current status, Roadmap phase, Target status @ Phase 12. | RESOLVED |
| D-25 | Minor | Non-seed KPIs labelled "candidate KPI"; related P1-007 KPI ids cited. | RESOLVED |
| D-26 | Minor | Phase 4 rule-based proposal; AI from Phase 9 (P-01 step 3; UC-001 A1, AC2). | RESOLVED |
| D-27 | Minor | (a) €592.50 in P-02 example; (b) resolved by realignment (Category Manager Hydraulics = Tomasz Wydmiński); (c) J-01 sentence rewritten; (d) UC-006 AC3 states "another supplier". | RESOLVED |
| D-28 | Minor | Requester removed from P-10 reviewer lane; CISO proposal M-8; UC-001 AC2 marked dependent. | PARTIAL — depends on CISO decision |
| D-29 | Minor | UC-026 aligned with RBAC §5.1 and SOD-06 (A1–A3, E1, AC2–AC4). | RESOLVED |
| D-30 | Minor | GL #141 "Datenstandsversion"; #130 "First-Time-Match-Quote" (related: Dunkelbuchungsquote); #156 „Demo-Daten“; en-GB spelling across all three documents. Note: `kpi-definitions.md` KPI-011 still uses "Erstabgleichquote" (data-ai-lead to align). | RESOLVED (P1-007 follow-up) |
| N-01 | Note | GL #33 note added. | RESOLVED |
| N-02 | Note | GL #53 German term changed. | RESOLVED |
| N-03 | Note | GL #88 legal-currency note added. | RESOLVED |
| N-04 | Note | GL #145, section I: adapter mode ≠ capability status. | RESOLVED |
| N-05 | Note | Award band A rule deferred until sourcing is scheduled (P-05 is FUTURE). | OPEN — deferred by design |

### Self-identified changes (not in the review)
| ID | Change | Status |
|---|---|---|
| S-01 | Operating-mode notes (Integrated vs Native) added to P-01, P-02, UC-005 A3/AC4, UC-006 A3, per PRD §1.4. | RESOLVED |
| S-02 | Demo KPI values aligned with `kpi-definitions.md` (maverick 4.2 % / target 4.0 %, realised savings €4.56 M, SUM 75.6 %, contract coverage 65.0 %, open exceptions 20). | RESOLVED |
| S-03 | Executive setting group targets conflicted with RBAC (EXE read-only): PM records board-agreed targets; re-baseline PM + FIN (P-07, UC-019); CISO option M-10. | RESOLVED |
| S-04 | J-10 and UC-027 marked superseded by ADR-003. | RESOLVED |
| S-05 | UC-008 AC4 contradicted RBAC §3.2 (CAT has `A:c` category qualification); negative test now uses `buyer_operational`. | RESOLVED |
| S-06 | Company codes aligned to the committed dataset (`NM01` DE, `NM02` PL); plant codes KI01/RO01/GD01 match `erp_plant_code`. | RESOLVED |
| S-07 | Category rules naming Executive (CAPEX ≥ €250k, consulting ≥ €25k) and the Tenant Admin's IT function rewritten per ODR-003 D1. | RESOLVED |
