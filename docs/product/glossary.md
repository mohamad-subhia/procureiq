# ProcureIQ — Domain Glossary (English / Deutsch)

| Field | Value |
|---|---|
| Task | P1-002 (Phase 1) |
| Author | senior-business-analyst (VHQ-006) |
| Independent reviewer | chief-product-officer — review record `evidence/phase-1/review-P1-002-cpo.md` (round 1: APPROVE WITH CHANGES; 40-term spot-check) |
| Document state | IMPLEMENTED, revision 1 (addresses review round 1). Awaiting CPO re-check. Not INDEPENDENTLY VERIFIED. |
| Usage | Source of truth for terminology in specs, UI copy (i18n de/en message catalogues) and documentation. UI labels use the German term in column 3 unless the IA/UX team records a deviation. The English column uses **en-GB** spelling (cost centre, organisation, catalogue), matching the PRD and the en-GB UI locale. |

**Notes on SAP references.** SAP tables, fields and transactions are given as orientation for the integration layer (all SAP interaction is **MOCK** until a CEO-approved Decision Request). In SAP S/4HANA some classic tables are replaced or wrapped (e.g. material documents in `MATDOC`; vendors maintained as Business Partner `BUT000` with `LFA1`/`LFB1` still populated via Customer-Vendor Integration). Field names must be confirmed with each customer's SAP team before a SANDBOX/LIVE mapping.

**Conventions.** Gender-inclusive German role names are written with the feminine form in brackets, e.g. *Einkäufer(in)*. Abbreviations used in German business practice are given in brackets. When used as a standalone UI label, adjectives at the start are capitalised (e.g. "Gesperrte Rechnung").

## A. Processes and documents (Procure-to-Pay)

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 1 | Procurement | Beschaffung; Einkauf | All activities to obtain goods and services from external suppliers, from need to payment. | "Einkauf" is the usual name of the department. |
| 2 | Procure-to-Pay (P2P) | Procure-to-Pay; operativer Beschaffungsprozess (Bestellung bis Zahlung) | End-to-end operational process: requisition → approval → PO → goods receipt → invoice → 3-way match → payment. | ProcureIQ process models P-01, P-02. |
| 3 | Source-to-Contract (S2C) | Source-to-Contract; strategischer Beschaffungsprozess (Bezugsquellenfindung bis Vertrag) | Strategic process: demand → sourcing event → evaluation → award → contract. | Process P-05 (FUTURE in ProcureIQ). |
| 4 | Purchase requisition (PR) | Bestellanforderung (BANF) | Internal request to procure goods or services, subject to approval, before a PO exists. | SAP table `EBAN`, transaction `ME51N`. |
| 5 | Free-text requisition | Freitext-BANF | Requisition line without a material master or catalogue item, described in text. | Rule-based proposal (Phase 4); AI classification from Phase 9 (P-10). SAP `EBAN-TXZ01` short text. |
| 6 | Catalogue item | Katalogartikel | Pre-negotiated item with fixed price and supplier, selectable by requesters. | Punch-out catalogues via OCI are FUTURE. |
| 7 | Punch-out catalogue | Punch-out-Katalog (OCI) | External supplier web shop opened from the procurement system, returning the basket as requisition lines. | SAP Open Catalog Interface (OCI). FUTURE in ProcureIQ. |
| 8 | Purchase order (PO) | Bestellung | Legally binding order to a supplier with items, quantities, prices and terms. | SAP header `EKKO`, items `EKPO`; `EKKO-BSTYP = F`; standard document type `BSART = NB`; transaction `ME21N`. |
| 9 | PO line item | Bestellposition | One line of a PO (material/service, quantity, price, delivery date, account assignment). | SAP `EKPO-EBELP`. |
| 10 | Schedule line | Einteilung | Partial quantity of a PO line with its own delivery date. | SAP `EKET`. |
| 11 | Order confirmation | Auftragsbestätigung (AB) | Supplier's confirmation of a PO, possibly with changed dates or prices. | SAP confirmations `EKES`; confirmation control key `EKPO-BSTAE`. |
| 12 | Call-off order | Abrufbestellung; Kontraktabruf | PO issued against an existing framework agreement. | SAP: PO referencing contract (`EKPO-KONNR`, `KTPNR`). |
| 13 | Delivery note | Lieferschein | Supplier document accompanying a delivery, listing delivered items. | Number stored on GR (SAP `MKPF-XBLNR` / `MATDOC`). |
| 14 | Goods receipt (GR) | Wareneingang (WE) | Posting of physically received goods against a PO; increases stock and enables invoice matching. | SAP `MIGO`; `MKPF`/`MSEG` (S/4: `MATDOC`). Mirrored from the ERP in Integrated mode. |
| 15 | Movement type | Bewegungsart | Code classifying a stock movement. | SAP `BWART`: 101 GR for PO, 122 return delivery to vendor. |
| 16 | Return delivery | Rücklieferung | Posting that sends goods back to the supplier, e.g. after failed inspection. | SAP movement type 122. |
| 17 | Over-delivery tolerance | Überlieferungstoleranz | Allowed percentage by which a delivery may exceed the ordered quantity. | SAP `EKPO-UEBTO`. ProcureIQ default 0 % direct material. |
| 18 | Incoming inspection | Wareneingangsprüfung | Quality check of received goods before release to unrestricted stock. | SAP QM inspection lot `QALS`. |
| 19 | Inspection lot | Prüflos | Quantity of material subject to a quality inspection with its results. | SAP `QALS`. |
| 20 | Inspection certificate 3.1 / 3.2 | Abnahmeprüfzeugnis 3.1 / 3.2 | Material test certificate per EN 10204; 3.2 is additionally confirmed by an independent inspector (e.g. classification society). | Required for class-approved ship plate in the demo tenant. |
| 21 | Quality notification | Qualitätsmeldung; Reklamation (Mängelrüge) | Record of a defect or complaint, e.g. against a supplier. | SAP `QMEL`, notification type Q2 (complaint against vendor). Feeds supplier ppm. |
| 22 | Service entry sheet | Leistungserfassungsblatt | Confirmation of services performed against a service PO; equivalent of a GR for services. | SAP `ESSR`, transaction `ML81N` (classic). |
| 23 | Invoice | Rechnung | Supplier's request for payment for goods or services delivered. | — |
| 24 | E-invoice | E-Rechnung | Structured electronic invoice (e.g. XRechnung, ZUGFeRD). | Receipt of e-invoices mandatory for domestic B2B in Germany since 2025-01-01. Structured ingestion in ProcureIQ depends on CEO question PRD Q-07 (proposed R1.x). |
| 25 | Invoice verification | Rechnungsprüfung | Checking an invoice against PO and GR before posting and payment release. | SAP `MIRO`; header `RBKP`, items `RSEG`. |
| 26 | Three-way match | Drei-Wege-Abgleich (3-Way-Match) | Comparison of invoice to PO (price) and GR (quantity) within tolerances. | GR-based invoice verification flag SAP `EKPO-WEBRE`. |
| 27 | Two-way match | Zwei-Wege-Abgleich | Comparison of invoice to PO only (no GR), e.g. for some services. | — |
| 28 | Tolerance limit | Toleranzgrenze | Permitted deviation between invoice and reference documents before blocking. | SAP config `OMR6`; tolerance keys PP (price), DQ (quantity). ProcureIQ default: +2 % and ≤ €100 per line, stricter applies (ODR-003 D2). |
| 29 | Price variance | Preisabweichung | Difference between invoiced and ordered unit price. | Block reason `PRICE`. Only unfavourable variances block. |
| 30 | Quantity variance | Mengenabweichung | Difference between invoiced quantity and received (not yet invoiced) quantity. | Block reason `QUANTITY`. |
| 31 | Blocked invoice | gesperrte Rechnung | Invoice posted with a payment block because of variances. | SAP `RBKP-ZLSPR = R`. As a standalone UI label: "Gesperrte Rechnung". |
| 32 | Payment block | Zahlsperre | Indicator preventing payment of an invoice or of all items of a supplier. | SAP `RBKP-ZLSPR` (invoice), `LFB1-ZAHLS` (vendor/company code). |
| 33 | Credit memo | Gutschrift | Supplier document reducing an amount previously invoiced. | In VAT law "Gutschrift" also means self-billing (§ 14 Abs. 2 UStG). For a supplier-issued correction of an invoice prefer "Rechnungskorrektur"; use "Gutschrift" only in the commercial sense. |
| 34 | Subsequent debit / credit | Nachbelastung / Nachgutschrift | Invoice correction that changes value without changing quantity. | SAP MIRO transaction types. |
| 35 | Duplicate invoice check | Dublettenprüfung | Detection of invoices entered more than once. | Same supplier + invoice number, or same supplier + amount + date ± 3 days. |
| 36 | GR/IR clearing account | WE/RE-Verrechnungskonto | Interim G/L account balancing goods received and invoices received. | SAP `MR11` to clear differences. |
| 37 | Accrual for uninvoiced receipts | Rückstellung für ausstehende Rechnungen | Month-end recognition of costs for goods received but not yet invoiced. | Derived from GR/IR balance. |
| 38 | Accounts payable (AP) | Kreditorenbuchhaltung | Finance function recording and paying supplier invoices. | SAP payment run `F110` (outside ProcureIQ). |

## B. Organisation and account assignment

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 39 | Company code | Buchungskreis | Smallest legally independent accounting entity. | SAP `T001-BUKRS`. Demo: NM01 (DE), NM02 (PL). |
| 40 | Plant | Werk | Production or storage site. | SAP `T001W-WERKS`. Demo: KI01, RO01, GD01. |
| 41 | Purchasing organisation | Einkaufsorganisation | Organisational unit negotiating conditions with suppliers. | SAP `T024E-EKORG`. Demo: NM00. |
| 42 | Purchasing group | Einkäufergruppe | Buyer or team responsible for certain materials or activities. | SAP `T024-EKGRP`. Demo: S01, C01, H01, E01, I01. |
| 43 | Cost centre | Kostenstelle | Organisational unit to which costs are assigned. | SAP `CSKS-KOSTL`. |
| 44 | WBS element | PSP-Element (Projektstrukturplanelement) | Element of a project structure to which costs are assigned, e.g. a newbuild hull. | SAP `PRPS`, external key `POSID`. Demo: NB-417.03.HULL. |
| 45 | Internal order | Innenauftrag | Controlling object for tracking costs of a specific measure (e.g. investment). | SAP `AUFK-AUFNR`. |
| 46 | Account assignment category | Kontierungstyp | Indicates which object a PO line is charged to (cost centre, project, order, asset). | SAP `EKPO-KNTTP` (K, P, F, A); details in `EKKN`. |
| 47 | G/L account | Sachkonto | General-ledger account for postings. | SAP `SKA1`/`SKB1`, `SAKNR`. |
| 48 | Budget availability check | Budgetprüfung; Verfügbarkeitskontrolle | Check that sufficient budget remains before commitment. | ProcureIQ Phase 8; warning by default, block configurable (PRD FR-PROC-017). |
| 49 | Commitment | Obligo | Amount committed by approved requisitions and open POs but not yet invoiced. | SAP CO commitment management. |
| 50 | Org unit | Organisationseinheit | Node of the tenant's organisational hierarchy in ProcureIQ. | ProcureIQ entity `OrgUnit`. |
| 51 | Direct material | Produktionsmaterial (direktes Material) | Material that becomes part of the product (e.g. ship plate, winches). | — |
| 52 | Indirect material / spend | Nicht-Produktionsmaterial (indirekter Bedarf) | Goods and services not part of the product (e.g. PPE, IT, consulting). | — |
| 53 | CAPEX / OPEX | Investitionsausgaben / Betriebskosten; operative Ausgaben (OPEX) | Capital expenditure vs operating expenditure. | "Betriebsausgaben" is avoided because it is primarily an income-tax term. CAPEX lines carry an investment order; demo-tenant rule adds the Finance Controller. |

## C. Master data and categories

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 54 | Master data | Stammdaten | Long-lived reference data (suppliers, materials, cost centres). | — |
| 55 | Transactional data | Bewegungsdaten | Data created by business transactions (requisitions, POs, invoices). | — |
| 56 | Material master | Materialstamm | Central record of a material with general, plant and purchasing data. | SAP `MARA` (general), `MARC` (plant). |
| 57 | Material group | Warengruppe | SAP grouping of materials and services with similar attributes. | SAP `T023`, field `MATKL`. Mapped to ProcureIQ category. |
| 58 | Spend category | Beschaffungskategorie (Einkaufswarengruppe) | Node of the ProcureIQ spend taxonomy used for analysis and category management. | Mapped from Warengruppe, UNSPSC and ECLASS. |
| 59 | Spend taxonomy | Warengruppensystematik; Spend-Taxonomie | Hierarchical classification of all purchased goods and services. | — |
| 60 | UNSPSC | UNSPSC | United Nations Standard Products and Services Code, a global classification hierarchy. | Mapping target for categories. |
| 61 | ECLASS | ECLASS (früher eCl@ss) | ISO/IEC-compliant classification and product description standard widely used in German industry. | Mapping target for categories. |
| 62 | Purchasing info record | Einkaufsinfosatz | Supplier-material relationship with prices and conditions. | SAP `EINA`/`EINE`. |
| 63 | Source list | Orderbuch | List of allowed sources of supply per material and plant. | SAP `EORD`, transaction `ME01`. |
| 64 | Planned delivery time | Planlieferzeit | Number of days needed to obtain the material externally. | SAP `MARC-PLIFZ`, `EINE-APLFZ`. |
| 65 | Lead time | Wiederbeschaffungszeit | Total time from need to availability. | Used in requisition validation. |
| 66 | Incoterms | Incoterms (Lieferbedingungen) | ICC rules defining delivery obligations, costs and risk transfer. | SAP `EKKO-INCO1`/`INCO2`. Version Incoterms 2020. |
| 67 | Payment terms | Zahlungsbedingungen | Agreed due dates and cash discounts. | SAP `ZTERM` (table `T052`). |
| 68 | Cash discount | Skonto | Discount for payment within a defined period. | e.g. 14 days 2 %. |
| 69 | Exchange rate | Wechselkurs | Rate used to convert currencies; ProcureIQ stores rate and rate date. | SAP `TCURR`. Demo: PLN → EUR. |

## D. Supplier management

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 70 | Supplier; vendor | Lieferant; Kreditor | External party supplying goods or services; "Kreditor" is the accounting view. | SAP `LFA1` (general), `LFB1` (company code), `LFM1` (purchasing org); S/4 Business Partner `BUT000`. |
| 71 | Supplier master data | Lieferantenstammdaten | Supplier's identifying, legal, bank, purchasing and accounting data. | — |
| 72 | VAT identification number | Umsatzsteuer-Identifikationsnummer (USt-IdNr.) | EU tax id used for duplicate checks and invoicing. | SAP `LFA1-STCEG`. |
| 73 | Bank details | Bankverbindung | Supplier's bank account for payments; changes require four-eyes verification. | SAP `LFBK`. Maker = Supplier Manager with call-back attestation, checker = Finance Controller (SOD-02). |
| 74 | Supplier onboarding | Lieferantenaufnahme; Lieferanten-Onboarding | Process of collecting data, checking and creating a new supplier. | Process P-03. |
| 75 | Supplier self-disclosure | Lieferantenselbstauskunft | Questionnaire completed by the supplier with company, compliance and certificate data. | Via supplier portal (PLANNED, Phase 5). |
| 76 | Supplier qualification | Lieferantenqualifizierung; Lieferantenfreigabe | Decision that a supplier is approved for given categories and plants, possibly with conditions. | States QUALIFIED / CONDITIONALLY_QUALIFIED / REJECTED. |
| 77 | Approved supplier list | Liste freigegebener Lieferanten | List of suppliers qualified for a category. | — |
| 78 | Supplier evaluation | Lieferantenbewertung | Periodic, criteria-based assessment of supplier performance. | SAP vendor evaluation `ME61`. Process P-04. |
| 79 | Supplier scorecard | Lieferantenscorecard; Bewertungsbogen | Report of a supplier's score per criterion and class (A–D). | Normalisation per criterion defined in P-04. |
| 80 | Supplier risk management | Lieferantenrisikomanagement | Identifying, assessing and mitigating risks from suppliers (financial, compliance, delivery). | — |
| 81 | Supplier development | Lieferantenentwicklung | Structured measures with a supplier to close performance gaps. | Development plan in P-04. |
| 82 | 8D report | 8D-Report | Eight-discipline problem-solving method for quality complaints. | — |
| 83 | Supplier phase-out | Lieferantenausphasung; Auslistung | Controlled termination of a supplier relationship. | — |
| 84 | Purchasing block | Einkaufssperre (Bestellsperre) | Prevents new POs to a supplier. | SAP `LFA1-SPERM` (central), `LFM1-SPERM` (per purchasing org). Set by Supplier Manager; lifted by Procurement Manager. |
| 85 | Posting block | Buchungssperre | Prevents accounting postings for a supplier. | SAP `LFA1-SPERR`, `LFB1-SPERR`. |
| 86 | Single source / sole source | Single Source / Sole Source (Alleinlieferant) | Single source: one supplier chosen although others exist. Sole source: only one supplier exists. | Risk factor in P-04. |
| 87 | Second source | Zweitlieferant | Additional qualified supplier to reduce dependency. | — |
| 88 | Supply Chain Due Diligence Act (LkSG) | Lieferkettensorgfaltspflichtengesetz (LkSG) | German law requiring companies above a size threshold to manage human-rights and environmental risks in supply chains. | Applies to the demo tenant (≥ 1,000 employees in Germany: Kiel 1,250 + Rostock 700). The law is under legislative amendment; legal currency to be checked; no legal sufficiency claimed (PRD FR-SUP-012). |
| 89 | Sanctions screening | Sanktionslistenprüfung | Check of suppliers against sanctions and embargo lists. | R1.0: manual screening attestation (PLANNED). Provider feeds are FUTURE (FR-SUP-014) and MOCK if demoed. |
| 90 | Safety data sheet (SDS) | Sicherheitsdatenblatt (SDB) | Document on hazards and safe handling of chemical products (REACH). | EHS approval rule for new coatings. |
| 91 | Classification society approval | Zulassung durch Klassifikationsgesellschaft | Approval of a manufacturer or product by a ship classification society. | Required for class steel in the demo tenant. |

## E. Sourcing and contracts

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 92 | Sourcing event | Ausschreibung; Sourcing-Event | Structured competitive process (RFI, RFQ, RFP, auction) to select suppliers. | Process P-05 — FUTURE in ProcureIQ (PRD FR-PROC-019). |
| 93 | Request for information (RFI) | Informationsanfrage (RFI) | Request to suppliers for general capability information. | — |
| 94 | Request for quotation (RFQ) | Angebotsanfrage; Anfrage | Request to suppliers for prices on defined items. | SAP `EKKO-BSTYP = A`, transaction `ME41`. |
| 95 | Request for proposal (RFP) | Angebotsaufforderung (RFP) | Request for a solution proposal where requirements are less fixed. | — |
| 96 | Quotation; bid | Angebot | Supplier's response to an RFQ/RFP. | SAP `ME47` to maintain quotations. |
| 97 | Specification | Leistungsbeschreibung; Lastenheft | Description of required goods or services. | "Leistungsverzeichnis" for itemised services. |
| 98 | Sealed bid | verschlossenes Angebot | Bid not visible to the buyer until the deadline. | — |
| 99 | Bid comparison | Preisspiegel; Angebotsvergleich | Side-by-side comparison of bids. | SAP `ME49`. In R1.0 a price comparison document attached to the requisition (P-01 step 12). |
| 100 | Total cost of ownership (TCO) | Gesamtbetriebskosten (TCO) | All costs over the life of a purchase, not only price. | — |
| 101 | Award | Zuschlag; Vergabe | Decision to contract with a selected supplier. | Approved per value bands (FUTURE with P-05). |
| 102 | Reverse auction | Rückwärtsauktion (Reverse Auction) | Online auction where suppliers lower prices competitively. | FUTURE in ProcureIQ. |
| 103 | Contract | Vertrag | Legally binding agreement with a supplier. | R1.0: contract reference with ceiling consumption (FR-PROC-016); full lifecycle management out of scope. |
| 104 | Framework agreement | Rahmenvertrag; Kontrakt | Long-term agreement with prices and conditions against which call-offs are made. | SAP `EKKO-BSTYP = K`, transaction `ME31K`. |
| 105 | Scheduling agreement | Lieferplan | Long-term agreement with delivery schedules. | SAP `EKKO-BSTYP = L`, transaction `ME31L`. |
| 106 | Demand bundling | Bedarfsbündelung | Combining requirements across units to increase leverage. | — |
| 107 | Baseline price | Referenzpreis; Basispreis | Reference price used to calculate savings. | — |

## F. Approval, control and compliance

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 108 | Approval workflow | Genehmigungsworkflow; Freigabeprozess | Sequence of approval steps a document must pass. | — |
| 109 | Approval matrix | Genehmigungsmatrix; Freigabematrix | Rules defining approvers by value band, category and organisation. | Versioned tenant configuration; proposed by Procurement Manager, co-approved by Finance Controller (SOD-09). |
| 110 | Release strategy | Freigabestrategie | SAP mechanism for approving PRs and POs. | SAP `EBAN-FRGKZ`, `EKKO-FRGKE`; configured via classification. |
| 111 | Delegation of authority | Kompetenzregelung; Unterschriftenregelung | Company rules on who may commit the company up to which amount. | Basis for the approval matrix. |
| 112 | Approval delegation (deputy) | Vertretungsregelung | Temporary transfer of approval tasks to a deputy. | UC-003. |
| 113 | Segregation of duties (SoD) | Funktionstrennung | Separation of conflicting tasks (e.g. request and approve) between persons. | Enforced server-side. |
| 114 | Four-eyes principle | Vier-Augen-Prinzip | Requirement that two different persons perform or confirm an action. | A single person's acceptance is never "four-eyes". |
| 115 | Audit trail | Prüfpfad; Audit-Trail | Chronological, tamper-evident record of who changed what and when. | German GoBD requirements for accounting-relevant records. |
| 116 | Audit event | Audit-Ereignis | Single append-only record of a state change. | Fields defined in processes document §0.2. |
| 117 | Maverick spend | Maverick Buying; Beschaffung am Einkauf vorbei | Spend that bypasses agreed contracts or procurement processes. | KPI "maverick spend %" (KPI-004, de "Maverick-Buying-Quote"). |
| 118 | Change request (CR) | Änderungsantrag | Formal request to change configuration or process. | Process P-11 (FUTURE, pending PRD Q-02). |
| 119 | Change advisory board (CAB) | Änderungsgremium (Change Advisory Board) | Group that assesses and approves normal changes. | — |
| 157 | Approval band | Genehmigungsstufe (Wertgrenze) | Value range of a requisition that determines which approvers are added. | Bands A–E per ODR-003 D1 (€5,000 / €25,000 / €250,000 / €1,000,000). |
| 158 | Sourcing check | Bezugsquellenprüfung | Mandatory check by the buyer at PO creation (contract, quotations, price comparison); not an approval step. | P-01 step 12. |
| 159 | Commercial justification | kaufmännische Begründung | Buyer's documented reason for accepting an invoice variance above €1,000; the Finance Controller then decides. | ODR-003 D2. |
| 160 | Re-approval | erneute Genehmigung | New approval after a PO increase of > 10 % or > €5,000 (cumulative), a band crossing, or a supplier/currency change. | ODR-003 D5. |

## G. Analytics, KPIs and data

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 121 | Spend analysis | Ausgabenanalyse; Spend-Analyse | Analysis of purchasing volume by supplier, category, org unit, time. | — |
| 122 | Spend cube | Spend-Cube | Multidimensional dataset of spend (supplier × category × org × time). | ProcureIQ entity `SpendFact`. |
| 123 | Addressable spend | beeinflussbares Einkaufsvolumen | Spend that procurement can influence (excludes taxes, intercompany, etc.). | Denominator of several KPIs (KPI-001). |
| 124 | Spend under management | gesteuertes Einkaufsvolumen (Spend under Management) | Share of addressable spend managed by procurement via contracts or sourcing. | Formula in P1-007 KPI-002. |
| 125 | Contract coverage | Vertragsabdeckung | Share of spend covered by valid contracts. | KPI-003. |
| 126 | Savings (negotiated vs realised) | Einsparungen (verhandelt vs. realisiert) | Negotiated: price reduction agreed vs baseline × planned volume. Realised: price delta × actual quantity purchased. | Finance validates definition (P-07). KPI-006, KPI-007. |
| 127 | PO cycle time | Bestelldurchlaufzeit | Time from requisition submission to PO release. | KPI-008. |
| 128 | On-time delivery (OTD) | Liefertermintreue | Share of deliveries received on or before the confirmed date. | KPI-009 (fallback requested date). |
| 129 | Parts per million (ppm) | ppm (Fehlerquote in Teilen pro Million) | Defective quantity per million delivered units. | KPI-010. |
| 130 | Invoice first-time-match rate | First-Time-Match-Quote | Share of invoices matched without manual intervention. | Related term: Dunkelbuchungsquote (touchless posting rate). "Erstabgleichquote" is not an established term. KPI-011 (aligned in P1-007 rev2, 2026-12-04: `kpis.json` and `kpi-definitions.md` use "First-Time-Match-Quote"). |
| 131 | Payment term compliance | Zahlungszieltreue | Share of invoices paid in line with agreed payment terms. | KPI-012. |
| 132 | Key performance indicator (KPI) | Kennzahl (KPI) | Defined metric with formula, source, owner and thresholds. | Versioned definitions (P-07). No individual employee KPIs by default (FR-KPI-010). |
| 133 | Target cascade | Zielkaskadierung | Breakdown of group targets to categories and plants. | Consistency checks in P-07. |
| 134 | Data Integration Center (DIC) | Data Integration Center (Datenintegrationszentrum) | ProcureIQ module for importing, mapping, validating and publishing data. | Process P-06. |
| 135 | ETL | ETL (Extraktion, Transformation, Laden) | Extract, transform, load pipeline. | — |
| 136 | Staging area | Staging-Bereich | Storage of raw imported data before transformation. | Raw files immutable, checksum. |
| 137 | Mapping template | Mapping-Vorlage (Feldzuordnung) | Saved, versioned mapping of source columns to ProcureIQ fields. | — |
| 138 | Data quality rule | Datenqualitätsregel | Rule checking completeness, validity, uniqueness, consistency or timeliness. | Severity error (record quarantined) / warning (record loads, flagged); rules may be marked critical. |
| 139 | Data steward | Data Steward (Datenverantwortliche(r)) | Person responsible for data quality of a domain. | Role `data_steward` (code DST) defined in `docs/security/rbac-matrix.md` §1.1 (permissions §3.11). |
| 140 | Data lineage | Datenherkunft (Data Lineage) | Traceable path from source file to published figure. | — |
| 141 | Dataset version | Datenstandsversion (Version des Datenbestands) | Immutable published state of the spend cube. | Rollback possible. "Datensatz" means a single record and is not used here. |
| 161 | Quarantine (record) | Quarantäne (Datensatz) | Holding area for a record that failed an error-severity rule; kept with reason and reprocessable, never silently dropped. | PRD FR-ETL-006; ODR-003 D3. |
| 162 | Batch on hold | Ladelauf angehalten (ON_HOLD) | Status of an import batch with > 2 % quarantined records or a failed critical rule; nothing reaches curated data until fixed or released by a second person. | Event `import.held`; ODR-003 D3. |
| 163 | Candidate KPI | Kandidat-Kennzahl | Metric mentioned in process models but not in the PRD seed catalogue; not shown as a tile until defined. | — |
| 164 | PO compliance | Bestellquote (Spend mit Bestellung) | Share of spend ordered with a purchase order (no-PO-no-pay compliance). | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-005. |
| 165 | Savings realisation rate | Realisierungsquote Einsparungen | Realised savings as a share of negotiated savings for the same period. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-007; see #126. |
| 166 | Invoice processing time | Rechnungsdurchlaufzeit | Average time from invoice receipt to approval for payment. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-013. |
| 167 | Open invoice exceptions | Offene Rechnungsklärungsfälle | Number of invoices currently blocked in a match exception. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-014. |
| 168 | Pending approval age | Durchschnittsalter offener Freigaben | Average age of requisitions waiting for approval. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-015. |
| 169 | Contracts expiring within 90 days | Auslaufende Verträge (90 Tage) | Number of active contracts whose end date is within the next 90 days. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-016. |
| 170 | High-risk supplier spend share | Spend-Anteil Hochrisiko-Lieferanten | Share of last-twelve-months spend with suppliers of risk level HIGH. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-017. |
| 171 | ESG score (spend-weighted) | ESG-Score (spendgewichtet) | Average supplier ESG score weighted by last-twelve-months spend. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-018. |
| 172 | ESG assessment coverage | ESG-Bewertungsabdeckung | Share of spend with suppliers holding an ESG assessment not older than 24 months. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-019. |
| 173 | Data quality score | Datenqualitätsindex | Share of checked records passing all DQ rules in the latest load. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-020; FR-ETL-004; see #138. |
| 174 | Integration run success rate | Erfolgsquote Integrationsläufe | Share of integration runs finishing SUCCESS or WARNING in the last 14 days. | **Proposed** (P1-007 `kpi-definitions.md` §5; pending glossary-owner confirmation). KPI-021; in the demo shown with "(MOCK)" suffix and MOCK badge. |

## H. Platform, integration and AI

| # | English term | German term | Definition (EN) | Notes |
|---|---|---|---|---|
| 142 | Tenant | Mandant (ProcureIQ-Mandant) | Customer organisation isolated in ProcureIQ with its own data, users and branding. | Not the same as SAP client (`MANDT`); in UI use "Organisation" where confusion is likely. |
| 143 | Role-based access control (RBAC) | rollenbasierte Zugriffskontrolle; Berechtigungskonzept | Permissions granted via roles; enforced on the server. | Matrix in P1-006. |
| 144 | White-label | White-Label (mandantenspezifisches Branding) | Tenant-specific logo and colours within accessibility limits. | — |
| 145 | Adapter | Adapter (Schnittstellenadapter) | ProcureIQ component connecting to an external system via a common port. | Adapter modes MOCK / SANDBOX / LIVE. The adapter mode is distinct from the capability status label (#155), even though both use the word "LIVE". |
| 146 | MOCK | MOCK (Simulation) | Adapter mode returning synthetic data without contacting the real system; always visibly labelled. | Default for SAP, Power BI, Power Automate and e-mail delivery. |
| 147 | Sync run | Synchronisationslauf | One execution of data exchange with an external system, logged with counts and errors. | — |
| 148 | Outbox event | Outbox-Ereignis | Message stored in the same transaction as a business change and delivered reliably later. | Used for SAP sync. |
| 149 | Webhook | Webhook | HTTP callback triggered by an event. | Power Automate hand-off. |
| 150 | Idempotency key | Idempotenzschlüssel | Unique key ensuring a repeated message is applied only once. | — |
| 151 | AI classification suggestion | KI-Klassifizierungsvorschlag | Model-generated category proposal with confidence and rationale, requiring human confirmation by default. | Process P-10. Optional tenant auto-apply for ETL lines only, labelled "AI-applied" (ODR-003 D4). |
| 152 | Confidence score | Konfidenzwert | Model's estimated probability that a suggestion is correct (0–1). | Bands ≥ 0.90 (bulk confirmation by a human) / 0.60–0.89 (individual review) / < 0.60 (no suggestion shown) — ODR-003 D4. |
| 153 | Human-in-the-loop | Human-in-the-Loop (menschliche Prüfung) | Principle that a person decides before AI output takes effect. | — |
| 154 | AI governance register | KI-Governance-Register | Record of each AI feature: model, purpose, data flow, opt-in, evaluation. | Required by security rule "AI features". |
| 155 | Capability status label | Funktionsstatus | One of LIVE, INTERACTIVE DEMO, PLANNED, FUTURE, shown for every capability. | German labels in section I. |
| 156 | Demo data marker | Kennzeichnung „Demo-Daten“ | Visible label on every screen using synthetic data. | — |

## I. Roles and status labels (UI copy)

German labels are proposals for the i18n catalogues; the UX team may record a deviation. Role codes follow the PRD (processes document §0.5).

| Role code | English (UI) | German (UI) | Notes |
|---|---|---|---|
| `requester` | Requester | Bedarfsanforderer(in) | — |
| `buyer_operational` | Operational Buyer | Operative(r) Einkäufer(in) | — |
| `buyer_strategic` | Strategic Buyer | Strategische(r) Einkäufer(in) | — |
| `category_manager` | Category Manager | Warengruppenmanager(in) | — |
| `supplier_manager` | Supplier Manager | Lieferantenmanager(in) | — |
| `procurement_head` | Procurement Manager / Head of Procurement | Einkaufsleiter(in) | The PRD persona title is "Procurement Manager / CPO". |
| `finance_controller` | Finance Controller | Controller(in) | — |
| `tenant_admin` | Tenant Admin | Mandantenadministrator(in) | — |
| `auditor` | Auditor | Prüfer(in) (Interne Revision) | Read-only, time-boxed. |
| `executive` | Executive | Geschäftsführung | Read-only aggregates; band E approver attribute pending CISO. |
| `supplier_external` | Supplier Contact | Lieferantenkontakt (extern) | Not in RBAC v0. |
| `integration_service_account` | Integration service account | Integrationsdienstkonto | Non-human; code pending CISO. |
| proposed `ap_clerk` | AP clerk | Kreditorenbuchhalter(in) | Pending CISO. |
| `data_steward` | Data steward | Data Steward (Datenverantwortliche(r)) | RBAC code DST (`rbac-matrix.md` §1.1, §3.11). |
| proposed `warehouse_clerk` | Warehouse clerk | Lagermitarbeiter(in) | Pending CISO. |
| proposed `quality_inspector` | Quality inspector | Qualitätsprüfer(in) | Pending CISO. |
| attribute | Cost-centre manager (approver) | Kostenstellenverantwortliche(r) | Band A approver attribute. |

| Status label (EN) | German | Meaning |
|---|---|---|
| LIVE | LIVE | Works with real customer data in the released product. |
| INTERACTIVE DEMO | INTERAKTIVE DEMO | Works in the product against synthetic data or MOCK adapters. |
| PLANNED | GEPLANT | Scheduled in roadmap phases 2–12. |
| FUTURE | VISION | Vision, not scheduled. |

Adapter modes (MOCK / SANDBOX / LIVE) are a different concept (#145) and must not be shown with the same badge style as status labels.

## Revision history
| Revision | Date | Author | Change |
|---|---|---|---|
| 0 | 2026-12-02 | senior-business-analyst | Initial draft, 156 terms |
| 1 | 2026-12-03 | senior-business-analyst | CPO review round 1: D-13 (section I), D-08 (#161, #162), D-30 (#141, #130, #156, en-GB), N-01 to N-04, #31 capitalisation; ODR-003 notes (#28, #48, #151, #152); new terms #157–#163. New terms are numbered after #156 so existing numbers stay stable. Per-defect resolution table: `docs/product/use-cases.md`, "Revision history". |
| 1a | 2026-12-04 | data-ai-lead | P1-007 BA review fixes (BA-5, BA-9): #130 note (KPI-011 aligned); #139 and section I `data_steward` = RBAC role DST; proposed KPI terms #164–#174 (status "proposed", glossary owner to confirm). |
