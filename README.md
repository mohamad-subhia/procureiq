# ProcureIQ

**Digital procurement platform** · Own product · Concept, product design and prototypes

Procurement in one place, from requisition through approval, order and goods receipt to invoice with three-way match. Plus supplier scoring, spend analytics and links to SAP, Excel and SQL.

![Prototype](docs/case-study/screenshots/de.webp)

## Screenshots

| | |
|---|---|
| ![Spend analytics](docs/case-study/screenshots/spend.webp) | ![Supplier 360](docs/case-study/screenshots/supplier.webp) |
| ![Requisition approval](docs/case-study/screenshots/approval.webp) | ![Three-way match](docs/case-study/screenshots/3way.webp) |
| ![AI spend insights](docs/case-study/screenshots/ai.webp) | ![Data integration](docs/case-study/screenshots/integration.webp) |

## What is in this repository

| Path | Content |
|---|---|
| `docs/product/` | Product requirements (PRD), use cases, processes and journeys, data requirements, KPI definitions, glossary (de/en) |
| `docs/design/` | Screen specifications |
| `design/tokens/` | Design tokens and base styles |
| `design/mockups/` | Clickable HTML prototypes in German and English |
| `design/data/` | Synthetic demo data for the fictional tenant *Nordic Marine Industries GmbH* |
| `tools/` | Generators for demo data and design tokens |
| `db/bootstrap/` | Local PostgreSQL bootstrap scripts |
| `docs/case-study/` | Case study with screenshots |

## Status

Concept and product design are done. The build (Next.js, FastAPI, PostgreSQL) follows. All data is synthetic, all integrations are planned as mock adapters until real connections are approved.

## Try the prototypes

Open `design/mockups/product/spend-dashboard.html` (or `spend-dashboard.de.html`) in a browser.

---

More projects: **[mohamad-subhia.github.io](https://mohamad-subhia.github.io)**
