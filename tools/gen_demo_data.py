#!/usr/bin/env python3
"""Deterministic synthetic demo-data generator for ProcureIQ (Phase 1, task P1-007).

Tenant: "Nordic Marine Industries GmbH" -- a FICTIONAL shipbuilding & marine-equipment
manufacturer (HQ Kiel; plants Kiel, Rostock, Gdansk; FY = calendar year; base currency EUR).

* Python 3.12, standard library only.
* Fixed seed -> byte-identical output on every run (no wall-clock values in the data).
* All companies, persons, identifiers and figures are invented. No real IBANs or VAT IDs
  are generated at all: only masked representations and hashes of random strings.
* All "AI" output in ai_insights.json is produced by deterministic rules in this script
  (no ML / LLM model is involved) and is labelled ai_generated + source "synthetic".
* All integration runs are labelled "mode": "MOCK".

Usage:
    .venv\\Scripts\\python tools/gen_demo_data.py            # write design/data/nordic-marine/*.json
    .venv\\Scripts\\python tools/gen_demo_data.py --verify   # regenerate in memory, compare with disk
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import statistics
import sys
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Callable

SEED = 20261202
AS_OF = date(2026, 11, 30)
GENERATOR = "tools/gen_demo_data.py"
TENANT_NAME = "Nordic Marine Industries GmbH"
TENANT_LABEL = f"{TENANT_NAME} (fictional)"
SCHEMA_VERSION = "1.0"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "design" / "data" / "nordic-marine"

YTD_START, YTD_END = date(2026, 1, 1), AS_OF  # headline period: FY2026 YTD
PY_START, PY_END = date(2025, 1, 1), date(2025, 11, 30)  # comparison: same period FY2025
LTM_START = date(2025, 12, 1)  # last twelve months: Dec 2025 .. Nov 2026

# Fixed synthetic FX rates (EUR per 1 unit of currency) and their rate dates.
FX: dict[str, tuple[float, str]] = {
    "EUR": (1.0, "2026-11-27"),
    "SEK": (0.0870, "2026-11-27"),
    "NOK": (0.0850, "2026-11-27"),
    "PLN": (0.2340, "2026-11-20"),  # deliberately stale -> DQ finding DQ-FX-001
}
COUNTRY_CCY = {"SE": "SEK", "NO": "NOK", "PL": "PLN"}
EU_COUNTRIES = {"DE", "SE", "DK", "PL", "FI", "NL", "IT"}

# Approval policy: (lower bound exclusive in EUR, role). Amount > bound adds the level.
# Requisition approval bands per ODR-003 D1 (cumulative; bound = lower bound exclusive, EUR net):
# A <= 5k cost-centre manager (catalogue auto-approval allowed), B + category manager, C + procurement
# manager, D + finance controller IN PARALLEL with the procurement manager, E + executive.
# The buyer is never an approver. Band E is in force: CISO decision rbac-matrix.md section 5.3 (EXE with the
# `board_approver` attribute, band E only); the ODR-003 FIN fallback is not used by the demo tenant.
APPROVAL_LEVELS = [(0, "COST_CENTRE_MANAGER"), (5_000, "CATEGORY_MANAGER"), (25_000, "PROCUREMENT_MANAGER"),
                   (250_000, "FINANCE_CONTROLLER"), (1_000_000, "EXECUTIVE")]
APPROVAL_BAND = {"COST_CENTRE_MANAGER": "A", "CATEGORY_MANAGER": "B", "PROCUREMENT_MANAGER": "C",
                 "FINANCE_CONTROLLER": "D", "EXECUTIVE": "E"}
CATALOGUE_L2 = {"MRO-01", "MRO-03"}  # tools/consumables and PPE: catalogue items in the demo tenant
SPLIT_THRESHOLD_EUR = 25_000  # procurement-manager band C; split-order detection threshold

SEASON = {1: .92, 2: .97, 3: 1.06, 4: 1.02, 5: 1.03, 6: 1.05, 7: .94, 8: .84, 9: 1.06, 10: 1.08, 11: 1.10, 12: .93}
ANNUAL_SPEND = {2024: 262e6, 2025: 272e6, 2026: 283e6}
BUDGET_FY2026 = 285e6
SPIKE = ("PRP", "PL-ROS", "2026-09", 2.3)  # one-off thruster retrofit package -> anomaly
# KPI-009 on-time delivery (PRD v1.1 M-01): reference = supplier-confirmed date (fallback requested date),
# tolerance default 0 days. The demo has no confirmation dates, so the confirmed date is approximated as
# requested date + 2 days ("demo approximation", shown in kpis.json -> value_label).
OTD_CONFIRMED_PROXY_DAYS = 2
OTD_TOLERANCE_DAYS = 0
OTD_GRACE_DAYS = OTD_CONFIRMED_PROXY_DAYS + OTD_TOLERANCE_DAYS  # on time <=> GR date <= proxy confirmed + tolerance
NON_PO_INVOICES = 12  # invoice volume target ~550 (P1-007)
# Official IBAN lengths per country (used only to shape MASKED placeholders; no IBAN is ever generated).
IBAN_LEN = {"DE": 22, "SE": 24, "NO": 15, "PL": 28, "DK": 18, "FI": 18, "NL": 18, "IT": 27}


def R(name: str) -> random.Random:
    """Independent deterministic stream per domain (str seeds are hashed with SHA-512)."""
    return random.Random(f"{SEED}:{name}")


def money(x: float) -> float:
    return round(x + 0.0, 2)


def pct(n: float, d: float) -> float | None:
    return None if not d else round(100.0 * n / d, 1)


def iso(d: date | None) -> str | None:
    return d.isoformat() if d else None


def pdate(s: str | None) -> date | None:
    return date.fromisoformat(s) if s else None


def short_hash(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]


# ----------------------------------------------------------------------------- calendar
def _months() -> list[tuple[int, int]]:
    out, y, m = [], 2024, 12
    for _ in range(24):
        out.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


MONTHS = _months()  # Dec 2024 .. Nov 2026


def mkey(ym: tuple[int, int]) -> str:
    return f"{ym[0]:04d}-{ym[1]:02d}"


def month_first(ym: tuple[int, int]) -> date:
    return date(ym[0], ym[1], 1)


def month_last(ym: tuple[int, int]) -> date:
    y, m = ym
    nxt = date(y + 1, 1, 1) if m == 12 else date(y, m + 1, 1)
    return nxt - timedelta(days=1)


def midx(d: date) -> int:
    return (d.year - 2024) * 12 + d.month - 12


def add_months(d: date, n: int) -> date:
    y, m = d.year + (d.month - 1 + n) // 12, (d.month - 1 + n) % 12 + 1
    return date(y, m, min(d.day, 28))


# ----------------------------------------------------------------------------- tenant master data
PLANTS = [
    {"id": "PL-KIE", "erp_plant_code": "KI01", "company_code": "NM01", "name": "Kiel", "city": "Kiel", "country": "DE", "employees": 1250,
     "role_en": "HQ, shipyard & outfitting", "role_de": "Zentrale, Werft & Ausrüstung"},
    {"id": "PL-ROS", "erp_plant_code": "RO01", "company_code": "NM01", "name": "Rostock", "city": "Rostock", "country": "DE", "employees": 700,
     "role_en": "Propulsion & hydraulics assembly", "role_de": "Montage Antriebe & Hydraulik"},
    {"id": "PL-GDN", "erp_plant_code": "GD01", "company_code": "NM02", "name": "Gdańsk", "city": "Gdańsk", "country": "PL", "employees": 450,
     "role_en": "Hull block fabrication", "role_de": "Sektionsbau"},
]
PLANT_IDS = [p["id"] for p in PLANTS]
# Fictional ERP org structure (MOCK). Plant codes are deliberately distinct from company codes.
COMPANY_CODES = [
    {"code": "NM01", "name": "Nordic Marine Industries GmbH", "country": "DE", "currency": "EUR",
     "plants": ["KI01", "RO01"]},
    {"code": "NM02", "name": "Nordic Marine Industries GmbH, Gdańsk branch", "country": "PL", "currency": "EUR",
     "local_currency": "PLN", "plants": ["GD01"]},
]
PLANT_CODE = {"PL-KIE": "KIE", "PL-ROS": "ROS", "PL-GDN": "GDN"}
FUNCS = [("4100", "Hull production", "Rumpfbau"), ("4200", "Outfitting & assembly", "Ausrüstung & Montage"),
         ("4300", "Maintenance", "Instandhaltung"), ("4400", "Logistics & warehouse", "Logistik & Lager"),
         ("4500", "Quality", "Qualität"), ("5100", "Engineering", "Konstruktion"), ("6100", "IT", "IT"),
         ("7100", "Administration", "Verwaltung")]

ORG_UNITS = [
    ("OU-NMI", None, "COMPANY", "Nordic Marine Industries GmbH", "Nordic Marine Industries GmbH"),
    ("OU-BOARD", "OU-NMI", "BOARD", "Executive board", "Geschäftsführung"),
    ("OU-PROC", "OU-BOARD", "FUNCTION", "Central procurement", "Zentraleinkauf"),
    ("OU-PROC-DIR", "OU-PROC", "TEAM", "Direct materials", "Direktes Material"),
    ("OU-PROC-IND", "OU-PROC", "TEAM", "Indirect materials & services", "Indirektes Material & Dienstleistungen"),
    ("OU-FIN", "OU-BOARD", "FUNCTION", "Finance & controlling", "Finanzen & Controlling"),
    ("OU-AP", "OU-FIN", "TEAM", "Accounts payable", "Kreditorenbuchhaltung"),
    ("OU-AUD", "OU-BOARD", "FUNCTION", "Internal audit", "Interne Revision"),
    ("OU-OPS", "OU-BOARD", "FUNCTION", "Operations", "Produktion"),
    ("OU-PL-KIE", "OU-OPS", "PLANT", "Plant Kiel", "Werk Kiel"),
    ("OU-PL-ROS", "OU-OPS", "PLANT", "Plant Rostock", "Werk Rostock"),
    ("OU-PL-GDN", "OU-OPS", "PLANT", "Plant Gdańsk", "Werk Gdańsk"),
    ("OU-ENG", "OU-BOARD", "FUNCTION", "Engineering", "Konstruktion"),
    ("OU-QM", "OU-BOARD", "FUNCTION", "Quality management", "Qualitätsmanagement"),
    ("OU-IT", "OU-BOARD", "FUNCTION", "IT", "IT"),
]

# (id, display_name, role, persona_id (PRD section 3) or None, org_unit, plant, categories, approval_limit_eur)
USERS = [
    ("U-001", "Dr. Katrin Albers", "procurement_head", "P-01", "OU-PROC", "PL-KIE", [], 250_000),
    ("U-002", "Michael Jansen", "executive", "P-10", "OU-BOARD", "PL-KIE", [], None),
    ("U-003", "Jonas Wendt", "buyer_strategic", "P-02", "OU-PROC-DIR", "PL-KIE", ["STL"], None),
    ("U-004", "Marta Kowalska", "buyer_operational", "P-03", "OU-PROC", "PL-GDN", [], None),
    ("U-005", "Henrik Sørensen", "category_manager", "P-04", "OU-PROC-DIR", "PL-KIE", ["ELA", "ENG"], 25_000),
    ("U-006", "Lea Hoffmann", "supplier_manager", "P-05", "OU-QM", "PL-KIE", [], None),
    ("U-007", "Tobias Krüger", "requester", "P-06", "OU-PL-ROS", "PL-ROS", [], None),
    ("U-008", "Sabine Reuter", "finance_controller", "P-07", "OU-FIN", "PL-KIE", [], None),
    ("U-009", "Felix Brandt", "tenant_admin", "P-08", "OU-IT", "PL-KIE", [], None),
    ("U-010", "Ingrid Lund", "auditor", "P-09", "OU-AUD", "PL-KIE", [], None),
    ("U-011", "Malin Kiesberg", "category_manager", None, "OU-PROC-DIR", "PL-KIE", ["STL", "CAF", "COT"], 25_000),
    ("U-012", "Tomasz Wydmiński", "category_manager", None, "OU-PROC-DIR", "PL-ROS", ["PRP", "HYD"], 25_000),
    ("U-013", "Svenja Möllerhoff", "category_manager", None, "OU-PROC-IND", "PL-KIE", ["MRO", "LOG", "ITS"], 25_000),
    ("U-014", "Nils Reepschläger", "buyer_operational", None, "OU-PROC", "PL-KIE", [], None),
    ("U-015", "Paula Ankerholt", "buyer_operational", None, "OU-PROC", "PL-ROS", [], None),
    ("U-016", "Lars Tidemann", "plant_manager", None, "OU-PL-KIE", "PL-KIE", [], 5_000),
    ("U-017", "Birte Wellhöft", "plant_manager", None, "OU-PL-ROS", "PL-ROS", [], 5_000),
    ("U-018", "Piotr Bursztynowicz", "plant_manager", None, "OU-PL-GDN", "PL-GDN", [], 5_000),
    ("U-019", "Greta Hafenmeyer", "ap_clerk", None, "OU-AP", "PL-KIE", [], None),
    ("U-020", "Mats Dünenberg", "data_steward", None, "OU-IT", "PL-KIE", [], None),
    ("U-021", "Anke Werftmann", "requester", None, "OU-PL-KIE", "PL-KIE", [], None),
    ("U-022", "Bjarne Spantholz", "requester", None, "OU-PL-KIE", "PL-KIE", [], None),
    ("U-023", "Clara Kielwasser", "requester", None, "OU-ENG", "PL-KIE", [], None),
    ("U-024", "Dirk Bugsier", "requester", None, "OU-IT", "PL-KIE", [], None),
    ("U-025", "Emil Pollerbeck", "requester", None, "OU-PL-ROS", "PL-ROS", [], None),
    ("U-026", "Femke Schottwand", "requester", None, "OU-PL-ROS", "PL-ROS", [], None),
    ("U-027", "Gesa Ruderhaus", "requester", None, "OU-PL-ROS", "PL-ROS", [], None),
    ("U-028", "Irena Kotwicka", "requester", None, "OU-PL-GDN", "PL-GDN", [], None),
    ("U-029", "Jakub Żaglewski", "requester", None, "OU-PL-GDN", "PL-GDN", [], None),
    ("U-030", "Karolina Burtowa", "requester", None, "OU-PL-GDN", "PL-GDN", [], None),
    ("U-031", "Leon Kabelgatt", "requester", None, "OU-PL-GDN", "PL-GDN", [], None),
]
PLANT_MANAGER = {"PL-KIE": "U-016", "PL-ROS": "U-017", "PL-GDN": "U-018"}
PLANT_BUYER = {"PL-KIE": "U-014", "PL-ROS": "U-015", "PL-GDN": "U-004"}
REQUESTERS = {"PL-KIE": ["U-021", "U-022", "U-023", "U-024"], "PL-ROS": ["U-007", "U-025", "U-026", "U-027"],
              "PL-GDN": ["U-028", "U-029", "U-030", "U-031"]}
ROLE_APPROVER = {"PROCUREMENT_MANAGER": "U-001", "FINANCE_CONTROLLER": "U-008", "EXECUTIVE": "U-002"}
# RBAC tenant role catalogue: machine code -> short code (docs/security/rbac-matrix.md section 1.1).
RBAC_CATALOGUE = {"requester": "REQ", "buyer_operational": "OPB", "buyer_strategic": "STB", "category_manager": "CAT",
                  "supplier_manager": "SUP", "procurement_head": "PM", "finance_controller": "FIN", "ap_clerk": "APC",
                  "warehouse_clerk": "WHC", "quality_inspector": "QIN", "data_steward": "DST", "tenant_admin": "TA",
                  "auditor": "AUD", "executive": "EXE", "supplier_external": "SXT", "integration_service": "ISA"}
# Job titles that are not catalogue roles -> catalogue role (the matrix has no plant-manager role: plant
# managers are requesters carrying the `cost_center_approver` attribute, rbac-matrix.md section 1.2).
RBAC_NON_CATALOGUE = {"plant_manager": "REQ"}
# Product role -> RBAC tenant role code. Every catalogue job title maps to its own code (P12-S-8: ap_clerk is
# APC, not FIN; data_steward is DST, not TA).
RBAC_ROLE = {**RBAC_CATALOGUE, **RBAC_NON_CATALOGUE}
AP_CLERK = "U-019"


def L2(id_: str, code: str, en: str, de: str, share: float, items: list[tuple[str, str, float]], kw: list[str]) -> dict:
    return {"id": id_, "code": code, "en": en, "de": de, "share": share, "items": items, "kw": kw}


CATS: list[dict[str, Any]] = [
    {"id": "STL", "code": "36-10-00-00", "en": "Steel & plates", "de": "Stahl & Bleche", "type": "DIRECT", "share": .22,
     "plants": (.35, .15, .50), "lead": 42, "po_median": 85_000, "po_rate": .955, "mav": .025, "func": "4100",
     "cm": "U-011", "avg_line": 24_000, "l2": [
        L2("STL-01", "36-10-01-00", "Ship plates", "Schiffbaubleche", .45,
           [("Shipbuilding plate AH36 12 mm", "t", 980.0), ("Shipbuilding plate S355 20 mm", "t", 1040.0)],
           ["blech", "plate", "ah36", "s355", "zuschnitt"]),
        L2("STL-02", "36-10-02-00", "Profiles & bulb flats", "Profile & Wulstflachstahl", .25,
           [("Bulb flat HP 200x10", "t", 1120.0), ("Angle profile L 150x90x10", "t", 1060.0)],
           ["profil", "bulb", "wulst", "angle"]),
        L2("STL-03", "36-10-03-00", "Pipes & tubes", "Rohre", .18,
           [("Seamless pipe DN150 P235GH", "m", 68.0), ("Stainless tube 316L DN50", "m", 42.0)],
           ["rohr", "pipe", "tube", "nahtlos"]),
        L2("STL-04", "36-10-04-00", "Stainless & special steel", "Edelstahl & Sonderstahl", .12,
           [("Duplex plate 1.4462 10 mm", "t", 6200.0)], ["duplex", "edelstahl", "stainless"])]},
    {"id": "PRP", "code": "36-20-00-00", "en": "Propulsion", "de": "Antriebstechnik", "type": "DIRECT", "share": .15,
     "plants": (.55, .40, .05), "lead": 110, "po_median": 150_000, "po_rate": .965, "mav": .02, "func": "4200",
     "cm": "U-012", "avg_line": 60_000, "l2": [
        L2("PRP-01", "36-20-01-00", "Main engines & gensets", "Hauptmotoren & Aggregate", .35,
           [("Diesel generator set 1,200 kW", "pc", 410_000.0), ("Engine overhaul kit", "set", 38_000.0)],
           ["motor", "engine", "generator", "aggregat"]),
        L2("PRP-02", "36-20-02-00", "Propellers & shafts", "Propeller & Wellen", .25,
           [("Controllable pitch propeller hub", "pc", 265_000.0), ("Propeller shaft 380 mm", "pc", 92_000.0)],
           ["propeller", "welle", "shaft"]),
        L2("PRP-03", "36-20-03-00", "Thrusters", "Querstrahlruder", .25,
           [("Tunnel thruster 800 kW", "pc", 315_000.0), ("Azimuth thruster spare module", "pc", 54_000.0)],
           ["thruster", "querstrahl"]),
        L2("PRP-04", "36-20-04-00", "Gearboxes & couplings", "Getriebe & Kupplungen", .15,
           [("Reduction gearbox 2,000 kW", "pc", 188_000.0), ("Flexible coupling", "pc", 9_800.0)],
           ["getriebe", "gearbox", "kupplung", "coupling"])]},
    {"id": "HYD", "code": "36-30-00-00", "en": "Hydraulics", "de": "Hydraulik", "type": "DIRECT", "share": .07,
     "plants": (.40, .50, .10), "lead": 38, "po_median": 35_000, "po_rate": .93, "mav": .055, "func": "4200",
     "cm": "U-012", "avg_line": 6_000, "l2": [
        L2("HYD-01", "36-30-01-00", "Pumps & power units", "Pumpen & Aggregate", .35,
           [("Hydraulic power unit 75 kW", "pc", 46_000.0), ("Axial piston pump", "pc", 7_800.0)],
           ["pump", "pumpe", "power unit"]),
        L2("HYD-02", "36-30-02-00", "Cylinders & actuators", "Zylinder & Stellantriebe", .30,
           [("Hydraulic cylinder 160/110-1200", "pc", 5_400.0), ("Rotary actuator", "pc", 11_200.0)],
           ["zylinder", "cylinder", "actuator", "ruderanlage"]),
        L2("HYD-03", "36-30-03-00", "Valves & manifolds", "Ventile & Steuerblöcke", .20,
           [("Proportional valve block", "pc", 3_900.0), ("Ball valve DN80 PN40", "pc", 640.0)],
           ["ventil", "valve"]),
        L2("HYD-04", "36-30-04-00", "Hoses & fittings", "Schläuche & Armaturen", .15,
           [("Hydraulic hose assembly DN25", "pc", 85.0), ("Fitting set stainless", "set", 240.0)],
           ["schlauch", "hose", "fitting"])]},
    {"id": "ELA", "code": "36-40-00-00", "en": "Electrical & automation", "de": "Elektrotechnik & Automatisierung",
     "type": "DIRECT", "share": .14, "plants": (.60, .30, .10), "lead": 45, "po_median": 45_000, "po_rate": .925,
     "mav": .05, "func": "4200", "cm": "U-005", "avg_line": 9_000, "l2": [
        L2("ELA-01", "36-40-01-00", "Switchboards & drives", "Schaltanlagen & Antriebe", .35,
           [("Main switchboard section 690 V", "pc", 128_000.0), ("Frequency converter 400 kW", "pc", 36_000.0)],
           ["schaltanlage", "switchboard", "umrichter", "converter"]),
        L2("ELA-02", "36-40-02-00", "Cables & wiring", "Kabel & Leitungen", .25,
           [("Marine power cable 3x95 mm²", "m", 46.0), ("Signal cable 12x2x0.75", "m", 7.8)],
           ["kabel", "cable", "leitung"]),
        L2("ELA-03", "36-40-03-00", "Automation & control", "Automatisierung & Steuerung", .25,
           [("Integrated automation controller", "pc", 21_000.0), ("I/O module", "pc", 780.0)],
           ["sps", "plc", "automation", "baugruppe"]),
        L2("ELA-04", "36-40-04-00", "Navigation & communication", "Navigation & Kommunikation", .15,
           [("Radar console", "pc", 58_000.0), ("Bridge alarm panel", "pc", 6_400.0)],
           ["radar", "navigation", "alarm"])]},
    {"id": "COT", "code": "36-50-00-00", "en": "Coatings & paints", "de": "Beschichtungen & Farben", "type": "DIRECT",
     "share": .04, "plants": (.45, .20, .35), "lead": 12, "po_median": 18_000, "po_rate": .90, "mav": .07,
     "func": "4100", "cm": "U-011", "avg_line": 2_500, "l2": [
        L2("COT-01", "36-50-01-00", "Anticorrosive coatings", "Korrosionsschutz", .55,
           [("Epoxy primer 20 L", "can", 310.0), ("Zinc silicate primer 20 L", "can", 420.0)],
           ["grundierung", "primer", "epoxid", "epoxy"]),
        L2("COT-02", "36-50-02-00", "Antifouling", "Antifouling", .30,
           [("Antifouling coating 20 L", "can", 560.0)], ["antifouling"]),
        L2("COT-03", "36-50-03-00", "Surface preparation", "Oberflächenvorbereitung", .15,
           [("Blasting abrasive 25 kg", "bag", 19.0), ("Thinner 20 L", "can", 95.0)],
           ["strahlmittel", "abrasive", "verdünnung", "thinner"])]},
    {"id": "CAF", "code": "36-60-00-00", "en": "Castings & forgings", "de": "Guss- & Schmiedeteile", "type": "DIRECT",
     "share": .08, "plants": (.40, .45, .15), "lead": 70, "po_median": 60_000, "po_rate": .95, "mav": .035,
     "func": "4200", "cm": "U-011", "avg_line": 18_000, "l2": [
        L2("CAF-01", "36-60-01-00", "Steel castings", "Stahlguss", .50,
           [("Stern frame casting", "pc", 145_000.0), ("Rudder horn casting", "pc", 88_000.0)],
           ["guss", "casting"]),
        L2("CAF-02", "36-60-02-00", "Forgings", "Schmiedeteile", .35,
           [("Forged rudder stock", "pc", 52_000.0), ("Forged flange DN300", "pc", 1_450.0)],
           ["geschmiedet", "forged", "schmiede", "flansch"]),
        L2("CAF-03", "36-60-03-00", "Non-ferrous castings", "NE-Metallguss", .15,
           [("Bronze bearing bush", "pc", 3_100.0), ("Nickel-aluminium bronze casting", "pc", 24_000.0)],
           ["bronze"])]},
    {"id": "MRO", "code": "39-10-00-00", "en": "MRO", "de": "MRO (Instandhaltung, Reparatur & Betrieb)",
     "type": "INDIRECT", "share": .06, "plants": (.50, .30, .20), "lead": 6, "po_median": 4_500, "po_rate": .80,
     "mav": .13, "func": "4300", "cm": "U-013", "avg_line": 650, "l2": [
        L2("MRO-01", "39-10-01-00", "Tools & consumables", "Werkzeuge & Verbrauchsmaterial", .30,
           [("Welding wire G3Si1 15 kg", "spool", 48.0), ("Grinding disc 125 mm (box of 25)", "box", 39.0)],
           ["schweißdraht", "welding wire", "trennscheibe", "grinding"]),
        L2("MRO-02", "39-10-02-00", "Spare parts", "Ersatzteile", .35,
           [("Crane slewing bearing seal kit", "set", 2_400.0), ("Bearing 6316-2Z", "pc", 145.0)],
           ["lager", "bearing", "dichtung", "seal", "ersatzteil"]),
        L2("MRO-03", "39-10-03-00", "PPE & safety", "PSA & Arbeitssicherheit", .15,
           [("Welding helmet auto-darkening", "pc", 210.0), ("Safety harness", "pc", 160.0)],
           ["handschuh", "brille", "helm", "ppe", "schutz"]),
        L2("MRO-04", "39-10-04-00", "Facility services", "Facility-Services", .20,
           [("Crane inspection service", "job", 3_800.0)], ["kraninspektion", "facility"])]},
    {"id": "LOG", "code": "39-20-00-00", "en": "Logistics", "de": "Logistik", "type": "INDIRECT", "share": .07,
     "plants": (.45, .25, .30), "lead": 4, "po_median": 8_000, "po_rate": .84, "mav": .09, "func": "4400",
     "cm": "U-013", "avg_line": 1_800, "l2": [
        L2("LOG-01", "39-20-01-00", "Road freight", "Straßentransport", .55,
           [("FTL Kiel-Gdańsk", "trip", 1_650.0), ("Heavy-load transport with escort", "trip", 5_200.0)],
           ["fahrt", "ftl", "transport", "lkw"]),
        L2("LOG-02", "39-20-02-00", "Sea freight", "Seefracht", .30,
           [("Container 40' Baltic feeder", "box", 2_100.0)], ["container", "seefracht"]),
        L2("LOG-03", "39-20-03-00", "Warehousing", "Lagerung", .15,
           [("Warehouse storage (pallet-month)", "pallet", 14.0)], ["lager", "storage", "pallet"])]},
    {"id": "ITS", "code": "39-30-00-00", "en": "IT & services", "de": "IT & Dienstleistungen", "type": "INDIRECT",
     "share": .06, "plants": (.75, .15, .10), "lead": 18, "po_median": 22_000, "po_rate": .79, "mav": .11,
     "func": "6100", "cm": "U-013", "avg_line": 4_200, "l2": [
        L2("ITS-01", "39-30-01-00", "Software & licences", "Software & Lizenzen", .40,
           [("CAD licence (annual)", "licence", 7_400.0), ("ERP user subscription (annual)", "licence", 1_650.0)],
           ["lizenz", "licence", "software"]),
        L2("ITS-02", "39-30-02-00", "Hardware", "Hardware", .25,
           [("Engineering workstation", "pc", 3_900.0), ("Rugged tablet", "pc", 1_450.0)],
           ["laptop", "workstation", "tablet", "hardware"]),
        L2("ITS-03", "39-30-03-00", "IT services", "IT-Dienstleistungen", .35,
           [("Managed service desk (month)", "month", 18_500.0), ("Network support (day)", "day", 980.0)],
           ["support", "service desk", "netzwerk"])]},
    {"id": "ENG", "code": "39-40-00-00", "en": "Engineering services", "de": "Ingenieurdienstleistungen",
     "type": "INDIRECT", "share": .11, "plants": (.70, .20, .10), "lead": 28, "po_median": 40_000, "po_rate": .86,
     "mav": .08, "func": "5100", "cm": "U-005", "avg_line": 9_500, "l2": [
        L2("ENG-01", "39-40-01-00", "Ship design", "Schiffsentwurf", .45,
           [("Basic design package", "pkg", 185_000.0), ("Design engineer (day)", "day", 920.0)],
           ["design", "entwurf", "engineer"]),
        L2("ENG-02", "39-40-02-00", "Calculation & class approval support", "Berechnung & Klassenzulassung", .25,
           [("FEM strength analysis", "pkg", 36_000.0), ("Class approval documentation", "pkg", 21_000.0)],
           ["fem", "berechnung", "class approval"]),
        L2("ENG-03", "39-40-03-00", "Testing & inspection", "Prüfung & Inspektion", .30,
           [("NDT inspection (day)", "day", 1_350.0), ("Sea trial support", "job", 28_000.0)],
           ["prüfung", "ultraschall", "ndt", "inspection"])]},
]
CAT = {c["id"]: c for c in CATS}
L2MAP = {l2["id"]: (c["id"], l2) for c in CATS for l2 in c["l2"]}
SERVICE_CATS = {"LOG", "ITS", "ENG"}

# Free-text PO lines without material group -> DQ-PO-001 + AI classification suggestions.
UNCLASSIFIED_TEXTS = [
    ("STL-01", "Blech 15mm AH36 Zuschnitt lt. Zeichnung"), ("STL-03", "Rohr DN100 nahtlos Ersatz"),
    ("PRP-04", "Kupplung elastisch Ersatzteil"), ("HYD-02", "Hyd.-Zylinder Reparatur Ruderanlage"),
    ("HYD-04", "Schlauchleitungen diverse"), ("ELA-02", "Kabel Restmengen Deck 3"),
    ("ELA-03", "SPS Baugruppe Tausch"), ("COT-01", "Grundierung Epoxid Nachlieferung"),
    ("CAF-02", "Flansch geschmiedet DN250"), ("MRO-01", "Schweißdraht + Trennscheiben"),
    ("MRO-03", "Schutzhandschuhe & Schutzbrillen"), ("LOG-01", "Sonderfahrt Rostock-Kiel"),
    ("ITS-02", "Laptop Ersatz Konstruktion"), ("ENG-03", "Ultraschallprüfung Schweißnähte"),
    ("MRO-02", "Lager + Dichtungen Kran 2"), ("ITS-03", "Support Netzwerk Halle 4"),
]

# (name, country, city, category). Order inside a category = spend rank. All names invented.
SUPPLIERS_DEF = [
    ("Brinewald Stahlhandel GmbH", "DE", "Duisburg", "STL"), ("Seagrift Steel AB", "SE", "Luleå", "STL"),
    ("Kowalwave Stal Sp. z o.o.", "PL", "Katowice", "STL"), ("Tidewrought Plates GmbH", "DE", "Salzgitter", "STL"),
    ("Ruukvale Teräs Oy", "FI", "Raahe", "STL"), ("IJzerduin Metals B.V.", "NL", "IJmuiden", "STL"),
    ("Gullhaven Propulsion AS", "NO", "Ålesund", "PRP"), ("Wellenquell Antriebe GmbH", "DE", "Augsburg", "PRP"),
    ("Skjoldfoss Thrusters AS", "NO", "Bergen", "PRP"), ("Propellio Marina S.r.l.", "IT", "Genova", "PRP"),
    ("Fyrvik Shaftline AB", "SE", "Göteborg", "PRP"), ("Bladeholm Propeller ApS", "DK", "Frederikshavn", "PRP"),
    ("Ankerfeld Hydraulik GmbH", "DE", "Lohr am Main", "HYD"), ("Pumpula Hydraulics Oy", "FI", "Tampere", "HYD"),
    ("Hydrovik Sp. z o.o.", "PL", "Wrocław", "HYD"), ("Druckwerk Nordmole GmbH", "DE", "Hamburg", "HYD"),
    ("Sylinderfjord AS", "NO", "Stavanger", "HYD"), ("Ventilhus Kattegat ApS", "DK", "Odense", "HYD"),
    ("Nebelhorn Elektrotechnik GmbH", "DE", "Nürnberg", "ELA"), ("Voltaholm Automation AB", "SE", "Västerås", "ELA"),
    ("Kabelwerk Möwenbucht GmbH", "DE", "Bremen", "ELA"), ("Iskraport Elektro Sp. z o.o.", "PL", "Gdynia", "ELA"),
    ("Lumivirta Systems Oy", "FI", "Vaasa", "ELA"), ("Schaltbrise Controls GmbH", "DE", "Erlangen", "ELA"),
    ("Saltguard Coatings ApS", "DK", "Kongens Lyngby", "COT"), ("Farbenmeer Beschichtungen GmbH", "DE", "Hamburg", "COT"),
    ("Lakkvik Marine Paints AS", "NO", "Sandefjord", "COT"), ("Powłokan Sp. z o.o.", "PL", "Szczecin", "COT"),
    ("Rustbane Protect B.V.", "NL", "Rotterdam", "COT"), ("Patinara Vernici S.r.l.", "IT", "Trieste", "COT"),
    ("Gießerei Krähenfels GmbH", "DE", "Chemnitz", "CAF"), ("Smidesholm Gjuteri AB", "SE", "Sandviken", "CAF"),
    ("Odlewnia Bursztynowa Sp. z o.o.", "PL", "Elbląg", "CAF"), ("Hünenstein Schmiede GmbH", "DE", "Siegen", "CAF"),
    ("Valukoski Foundry Oy", "FI", "Karkkila", "CAF"), ("Kuźniawal Sp. z o.o.", "PL", "Stalowa Wola", "CAF"),
    ("Werkzeugkiste Nordwind GmbH", "DE", "Lübeck", "MRO"), ("Spareloft Industrial ApS", "DK", "Aarhus", "MRO"),
    ("Narzędziownia Bałtycka Sp. z o.o.", "PL", "Gdańsk", "MRO"), ("Reservedel Havbris AS", "NO", "Haugesund", "MRO"),
    ("Instandwerk Ostseeblick GmbH", "DE", "Rostock", "MRO"), ("Underhåll Norrsken AB", "SE", "Malmö", "MRO"),
    ("Kranichsand Spedition GmbH", "DE", "Bremerhaven", "LOG"), ("Havnefrakt Logistikk AS", "NO", "Oslo", "LOG"),
    ("Ładunek Ekspres Sp. z o.o.", "PL", "Poznań", "LOG"), ("Kaijalog Oy", "FI", "Kotka", "LOG"),
    ("Schwerlast Seemöwe GmbH", "DE", "Kiel", "LOG"), ("Vrachtvlieg Logistics B.V.", "NL", "Venlo", "LOG"),
    ("Bytewerft Solutions GmbH", "DE", "Berlin", "ITS"), ("Kodkajen AB", "SE", "Stockholm", "ITS"),
    ("Datahavn ApS", "DK", "København", "ITS"), ("Cyfrodok Sp. z o.o.", "PL", "Kraków", "ITS"),
    ("Wolkenleuchte IT-Services GmbH", "DE", "München", "ITS"), ("Pilvisatama Oy", "FI", "Espoo", "ITS"),
    ("Konstruktionsbüro Leuchtturm GmbH", "DE", "Kiel", "ENG"), ("Rumpfwerk Engineering GmbH", "DE", "Hamburg", "ENG"),
    ("Skrogteknikk AS", "NO", "Trondheim", "ENG"), ("Kadłub Projekt Sp. z o.o.", "PL", "Gdańsk", "ENG"),
    ("Scheepsontwerp Duinkerk B.V.", "NL", "Delft", "ENG"), ("Calcolo Navale Brezza S.r.l.", "IT", "Trieste", "ENG"),
]
# Scenario flags by supplier index (0-based). They create the stories the demo needs.
PHASE_OUT = {5, 46}
BLOCKED = {34: date(2026, 7, 14)}
ONBOARDING = {53: date(2026, 9, 15), 59: date(2026, 10, 20)}
HIGH_RISK = {34, 9, 32, 16, 44}
MISSING_VAT = {39, 45, 57, 47}
VAT_PREFIX_MISMATCH = {50: "SE"}
BANK_COUNTRY_MISMATCH = {35: "DE", 43: "SE"}
ESG_MISSING = {41, 51, 58}
ESG_STALE = {2, 29}
LOW_OTD = {8: .72, 32: .70, 14: .76, 44: .74}
RANK_W = [0.34, 0.24, 0.16, 0.12, 0.08, 0.06]
TAIL_SHARE = 0.15
TAIL_SUPPLIER_COUNT = 1_140  # aggregated long-tail vendors not listed individually


def mask_iban(cc: str, tail4: str) -> str:
    """Masked placeholder in the docs/security/data-classification.md style (country + last 4 visible).

    Check digits are masked too (stricter than the policy example) because no real account exists behind
    the placeholder; the result can never be a syntactically valid IBAN.
    """
    raw = cc + "•" * (IBAN_LEN[cc] - 6) + tail4
    return " ".join(raw[i:i + 4] for i in range(0, len(raw), 4))


def legal_form(name: str) -> str:
    for lf in ("Sp. z o.o.", "S.r.l.", "B.V.", "GmbH", "ApS", "AB", "AS", "Oy"):
        if name.endswith(lf):
            return lf
    return "other"


# ============================================================================= generator
class Builder:
    def __init__(self) -> None:
        self.cube_cells: dict[tuple[int, str, str], float] = {}
        self.cat_total: dict[tuple[int, str], float] = {}
        self.sup: list[dict[str, Any]] = []
        self.share: dict[int, dict[int, float]] = {}
        self.contracts: list[dict[str, Any]] = []
        self.pos: list[dict[str, Any]] = []
        self.prs: list[dict[str, Any]] = []
        self.invoices: list[dict[str, Any]] = []
        self.cube: list[dict[str, Any]] = []
        self.dq: dict[str, Any] = {}
        self.runs: dict[str, Any] = {}
        self.ai: list[dict[str, Any]] = []
        self.kpis: dict[str, Any] = {}
        self.log: list[str] = []

    # ------------------------------------------------------------------ spend cube (amounts)
    def build_cube_spend(self) -> None:
        rng = R("cube")
        for mi, ym in enumerate(MONTHS):
            base = ANNUAL_SPEND[ym[0]] / 12 * SEASON[ym[1]]
            for c in CATS:
                cf = c["share"] * ((1.04 - 0.004 * mi) if c["id"] == "STL" else 1.0)
                for pi, pid in enumerate(PLANT_IDS):
                    v = base * cf * c["plants"][pi] * rng.uniform(0.9, 1.1)
                    if (c["id"], pid, mkey(ym)) == SPIKE[:3]:
                        v *= SPIKE[3]
                    self.cube_cells[(mi, c["id"], pid)] = v
                self.cat_total[(mi, c["id"])] = sum(self.cube_cells[(mi, c["id"], p)] for p in PLANT_IDS)

    # ------------------------------------------------------------------ suppliers (base)
    def active_month(self, si: int, mi: int) -> bool:
        ym = MONTHS[mi]
        onb = ONBOARDING.get(si)
        blk = BLOCKED.get(si)
        if onb and month_first(ym) < date(onb.year, onb.month, 1):
            return False
        if blk and month_first(ym) > blk:
            return False
        return True

    def sup_month_spend(self, si: int, mi: int) -> float:
        if not self.active_month(si, mi):
            return 0.0
        y = max(2025, MONTHS[mi][0])
        return self.cat_total[(mi, self.sup[si]["primary_category_l1"])] * self.share[si][y]

    def build_suppliers(self) -> None:
        rng = R("suppliers")
        by_cat: dict[str, list[int]] = {}
        for si, (name, cc, city, cat) in enumerate(SUPPLIERS_DEF):
            by_cat.setdefault(cat, []).append(si)
        for si, (name, cc, city, cat) in enumerate(SUPPLIERS_DEF):
            rank = by_cat[cat].index(si)
            ctype = CAT[cat]["type"]
            vat_cc = VAT_PREFIX_MISMATCH.get(si, cc)
            vat_raw = f"{vat_cc}{rng.randint(100000000, 999999999)}" + ("MVA" if vat_cc == "NO" else "")
            bank_cc = BANK_COUNTRY_MISMATCH.get(si, cc)
            iban_tail = f"{rng.randint(0, 9999):04d}"
            iban_seed = f"{bank_cc}-{si}-{rng.random()}"
            if si in MISSING_VAT:
                vat_masked, vat_hash = None, None
            else:
                tail = vat_raw[-7:-3] + "MVA" if vat_raw.endswith("MVA") else vat_raw[-4:]
                vat_masked, vat_hash = f"{vat_cc}*****{tail}", short_hash(vat_raw)
            terms = rng.choices([("NET30", 30), ("NET45", 45), ("NET60", 60), ("2/14 NET30", 30)],
                                [.3, .25, .3, .15])[0]
            if si in BLOCKED:
                status = "BLOCKED"
            elif si in ONBOARDING:
                status = "ONBOARDING"
            elif si in PHASE_OUT:
                status = "PHASE_OUT"
            else:
                status = "ACTIVE"
            if status == "BLOCKED":
                preferred = "NONE"
            elif rank <= 1:
                preferred = "STRATEGIC" if ctype == "DIRECT" else "PREFERRED"
            elif rank <= 3:
                preferred = "PREFERRED"
            else:
                preferred = "APPROVED"
            if ctype == "DIRECT":
                kraljic = "STRATEGIC" if rank <= 1 else ("BOTTLENECK" if cat in ("PRP", "CAF") else "LEVERAGE")
            else:
                kraljic = "LEVERAGE" if rank <= 1 else "NON_CRITICAL"
            geo = {"DE": 10, "NL": 10, "DK": 10, "SE": 12, "NO": 14, "FI": 12, "IT": 22, "PL": 20}[cc]
            if si in HIGH_RISK:
                fin, sup_r, comp = rng.randint(80, 95), rng.randint(78, 92), rng.randint(30, 55)
                if si in BLOCKED:
                    comp = 92
            else:
                fin = rng.randint(10, 55)
                sup_r = rng.randint(30, 70) if cat in ("PRP", "CAF") else rng.randint(10, 45)
                comp = rng.randint(5, 35)
            score = round(.35 * fin + .2 * geo + .3 * sup_r + .15 * comp)
            level = "HIGH" if score >= 60 else ("MEDIUM" if score >= 35 else "LOW")
            if si in ESG_MISSING:
                esg = None
                esg_on = None
            else:
                esg = rng.randint(38, 88)
                months_ago = rng.randint(26, 32) if si in ESG_STALE else rng.randint(1, 20)
                esg_on = add_months(AS_OF, -months_ago)
            if si in ONBOARDING:
                onboarded = ONBOARDING[si]
            else:
                onboarded = date(rng.randint(2006, 2023), rng.randint(1, 12), rng.randint(1, 28))
            self.sup.append({
                "id": f"SUP-{si + 1:04d}",
                "sap_vendor_id": f"{100001 + si:010d}",
                "name": name,
                "legal_form": legal_form(name),
                "country": cc,
                "city": city,
                "currency": COUNTRY_CCY.get(cc, "EUR"),
                "primary_category_l1": cat,
                "categories_l2": [l2["id"] for l2 in CAT[cat]["l2"]],
                "status": status,
                "status_since": iso(BLOCKED.get(si) or ONBOARDING.get(si)),
                "preferred_level": preferred,
                "kraljic_segment": kraljic,
                "category_rank": rank + 1,
                "vat_id_masked": vat_masked,
                "vat_id_hash": vat_hash,
                "bank_country": bank_cc,
                "iban_masked": mask_iban(bank_cc, iban_tail),
                "iban_hash": short_hash(iban_seed),
                "payment_terms_code": terms[0],
                "payment_terms_days": terms[1],
                "risk_score": score,
                "risk_level": level,
                "risk_drivers": {"financial": fin, "geopolitical": geo, "supply_dependency": sup_r,
                                 "compliance": comp},
                "risk_assessed_on": iso(add_months(AS_OF, -rng.randint(0, 5))),
                "esg_score": esg,
                "esg_rating": None if esg is None else ("A" if esg >= 80 else "B" if esg >= 65 else "C" if esg >= 50 else "D" if esg >= 35 else "E"),
                "esg_assessed_on": iso(esg_on),
                "certifications": (["ISO 9001", "ISO 14001"] + (["ISO 45001"] if rng.random() < .5 else []))
                if ctype == "DIRECT" else (["ISO 9001"] if rng.random() < .7 else []) + (["ISO 27001"] if cat == "ITS" else []),
                "class_society_approval": ctype == "DIRECT" and cat != "COT" or None,
                "onboarded_on": iso(onboarded),
                "fictional": True,
                "_otd_p": LOW_OTD.get(si, rng.uniform(.86, .975)),
                "_ppm_median": rng.lognormvariate(math.log(260), .75),
            })
        # spend shares per year
        for cat, idxs in by_cat.items():
            for y in (2025, 2026):
                w = [RANK_W[k] * rng.uniform(.85, 1.15) for k in range(len(idxs))]
                for k, si in enumerate(idxs):
                    if si in ONBOARDING:
                        w[k] = 0.0 if y == 2025 else 0.03
                    if si in PHASE_OUT and y == 2026:
                        w[k] *= 0.5
                tot = sum(w)
                for k, si in enumerate(idxs):
                    self.share.setdefault(si, {})[y] = w[k] / tot * (1 - TAIL_SHARE)

    # ------------------------------------------------------------------ contracts
    def build_contracts(self) -> None:
        rng = R("contracts")
        by_cat: dict[str, list[int]] = {}
        for si, d in enumerate(SUPPLIERS_DEF):
            by_cat.setdefault(d[3], []).append(si)
        expiring = {("STL", 1): date(2026, 12, 31), ("HYD", 0): date(2027, 1, 31), ("ELA", 2): date(2027, 2, 15),
                    ("LOG", 0): date(2026, 12, 15), ("ITS", 1): date(2027, 2, 28)}
        expired = {("MRO", 0): date(2026, 9, 30), ("COT", 1): date(2026, 8, 31)}
        negotiation = {("MRO", 3): 0, ("COT", 3): 1}  # slot -> rank of supplier the new contract is for
        no_owner = {("PRP", 3), ("ENG", 2)}
        seq: dict[int, int] = {}
        for c in CATS:
            for rank in range(4):
                key = (c["id"], rank)
                si = by_cat[c["id"]][negotiation.get(key, rank)]
                s = self.sup[si]
                fy25 = sum(self.sup_month_spend(si, mi) for mi in range(1, 13))
                annual = fy25 * rng.uniform(.80, .95)
                if key in negotiation:
                    status, start, end = "IN_NEGOTIATION", date(2027, 1, 1), date(2029, 12, 31)
                elif key in expired:
                    end = expired[key]
                    start, status = add_months(end, -36) + timedelta(days=1), "EXPIRED"
                elif key in expiring:
                    end = expiring[key]
                    start, status = add_months(end, -rng.choice([24, 36])) + timedelta(days=1), "EXPIRING"
                else:
                    start = date(rng.randint(2023, 2026), rng.randint(1, 12), 1)
                    if start > date(2026, 6, 1):
                        start = date(2026, 6, 1)
                    end = add_months(start, rng.choice([24, 36, 48])) - timedelta(days=1)
                    while end <= date(2027, 3, 1):
                        end = add_months(end, 12)
                    status = "ACTIVE"
                start = date(start.year, start.month, 1)
                yr = start.year
                seq[yr] = seq.get(yr, 0) + 1
                sav_pct = round(rng.uniform(1.5, 6.5), 1)
                ctype = {"DIRECT": "FRAMEWORK_AGREEMENT"}.get(c["type"], "SERVICE_AGREEMENT")
                if c["id"] == "LOG":
                    ctype = "FREIGHT_RATE_AGREEMENT"
                if c["id"] == "ITS":
                    ctype = "LICENCE_AND_SERVICE_AGREEMENT"
                years = max(1, round((end - start).days / 365))
                self.contracts.append({
                    "id": f"CTR-{yr}-{seq[yr]:03d}",
                    "sap_outline_agreement": f"46000{len(self.contracts) + 101:05d}",
                    "title_en": f"{c['en']} - {ctype.replace('_', ' ').lower()} {start.year}-{end.year}",
                    "supplier_id": s["id"],
                    "supplier_name": s["name"],
                    "category_l1": c["id"],
                    "categories_l2": [l2["id"] for l2 in c["l2"]][:rng.randint(2, len(c["l2"]))],
                    "contract_type": ctype,
                    "status": status,
                    "start_date": iso(start),
                    "end_date": iso(end),
                    "days_to_expiry": (end - AS_OF).days,
                    "notice_period_days": rng.choice([90, 90, 180]),
                    "auto_renewal": rng.random() < .3,
                    "currency": s["currency"],
                    "annual_value_eur": round(annual),
                    "total_value_eur": round(annual * years),
                    "price_adjustment": "STEEL_INDEX_QUARTERLY" if c["id"] in ("STL", "CAF") else rng.choice(["FIXED", "CPI_ANNUAL"]),
                    "payment_terms_code": s["payment_terms_code"],
                    "negotiated_savings_pct": sav_pct,
                    "negotiated_savings_annual_eur": round(annual * sav_pct / 100),
                    "owner_user_id": None if key in no_owner else c["cm"],
                    "_si": si,
                    "_r": rng.uniform(.6, .95),
                })

    def contract_active(self, ctr: dict, d1: date, d2: date) -> bool:
        if ctr["status"] == "IN_NEGOTIATION":
            return False
        return pdate(ctr["start_date"]) <= d2 and pdate(ctr["end_date"]) >= d1

    # ------------------------------------------------------------------ full cube fields
    def build_cube(self) -> None:
        rng = R("cube-fields")
        ctr_by_sup: dict[int, list[dict]] = {}
        for ctr in self.contracts:
            ctr_by_sup.setdefault(ctr["_si"], []).append(ctr)
        sup_by_cat: dict[str, list[int]] = {}
        for si, d in enumerate(SUPPLIERS_DEF):
            sup_by_cat.setdefault(d[3], []).append(si)
        realised_by_ctr: dict[str, float] = {}
        for mi, ym in enumerate(MONTHS):
            m1, m2 = month_first(ym), month_last(ym)
            for c in CATS:
                ct = self.cat_total[(mi, c["id"])]
                contract_eur = preferred_eur = realised = negotiated = 0.0
                for si in sup_by_cat[c["id"]]:
                    ss = self.sup_month_spend(si, mi)
                    act = [k for k in ctr_by_sup.get(si, []) if self.contract_active(k, m1, m2)]
                    if act:
                        contract_eur += ss * .95
                        for k in act:
                            r = k["negotiated_savings_pct"] / 100 * k["_r"] * ss * .95
                            realised += r
                            negotiated += k["negotiated_savings_annual_eur"] / 12
                            realised_by_ctr[k["id"]] = realised_by_ctr.get(k["id"], 0.0) + (r if m1 >= YTD_START else 0.0)
                    elif self.sup[si]["preferred_level"] in ("STRATEGIC", "PREFERRED"):
                        preferred_eur += ss
                contract_frac = contract_eur / ct
                managed_frac = min(.98, contract_frac + preferred_eur / ct + TAIL_SHARE * .3)
                po_rate = min(.99, c["po_rate"] + .0012 * mi) * rng.uniform(.99, 1.01)
                mav_rate = c["mav"] * (1 - .012 * mi) * rng.uniform(.85, 1.15)
                l2w = [l2["share"] * rng.uniform(.85, 1.15) for l2 in c["l2"]]
                for pid in PLANT_IDS:
                    v = self.cube_cells[(mi, c["id"], pid)]
                    f = v / ct
                    po_spend = min(v, v * po_rate)
                    contract_spend = v * contract_frac
                    mav = min(v * mav_rate, v - contract_spend)
                    self.cube.append({
                        "month": mkey(ym),
                        "fiscal_year": ym[0],
                        "plant_id": pid,
                        "category_l1": c["id"],
                        "spend_eur": money(v),
                        "po_spend_eur": money(po_spend),
                        "non_po_spend_eur": money(v - po_spend),
                        "contract_spend_eur": money(contract_spend),
                        "managed_spend_eur": money(v * managed_frac),
                        "maverick_spend_eur": money(mav),
                        "savings_negotiated_prorata_eur": money(negotiated * f),
                        "savings_realised_eur": money(realised * f),
                        "invoice_line_count": max(1, round(v / c["avg_line"])),
                        "by_l2": {l2["id"]: money(v * w / sum(l2w)) for l2, w in zip(c["l2"], l2w)},
                    })
        for k in self.contracts:
            si = k["_si"]
            st, en = pdate(k["start_date"]), min(pdate(k["end_date"]), AS_OF)
            consumed = 0.0
            if k["status"] != "IN_NEGOTIATION":
                for mi, ym in enumerate(MONTHS):
                    if st <= month_last(ym) and en >= month_first(ym):
                        consumed += self.sup_month_spend(si, mi) * .95
                if st < month_first(MONTHS[0]):
                    pre_months = (MONTHS[0][0] - st.year) * 12 + MONTHS[0][1] - st.month
                    consumed += k["annual_value_eur"] / 12 * pre_months
            k["consumed_eur"] = round(consumed)
            k["consumption_pct"] = pct(consumed, k["total_value_eur"])
            k["realised_savings_fy2026_ytd_eur"] = round(realised_by_ctr.get(k["id"], 0.0))
        for si, s in enumerate(self.sup):
            s["contract_ids"] = [k["id"] for k in self.contracts if k["_si"] == si]
            s["has_active_contract"] = any(k["status"] in ("ACTIVE", "EXPIRING") for k in self.contracts if k["_si"] == si)

    # ------------------------------------------------------------------ purchase orders
    def pick_supplier(self, rng: random.Random, cat: str, d: date) -> int:
        mi = midx(d)
        idxs = [si for si, x in enumerate(SUPPLIERS_DEF) if x[3] == cat]
        w = []
        for si in idxs:
            ok = self.active_month(si, mi)
            if si in BLOCKED and d >= BLOCKED[si]:
                ok = False
            if si in ONBOARDING and d < ONBOARDING[si]:
                ok = False
            w.append(self.share[si][max(2025, d.year)] if ok else 0.0)
        return rng.choices(idxs, w)[0]

    def make_lines(self, rng: random.Random, cat: str, target_eur: float, created: date, ccy: str) -> list[dict]:
        c = CAT[cat]
        n = rng.choices([1, 2, 3, 4, 5], [35, 25, 18, 12, 10])[0]
        ws = [rng.random() + .2 for _ in range(n)]
        lead = max(1, round(c["lead"] * rng.uniform(.7, 1.3)))
        lines = []
        steel_f = (1.04 - 0.004 * midx(created)) if cat in ("STL",) else 1.0
        for i in range(n):
            l2 = rng.choices(c["l2"], [x["share"] for x in c["l2"]])[0]
            text, uom, price = rng.choice(l2["items"])
            unit_eur = price * steel_f * rng.uniform(.92, 1.08)
            amount = target_eur * ws[i] / sum(ws)
            qty: float = amount / unit_eur
            qty = max(0.5, round(qty, 1)) if uom == "t" else max(1, round(qty))
            unit_doc = round(unit_eur / FX[ccy][0], 2)
            net_doc = money(qty * unit_doc)
            lines.append({
                "line_no": (i + 1) * 10,
                "item_text": text,
                "material_group": l2["id"],
                "classification_status": "CLASSIFIED_MASTER_DATA",
                "quantity": qty,
                "uom": uom,
                "unit_price": unit_doc,
                "net_amount": net_doc,
                "net_amount_eur": money(net_doc * FX[ccy][0]),
                "requested_delivery_date": iso(created + timedelta(days=lead + rng.randint(0, 6))),
                "delivered_quantity": 0,
                "delivery_date": None,
                "on_time": None,
            })
        return lines

    def build_pos(self) -> None:
        rng = R("po")
        month_w = [sum(self.cat_total[(mi, c["id"])] for c in CATS) for mi in range(24)]
        dates = []
        for _ in range(597):
            mi = rng.choices(range(24), month_w)[0]
            ym = MONTHS[mi]
            dates.append(date(ym[0], ym[1], rng.randint(1, month_last(ym).day)))
        dates.sort()
        raw = []
        for d in dates:
            cat = rng.choices([c["id"] for c in CATS], [c["share"] for c in CATS])[0]
            pid = rng.choices(PLANT_IDS, CAT[cat]["plants"])[0]
            si = self.pick_supplier(rng, cat, d)
            target = min(rng.lognormvariate(math.log(CAT[cat]["po_median"]), .95), CAT[cat]["po_median"] * 25)
            raw.append({"d": d, "cat": cat, "pid": pid, "si": si, "target": target, "split": False})
        # injected split-order pattern (same supplier, same day, each just below the procurement-manager threshold)
        split_si = [i for i, x in enumerate(SUPPLIERS_DEF) if x[0].startswith("Spareloft")][0]
        for unit in (2385.00, 2440.00, 2297.50):
            raw.append({"d": date(2026, 10, 14), "cat": "MRO", "pid": "PL-KIE", "si": split_si, "target": unit,
                        "split": True})
        raw.sort(key=lambda x: (x["d"], x["split"]))
        for n, x in enumerate(raw):
            s = self.sup[x["si"]]
            ccy = s["currency"]
            if x["split"]:
                lines = self.make_lines(random.Random(1), "MRO", 2400, x["d"], ccy)[:1]
                ln = lines[0]
                ln.update({"item_text": "Crane slewing bearing seal kit", "material_group": "MRO-02",
                           "quantity": 10, "uom": "set", "unit_price": x["target"],
                           "net_amount": money(10 * x["target"]), "net_amount_eur": money(10 * x["target"]),
                           "requested_delivery_date": iso(x["d"] + timedelta(days=7))})
            else:
                lines = self.make_lines(rng, x["cat"], x["target"], x["d"], ccy)
            age = (AS_OF - x["d"]).days
            ctr = None
            for k in self.contracts:
                if k["supplier_id"] == s["id"] and self.contract_active(k, x["d"], x["d"]):
                    ctr = k["id"]
            cat_has_contract = any(k["category_l1"] == x["cat"] and self.contract_active(k, x["d"], x["d"])
                                   for k in self.contracts)
            self.pos.append({
                "po_number": f"45000{18231 + n:05d}",
                "sap_doc_type": "NB",
                "created_date": iso(x["d"]),
                "created_by": PLANT_BUYER[x["pid"]],
                "supplier_id": s["id"],
                "supplier_name": s["name"],
                "plant_id": x["pid"],
                "cost_centre_id": f"{PLANT_CODE[x['pid']]}-{CAT[x['cat']]['func']}",
                "category_l1": x["cat"],
                "currency": ccy,
                "fx_rate_to_eur": FX[ccy][0],
                "net_amount": 0.0,
                "net_amount_eur": 0.0,
                "status": "",
                "approval_status": "APPROVED",
                "requisition_id": None,
                "contract_id": ctr,
                "off_contract": ctr is None and cat_has_contract,
                "retroactive": False,
                "split_order_suspect": False,
                "is_overdue": False,
                "payment_terms_days": s["payment_terms_days"],
                "incoterm": rng.choice(["DAP", "FCA", "DDP"]) if x["cat"] not in SERVICE_CATS else None,
                "requested_delivery_date": None,
                "line_count": len(lines),
                "lines": lines,
                "_age": age,
                "_si": x["si"],
                "_split": x["split"],
            })
        # injected: retroactive POs (invoice/service before PO) on single-line indirect POs
        cands = [p for p in self.pos if p["category_l1"] in ("LOG", "ITS", "ENG", "MRO") and p["line_count"] == 1
                 and 60 < p["_age"] < 600 and not p["_split"]]
        for p in rng.sample(cands, 8):
            p["retroactive"] = True
            d = pdate(p["created_date"]) - timedelta(days=rng.randint(4, 15))
            p["lines"][0]["requested_delivery_date"] = iso(d)
        # injected: unknown cost centre
        cands = [p for p in self.pos if p["plant_id"] == "PL-KIE" and p["category_l1"] == "ITS" and p["_age"] > 30
                 and not p["retroactive"]]
        for p in cands[-2:]:
            p["cost_centre_id"] = "KIE-4900"
        # statuses and deliveries
        for p in self.pos:
            age, created = p["_age"], pdate(p["created_date"])
            otd_p = self.sup[p["_si"]]["_otd_p"]
            if age <= 3:
                p["status"] = rng.choices(["DRAFT", "PENDING_APPROVAL", "RELEASED"], [25, 45, 30])[0]
            elif age <= 10 and not p["retroactive"]:
                p["status"] = rng.choices(["PENDING_APPROVAL", "RELEASED", "SENT", "CONFIRMED"], [15, 15, 30, 40])[0]
            elif rng.random() < .025 and not p["retroactive"] and not p["_split"]:
                p["status"] = "CANCELLED"
            else:
                p["status"] = "CONFIRMED"
            if p["status"] == "CONFIRMED":
                delivered = 0
                for ln in p["lines"]:
                    req = pdate(ln["requested_delivery_date"])
                    if p["retroactive"]:
                        act = req
                    elif rng.random() < otd_p:
                        act = req + timedelta(days=rng.randint(-6, OTD_GRACE_DAYS))
                    else:
                        act = req + timedelta(days=rng.randint(OTD_GRACE_DAYS + 1, 35))
                    if not p["retroactive"] and act < created:
                        act = created + timedelta(days=1)
                    if act <= AS_OF:
                        ln["delivery_date"] = iso(act)
                        ln["delivered_quantity"] = ln["quantity"]
                        ln["on_time"] = act <= req + timedelta(days=OTD_CONFIRMED_PROXY_DAYS) + timedelta(days=OTD_TOLERANCE_DAYS)
                        delivered += 1
                if delivered == len(p["lines"]):
                    p["status"] = "RECEIVED"
                elif delivered:
                    p["status"] = "PARTIALLY_RECEIVED"
            p["approval_status"] = {"DRAFT": "NOT_SUBMITTED", "PENDING_APPROVAL": "PENDING"}.get(p["status"], "APPROVED")
            p["net_amount"] = money(sum(ln["net_amount"] for ln in p["lines"]))
            p["net_amount_eur"] = money(sum(ln["net_amount_eur"] for ln in p["lines"]))
            p["requested_delivery_date"] = min(ln["requested_delivery_date"] for ln in p["lines"])
            p["is_overdue"] = p["status"] in ("SENT", "CONFIRMED", "PARTIALLY_RECEIVED") and any(
                ln["delivery_date"] is None and pdate(ln["requested_delivery_date"]) < AS_OF for ln in p["lines"])
        # split-order detection flag (computed, not injected): same supplier+day, each < threshold, sum > threshold
        groups: dict[tuple[str, str], list[dict]] = {}
        for p in self.pos:
            if p["status"] != "CANCELLED" and p["net_amount_eur"] < SPLIT_THRESHOLD_EUR:
                groups.setdefault((p["supplier_id"], p["created_date"]), []).append(p)
        for g in groups.values():
            if len(g) >= 2 and sum(p["net_amount_eur"] for p in g) > SPLIT_THRESHOLD_EUR:
                for p in g:
                    p["split_order_suspect"] = True
        # free-text unclassified lines
        used: set[str] = set()
        for l2id, text in UNCLASSIFIED_TEXTS:
            for p in reversed(self.pos):
                if p["po_number"] in used or p["status"] == "CANCELLED" or p["_age"] > 270 or p["_split"]:
                    continue
                hit = [ln for ln in p["lines"] if ln["material_group"] == l2id]
                if hit:
                    hit[0]["item_text"] = text
                    hit[0]["material_group"] = None
                    hit[0]["classification_status"] = "UNCLASSIFIED"
                    hit[0]["_true_l2"] = l2id
                    used.add(p["po_number"])
                    break
            else:
                self.log.append(f"WARN: no PO line found for unclassified text {l2id}")

    # ------------------------------------------------------------------ requisitions
    def approval_chain(self, amount: float, plant: str, cat: str) -> list[tuple[int, str, str]]:
        chain = []
        for lvl, (bound, role) in enumerate(APPROVAL_LEVELS, start=1):
            if amount > bound or lvl == 1:
                approver = {"COST_CENTRE_MANAGER": PLANT_MANAGER[plant], "CATEGORY_MANAGER": CAT[cat]["cm"]}.get(
                    role, ROLE_APPROVER.get(role, ""))
                chain.append((lvl, role, approver))
        return chain

    def build_prs(self) -> None:
        rng = R("pr")
        eligible = [p for p in self.pos if 1 <= p["_age"] <= 170 and p["status"] not in ("CANCELLED", "DRAFT")
                    and not p["retroactive"] and not p["_split"]]
        chosen = rng.sample(eligible, min(62, len(eligible)))
        chosen.sort(key=lambda p: p["po_number"])
        prs: list[dict] = []
        for p in chosen:
            amount = round(p["net_amount_eur"] * rng.uniform(.93, 1.06), -1)
            chain = self.approval_chain(amount, p["plant_id"], p["category_l1"])
            sourcing = rng.randint(1, 5) if amount <= SPLIT_THRESHOLD_EUR else rng.randint(4, 15)
            step_days = [rng.randint(0, 2) for _ in chain]
            po_created = pdate(p["created_date"])
            submitted = po_created - timedelta(days=sourcing + sum(step_days))
            steps, t = [], submitted
            for (lvl, role, appr), sd in zip(chain, step_days):
                t = t + timedelta(days=sd)
                steps.append({"level": lvl, "role": role, "approver_id": appr, "status": "APPROVED",
                              "decided_on": iso(t), "comment": None})
            prs.append(self._pr(rng, p["plant_id"], p["category_l1"], p["lines"], amount, submitted,
                                "CONVERTED_TO_PO", steps, p["po_number"], p["supplier_id"]))
            p["requisition_id"] = "?"  # filled after numbering
            prs[-1]["_po"] = p
        plan = [("APPROVED", 12, 2, 15), ("PENDING_APPROVAL", 28, 0, 20), ("REJECTED", 8, 5, 160),
                ("DRAFT", 6, 0, 10), ("CANCELLED", 4, 10, 150)]
        forced_high = 2
        forced_cat = 3
        for status, count, lo, hi in plan:
            for _ in range(count):
                cat = rng.choices([c["id"] for c in CATS], [c["share"] for c in CATS])[0]
                pid = rng.choices(PLANT_IDS, CAT[cat]["plants"])[0]
                amount = round(min(rng.lognormvariate(math.log(CAT[cat]["po_median"] * .6), .9),
                                   CAT[cat]["po_median"] * 15), -1)
                if status == "PENDING_APPROVAL" and forced_high:
                    # one band-E (> EUR 1 M) and one band-D requisition for the approval-route story
                    amount = 1_180_000.0 if forced_high == 2 else 353_250.0
                    cat, pid, forced_high = "PRP", "PL-ROS", forced_high - 1
                catalogue = status == "APPROVED" and forced_cat > 0  # band-A catalogue auto-approval story
                if catalogue:
                    cat, pid, forced_cat = "MRO", PLANT_IDS[forced_cat - 1], forced_cat - 1
                    cat_items = [(l2["id"], it) for l2 in CAT["MRO"]["l2"] if l2["id"] in CATALOGUE_L2 for it in l2["items"]]
                    amount = round(sum(it[1][2] * (6 + 4 * n) for n, it in enumerate(cat_items[:2])), 2)
                ago = rng.randint(lo, hi) if status != "PENDING_APPROVAL" else min(hi, int(rng.expovariate(1 / 5)))
                submitted = AS_OF - timedelta(days=ago)
                chain = self.approval_chain(amount, pid, cat)
                steps, t = [], submitted
                if status == "APPROVED":
                    for lvl, role, appr in chain:
                        t = min(AS_OF, t + timedelta(days=rng.randint(0, 2)))
                        steps.append({"level": lvl, "role": role, "approver_id": appr, "status": "APPROVED",
                                      "decided_on": iso(t), "comment": None})
                elif status == "PENDING_APPROVAL":
                    done = rng.randint(0, len(chain) - 1)
                    for i, (lvl, role, appr) in enumerate(chain):
                        if i < done:
                            t2 = t + timedelta(days=rng.randint(0, 2))
                            if t2 <= AS_OF:
                                t = t2
                                steps.append({"level": lvl, "role": role, "approver_id": appr, "status": "APPROVED",
                                              "decided_on": iso(t), "comment": None})
                                continue
                        st = "PENDING" if not any(s["status"] == "PENDING" for s in steps) else "NOT_STARTED"
                        steps.append({"level": lvl, "role": role, "approver_id": appr, "status": st,
                                      "decided_on": None, "comment": None})
                elif status == "REJECTED":
                    rej = rng.randint(0, len(chain) - 1)
                    for i, (lvl, role, appr) in enumerate(chain):
                        if i < rej:
                            t = t + timedelta(days=rng.randint(0, 2))
                            steps.append({"level": lvl, "role": role, "approver_id": appr, "status": "APPROVED",
                                          "decided_on": iso(t), "comment": None})
                        elif i == rej:
                            t = t + timedelta(days=rng.randint(0, 3))
                            steps.append({"level": lvl, "role": role, "approver_id": appr, "status": "REJECTED",
                                          "decided_on": iso(t), "comment": rng.choice([
                                              "Use framework agreement supplier", "Budget not available in Q4",
                                              "Specification incomplete", "Duplicate of existing request"])})
                elif status == "CANCELLED":
                    steps = [{"level": 1, "role": chain[0][1], "approver_id": chain[0][2], "status": "WITHDRAWN",
                              "decided_on": None, "comment": "Withdrawn by requester"}]
                lines = self.make_lines(rng, cat, amount, submitted, "EUR")
                if catalogue:
                    lines = []
                    for n, (l2id, (text, uom, price)) in enumerate(cat_items[:2]):
                        qty = 6 + 4 * n
                        lines.append({"line_no": (n + 1) * 10, "item_text": text, "material_group": l2id,
                                      "quantity": qty, "uom": uom, "delivered_quantity": 0, "delivery_date": None,
                                      "on_time": None})
                for ln in lines:
                    for k in ("delivered_quantity", "delivery_date", "on_time"):
                        ln.pop(k)
                prs.append(self._pr(rng, pid, cat, lines, amount, submitted, status, steps, None, None))
        self._apply_band_rules(prs)
        prs.sort(key=lambda r: (r["created_date"], r["estimated_amount_eur"]))
        for n, r in enumerate(prs):
            r["id"] = f"PR-2026-{4101 + n:05d}"
            r["sap_pr_number"] = f"00100{41101 + n:05d}"
            if "_po" in r:
                r.pop("_po")["requisition_id"] = r["id"]
        self.prs = prs

    @staticmethod
    def _apply_band_rules(prs: list[dict]) -> None:
        """ODR-003 D1: band letters, parallel FIN step in band D/E, catalogue auto-approval in band A."""
        for r in prs:
            st = r["approval_steps"]
            for step in st:
                step["band"] = APPROVAL_BAND.get(step["role"])
                step["parallel_with_role"] = "PROCUREMENT_MANAGER" if step["role"] == "FINANCE_CONTROLLER" else None
            pm = next((x for x in st if x["role"] == "PROCUREMENT_MANAGER"), None)
            fin = next((x for x in st if x["role"] == "FINANCE_CONTROLLER"), None)
            if pm and fin:
                if pm["status"] == "PENDING" and fin["status"] == "NOT_STARTED":
                    fin["status"] = "PENDING"  # parallel, not sequential
                if pm["decided_on"] and fin["decided_on"] and fin["decided_on"] > pm["decided_on"]:
                    fin["decided_on"] = pm["decided_on"]
            if (r["status"] in ("APPROVED", "CONVERTED_TO_PO") and r["estimated_amount_eur"] <= 5_000 and len(st) == 1
                    and r["items"] and all(i["material_group"] in CATALOGUE_L2 for i in r["items"])):
                st[0].update({"status": "AUTO_APPROVED", "approver_id": None, "decided_on": r["submitted_date"],
                              "comment": "Catalogue auto-approval (band A, ODR-003 D1)"})
            r["approval_band"] = max((x["band"] for x in st if x["band"]), default=None)

    def _pr(self, rng: random.Random, pid: str, cat: str, lines: list[dict], amount: float, submitted: date,
            status: str, steps: list[dict], po: str | None, sup: str | None) -> dict:
        c = CAT[cat]
        created = submitted - timedelta(days=rng.randint(0, 1))
        pending = [s for s in steps if s["status"] == "PENDING"]
        decided = [pdate(s["decided_on"]) for s in steps if s["decided_on"]]
        pending_since = (max(decided) if decided else submitted) if pending else None
        items = [{"line_no": ln["line_no"], "item_text": ln["item_text"], "material_group": ln["material_group"],
                  "quantity": ln["quantity"], "uom": ln["uom"]} for ln in lines]
        return {
            "id": "",
            "sap_pr_number": "",
            "title": lines[0]["item_text"] + (f" (+{len(lines) - 1} items)" if len(lines) > 1 else ""),
            "requester_id": rng.choice(REQUESTERS[pid]),
            "plant_id": pid,
            "cost_centre_id": f"{PLANT_CODE[pid]}-{c['func']}",
            "category_l1": cat,
            "suggested_supplier_id": sup,
            "currency": "EUR",
            "estimated_amount_eur": amount,
            "created_date": iso(created),
            "submitted_date": iso(submitted) if status != "DRAFT" else None,
            "needed_by_date": iso(submitted + timedelta(days=c["lead"] + 14)),
            "status": status,
            "approval_steps": steps if status != "DRAFT" else [],
            "current_approver_id": pending[0]["approver_id"] if pending else None,
            "pending_since": iso(pending_since),
            "age_days": (AS_OF - submitted).days if status in ("PENDING_APPROVAL", "APPROVED") else None,
            "po_number": po,
            "items": items,
        }

    # ------------------------------------------------------------------ invoices
    def build_invoices(self) -> None:
        rng = R("invoices")
        invs: list[dict] = []
        sup_by_id = {s["id"]: s for s in self.sup}
        for p in self.pos:
            if p["status"] not in ("PARTIALLY_RECEIVED", "RECEIVED"):
                continue
            dl = [ln for ln in p["lines"] if ln["delivery_date"]]
            groups = [dl]
            if len(dl) >= 2 and rng.random() < .02:
                cut = len(dl) // 2
                groups = [dl[:cut], dl[cut:]]
            for g in groups:
                last = max(pdate(ln["delivery_date"]) for ln in g)
                inv_date = last + timedelta(days=rng.randint(0, 7))
                if p["retroactive"]:
                    inv_date = pdate(p["created_date"]) - timedelta(days=rng.randint(1, 3))
                received = inv_date + timedelta(days=rng.randint(1, 4))
                if received > AS_OF:
                    continue
                invs.append(self._invoice(rng, p, sup_by_id[p["supplier_id"]], g, inv_date, received))
        # non-PO invoices
        for _ in range(NON_PO_INVOICES):
            cat = rng.choice(["LOG", "MRO", "ITS", "ENG"])
            si = self.pick_supplier(rng, cat, AS_OF - timedelta(days=200))
            s = self.sup[si]
            d = AS_OF - timedelta(days=rng.randint(5, 700))
            net_eur = round(rng.lognormvariate(math.log(2500), .8), 2)
            invs.append(self._invoice(rng, None, s, [], d, d + timedelta(days=rng.randint(1, 4)), net_eur, cat))
        # injected duplicate submissions
        recent = [i for i in invs if i["match_type"] == "THREE_WAY" and (AS_OF - pdate(i["received_date"])).days <= 60
                  and i["exception_type"] is None]
        for orig in rng.sample(recent, 4):
            dup = json.loads(json.dumps(orig))
            dup["supplier_invoice_no"] = orig["supplier_invoice_no"].replace("-", "")
            dup["received_date"] = iso(min(AS_OF, pdate(orig["received_date"]) + timedelta(days=rng.randint(3, 9))))
            dup.update({"exception_type": "DUPLICATE_SUSPECT", "match_status": "EXCEPTION_OPEN",
                        "first_time_match": False, "status": "EXCEPTION", "approved_date": None,
                        "paid_date": None, "paid_on_time": None, "variance_eur": 0.0, "resolution": None,
                        "_dup_of": orig["_key"]})
            invs.append(dup)
        # injected currency mismatches (invoice in EUR against a foreign-currency PO)
        fx_cands = [i for i in invs if i["match_type"] == "THREE_WAY" and i["currency"] != "EUR"
                    and i["exception_type"] is None and "_dup_of" not in i]
        for i in fx_cands[-2:]:
            i["currency"] = "EUR"
            for k in ("net_amount", "tax_amount", "gross_amount"):
                i[k] = i[k.replace("amount", "amount_eur")] if k != "tax_amount" else money(i["tax_amount"] * FX[i["_po_ccy"]][0])
            i.update({"exception_type": "CURRENCY_MISMATCH", "first_time_match": False})
            if i["status"] in ("PAID",):
                i["resolution"] = "Invoice currency corrected by supplier"
                i["match_status"] = "EXCEPTION_RESOLVED"
            else:
                i.update({"status": "EXCEPTION", "match_status": "EXCEPTION_OPEN", "approved_date": None,
                          "paid_date": None, "paid_on_time": None})
        invs.sort(key=lambda i: (i["received_date"], i["_key"]))
        key_to_id = {}
        for n, i in enumerate(invs):
            i["id"] = f"IV-{100001 + n}"
            i["sap_doc_no"] = f"51056{10001 + n:05d}"
            if "_dup_of" not in i:
                key_to_id[i["_key"]] = i["id"]
        for i in invs:
            i["duplicate_of_invoice_id"] = key_to_id.get(i.pop("_dup_of", None) or "", None)
        self.invoices = invs

    def _invoice(self, rng: random.Random, p: dict | None, s: dict, lines: list[dict], inv_date: date,
                 received: date, net_eur: float | None = None, cat: str | None = None) -> dict:
        ccy = p["currency"] if p else "EUR"
        fx = FX[ccy][0]
        if p:
            net_doc = sum(ln["net_amount"] for ln in lines)
        else:
            net_doc = net_eur or 0.0
        exc = None
        variance_doc = 0.0
        if p:
            p_ftm = .74 + .10 * midx(received) / 23
            if rng.random() > p_ftm:
                exc = rng.choices(["PRICE_VARIANCE", "QUANTITY_VARIANCE", "NO_GOODS_RECEIPT", "MISSING_PO_REFERENCE",
                                   "TAX_CODE"], [45, 20, 15, 10, 10])[0]
                if exc == "PRICE_VARIANCE":
                    # ODR-003 D2: blocks only if +2 % or EUR 100 per line is exceeded (stricter applies) -> at least
                    # EUR 150 overrun so every PRICE_VARIANCE really exceeds the absolute limit.
                    variance_doc = max(net_doc * rng.uniform(.01, .085), 150.0 / fx)
                elif exc == "QUANTITY_VARIANCE":
                    variance_doc = net_doc * rng.uniform(.05, .2)
        net_doc = money(net_doc + variance_doc)
        tax_rate = .19 if s["country"] == "DE" else 0.0
        tax_doc = money(net_doc * tax_rate)
        terms = s["payment_terms_days"]
        due = inv_date + timedelta(days=terms)
        age = (AS_OF - received).days
        resolved = None
        if exc:
            if age > 30 and rng.random() > .05:
                resolved = received + timedelta(days=rng.randint(2, 15))
                if resolved > AS_OF:
                    resolved = None
        approved = None
        if not exc or resolved:
            approved = (resolved or received) + timedelta(days=rng.randint(1, 6) if not resolved else rng.randint(0, 2))
            if approved > AS_OF:
                approved = None
        paid = None
        if approved:
            if rng.random() < .9:
                paid = max(approved, due - timedelta(days=rng.randint(0, 3)))
            else:
                paid = max(approved, due) + timedelta(days=rng.randint(1, 20))
            if paid > AS_OF:
                paid = None
        blocked = s["id"] in {self.sup[i]["id"] for i in BLOCKED} and received >= min(BLOCKED.values()) and not paid
        if blocked:
            status = "BLOCKED"
        elif exc and not resolved:
            status = "EXCEPTION"
        elif paid:
            status = "PAID"
        elif approved:
            status = "SCHEDULED" if due > AS_OF else "APPROVED"
        else:
            status = "IN_MATCHING" if age <= 1 else "IN_APPROVAL"
        resolution = None
        if resolved:
            resolution = {"PRICE_VARIANCE": "Price variance accepted by Finance Controller (reason documented)", "QUANTITY_VARIANCE": "Credit note received",
                          "NO_GOODS_RECEIPT": "Goods receipt posted", "MISSING_PO_REFERENCE": "PO reference added",
                          "TAX_CODE": "Tax code corrected"}[exc or ""]
        initials = "".join(w[0] for w in s["name"].split()[:2]).upper()
        return {
            "id": "",
            "sap_doc_no": "",
            "supplier_invoice_no": f"{initials}-{inv_date.year % 100:02d}-{rng.randint(1000, 9999)}",
            "supplier_id": s["id"],
            "supplier_name": s["name"],
            "po_number": p["po_number"] if p else None,
            "plant_id": p["plant_id"] if p else rng.choices(PLANT_IDS, CAT[cat or "MRO"]["plants"])[0],
            "category_l1": p["category_l1"] if p else cat,
            "match_type": "THREE_WAY" if p else "NON_PO",
            "invoice_date": iso(inv_date),
            "received_date": iso(received),
            "due_date": iso(due),
            "payment_terms_days": terms,
            "currency": ccy,
            "net_amount": net_doc,
            "tax_amount": tax_doc,
            "gross_amount": money(net_doc + tax_doc),
            "net_amount_eur": money(net_doc * fx),
            "gross_amount_eur": money((net_doc + tax_doc) * fx),
            "match_status": ("MATCHED" if not exc else ("EXCEPTION_RESOLVED" if resolved else "EXCEPTION_OPEN")) if p else "NOT_APPLICABLE",
            "exception_type": exc,
            "variance_eur": money(variance_doc * fx),
            "first_time_match": (exc is None) if p else None,
            "resolution": resolution,
            "resolved_date": iso(resolved),
            "status": status,
            "approved_date": iso(approved),
            "paid_date": iso(paid),
            "paid_on_time": (paid <= due) if paid else None,
            "ap_clerk_id": AP_CLERK,
            "variance_accepted_by_user_id": "U-008" if resolved and exc == "PRICE_VARIANCE" else None,
            "buyer_justification_required": bool(resolved and exc == "PRICE_VARIANCE" and variance_doc * fx > 1_000),
            "_key": f"{p['po_number'] if p else 'NONPO'}-{inv_date.isoformat()}-{rng.random():.6f}",
            "_po_ccy": ccy,
        }

    def close_pos(self) -> None:
        by_po: dict[str, list[dict]] = {}
        for i in self.invoices:
            if i["po_number"]:
                by_po.setdefault(i["po_number"], []).append(i)
        for p in self.pos:
            invs = [i for i in by_po.get(p["po_number"], []) if i["exception_type"] != "DUPLICATE_SUSPECT"]
            if p["status"] == "RECEIVED" and invs and all(i["status"] == "PAID" for i in invs) and \
                    sum(i["net_amount_eur"] for i in invs) >= .98 * p["net_amount_eur"]:
                p["status"] = "CLOSED"
            p["invoiced_amount_eur"] = money(sum(i["net_amount_eur"] for i in invs))

    # ------------------------------------------------------------------ supplier performance & spend
    def finish_suppliers(self) -> None:
        rng = R("supplier-perf")
        for si, s in enumerate(self.sup):
            fy25 = sum(self.sup_month_spend(si, mi) for mi in range(1, 13))
            ytd = sum(self.sup_month_spend(si, mi) for mi in range(13, 24))
            ltm = sum(self.sup_month_spend(si, mi) for mi in range(12, 24))
            lines = [ln for p in self.pos if p["_si"] == si for ln in p["lines"]
                     if ln["delivery_date"] and pdate(ln["delivery_date"]) >= LTM_START]
            ontime = sum(1 for ln in lines if ln["on_time"])
            s["spend_fy2025_eur"] = round(fy25)
            s["spend_fy2026_ytd_eur"] = round(ytd)
            s["spend_ltm_eur"] = round(ltm)
            s["otd_pct"] = pct(ontime, len(lines))
            s["otd_basis_lines"] = len(lines)
            if s["primary_category_l1"] in SERVICE_CATS:
                s["quality_ppm"], s["parts_received_ltm"], s["parts_rejected_ltm"] = None, None, None
            else:
                received = 0 if ltm == 0 else rng.randint(2_000, 60_000)
                rejected = round(received * s["_ppm_median"] / 1e6)
                s["parts_received_ltm"], s["parts_rejected_ltm"] = received, rejected
                s["quality_ppm"] = round(rejected / received * 1e6) if received else None
            open_pos = [p for p in self.pos if p["_si"] == si and p["status"] in
                        ("PENDING_APPROVAL", "RELEASED", "SENT", "CONFIRMED", "PARTIALLY_RECEIVED")]
            s["open_po_count"] = len(open_pos)
            s["open_po_value_eur"] = money(sum(p["net_amount_eur"] for p in open_pos))
            s["open_invoice_exceptions"] = sum(1 for i in self.invoices if i["supplier_id"] == s["id"]
                                               and i["status"] == "EXCEPTION")
        total_ltm = sum(s["spend_ltm_eur"] for s in self.sup)
        for s in sorted(self.sup, key=lambda x: -x["spend_ltm_eur"]):
            s["spend_share_ltm_pct"] = round(100 * s["spend_ltm_eur"] / total_ltm, 2)

    # ------------------------------------------------------------------ data quality run (real checks)
    def build_dq(self) -> None:
        rules: list[dict] = []
        issues: list[dict] = []
        cc_ids = {f"{PLANT_CODE[p]}-{f[0]}" for p in PLANT_IDS for f in FUNCS}

        def rule(rid: str, en: str, de: str, dim: str, entity: str, sev: str, checked: int,
                 fails: list[tuple[str, str | None, str, dict, str]]) -> None:
            rules.append({"rule_id": rid, "name_en": en, "name_de": de, "dimension": dim, "entity": entity,
                          "severity": sev, "records_checked": checked, "records_failed": len(fails),
                          "pass_rate_pct": pct(checked - len(fails), checked)})
            for rec, field, msg, details, action in fails:
                issues.append({"issue_id": "", "rule_id": rid, "dimension": dim, "severity": sev, "entity": entity,
                               "record_id": rec, "field": field, "message_key": f"dq.{rid.lower()}",
                               "message_en": msg, "details": details, "suggested_action": action})

        # raw vendor import = 60 managed suppliers + 3 near-duplicate raw records
        raw = [{"raw_id": f"RAW-V-{i + 1:04d}", "name": s["name"], "vat": s["vat_id_hash"], "iban": s["iban_hash"],
                "country": s["country"], "sid": s["id"]} for i, s in enumerate(self.sup)]
        s1, s12, s42 = self.sup[1], self.sup[12], self.sup[42]
        raw += [{"raw_id": "RAW-V-0061", "name": "Seagrift Steel A.B.", "vat": s1["vat_id_hash"], "iban": None,
                 "country": "SE", "sid": None},
                {"raw_id": "RAW-V-0062", "name": "Ankerfeld Hydraulik GmbH & Co. KG", "vat": None,
                 "iban": s12["iban_hash"], "country": "DE", "sid": None},
                {"raw_id": "RAW-V-0063", "name": "Kranichsand-Spedition", "vat": None, "iban": None, "country": "DE",
                 "sid": None}]
        legal = {"gmbh", "ab", "as", "aps", "oy", "bv", "sp", "srl", "co", "kg", "o"}

        def norm(n: str) -> str:
            t = "".join(ch.lower() if ch.isalnum() else " " for ch in n).split()
            return " ".join(w for w in t if len(w) > 1 and w not in legal)

        dup_fails = []
        for i in range(len(raw)):
            for j in range(i + 1, len(raw)):
                a, b = raw[i], raw[j]
                reasons = []
                if a["vat"] and a["vat"] == b["vat"]:
                    reasons.append("same VAT ID hash")
                if a["iban"] and a["iban"] == b["iban"]:
                    reasons.append("same IBAN hash")
                sim = SequenceMatcher(None, norm(a["name"]), norm(b["name"])).ratio()
                if sim >= .9:
                    reasons.append(f"normalised name similarity {sim:.2f}")
                if reasons:
                    conf = "HIGH" if any("hash" in r for r in reasons) else "MEDIUM"
                    dup_fails.append((b["raw_id"], "name",
                                      f"Raw vendor '{b['name']}' is a duplicate candidate of '{a['name']}'",
                                      {"candidate_of_raw_id": a["raw_id"], "candidate_of_supplier_id": a["sid"],
                                       "match_reasons": reasons, "match_confidence": conf,
                                       "name_similarity": round(sim, 2)},
                                      "Review in de-duplication queue; merge or confirm distinct"))
        rule("DQ-SUP-002", "Duplicate supplier candidates", "Dubletten-Kandidaten Lieferanten", "UNIQUENESS",
             "supplier", "HIGH", len(raw), dup_fails)
        rule("DQ-SUP-001", "VAT ID present", "USt-IdNr. vorhanden", "COMPLETENESS", "supplier", "MEDIUM",
             len(self.sup), [(s["id"], "vat_id_masked", f"Supplier '{s['name']}' has no VAT ID", {},
                              "Request VAT ID from supplier; block new POs until provided")
                             for s in self.sup if not s["vat_id_masked"]])
        rule("DQ-SUP-003", "Bank account country matches supplier country", "Bankland entspricht Lieferantenland",
             "CONSISTENCY", "supplier", "HIGH", len(self.sup),
             [(s["id"], "bank_country", f"Bank country {s['bank_country']} differs from supplier country {s['country']}",
               {"supplier_country": s["country"], "bank_country": s["bank_country"]},
               "Verify bank details by call-back (fraud prevention) and document exception")
              for s in self.sup if s["bank_country"] != s["country"]])
        rule("DQ-SUP-004", "VAT ID prefix matches country", "USt-IdNr.-Präfix passt zum Land", "VALIDITY", "supplier",
             "MEDIUM", sum(1 for s in self.sup if s["vat_id_masked"]),
             [(s["id"], "vat_id_masked", f"VAT prefix {s['vat_id_masked'][:2]} does not match country {s['country']}",
               {}, "Correct VAT ID in vendor master") for s in self.sup
              if s["vat_id_masked"] and s["vat_id_masked"][:2] != s["country"]])
        rule("DQ-SUP-005", "ESG assessment present and not older than 24 months",
             "ESG-Bewertung vorhanden und max. 24 Monate alt", "TIMELINESS", "supplier", "LOW",
             len(self.sup),
             [(s["id"], "esg_assessed_on", "ESG assessment missing" if not s["esg_assessed_on"] else
               f"ESG assessment from {s['esg_assessed_on']} is older than 24 months", {},
               "Send ESG questionnaire") for s in self.sup
              if not s["esg_assessed_on"] or pdate(s["esg_assessed_on"]) < add_months(AS_OF, -24)])
        all_lines = [(p, ln) for p in self.pos for ln in p["lines"]]
        rule("DQ-PO-001", "PO line has material group / category", "Bestellposition hat Warengruppe", "COMPLETENESS",
             "po_line", "MEDIUM", len(all_lines),
             [(f"{p['po_number']}/{ln['line_no']}", "material_group", f"Free-text line '{ln['item_text']}' has no category",
               {"po_number": p["po_number"]}, "Review AI classification suggestion")
              for p, ln in all_lines if not ln["material_group"]])
        rule("DQ-PO-002", "Cost centre exists in master data", "Kostenstelle im Stamm vorhanden", "REFERENTIAL_INTEGRITY",
             "purchase_order", "HIGH", len(self.pos),
             [(p["po_number"], "cost_centre_id", f"Cost centre {p['cost_centre_id']} not found", {},
               "Correct account assignment in SAP (MOCK)") for p in self.pos if p["cost_centre_id"] not in cc_ids])
        rule("DQ-PO-003", "Requested delivery date not before PO date", "Wunschtermin nicht vor Bestelldatum", "VALIDITY",
             "purchase_order", "MEDIUM", len(self.pos),
             [(p["po_number"], "requested_delivery_date",
               f"Requested delivery {p['requested_delivery_date']} before PO date {p['created_date']} (possible retroactive PO)",
               {}, "Check for after-the-fact ordering (maverick)") for p in self.pos
              if p["requested_delivery_date"] < p["created_date"]])
        # duplicate invoices: same supplier, same gross amount, normalised invoice no, received within 14 days
        dfails = []
        invs = self.invoices
        for i in range(len(invs)):
            for j in range(i + 1, len(invs)):
                a, b = invs[i], invs[j]
                if a["supplier_id"] == b["supplier_id"] and a["gross_amount"] == b["gross_amount"] and \
                        a["supplier_invoice_no"].replace("-", "") == b["supplier_invoice_no"].replace("-", "") and \
                        abs((pdate(a["received_date"]) - pdate(b["received_date"])).days) <= 14:
                    dfails.append((b["id"], "supplier_invoice_no",
                                   f"Invoice {b['supplier_invoice_no']} duplicates {a['id']} ({a['supplier_invoice_no']})",
                                   {"duplicate_of": a["id"], "gross_amount": b["gross_amount"],
                                    "currency": b["currency"]}, "Hold payment; confirm with supplier"))
        rule("DQ-INV-001", "Duplicate invoice suspect", "Verdacht auf Doppelrechnung", "UNIQUENESS", "invoice", "HIGH",
             len(invs), dfails)
        po_ccy = {p["po_number"]: p["currency"] for p in self.pos}
        rule("DQ-INV-002", "Invoice currency equals PO currency", "Rechnungswährung entspricht Bestellwährung",
             "CONSISTENCY", "invoice", "MEDIUM", sum(1 for i in invs if i["po_number"]),
             [(i["id"], "currency", f"Invoice currency {i['currency']} differs from PO currency {po_ccy[i['po_number']]}",
               {"po_number": i["po_number"]}, "Request corrected invoice") for i in invs
              if i["po_number"] and i["currency"] != po_ccy[i["po_number"]]])
        rule("DQ-CTR-001", "Contract owner assigned", "Vertragsverantwortlicher zugeordnet", "COMPLETENESS", "contract",
             "LOW", len(self.contracts),
             [(k["id"], "owner_user_id", "Contract has no owner", {}, "Assign category manager")
              for k in self.contracts if not k["owner_user_id"]])
        rule("DQ-FX-001", "FX rate not older than 3 days", "Wechselkurs max. 3 Tage alt", "TIMELINESS", "fx_rate", "MEDIUM",
             len(FX) - 1, [(ccy, "rate_date", f"{ccy} rate dated {d} is {(AS_OF - pdate(d)).days} days old", {},
                            "Refresh FX rates (MOCK feed)") for ccy, (_, d) in FX.items()
                           if ccy != "EUR" and (AS_OF - pdate(d)).days > 3])
        rng = R("dq")
        for n, it in enumerate(issues):
            it["issue_id"] = f"DQI-{n + 1:04d}"
            it["status"] = rng.choices(["OPEN", "IN_REVIEW", "RESOLVED", "ACCEPTED_EXCEPTION"], [55, 25, 12, 8])[0]
            it["assigned_role"] = "data_steward" if it["entity"] in ("supplier", "fx_rate") else (
                "ap_clerk" if it["entity"] == "invoice" else "buyer_operational")
            it["detected_at"] = "2026-11-30T02:14:00Z"
        checked = sum(r["records_checked"] for r in rules)
        failed = sum(r["records_failed"] for r in rules)
        self.dq = {"run": {"run_id": "DQ-RUN-20261130-0200", "mode": "MOCK",
                           "source": "SAP S/4HANA extract (MOCK adapter) + demo master data",
                           "integration_run_id": "RUN-20261130-0200-SAP-VENDOR",
                           "started_at": "2026-11-30T02:10:00Z", "finished_at": "2026-11-30T02:14:00Z",
                           "stages": ["land", "validate", "standardise", "enrich", "publish"],
                           "rules_executed": len(rules), "records_checked": checked, "records_failed": failed,
                           "dq_score_pct": round(100 * (checked - failed) / checked, 2),
                           "open_issues": sum(1 for i in issues if i["status"] in ("OPEN", "IN_REVIEW"))},
                   "rules": rules, "issues": issues}

    # ------------------------------------------------------------------ integration runs (all MOCK)
    def build_runs(self) -> None:
        rng = R("runs")
        integ = [
            ("INT-SAP-VENDOR", "SAP S/4HANA", "Vendor master (LFA1/LFB1)", "INBOUND", [2], (1180, 1260)),
            ("INT-SAP-PO", "SAP S/4HANA", "Purchase orders delta (EKKO/EKPO)", "INBOUND", [0, 6, 12, 18], (20, 140)),
            ("INT-SAP-PR", "SAP S/4HANA", "Purchase requisitions delta (EBAN)", "INBOUND", [1], (8, 45)),
            ("INT-SAP-GR", "SAP S/4HANA", "Goods receipts delta (MSEG)", "INBOUND", [0, 6, 12, 18], (30, 210)),
            ("INT-SAP-INV", "SAP S/4HANA", "Supplier invoices delta (RBKP/RSEG)", "INBOUND", [0, 6, 12, 18], (25, 160)),
            ("INT-SAP-POOUT", "SAP S/4HANA", "Approved requisition handover (BAPI_PR_CREATE)", "OUTBOUND", [7, 13], (0, 9)),
            ("INT-PBI-SPEND", "Power BI", "Dataset refresh 'Procurement Spend'", "OUTBOUND", [5], (720, 720)),
            ("INT-PBI-SUPP", "Power BI", "Dataset refresh 'Supplier Performance'", "OUTBOUND", [5], (60, 60)),
            ("INT-PA-APPR", "Power Automate", "Flow 'Approval reminder'", "OUTBOUND", [7], (0, 30)),
            ("INT-PA-INVEXC", "Power Automate", "Flow 'Invoice exception notification'", "OUTBOUND", [9, 15], (0, 4)),
        ]
        runs = []
        for day in range(14):
            d = AS_OF - timedelta(days=13 - day)
            for iid, system, obj, direction, hours, (lo, hi) in integ:
                for h in hours:
                    mm = rng.randint(0, 4)
                    if iid == "INT-SAP-VENDOR" and d == AS_OF:
                        mm = 0
                    roll = rng.random()
                    status = "SUCCESS" if roll < .93 else ("WARNING" if roll < .975 else "FAILED")
                    if iid == "INT-SAP-VENDOR" and d == AS_OF:
                        status = "WARNING"
                    read = rng.randint(lo, hi)
                    rejected = 0 if status == "SUCCESS" else (rng.randint(1, 5) if status == "WARNING" else 0)
                    if iid == "INT-SAP-VENDOR" and d == AS_OF:
                        read, rejected = 63, 3
                    written = 0 if status == "FAILED" else read - rejected
                    dur = rng.randint(4, 90) if system == "SAP S/4HANA" else rng.randint(20, 240)
                    msg = None
                    if status == "FAILED":
                        msg = {"SAP S/4HANA": "MOCK: simulated RFC communication timeout",
                               "Power BI": "MOCK: simulated gateway timeout during refresh",
                               "Power Automate": "MOCK: simulated HTTP 429 from flow trigger"}[system]
                    elif status == "WARNING":
                        msg = f"MOCK: {rejected} record(s) rejected by validation (see DQ run)"
                    start = f"{iso(d)}T{h:02d}:{mm:02d}:00Z"
                    end_s = h * 3600 + mm * 60 + dur
                    runs.append({
                        "run_id": f"RUN-{d.strftime('%Y%m%d')}-{h:02d}{mm:02d}-{iid[4:]}",
                        "integration_id": iid, "system": system, "object": obj, "direction": direction,
                        "trigger": "SCHEDULE", "started_at": start,
                        "finished_at": f"{iso(d)}T{end_s // 3600 % 24:02d}:{end_s // 60 % 60:02d}:{end_s % 60:02d}Z",
                        "duration_s": dur, "status": status, "records_read": read, "records_written": written,
                        "records_rejected": rejected, "message": msg, "mode": "MOCK"})
            if d.weekday() == 0:
                runs.append({"run_id": f"RUN-{d.strftime('%Y%m%d')}-0600-PA-CTREXP", "integration_id": "INT-PA-CTREXP",
                             "system": "Power Automate", "object": "Flow 'Contract expiry alert'",
                             "direction": "OUTBOUND", "trigger": "SCHEDULE", "started_at": f"{iso(d)}T06:00:00Z",
                             "finished_at": f"{iso(d)}T06:00:41Z", "duration_s": 41, "status": "SUCCESS",
                             "records_read": sum(1 for k in self.contracts if k["status"] == "EXPIRING"),
                             "records_written": sum(1 for k in self.contracts if k["status"] == "EXPIRING"),
                             "records_rejected": 0, "message": None, "mode": "MOCK"})
        runs.sort(key=lambda r: r["started_at"])
        for r in runs:
            if r["integration_id"] == "INT-SAP-VENDOR" and r["started_at"].startswith(iso(AS_OF) or ""):
                r["run_id"] = "RUN-20261130-0200-SAP-VENDOR"
                r["dq_run_id"] = "DQ-RUN-20261130-0200"
        catalogue = [{"integration_id": iid, "system": system, "object": obj, "direction": direction,
                      "schedule_utc_hours": hours, "mode": "MOCK", "capability_label": "INTERACTIVE DEMO",
                      "connection": "none (MOCK adapter; no external system contacted)"}
                     for iid, system, obj, direction, hours, _ in integ]
        catalogue.append({"integration_id": "INT-PA-CTREXP", "system": "Power Automate",
                          "object": "Flow 'Contract expiry alert'", "direction": "OUTBOUND",
                          "schedule_utc_hours": [6], "schedule_note": "Mondays", "mode": "MOCK",
                          "capability_label": "INTERACTIVE DEMO",
                          "connection": "none (MOCK adapter; no external system contacted)"})
        self.runs = {"integrations": catalogue, "runs": runs}

    # ------------------------------------------------------------------ AI insights (synthetic, rule-generated)
    def build_ai(self) -> None:
        rng = R("ai")
        out: list[dict] = []
        method = "Synthetic placeholder: deterministic rule in tools/gen_demo_data.py. No ML or LLM model was used."

        def add(feature: str, typ: str, title: str, expl: str, conf: float, refs: list[str], impact: float | None,
                extra: dict | None = None, created: str = "2026-11-30") -> None:
            st = rng.choices(["NEW", "UNDER_REVIEW", "ACCEPTED", "DISMISSED"], [60, 20, 12, 8])[0]
            out.append({"id": "", "ai_feature_id": feature, "type": typ, "title_en": title, "explanation_en": expl,
                        "confidence": round(min(.97, max(.3, conf)), 2), "evidence_refs": refs,
                        "estimated_impact_eur": None if impact is None else round(impact),
                        "status": st, "reviewer_user_id": None if st in ("NEW",) else rng.choice(["U-001", "U-005", "U-011", "U-013"]),
                        "human_review_required": True, "created_at": f"{created}T03:00:00Z",
                        "ai_generated": True, "source": "synthetic", "label": "AI-generated (synthetic demo)",
                        "model": None, "method": method, **(extra or {})})

        # 1) classification suggestions for free-text lines
        sup_cat = {s["id"]: s["primary_category_l1"] for s in self.sup}
        correct = total = 0
        for p in self.pos:
            for ln in p["lines"]:
                if ln["classification_status"] != "UNCLASSIFIED":
                    continue
                text = ln["item_text"].lower()
                scores = []
                for c in CATS:
                    for l2 in c["l2"]:
                        kw = sum(1 for k in l2["kw"] if k in text)
                        if kw:
                            scores.append((kw + (.5 if sup_cat[p["supplier_id"]] == c["id"] else 0), l2["id"]))
                scores.sort(key=lambda x: (-x[0], x[1]))
                if not scores:
                    continue
                best, s2 = scores[0][0], (scores[1][0] if len(scores) > 1 else 0)
                sug = scores[0][1]
                conf = .40 + .12 * best + .18 * (best - s2)
                true = ln.pop("_true_l2")
                total += 1
                correct += sug == true
                alts = [{"category_l2": x[1], "score": x[0]} for x in scores[1:3]]
                cc = round(min(.97, max(.3, conf)), 2)
                band = "HIGH" if cc >= .9 else ("MEDIUM" if cc >= .6 else "LOW")
                policy = {"confidence_band": band,
                          "review_mode": {"HIGH": "PRESELECTED_FOR_BULK_CONFIRMATION", "MEDIUM": "INDIVIDUAL_REVIEW",
                                          "LOW": "MANUAL_CLASSIFICATION"}[band],
                          "suggestion_displayed": band != "LOW", "requires_human_confirmation": True,
                          "applied": False, "decision_policy": "ODR-003 D4"}
                add("AI-001", "CLASSIFICATION_SUGGESTION", f"Classify '{ln['item_text']}' as {sug} {L2MAP[sug][1]['en']}",
                    f"Keyword match on line text ({scores[0][0] - (.5 if sup_cat[p['supplier_id']] == L2MAP[sug][0] else 0):g} "
                    f"keyword hits) and supplier primary category {sup_cat[p['supplier_id']]}.",
                    conf, [f"{p['po_number']}/{ln['line_no']}", p["supplier_id"]], None,
                    {"suggested_category_l2": sug, "alternatives": alts, **policy,
                     "_eval": {"true_category_l2": true, "correct": sug == true}}, created=p["created_date"])
        self.log.append(f"Classification placeholder accuracy on {total} synthetic free-text lines: {correct}/{total}")
        # 2) anomalies: spend spikes (z-score vs trailing 12 months)
        cells: dict[tuple[str, str], list[float]] = {}
        for row in self.cube:
            cells.setdefault((row["category_l1"], row["plant_id"]), []).append(row["spend_eur"])
        spikes = []
        for (cat, pid), series in cells.items():
            for mi in range(12, 24):
                hist = series[mi - 12:mi]
                mu, sd = statistics.mean(hist), statistics.pstdev(hist)
                z = (series[mi] - mu) / sd if sd else 0
                if z >= 3:
                    spikes.append((z, cat, pid, mi, series[mi], mu))
        for z, cat, pid, mi, v, mu in sorted(spikes, reverse=True)[:3]:
            add("AI-002", "ANOMALY", f"Spend spike {CAT[cat]['en']} / {pid} in {mkey(MONTHS[mi])}",
                f"Monthly spend EUR {v:,.0f} vs trailing-12-month mean EUR {mu:,.0f} (z = {z:.1f}).",
                .55 + .03 * z, [f"spend_monthly:{mkey(MONTHS[mi])}/{pid}/{cat}"], v - mu,
                {"anomaly_kind": "SPEND_SPIKE", "z_score": round(z, 1)})
        # price variances > 5 %
        for i in self.invoices:
            if i["exception_type"] == "PRICE_VARIANCE" and i["net_amount_eur"] - i["variance_eur"] > 0:
                vp = i["variance_eur"] / (i["net_amount_eur"] - i["variance_eur"])
                if vp > .05 and (AS_OF - pdate(i["received_date"])).days <= 365:
                    add("AI-002", "ANOMALY", f"Invoice {i['id']} price {vp:.1%} above PO",
                        f"Invoiced net exceeds PO value by EUR {i['variance_eur']:,.2f} ({vp:.1%}); tolerance +2 % and EUR 100 per line, stricter applies.",
                        .6 + vp * 3, [i["id"], i["po_number"]], i["variance_eur"],
                        {"anomaly_kind": "PRICE_VARIANCE"}, created=i["received_date"])
        for i in self.invoices:
            if i["duplicate_of_invoice_id"]:
                add("AI-002", "ANOMALY", f"Possible duplicate invoice {i['id']}",
                    f"Same supplier, same gross amount and equivalent invoice number as {i['duplicate_of_invoice_id']}.",
                    .9, [i["id"], i["duplicate_of_invoice_id"]], i["gross_amount_eur"],
                    {"anomaly_kind": "DUPLICATE_INVOICE"}, created=i["received_date"])
        split = [p for p in self.pos if p["split_order_suspect"]]
        if split:
            add("AI-002", "ANOMALY", f"Possible split order: {len(split)} POs same supplier/day below EUR {SPLIT_THRESHOLD_EUR:,}",
                f"POs {', '.join(p['po_number'] for p in split)} total EUR {sum(p['net_amount_eur'] for p in split):,.2f}; "
                f"each stays below the procurement-manager approval threshold.", .82, [p["po_number"] for p in split],
                None, {"anomaly_kind": "SPLIT_ORDER"}, created=split[0]["created_date"])
        retro = [p for p in self.pos if p["retroactive"]]
        add("AI-002", "ANOMALY", f"{len(retro)} retroactive POs (invoice or service before PO)",
            "Invoice date precedes PO creation date; indicates after-the-fact ordering (maverick buying).",
            .88, [p["po_number"] for p in retro], sum(p["net_amount_eur"] for p in retro),
            {"anomaly_kind": "RETROACTIVE_PO"})
        offc: dict[str, list[dict]] = {}
        for p in self.pos:
            if p["off_contract"] and p["_age"] <= 120 and p["status"] != "CANCELLED":
                offc.setdefault(p["supplier_id"], []).append(p)
        for sid, ps in sorted(offc.items(), key=lambda x: -sum(p["net_amount_eur"] for p in x[1]))[:3]:
            add("AI-002", "ANOMALY", f"Off-contract buying from {ps[0]['supplier_name']}",
                f"{len(ps)} POs in the last 120 days in category {ps[0]['category_l1']} while a framework agreement with "
                f"another supplier is active.", .7, [p["po_number"] for p in ps], sum(p["net_amount_eur"] for p in ps),
                {"anomaly_kind": "OFF_CONTRACT"})
        # 3) supplier risk signals
        for s in self.sup:
            drivers = []
            if s["risk_level"] == "HIGH":
                drivers.append(f"composite risk score {s['risk_score']}")
            if s["otd_pct"] is not None and s["otd_basis_lines"] >= 5 and s["otd_pct"] < 85:
                drivers.append(f"on-time delivery {s['otd_pct']} % (LTM, {s['otd_basis_lines']} lines)")
            if s["esg_score"] is None and s["spend_ltm_eur"] > 1_000_000:
                drivers.append("no ESG assessment despite LTM spend > EUR 1 M")
            if s["status"] == "BLOCKED" and s["open_po_count"]:
                drivers.append(f"blocked supplier with {s['open_po_count']} open POs")
            if drivers:
                add("AI-003", "RISK_SIGNAL", f"Risk signal: {s['name']}", "; ".join(drivers) + ".",
                    .5 + .1 * len(drivers), [s["id"]], None,
                    {"supplier_id": s["id"], "drivers": drivers, "spend_ltm_eur": s["spend_ltm_eur"]})
        # 4) savings opportunities
        for k in self.contracts:
            if k["status"] == "EXPIRING":
                add("AI-004", "SAVINGS_OPPORTUNITY", f"Renegotiate {k['id']} ({k['supplier_name']}) before expiry",
                    f"Contract ends {k['end_date']} ({k['days_to_expiry']} days); estimate 3 % of annual value.",
                    .68, [k["id"], k["supplier_id"]], k["annual_value_eur"] * .03, {"lever": "RENEGOTIATION"})
        by_cat_tail: dict[str, float] = {}
        for s in self.sup:
            if s["category_rank"] >= 4:
                by_cat_tail[s["primary_category_l1"]] = by_cat_tail.get(s["primary_category_l1"], 0) + s["spend_ltm_eur"]
        for cat, v in sorted(by_cat_tail.items(), key=lambda x: -x[1])[:3]:
            add("AI-004", "SAVINGS_OPPORTUNITY", f"Consolidate low-share suppliers in {CAT[cat]['en']}",
                f"Rank 4-6 suppliers hold EUR {v:,.0f} LTM spend; volume bundling estimate 4 %.", .6,
                [s["id"] for s in self.sup if s["primary_category_l1"] == cat and s["category_rank"] >= 4], v * .04,
                {"lever": "SUPPLIER_CONSOLIDATION", "category_l1": cat})
        mav: dict[str, float] = {}
        for row in self.cube:
            if pdate(row["month"] + "-01") >= LTM_START:
                mav[row["category_l1"]] = mav.get(row["category_l1"], 0) + row["maverick_spend_eur"]
        for cat, v in sorted(mav.items(), key=lambda x: -x[1])[:2]:
            add("AI-004", "SAVINGS_OPPORTUNITY", f"Reduce maverick spend in {CAT[cat]['en']}",
                f"EUR {v:,.0f} maverick spend in the last 12 months; channel to catalogues/contracts, estimate 8 % price effect.",
                .62, [f"spend_monthly:category={cat}"], v * .08, {"lever": "COMPLIANCE", "category_l1": cat})
        pv = [i for i in self.invoices if i["exception_type"] == "PRICE_VARIANCE" and i["match_status"] == "EXCEPTION_RESOLVED"]
        add("AI-004", "SAVINGS_OPPORTUNITY", "Recover accepted price variances",
            f"{len(pv)} price variances were accepted in matching; claim back where not contractually justified.",
            .55, [i["id"] for i in pv][:20], sum(i["variance_eur"] for i in pv), {"lever": "RECOVERY"})
        for n, x in enumerate(out):
            x["id"] = f"AIX-{n + 1:04d}"
        self.ai = out
        self.ai_eval = {"classification_lines": total, "classification_correct": correct}

    # ------------------------------------------------------------------ KPIs
    def build_kpis(self) -> None:
        cube = self.cube

        def csum(field: str, s: date, e: date, plant: str | None) -> float:
            return sum(r[field] for r in cube if s <= pdate(r["month"] + "-01") <= e and (plant is None or r["plant_id"] == plant))

        def cratio(field: str) -> Callable[[date, date, str | None], float | None]:
            return lambda s, e, p: pct(csum(field, s, e, p), csum("spend_eur", s, e, p))

        def cycle(s: date, e: date, p: str | None) -> float | None:
            # PRD v1.1 M-02: end = PO release timestamp; PO creation date only for documents without a release
            # step, flagged. Demo POs carry no release timestamp, so every document uses the flagged fallback.
            v = [(pdate(r["_po_created"]) - pdate(r["submitted_date"])).days for r in self.prs_conv
                 if s <= pdate(r["_po_created"]) <= e and (p is None or r["plant_id"] == p)]
            return round(statistics.median(v), 1) if v else None  # median per PRD VH-03

        def otd(s: date, e: date, p: str | None) -> float | None:
            v = [ln["on_time"] for po in self.pos for ln in po["lines"] if ln["delivery_date"]
                 and s <= pdate(ln["delivery_date"]) <= e and (p is None or po["plant_id"] == p)]
            return pct(sum(v), len(v))

        def inv_filter(field: str, s: date, e: date, p: str | None) -> list[dict]:
            return [i for i in self.invoices if i[field] and s <= pdate(i[field]) <= e and (p is None or i["plant_id"] == p)]

        def ftm(s: date, e: date, p: str | None) -> float | None:
            v = [i for i in inv_filter("received_date", s, e, p) if i["match_type"] == "THREE_WAY"]
            return pct(sum(1 for i in v if i["first_time_match"]), len(v))

        def paycomp(s: date, e: date, p: str | None) -> float | None:
            v = inv_filter("paid_date", s, e, p)
            return pct(sum(1 for i in v if i["paid_on_time"]), len(v))

        def proc(s: date, e: date, p: str | None) -> float | None:
            v = [(pdate(i["approved_date"]) - pdate(i["received_date"])).days for i in inv_filter("approved_date", s, e, p)]
            return round(statistics.mean(v), 1) if v else None

        def open_exc(s: date, e: date, p: str | None) -> float:
            return sum(1 for i in self.invoices if i["status"] == "EXCEPTION" and (p is None or i["plant_id"] == p))

        def pend_age(s: date, e: date, p: str | None) -> float | None:
            v = [r["age_days"] for r in self.prs if r["status"] == "PENDING_APPROVAL" and (p is None or r["plant_id"] == p)]
            return round(statistics.mean(v), 1) if v else None

        ltm_total = sum(x["spend_ltm_eur"] for x in self.sup)
        goods = [x for x in self.sup if x["parts_received_ltm"]]
        assessed = [x for x in self.sup if x["esg_score"] is not None]
        valid_esg = [x for x in assessed if pdate(x["esg_assessed_on"]) >= add_months(AS_OF, -24)]
        runs = self.runs["runs"]
        fy25_spend = csum("spend_eur", date(2025, 1, 1), date(2025, 12, 31), None)
        ytd_frac = sum(SEASON[m] for m in range(1, 12)) / 12
        sav_target = round(fy25_spend * .025 * 11 / 12)
        exp = [k for k in self.contracts if k["status"] == "EXPIRING"]
        pend = [r for r in self.prs if r["status"] == "PENDING_APPROVAL"]
        open_e = [i for i in self.invoices if i["status"] == "EXCEPTION"]

        T = Callable[[date, date, str | None], float | None]
        defs: list[tuple[str, str, str, str, str, str, float, float, T, bool, bool, list[str], str, Any]] = [
            ("KPI-001", "Addressable spend", "Beeinflussbares Einkaufsvolumen", "EUR", "currency_compact", "neutral",
             round(BUDGET_FY2026 * ytd_frac), 0, lambda s, e, p: round(csum("spend_eur", s, e, p)), True, True,
             ["spend_monthly.json"], "P-10", None),
            ("KPI-002", "Spend under management", "Gesteuertes Einkaufsvolumen (Spend under Management)", "%", "percent_1", "higher_is_better",
             85, 5, cratio("managed_spend_eur"), True, True, ["spend_monthly.json"], "P-01", None),
            ("KPI-003", "Contract coverage %", "Vertragsabdeckung", "%", "percent_1", "higher_is_better", 70, 5,
             cratio("contract_spend_eur"), True, True, ["spend_monthly.json", "contracts.json"], "P-04", None),
            ("KPI-004", "Maverick spend %", "Maverick-Buying-Quote", "%", "percent_1", "lower_is_better", 4.0, 1.0,
             cratio("maverick_spend_eur"), True, True, ["spend_monthly.json"], "P-01", None),
            ("KPI-005", "PO compliance", "Bestellquote (Spend mit Bestellung)", "%", "percent_1", "higher_is_better",
             95, 2, cratio("po_spend_eur"), True, True, ["spend_monthly.json"], "P-07", None),
            ("KPI-006", "Realised savings", "Realisierte Einsparungen", "EUR", "currency_compact", "higher_is_better",
             sav_target, round(sav_target * .1), lambda s, e, p: round(csum("savings_realised_eur", s, e, p)), True, True,
             ["spend_monthly.json", "contracts.json"], "P-01", None),
            ("KPI-007", "Savings realisation rate", "Realisierungsquote Einsparungen", "%", "percent_1",
             "higher_is_better", 90, 5,
             lambda s, e, p: pct(csum("savings_realised_eur", s, e, p), csum("savings_negotiated_prorata_eur", s, e, p)),
             True, True, ["spend_monthly.json", "contracts.json"], "P-07", None),
            ("KPI-008", "PO cycle time", "Bestelldurchlaufzeit", "days", "days_1",
             "lower_is_better", 7, 2, cycle, True, True, ["requisitions.json", "purchase_orders.json"], "P-03", None),
            ("KPI-009", "On-time delivery %", "Liefertermintreue", "%", "percent_1", "higher_is_better", 92, 3, otd,
             True, True, ["purchase_orders.json"], "P-05", None),
            ("KPI-010", "Supplier quality ppm", "Lieferantenqualität (ppm)", "ppm", "integer", "lower_is_better", 400, 100,
             lambda s, e, p: round(sum(x["parts_rejected_ltm"] for x in goods) / sum(x["parts_received_ltm"] for x in goods) * 1e6),
             False, False, ["suppliers.json"], "P-05", None),
            ("KPI-011", "Invoice first-time-match rate", "First-Time-Match-Quote", "%", "percent_1",
             "higher_is_better", 85, 5, ftm, True, True, ["invoices.json"], "P-07", None),
            ("KPI-012", "Payment-term compliance %", "Zahlungszieltreue", "%", "percent_1", "higher_is_better", 95, 3,
             paycomp, True, True, ["invoices.json"], "P-07", None),
            ("KPI-013", "Invoice processing time", "Rechnungsdurchlaufzeit", "days", "days_1", "lower_is_better", 5,
             1.5, proc, True, True, ["invoices.json"], "P-07", None),
            ("KPI-014", "Open invoice exceptions", "Offene Rechnungsklärungsfälle", "count", "integer",
             "lower_is_better", 10, 5, open_exc, False, True, ["invoices.json"], "P-03",
             {"label": "open_value_eur", "value": round(sum(i["gross_amount_eur"] for i in open_e))}),
            ("KPI-015", "Pending approval age", "Durchschnittsalter offener Freigaben", "days", "days_1",
             "lower_is_better", 3, 2, pend_age, False, True, ["requisitions.json"], "P-01",
             {"label": "pending_count", "value": len(pend)}),
            ("KPI-016", "Contracts expiring within 90 days", "Auslaufende Verträge (90 Tage)", "count", "integer",
             "lower_is_better", 3, 2, lambda s, e, p: len(exp), False, False, ["contracts.json"], "P-04",
             {"label": "annual_value_eur", "value": sum(k["annual_value_eur"] for k in exp)}),
            ("KPI-017", "High-risk supplier spend share", "Spend-Anteil Hochrisiko-Lieferanten", "%", "percent_1",
             "lower_is_better", 5, 3,
             lambda s, e, p: pct(sum(x["spend_ltm_eur"] for x in self.sup if x["risk_level"] == "HIGH"), ltm_total),
             False, False, ["suppliers.json"], "P-05", None),
            ("KPI-018", "ESG score (spend-weighted)", "ESG-Score (spendgewichtet)", "score", "decimal_1",
             "higher_is_better", 65, 5,
             lambda s, e, p: round(sum(x["esg_score"] * x["spend_ltm_eur"] for x in assessed) /
                                   sum(x["spend_ltm_eur"] for x in assessed), 1),
             False, False, ["suppliers.json"], "P-05", None),
            ("KPI-019", "ESG assessment coverage", "ESG-Bewertungsabdeckung", "%", "percent_1", "higher_is_better",
             90, 5, lambda s, e, p: pct(sum(x["spend_ltm_eur"] for x in valid_esg), ltm_total), False, False,
             ["suppliers.json"], "P-05", None),
            ("KPI-020", "Data quality score", "Datenqualitätsindex", "%", "percent_2", "higher_is_better", 98, 1,
             lambda s, e, p: self.dq["run"]["dq_score_pct"], False, False, ["dq_issues.json"], "P-08", None),
            ("KPI-021", "Integration run success rate (MOCK)", "Erfolgsquote Integrationsläufe (MOCK)", "%",
             "percent_1", "higher_is_better", 99, 1,
             lambda s, e, p: pct(sum(1 for r in runs if r["status"] in ("SUCCESS", "WARNING")), len(runs)), False,
             False, ["integration_runs.json"], "P-08", None),
        ]
        n_cycle_fallback = sum(1 for r in self.prs_conv if YTD_START <= pdate(r["_po_created"]) <= YTD_END)
        # Required value labels (PRD v1.1 seed KPI definition rules M-01..M-03): every tile, export and drill-down
        # shows them; deviations of the demo dataset from the product rule are never hidden.
        value_labels: dict[str, dict] = {
            "KPI-006": {"code": "CALCULATED_NOT_FINANCE_VALIDATED", "rule": "PRD v1.1 M-03",
                        "en": "calculated, not finance-validated",
                        "de": "berechnet, nicht vom Controlling validiert",
                        "detail": "Computed from contract price deltas; no finance_controller validation workflow "
                                  "exists yet (FR-PCM-002, planned Phase 8; PRD M-03)."},
            "KPI-008": {"code": "DEMO_APPROXIMATION", "rule": "PRD v1.1 M-02",
                        "en": "demo approximation", "de": "Demo-Näherung",
                        "detail": f"Demo POs have no release timestamp: PO creation date used as flagged fallback "
                                  f"for all {n_cycle_fallback} converted requisitions in the period."},
            "KPI-009": {"code": "DEMO_APPROXIMATION", "rule": "PRD v1.1 M-01",
                        "en": "demo approximation", "de": "Demo-Näherung",
                        "detail": f"Demo has no supplier confirmation dates: confirmed date approximated as requested "
                                  f"date + {OTD_CONFIRMED_PROXY_DAYS} days; tolerance {OTD_TOLERANCE_DAYS} days (tenant default)."},
        }
        out = []
        for (kid, en, de, unit, fmt, pol, target, tol, fn, has_trend, by_plant, src, owner, secondary) in defs:
            v = fn(YTD_START, YTD_END, None)
            cmp_v = fn(PY_START, PY_END, None) if has_trend else None
            if v is None:
                rag = "NO_DATA"
            elif pol == "neutral":
                rag = "INFO"
            elif pol == "higher_is_better":
                rag = "GREEN" if v >= target else ("AMBER" if v >= target - tol else "RED")
            else:
                rag = "GREEN" if v <= target else ("AMBER" if v <= target + tol else "RED")
            direction = "N/A"
            if v is not None and cmp_v is not None:
                d = v - cmp_v
                if abs(d) <= abs(cmp_v) * .01:
                    direction = "STABLE"
                elif pol == "neutral":
                    direction = "UP" if d > 0 else "DOWN"
                else:
                    direction = "IMPROVING" if (d > 0) == (pol == "higher_is_better") else "WORSENING"
            trend = []
            if has_trend:
                for ym in MONTHS[12:]:
                    trend.append({"month": mkey(ym), "value": fn(month_first(ym), month_last(ym), None)})
            out.append({
                "id": kid, "name_en": en, "name_de": de, "unit": unit, "display_format": fmt, "polarity": pol,
                "target": target, "amber_tolerance": tol, "value": v,
                "secondary": secondary,
                "period": "FY2026 YTD (2026-01-01..2026-11-30)" if has_trend else "Snapshot as of 2026-11-30",
                "comparison_value": cmp_v,
                "comparison_period": "FY2025 same period (2025-01-01..2025-11-30)" if has_trend else None,
                "delta": None if cmp_v is None or v is None else round(v - cmp_v, 2),
                "trend_direction": direction, "status": rag,
                "by_plant": {pid: fn(YTD_START, YTD_END, pid) for pid in PLANT_IDS} if by_plant else None,
                "trend": trend,
                "trend_note": None if has_trend else "Snapshot KPI: no monthly history in the demo dataset",
                "value_label": value_labels.get(kid),
                "owner_persona": owner, "source_files": src,
            })
        self.kpis = {"as_of": iso(AS_OF), "fiscal_year": "FY2026 (calendar year)",
                     "rag_rule": "higher_is_better: GREEN >= target, AMBER >= target - tolerance, else RED; "
                                 "lower_is_better mirrored; neutral -> INFO",
                     "kpis": out}

    # ------------------------------------------------------------------ assemble
    def run(self) -> dict[str, dict]:
        self.build_cube_spend()
        self.build_suppliers()
        self.build_contracts()
        self.build_cube()
        self.build_pos()
        self.build_prs()
        self.prs_conv = [dict(r, _po_created=next(p["created_date"] for p in self.pos if p["po_number"] == r["po_number"]))
                         for r in self.prs if r["status"] == "CONVERTED_TO_PO"]
        self.build_invoices()
        self.close_pos()
        self.finish_suppliers()
        self.build_dq()
        self.build_runs()
        self.build_ai()
        self.build_kpis()
        return self.assemble()

    def assemble(self) -> dict[str, dict]:
        def clean(rows: list[dict]) -> list[dict]:
            res = []
            for r in rows:
                c = {k: v for k, v in r.items() if not k.startswith("_")}
                if "lines" in c:
                    c["lines"] = [{k: v for k, v in ln.items() if not k.startswith("_")} for ln in c["lines"]]
                res.append(c)
            return res

        tenant = {
            "tenant": {"id": "t-nordic-marine", "name": TENANT_NAME, "fictional": True, "industry": "Shipbuilding & marine equipment",
                       "headquarters": "Kiel, DE", "employees": 2400, "revenue_eur": 480_000_000,
                       "fiscal_year": {"type": "CALENDAR", "current": "FY2026", "start_month": 1},
                       "base_currency": "EUR", "reporting_currencies": ["EUR"], "locales": ["de-DE", "en-GB"],
                       "erp": {"system": "SAP S/4HANA", "mode": "MOCK", "client": "100"}},
            "company_codes": COMPANY_CODES,
            "purchasing_organisation": {"code": "NM00", "name": "Nordic Marine purchasing (central)",
                                        "company_codes": ["NM01", "NM02"]},
            "plants": PLANTS,
            "org_units": [{"id": i, "parent_id": p, "type": t, "name_en": en, "name_de": de} for i, p, t, en, de in ORG_UNITS],
            "cost_centres": [{"id": f"{PLANT_CODE[p]}-{f[0]}", "plant_id": p, "function_code": f[0], "name_en": f[1],
                              "name_de": f[2], "manager_user_id": PLANT_MANAGER[p]} for p in PLANT_IDS for f in FUNCS],
            "users": [{"id": u[0], "display_name": u[1], "role": u[2], "rbac_role": RBAC_ROLE[u[2]], "persona_id": u[3], "org_unit_id": u[4],
                       "plant_id": u[5], "category_responsibility": u[6], "approval_limit_eur": u[7],
                       "approver_attribute": u[7] is not None or u[0] in ROLE_APPROVER.values(), "fictional": True}
                      for u in USERS],
            "approval_policy": {"currency": "EUR", "source": "ODR-003 D1 (product default, tenant-configurable)",
                                "levels": [{"level": n + 1, "band": APPROVAL_BAND[r], "role": r, "applies_above_eur": b,
                                            "parallel_with_role": "PROCUREMENT_MANAGER" if r == "FINANCE_CONTROLLER" else None}
                                           for n, (b, r) in enumerate(APPROVAL_LEVELS)],
                                "catalogue_auto_approval": "Band A only: all lines catalogue/framework items, qualified supplier, budget available",
                                "buyer_is_approver": False,
                                "note": "Level 1 always applies; higher levels are added when the amount exceeds the bound. "
                                        "Bands A-E per ODR-003 D1 are in force. Band E (EXECUTIVE) is approved by an executive holding "
                                        "the board_approver attribute (CISO decision, RBAC matrix section 5.3); the ODR-003 "
                                        "fallback (finance controller with board-level limit) is not used by this tenant."},
            "fx_rates": [{"currency": c, "eur_per_unit": v, "rate_date": d, "source": "synthetic fixed rate"}
                         for c, (v, d) in FX.items()],
        }
        cats = {"code_system": "eCl@ss-style codes (illustrative; NOT mapped to an official eCl@ss release)",
                "categories": [{"id": c["id"], "level": 1, "parent_id": None, "code": c["code"], "name_en": c["en"],
                                "name_de": c["de"], "type": c["type"], "category_manager_user_id": c["cm"],
                                "typical_lead_time_days": c["lead"]} for c in CATS] +
                              [{"id": l2["id"], "level": 2, "parent_id": c["id"], "code": l2["code"], "name_en": l2["en"],
                                "name_de": l2["de"], "keywords": l2["kw"]} for c in CATS for l2 in c["l2"]]}
        sup_rows = clean(self.sup)
        ctr_rows = clean(self.contracts)
        po_rows = clean(self.pos)
        inv_rows = clean(self.invoices)
        fy = {y: round(sum(r["spend_eur"] for r in self.cube if r["fiscal_year"] == y)) for y in (2024, 2025, 2026)}
        files = {
            "tenant.json": ({**tenant}, "Tenant master data: company, plants, org units, cost centres, demo users, approval policy, FX rates.", None,
                            ["Users are fictional demo personas aligned with docs/product/prd.md section 3 where persona_id is set."]),
            "categories.json": (cats, "Two-level category tree with eCl@ss-style codes and classification keywords.",
                                len(cats["categories"]), None),
            "suppliers.json": ({"suppliers": sup_rows,
                                "tail": {"supplier_count": TAIL_SUPPLIER_COUNT, "spend_share_pct": TAIL_SHARE * 100,
                                         "note": "Long-tail vendors are aggregated, not listed individually."}},
                               "Managed supplier base with risk, ESG, performance and spend.", len(sup_rows),
                               ["Spend figures are allocated from the full-ledger cube (spend_monthly.json); listed suppliers cover 85 % of spend.",
                                "OTD % is computed from delivered PO lines in purchase_orders.json (LTM); quality ppm from simulated LTM receipts.",
                                "VAT IDs and IBANs are masked placeholders of random strings; no real identifiers exist in this dataset."]),
            "contracts.json": ({"contracts": ctr_rows}, "Framework, service and freight contracts.", len(ctr_rows), None),
            "purchase_orders.json": ({"purchase_orders": po_rows}, "Sample of purchase orders over 24 months (Dec 2024 - Nov 2026).",
                                     len(po_rows), ["This is a representative drill-down sample, not the full ledger: PO totals do not add up to spend_monthly.json.",
                                                    "PO numbers, SAP document types and outline agreements are MOCK identifiers."]),
            "requisitions.json": ({"requisitions": self.prs}, "Purchase requisitions of the last ~6 months incl. pending approvals.",
                                  len(self.prs), None),
            "invoices.json": ({"invoices": inv_rows}, "Supplier invoices incl. 3-way-match exceptions, duplicates and non-PO invoices.",
                              len(inv_rows), None),
            "spend_monthly.json": ({"spend_basis": "ADDRESSABLE_EXTERNAL_SPEND_NET",
                                    "fy_totals_eur": {str(k): v for k, v in fy.items()}, "rows": self.cube},
                                   "Full-ledger spend cube: 24 months x 3 plants x 10 L1 categories (EUR).", len(self.cube),
                                   ["FY2024 contains December 2024 only; FY2026 is year-to-date (Jan-Nov).",
                                    "spend_eur = addressable external spend, net of VAT; excludes intercompany, taxes/duties, "
                                    "payroll, donations and pass-through items (glossary #123)."]),
            "kpis.json": (self.kpis, "Computed KPI values, targets, RAG status and 12-month trend.", len(self.kpis["kpis"]), None),
            "dq_issues.json": (self.dq, "Data-quality run over a simulated import; rules executed by the generator against this dataset.",
                               len(self.dq["issues"]), None),
            "integration_runs.json": (self.runs, "Integration catalogue and 14 days of run history. Every record is MOCK.",
                                      len(self.runs["runs"]), ["No external system was contacted. All runs are simulated."]),
            "ai_insights.json": ({"evaluation": {"classification_placeholder_accuracy":
                                                 f"{self.ai_eval['classification_correct']}/{self.ai_eval['classification_lines']}"},
                                  "insights": self.ai},
                                 "Synthetic AI insights: classification suggestions, anomalies, risk signals, savings opportunities.",
                                 len(self.ai), ["All insights are rule-generated placeholders labelled ai_generated=true, source=synthetic; no model was used.",
                                                "_eval fields hold ground truth for evaluation and must not be displayed to end users."]),
        }
        result = {}
        for name, (body, desc, count, notes) in files.items():
            result[name] = {"_meta": meta(name, desc, count, notes), **body}
        return result


def meta(file: str, description: str, count: int | None, notes: list[str] | None) -> dict:
    m: dict[str, Any] = {"synthetic": True, "tenant": TENANT_LABEL, "generator": GENERATOR, "seed": SEED,
                         "schema_version": SCHEMA_VERSION, "as_of": iso(AS_OF), "file": file,
                         "description": description, "base_currency": "EUR",
                         "disclaimer": "Fictional demo data. Companies, persons, identifiers and figures are invented; "
                                       "any resemblance to real entities is coincidental."}
    if count is not None:
        m["record_count"] = count
    if notes:
        m["notes"] = notes
    return m


def serialise(obj: dict) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def summary(b: Builder, files: dict[str, dict], blobs: dict[str, bytes]) -> list[str]:
    out = [f"ProcureIQ demo data generator | tenant: {TENANT_LABEL} | seed {SEED} | as_of {iso(AS_OF)}", ""]
    out.append("Files:")
    for name, blob in blobs.items():
        out.append(f"  {name:<24} records={files[name]['_meta'].get('record_count', '-')!s:<5} bytes={len(blob):<8} "
                   f"sha256={hashlib.sha256(blob).hexdigest()[:16]}")
    fy = files["spend_monthly.json"]["fy_totals_eur"]
    out += ["", "Spend (full-ledger cube):",
            f"  FY2025 total spend      EUR {fy['2025']:>13,}  ({100 * fy['2025'] / 480e6:.1f} % of EUR 480 M revenue)",
            f"  FY2026 YTD (Jan-Nov)    EUR {fy['2026']:>13,}",
            f"  Dec 2024 (FY2024 part)  EUR {fy['2024']:>13,}"]
    po_total = sum(p["net_amount_eur"] for p in b.pos)
    out.append(f"  PO sample total (24 m)  EUR {po_total:>13,.0f}  ({100 * po_total / (fy['2025'] + fy['2026'] + fy['2024']):.1f} % of 24-month spend)")
    listed = sum(s["spend_fy2025_eur"] for s in b.sup)
    out.append(f"  Listed suppliers FY2025 EUR {listed:>13,}  ({100 * listed / fy['2025']:.1f} % of FY2025 spend)")
    cnt = lambda rows, key: ", ".join(f"{k}={v}" for k, v in sorted(_count(rows, key).items()))  # noqa: E731
    out += ["", "Distributions:",
            f"  suppliers.status        {cnt(b.sup, 'status')}",
            f"  suppliers.risk_level    {cnt(b.sup, 'risk_level')}",
            f"  contracts.status        {cnt(b.contracts, 'status')}",
            f"  purchase_orders.status  {cnt(b.pos, 'status')}",
            f"  requisitions.status     {cnt(b.prs, 'status')}",
            f"  invoices.status         {cnt(b.invoices, 'status')}",
            f"  invoices.exception_type {cnt([i for i in b.invoices if i['exception_type']], 'exception_type')}",
            f"  dq rules / issues       {len(b.dq['rules'])} / {len(b.dq['issues'])}  (DQ score {b.dq['run']['dq_score_pct']} %)",
            f"  integration runs        {cnt(b.runs['runs'], 'status')}  (all mode=MOCK: {all(r['mode'] == 'MOCK' for r in b.runs['runs'])})",
            f"  ai_insights.type        {cnt(b.ai, 'type')}"]
    out += ["", "KPIs (FY2026 YTD or snapshot):"]
    for k in b.kpis["kpis"]:
        out.append(f"  {k['id']} {k['name_en']:<36} value={k['value']!s:<12} target={k['target']!s:<11} "
                   f"status={k['status']:<6} trend={k['trend_direction']}")
    out += ["", "Plausibility checks:"]
    checks = [
        ("FY2025 spend within EUR 250-300 M", 250e6 <= fy["2025"] <= 300e6),
        ("suppliers ~60", len(b.sup) == 60),
        ("contracts ~40", 35 <= len(b.contracts) <= 45),
        ("purchase orders ~600", 580 <= len(b.pos) <= 620),
        ("requisitions ~120", 110 <= len(b.prs) <= 130),
        ("invoices ~550 (500-600)", 500 <= len(b.invoices) <= 600),
        ("pending approvals present", any(r["status"] == "PENDING_APPROVAL" for r in b.prs)),
        ("match exceptions present", any(i["exception_type"] for i in b.invoices)),
        ("every integration run is MOCK", all(r["mode"] == "MOCK" for r in b.runs["runs"])),
        ("every AI insight ai_generated+synthetic", all(x["ai_generated"] and x["source"] == "synthetic" for x in b.ai)),
        ("every file has _meta.synthetic=true", all(f["_meta"]["synthetic"] is True for f in files.values())),
        ("PO sample < full-ledger spend", po_total < fy["2025"] + fy["2026"]),
        ("no unmasked IBAN-like strings", not any(_looks_like_iban(blob) for blob in blobs.values())),
    ]
    for label, ok in checks:
        out.append(f"  [{'PASS' if ok else 'FAIL'}] {label}")
    out += [f"  {line}" for line in b.log]
    b.checks_ok = all(ok for _, ok in checks)  # type: ignore[attr-defined]
    return out


def _count(rows: list[dict], key: str) -> dict[str, int]:
    res: dict[str, int] = {}
    for r in rows:
        res[str(r[key])] = res.get(str(r[key]), 0) + 1
    return res


def _looks_like_iban(blob: bytes) -> bool:
    """True if an unmasked IBAN shape appears anywhere in the file (same regex as --validate)."""
    return IBAN_RE.search(blob.decode("utf-8")) is not None


EXPECTED_FILES = ["tenant.json", "categories.json", "suppliers.json", "contracts.json", "purchase_orders.json",
                  "requisitions.json", "invoices.json", "spend_monthly.json", "kpis.json", "dq_issues.json",
                  "integration_runs.json", "ai_insights.json"]
# Unmasked IBAN shape anywhere in the text: 2 letters, 2 digits, then 11-30 alphanumerics (optionally space-grouped).
IBAN_RE = re.compile(r"\b[A-Z]{2}[0-9]{2}(?: ?[A-Z0-9]){11,30}\b")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def validate(out_dir: Path) -> int:
    """Independent read-back validation of the files on disk (does not regenerate)."""
    lines: list[str] = [f"Validation of {out_dir.as_posix()} (read back from disk, generator not re-run)", ""]
    results: list[tuple[str, bool, str]] = []

    def check(label: str, ok: bool, detail: str = "") -> None:
        results.append((label, ok, detail))

    data: dict[str, Any] = {}
    texts: dict[str, str] = {}
    lines.append("Files and checksums (sha256):")
    for name in EXPECTED_FILES:
        path = out_dir / name
        check(f"{name} exists", path.exists())
        if not path.exists():
            continue
        raw = path.read_bytes()
        texts[name] = raw.decode("utf-8")
        data[name] = json.loads(texts[name])
        lines.append(f"  {hashlib.sha256(raw).hexdigest()}  {name}  ({len(raw)} bytes)")
    extra = sorted(p.name for p in out_dir.glob("*.json") if p.name not in EXPECTED_FILES)
    check("no unexpected files", not extra, ", ".join(extra))
    lines.append("")

    for name, d in data.items():
        m = d.get("_meta", {})
        check(f"{name}: _meta.synthetic is true", m.get("synthetic") is True)
        check(f"{name}: _meta.tenant names fictional tenant",
              TENANT_NAME in str(m.get("tenant")) and "fictional" in str(m.get("tenant")), str(m.get("tenant")))
        check(f"{name}: _meta.generator and seed", m.get("generator") == GENERATOR and m.get("seed") == SEED,
              f"{m.get('generator')} / {m.get('seed')}")

    def rows(name: str, key: str) -> list[dict]:
        return data.get(name, {}).get(key, [])

    sup, ctr, po = rows("suppliers.json", "suppliers"), rows("contracts.json", "contracts"), rows("purchase_orders.json", "purchase_orders")
    pr, inv = rows("requisitions.json", "requisitions"), rows("invoices.json", "invoices")
    cube, kpis = rows("spend_monthly.json", "rows"), rows("kpis.json", "kpis")
    dq, runs = rows("dq_issues.json", "issues"), rows("integration_runs.json", "runs")
    integ, ai = rows("integration_runs.json", "integrations"), rows("ai_insights.json", "insights")
    cats = rows("categories.json", "categories")

    lines.append("Record counts (target in brackets):")
    for label, n, lo, hi, tgt in [("suppliers", len(sup), 55, 65, "~60"), ("contracts", len(ctr), 35, 45, "~40"),
                                  ("purchase_orders", len(po), 570, 630, "~600"), ("requisitions", len(pr), 110, 130, "~120"),
                                  ("invoices", len(inv), 500, 600, "~550"), ("kpis", len(kpis), 15, 99, ">=15"),
                                  ("spend_monthly rows", len(cube), 720, 720, "24x3x10=720"),
                                  ("categories", len(cats), 1, 999, "-"), ("dq_issues", len(dq), 1, 9999, "-"),
                                  ("integration_runs", len(runs), 1, 9999, "-"), ("ai_insights", len(ai), 1, 9999, "-")]:
        lines.append(f"  {label:<22} {n:>5}  [{tgt}]")
        check(f"count {label} within {lo}-{hi}", lo <= n <= hi, str(n))
    months = sorted({r["month"] for r in cube})
    po_months = sorted({p["created_date"][:7] for p in po})
    check("spend cube spans 24 months", len(months) == 24, f"{months[0] if months else '-'}..{months[-1] if months else '-'}")
    check("purchase orders span 24 months", len(po_months) == 24, f"{po_months[0] if po_months else '-'}..{po_months[-1] if po_months else '-'}")
    lines.append("")

    fy25 = sum(r["spend_eur"] for r in cube if r["fiscal_year"] == 2025)
    ytd26 = sum(r["spend_eur"] for r in cube if r["fiscal_year"] == 2026)
    ltm = sum(r["spend_eur"] for r in cube if r["month"] >= "2025-12")
    po_tot = sum(p["net_amount_eur"] for p in po)
    inv_tot = sum(i["net_amount_eur"] for i in inv)
    lines += ["Totals (EUR, addressable external spend net of VAT):",
              f"  FY2025 (Jan-Dec 2025)        {fy25:>16,.2f}",
              f"  LTM (Dec 2025-Nov 2026)      {ltm:>16,.2f}",
              f"  FY2026 YTD (Jan-Nov 2026)    {ytd26:>16,.2f}",
              f"  PO sample, 24 months         {po_tot:>16,.2f}  (drill-down sample, not the ledger)",
              f"  Invoice sample net           {inv_tot:>16,.2f}",
              f"  Exceptions in invoices       {sum(1 for i in inv if i['exception_type'])} "
              f"(open {sum(1 for i in inv if i['status'] == 'EXCEPTION')})", ""]
    check("FY2025 addressable spend within EUR 250-300 M", 250e6 <= fy25 <= 300e6, f"{fy25:,.0f}")
    check("LTM addressable spend within EUR 250-300 M", 250e6 <= ltm <= 300e6, f"{ltm:,.0f}")
    check("cube rows: spend = po + non-po", all(abs(r["spend_eur"] - r["po_spend_eur"] - r["non_po_spend_eur"]) < 0.02 for r in cube))
    check("cube rows: L2 split sums to L1", all(abs(sum(r["by_l2"].values()) - r["spend_eur"]) < 0.1 for r in cube))
    check("invoice match exceptions present", any(i["exception_type"] for i in inv))

    sup_ids, po_ids = {s["id"] for s in sup}, {p["po_number"] for p in po}
    ctr_ids, inv_ids = {k["id"] for k in ctr}, {i["id"] for i in inv}
    l1_ids = {c["id"] for c in cats if c["level"] == 1}
    check("unique ids (suppliers, contracts, POs, PRs, invoices)",
          len(sup_ids) == len(sup) and len(ctr_ids) == len(ctr) and len(po_ids) == len(po)
          and len({r["id"] for r in pr}) == len(pr) and len(inv_ids) == len(inv))
    check("RI: PO.supplier_id -> suppliers", all(p["supplier_id"] in sup_ids for p in po))
    check("RI: PO.contract_id -> contracts", all(p["contract_id"] in ctr_ids for p in po if p["contract_id"]))
    check("RI: PO.category_l1 -> categories", all(p["category_l1"] in l1_ids for p in po))
    check("RI: contract.supplier_id -> suppliers", all(k["supplier_id"] in sup_ids for k in ctr))
    check("RI: invoice.supplier_id -> suppliers", all(i["supplier_id"] in sup_ids for i in inv))
    check("RI: invoice.po_number -> POs", all(i["po_number"] in po_ids for i in inv if i["po_number"]))
    check("RI: invoice.duplicate_of -> invoices", all(i["duplicate_of_invoice_id"] in inv_ids for i in inv if i["duplicate_of_invoice_id"]))
    check("RI: requisition.po_number -> POs", all(r["po_number"] in po_ids for r in pr if r["po_number"]))
    check("RI: PO.requisition_id -> requisitions", all(p["requisition_id"] in {r["id"] for r in pr} for p in po if p["requisition_id"]))

    users = {u["id"]: u for u in data.get("tenant.json", {}).get("users", [])}
    steps = [(r, s) for r in pr for s in r["approval_steps"] if s.get("approver_id")]
    # P12-S-8 regression guard: independent of the generator's RBAC_ROLE table.
    bad_roles = [f"{u['id']}:{u['role']}->{u['rbac_role']}" for u in users.values()
                 if u["rbac_role"] not in RBAC_CATALOGUE.values()
                 or u["rbac_role"] != (RBAC_CATALOGUE.get(u["role"]) or RBAC_NON_CATALOGUE.get(u["role"]))]
    check("RBAC: every user rbac_role is a catalogue code matching the job title",
          bool(users) and not bad_roles, ", ".join(bad_roles) or f"{len(users)} users")
    matrix = ROOT / "docs" / "security" / "rbac-matrix.md"
    doc_cat = dict((m, c) for c, m in re.findall(r"^\| ([A-Z]{2,3}) \| `([a-z_]+)` \|", matrix.read_text(encoding="utf-8"),
                                                re.M)) if matrix.exists() else {}
    doc_cat.pop("platform_operator", None)  # platform role (section 1.3), not a tenant role
    check("RBAC: role catalogue matches docs/security/rbac-matrix.md section 1.1", doc_cat == RBAC_CATALOGUE,
          f"{len(doc_cat)} roles in matrix" if doc_cat == RBAC_CATALOGUE else
          f"diff {sorted(set(doc_cat.items()) ^ set(RBAC_CATALOGUE.items()))}")
    check("RBAC: no approval step assigned to an AUD/TA user",
          all(users[s["approver_id"]]["rbac_role"] not in ("AUD", "TA") for _, s in steps), f"{len(steps)} steps")
    check("ODR-003 D1: buyer (OPB/STB) is never an approver",
          all(users[s["approver_id"]]["rbac_role"] not in ("OPB", "STB") for _, s in steps))
    check("ODR-003 D1: executive approves only in band E (> EUR 1 M)",
          all(r["estimated_amount_eur"] > 1_000_000 and s["band"] == "E"
              for r, s in steps if users[s["approver_id"]]["rbac_role"] == "EXE"))
    check("ODR-003 D1: band D/E routes include parallel FIN step",
          all(any(s["role"] == "FINANCE_CONTROLLER" for s in r["approval_steps"])
              for r in pr if r["estimated_amount_eur"] > 250_000 and r["status"] not in ("DRAFT", "CANCELLED")))
    check("SoD: approver is never the requester", all(s["approver_id"] != r["requester_id"] for r, s in steps))
    autos = [(r, s) for r in pr for s in r["approval_steps"] if s["status"] == "AUTO_APPROVED"]
    check("ODR-003 D1: auto-approval only band A, <= EUR 5,000, catalogue lines only",
          bool(autos) and all(r["estimated_amount_eur"] <= 5_000 and s["band"] == "A" and len(r["approval_steps"]) == 1
                              and all(i["material_group"] in CATALOGUE_L2 for i in r["items"]) for r, s in autos),
          f"{len(autos)} auto-approved")
    check("approval bands match ODR-003 D1 (5k / 25k / 250k / 1M)",
          [lv["applies_above_eur"] for lv in data.get("tenant.json", {}).get("approval_policy", {}).get("levels", [])]
          == [0, 5_000, 25_000, 250_000, 1_000_000])
    check("plant codes are not company-code-like (1000/2000/3000)",
          all(p["erp_plant_code"] not in ("1000", "2000", "3000") and p["erp_plant_code"] != p["company_code"]
              for p in data.get("tenant.json", {}).get("plants", [])))
    check("ODR-003 D2: no resolution text says 'approved by buyer'",
          not any("by buyer" in (i.get("resolution") or "").lower() for i in inv))
    cls = [x for x in ai if x["type"] == "CLASSIFICATION_SUGGESTION"]
    check("ODR-003 D4: classification bands 0.90 / 0.60 applied, none auto-applied",
          all(x["confidence_band"] == ("HIGH" if x["confidence"] >= .9 else "MEDIUM" if x["confidence"] >= .6 else "LOW")
              and x["applied"] is False and x["requires_human_confirmation"] is True
              and x["suggestion_displayed"] == (x["confidence"] >= .6) for x in cls), f"{len(cls)} suggestions")
    check("every integration run mode == MOCK", bool(runs) and all(r.get("mode") == "MOCK" for r in runs), f"{len(runs)} runs")
    check("every integration catalogue entry mode == MOCK", bool(integ) and all(r.get("mode") == "MOCK" for r in integ))
    check("every AI insight ai_generated == true", bool(ai) and all(x.get("ai_generated") is True for x in ai))
    check("every AI insight source == synthetic", bool(ai) and all(x.get("source") == "synthetic" for x in ai))
    check("every AI insight requires human review", all(x.get("human_review_required") is True for x in ai))
    check("all suppliers flagged fictional", all(s.get("fictional") is True for s in sup))
    check("all users flagged fictional", all(u.get("fictional") is True for u in data.get("tenant.json", {}).get("users", [])))
    kmap = {k.get("id"): k for k in kpis}
    want_labels = {"KPI-006": ("CALCULATED_NOT_FINANCE_VALIDATED", "calculated, not finance-validated"),
                   "KPI-008": ("DEMO_APPROXIMATION", "demo approximation"),
                   "KPI-009": ("DEMO_APPROXIMATION", "demo approximation")}
    check("PRD M-01..M-03: KPI-006/008/009 carry required value_label (en+de)",
          all((kmap.get(kid, {}).get("value_label") or {}).get("code") == code
              and (kmap.get(kid, {}).get("value_label") or {}).get("en") == en
              and (kmap.get(kid, {}).get("value_label") or {}).get("de") for kid, (code, en) in want_labels.items()))
    check("value_label only on KPI-006/008/009",
          all(k.get("value_label") is None for k in kpis if k.get("id") not in want_labels))
    check("KPI-011 German name = glossary #130 'First-Time-Match-Quote'",
          kmap.get("KPI-011", {}).get("name_de") == "First-Time-Match-Quote")
    check("every KPI has value, target, polarity, owner",
          all(k.get("value") is not None and k.get("target") is not None and k.get("polarity") and k.get("owner_persona") for k in kpis))

    lines.append("Sensitive-pattern scan (full text of every file):")
    hits = {n: IBAN_RE.findall(t) for n, t in texts.items()}
    n_hits = sum(len(v) for v in hits.values())
    lines.append(f"  regex unmasked IBAN-like  {IBAN_RE.pattern}")
    lines.append(f"  matches: {n_hits}" + ("" if not n_hits else "  " + repr({k: v[:5] for k, v in hits.items() if v})))
    masked = [s["iban_masked"] for s in sup]
    lines.append(f"  masked IBAN placeholders in suppliers.json: {len(masked)} (example: {masked[0] if masked else '-'})")
    emails = {n: EMAIL_RE.findall(t) for n, t in texts.items()}
    n_mail = sum(len(v) for v in emails.values())
    lines.append(f"  e-mail address matches: {n_mail}")
    lines.append("")
    # Positive control: the regex must flag the published ISO 13616 example IBAN (grouped and compact)
    # and must not flag our masked placeholders; otherwise a zero-match result would be meaningless.
    controls = {"DE89 3704 0044 0532 0130 00": True, "DE89370400440532013000": True,
                mask_iban("DE", "3000"): False, mask_iban("NO", "1234"): False}
    check("IBAN regex positive/negative control", all(bool(IBAN_RE.search(k)) == v for k, v in controls.items()),
          "flags ISO example IBAN, ignores masked placeholders")
    check("no unmasked IBAN-like strings in any file", n_hits == 0, str(n_hits))
    check("every iban_masked hides all but country and last 4", all(sum(ch.isdigit() for ch in m) == 4 for m in masked))
    check("no raw VAT IDs (only masked)", all(s["vat_id_masked"] is None or "*" in s["vat_id_masked"] for s in sup))
    check("no e-mail addresses in data", n_mail == 0, str(n_mail))

    lines.append("Checks:")
    for label, ok, detail in results:
        lines.append(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))
    failed = sum(1 for _, ok, _ in results if not ok)
    lines.append("")
    lines.append(f"Validation result: {'PASS' if not failed else 'FAIL'} ({len(results) - failed}/{len(results)} checks passed)")
    for line in lines:
        print(line)
    return 1 if failed else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--verify", action="store_true", help="regenerate in memory and compare with files on disk")
    ap.add_argument("--validate", action="store_true", help="read files back from disk and run validation checks")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if args.validate:
        return validate(args.out)
    b = Builder()
    files = b.run()
    blobs = {name: serialise(obj) for name, obj in files.items()}
    if args.verify:
        bad = 0
        for name, blob in blobs.items():
            path = args.out / name
            same = path.exists() and path.read_bytes() == blob
            bad += not same
            print(f"  {'IDENTICAL' if same else 'DIFFERENT'}  {name}  sha256={hashlib.sha256(blob).hexdigest()[:16]}")
        print(f"Determinism check: {'PASS' if not bad else 'FAIL'} ({len(blobs) - bad}/{len(blobs)} files byte-identical)")
        return 1 if bad else 0
    args.out.mkdir(parents=True, exist_ok=True)
    for name, blob in blobs.items():
        (args.out / name).write_bytes(blob)
    for line in summary(b, files, blobs):
        print(line)
    try:
        shown = args.out.resolve().relative_to(ROOT)
    except ValueError:
        shown = args.out
    print(f"\nWrote {len(blobs)} files to {shown.as_posix()}")
    return 0 if b.checks_ok else 2  # type: ignore[attr-defined]


if __name__ == "__main__":
    raise SystemExit(main())
