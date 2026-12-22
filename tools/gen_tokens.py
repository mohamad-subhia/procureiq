"""Design token generator for ProcureIQ (P1-003, owner ux-ui-lead).

Single source -> design/tokens/tokens.json, design/tokens/tokens.css and the
WCAG contrast report. Run from the repo root:  python tools/gen_tokens.py . [--write]
Phase 2 (frontend-lead, review D-04): --check mode for CI, tests, Tailwind preset output.
"""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])

# ---------------------------------------------------------------- primitives
P = {
    "neutral": {  # "Basalt" - cool, slightly blue-green grey
        "0": "#FFFFFF", "25": "#F9FAFB", "50": "#F3F5F7", "100": "#E7EBEF",
        "200": "#D3D9DF", "300": "#B4BEC7", "400": "#8A96A3", "500": "#5A6571",
        "600": "#4A5561", "700": "#3A434D", "800": "#272E36", "850": "#1D232A",
        "900": "#151A20", "950": "#0E1217", "1000": "#080B0E",
    },
    "petrol": {  # brand primary - "Harbour Petrol"
        "50": "#EAF5F7", "100": "#CCE7EC", "200": "#9DD0D9", "300": "#63B2C0",
        "400": "#2E93A5", "500": "#0F7A8E", "600": "#0A6578", "700": "#0B5262",
        "800": "#0D4250", "900": "#0E3540", "950": "#08222A",
    },
    "fjord": {  # brand accent - indigo "Fjord"
        "50": "#EFEFFD", "100": "#DCDCFA", "200": "#BDBDF5", "300": "#9797EE",
        "400": "#7676E4", "500": "#5B5BD6", "600": "#4747BD", "700": "#38389A",
        "800": "#2C2C78", "900": "#22225A",
    },
    "green": {
        "50": "#E8F5EE", "100": "#C8E8D5", "300": "#6CC08F", "400": "#3FA56B",
        "500": "#22904F", "600": "#1A7F45", "700": "#146638", "800": "#0F4F2B",
        "900": "#0B3A20",
    },
    "amber": {
        "50": "#FDF4E3", "100": "#FAE3B5", "300": "#F0B94A", "400": "#E3A21F",
        "500": "#B47800", "600": "#A06C00", "700": "#7F5500", "800": "#5F4000",
        "900": "#3F2B00",
    },
    "red": {
        "50": "#FCECEC", "100": "#F7D0D0", "300": "#EE8A8A", "400": "#E25C5C",
        "500": "#D23A3A", "600": "#BB2A2A", "700": "#9C2222", "800": "#7A1B1B",
        "900": "#561313",
    },
    "blue": {
        "50": "#E9F1FC", "100": "#CBDDF7", "300": "#7FAEF0", "400": "#4F8DE6",
        "500": "#2F72D6", "600": "#1F5FC0", "700": "#184C9C", "800": "#133B78",
        "900": "#0E2A55",
    },
    "purple": {
        "50": "#F4EEFA", "100": "#E4D5F3", "300": "#BC94E2", "400": "#A372D6",
        "500": "#8C52C8", "600": "#7A3FB8", "700": "#632F99", "800": "#4C2475",
        "900": "#361A53",
    },
}

# data-viz -------------------------------------------------------------------
DV_CAT_LIGHT = ["#0F7A8E", "#D0662B", "#5B5BD6", "#2F8F55", "#C0447F", "#8A6A12", "#2D7FC0", "#64707C"]
DV_CAT_DARK = ["#3FB0C4", "#F08A4F", "#8F8FF0", "#55C07F", "#E57AAE", "#CBA640", "#5EA8E8", "#9AA6B2"]
DV_CAT_NAMES = ["petrol", "copper", "fjord", "moss", "berry", "ochre", "sky", "slate"]
DV_SEQ = ["#EAF5F7", "#CCE7EC", "#9DD0D9", "#63B2C0", "#2E93A5", "#0F7A8E", "#0A6578", "#0D4250", "#08222A"]
DV_DIV = ["#8C3A12", "#B8571E", "#E0915F", "#F3CDB2", "#EEF0F1", "#B9DEE5", "#5FB0BF", "#167C8F", "#0B4B59"]

# ------------------------------------------------------------ brand layer
# Tenant-overridable. Values are primitive references or hex.
BRAND = {
    "light": {
        "primary": "{petrol.600}", "primary-hover": "{petrol.700}", "primary-active": "{petrol.800}",
        "on-primary": "{neutral.0}", "subtle": "{petrol.50}", "subtle-strong": "{petrol.100}",
        "text": "{petrol.600}", "accent": "{fjord.500}", "accent-text": "{fjord.600}",
        "chrome-bg": "{petrol.950}", "chrome-fg": "{neutral.0}", "chrome-fg-muted": "{petrol.200}",
        "chrome-hover": "{petrol.900}",
    },
    "dark": {
        "primary": "{petrol.300}", "primary-hover": "{petrol.200}", "primary-active": "{petrol.100}",
        "on-primary": "{neutral.1000}", "subtle": "#0B2B33", "subtle-strong": "#0F3A45",
        "text": "{petrol.300}", "accent": "{fjord.400}", "accent-text": "{fjord.300}",
        "chrome-bg": "{neutral.1000}", "chrome-fg": "{neutral.50}", "chrome-fg-muted": "{neutral.300}",
        "chrome-hover": "{neutral.850}",
    },
}
TENANT = {  # sample: Nordic Marine Industries GmbH (fictional) - deep marine navy + signal orange accent
    "light": {
        "primary": "#14457A", "primary-hover": "#103963", "primary-active": "#0C2D4E",
        "on-primary": "#FFFFFF", "subtle": "#EAF0F8", "subtle-strong": "#CFDDEE",
        "text": "#14457A", "accent": "#C4531A", "accent-text": "#A8440F",
        "chrome-bg": "#0A2340", "chrome-fg": "#FFFFFF", "chrome-fg-muted": "#B4C7DE",
        "chrome-hover": "#123156",
    },
    "dark": {
        "primary": "#8DB4E2", "primary-hover": "#AAC8EC", "primary-active": "#C7DBF3",
        "on-primary": "#080B0E", "subtle": "#0F2238", "subtle-strong": "#16304D",
        "text": "#8DB4E2", "accent": "#F08A4F", "accent-text": "#F4A273",
        "chrome-bg": "#060E18", "chrome-fg": "#F3F5F7", "chrome-fg-muted": "#A9BCD3",
        "chrome-hover": "#102238",
    },
}

# -------------------------------------------------------------- semantic
# Every semantic colour; "{brand.x}" references the (overridable) brand layer.
SEM = {
    "light": {
        "bg-canvas": "{neutral.50}", "bg-surface": "{neutral.0}", "bg-surface-raised": "{neutral.0}",
        "bg-surface-sunken": "{neutral.25}", "bg-subtle": "{neutral.100}", "bg-hover": "{neutral.50}",
        "bg-pressed": "{neutral.100}", "bg-selected": "{brand.subtle}", "bg-selected-strong": "{brand.subtle-strong}",
        "bg-inverse": "{neutral.900}", "bg-overlay": "rgba(8, 11, 14, 0.48)", "bg-disabled": "{neutral.100}",
        "text-primary": "{neutral.900}", "text-secondary": "{neutral.600}", "text-tertiary": "{neutral.500}",
        "text-disabled": "{neutral.400}", "text-inverse": "{neutral.0}", "text-link": "{brand.text}",
        "text-link-hover": "{brand.primary-hover}", "text-brand": "{brand.text}",
        "border-subtle": "{neutral.100}", "border-default": "{neutral.200}", "border-strong": "{neutral.500}",
        "border-input": "{neutral.500}", "border-selected": "{brand.primary}",
        "action-primary-bg": "{brand.primary}", "action-primary-bg-hover": "{brand.primary-hover}",
        "action-primary-bg-active": "{brand.primary-active}", "action-primary-fg": "{brand.on-primary}",
        "action-secondary-bg": "{neutral.0}", "action-secondary-bg-hover": "{neutral.50}",
        "action-secondary-fg": "{neutral.900}", "action-secondary-border": "{neutral.500}",  # A11Y-2: >= 3:1
        "action-ghost-fg": "{brand.text}", "action-ghost-bg-hover": "{brand.subtle}",
        "action-danger-bg": "{red.600}", "action-danger-bg-hover": "{red.700}", "action-danger-fg": "{neutral.0}",
        "focus-ring": "{blue.600}", "focus-ring-inner": "{neutral.0}", "focus-ring-chrome": "{blue.300}",
        # status (locked)
        "status-success-fg": "{green.700}", "status-success-bg": "{green.50}", "status-success-border": "{green.500}",
        "status-success-solid": "{green.600}", "status-success-on-solid": "{neutral.0}",
        "status-warning-fg": "{amber.700}", "status-warning-bg": "{amber.50}", "status-warning-border": "{amber.500}",
        "status-warning-solid": "{amber.500}", "status-warning-on-solid": "{neutral.1000}",
        "status-danger-fg": "{red.700}", "status-danger-bg": "{red.50}", "status-danger-border": "{red.500}",
        "status-danger-solid": "{red.600}", "status-danger-on-solid": "{neutral.0}",
        "status-info-fg": "{blue.700}", "status-info-bg": "{blue.50}", "status-info-border": "{blue.500}",
        "status-info-solid": "{blue.600}", "status-info-on-solid": "{neutral.0}",
        "status-neutral-fg": "{neutral.700}", "status-neutral-bg": "{neutral.100}", "status-neutral-border": "{neutral.400}",
        # capability labels (locked)
        "capability-live-bg": "{green.600}", "capability-live-fg": "{neutral.0}", "capability-live-border": "{green.600}",
        "capability-demo-bg": "{blue.50}", "capability-demo-fg": "{blue.700}", "capability-demo-border": "{blue.500}",
        "capability-planned-bg": "{neutral.100}", "capability-planned-fg": "{neutral.700}", "capability-planned-border": "{neutral.400}",
        "capability-future-bg": "transparent", "capability-future-fg": "{neutral.600}", "capability-future-border": "{neutral.400}",
        # demo-data marker (locked)
        "demo-marker-bg": "{amber.50}", "demo-marker-stripe": "{amber.100}", "demo-marker-fg": "{amber.800}",
        "demo-marker-border": "{amber.500}",
        # agent status (locked) - indicator colour + label text colour
        "agent-working": "{green.500}", "agent-working-fg": "{green.700}",
        "agent-review": "{blue.500}", "agent-review-fg": "{blue.700}",
        "agent-blocked": "{red.500}", "agent-blocked-fg": "{red.700}",
        "agent-available": "{neutral.500}", "agent-available-fg": "{neutral.600}",
        "agent-meeting": "{purple.500}", "agent-meeting-fg": "{purple.700}",
        "agent-completed": "{petrol.500}", "agent-completed-fg": "{petrol.700}",
        "agent-failed": "{red.700}", "agent-failed-fg": "{red.800}",
        "agent-disconnected": "{neutral.800}", "agent-disconnected-fg": "{neutral.700}",
        "agent-unknown": "{amber.500}", "agent-unknown-fg": "{amber.700}",
        # chrome
        "chrome-bg": "{brand.chrome-bg}", "chrome-fg": "{brand.chrome-fg}", "chrome-fg-muted": "{brand.chrome-fg-muted}",
        "chrome-hover": "{brand.chrome-hover}",
        "nav-bg": "{neutral.0}", "nav-item-fg": "{neutral.700}", "nav-item-active-bg": "{brand.subtle}",
        "nav-item-active-fg": "{brand.text}", "nav-item-active-indicator": "{brand.primary}",
        "skeleton-base": "{neutral.100}", "skeleton-shine": "{neutral.50}",
        "tooltip-bg": "{neutral.900}", "tooltip-fg": "{neutral.0}",
        "dv-gridline": "{neutral.100}", "dv-axis": "{neutral.400}", "dv-label": "{neutral.600}",
    },
    "dark": {
        "bg-canvas": "{neutral.950}", "bg-surface": "{neutral.900}", "bg-surface-raised": "{neutral.850}",
        "bg-surface-sunken": "{neutral.1000}", "bg-subtle": "{neutral.800}", "bg-hover": "{neutral.850}",
        "bg-pressed": "{neutral.800}", "bg-selected": "{brand.subtle}", "bg-selected-strong": "{brand.subtle-strong}",
        "bg-inverse": "{neutral.100}", "bg-overlay": "rgba(0, 0, 0, 0.64)", "bg-disabled": "{neutral.850}",
        "text-primary": "{neutral.50}", "text-secondary": "{neutral.300}", "text-tertiary": "{neutral.400}",
        "text-disabled": "{neutral.600}", "text-inverse": "{neutral.900}", "text-link": "{brand.text}",
        "text-link-hover": "{brand.primary-hover}", "text-brand": "{brand.text}",
        "border-subtle": "{neutral.850}", "border-default": "{neutral.800}", "border-strong": "{neutral.400}",
        "border-input": "{neutral.400}", "border-selected": "{brand.primary}",
        "action-primary-bg": "{brand.primary}", "action-primary-bg-hover": "{brand.primary-hover}",
        "action-primary-bg-active": "{brand.primary-active}", "action-primary-fg": "{brand.on-primary}",
        "action-secondary-bg": "{neutral.850}", "action-secondary-bg-hover": "{neutral.800}",
        "action-secondary-fg": "{neutral.50}", "action-secondary-border": "{neutral.400}",  # A11Y-2: >= 3:1
        "action-ghost-fg": "{brand.text}", "action-ghost-bg-hover": "{brand.subtle}",
        "action-danger-bg": "{red.400}", "action-danger-bg-hover": "{red.300}", "action-danger-fg": "{neutral.1000}",
        "focus-ring": "{blue.300}", "focus-ring-inner": "{neutral.1000}", "focus-ring-chrome": "{blue.300}",
        "status-success-fg": "{green.300}", "status-success-bg": "#0E2A1B", "status-success-border": "{green.400}",
        "status-success-solid": "{green.400}", "status-success-on-solid": "{neutral.1000}",
        "status-warning-fg": "{amber.300}", "status-warning-bg": "#2E2108", "status-warning-border": "{amber.400}",
        "status-warning-solid": "{amber.300}", "status-warning-on-solid": "{neutral.1000}",
        "status-danger-fg": "{red.300}", "status-danger-bg": "#341414", "status-danger-border": "{red.400}",
        "status-danger-solid": "{red.400}", "status-danger-on-solid": "{neutral.1000}",
        "status-info-fg": "{blue.300}", "status-info-bg": "#0F2140", "status-info-border": "{blue.400}",
        "status-info-solid": "{blue.400}", "status-info-on-solid": "{neutral.1000}",
        "status-neutral-fg": "{neutral.200}", "status-neutral-bg": "{neutral.800}", "status-neutral-border": "{neutral.500}",
        "capability-live-bg": "{green.400}", "capability-live-fg": "{neutral.1000}", "capability-live-border": "{green.400}",
        "capability-demo-bg": "#0F2140", "capability-demo-fg": "{blue.300}", "capability-demo-border": "{blue.400}",
        "capability-planned-bg": "{neutral.800}", "capability-planned-fg": "{neutral.200}", "capability-planned-border": "{neutral.500}",
        "capability-future-bg": "transparent", "capability-future-fg": "{neutral.300}", "capability-future-border": "{neutral.500}",
        "demo-marker-bg": "#2E2108", "demo-marker-stripe": "#3A2A0B", "demo-marker-fg": "{amber.300}",
        "demo-marker-border": "{amber.500}",
        "agent-working": "{green.400}", "agent-working-fg": "{green.300}",
        "agent-review": "{blue.400}", "agent-review-fg": "{blue.300}",
        "agent-blocked": "{red.400}", "agent-blocked-fg": "{red.300}",
        "agent-available": "{neutral.300}", "agent-available-fg": "{neutral.300}",
        "agent-meeting": "{purple.400}", "agent-meeting-fg": "{purple.300}",
        "agent-completed": "{petrol.400}", "agent-completed-fg": "{petrol.300}",
        "agent-failed": "{red.500}", "agent-failed-fg": "{red.300}",
        "agent-disconnected": "{neutral.400}", "agent-disconnected-fg": "{neutral.400}",
        "agent-unknown": "{amber.400}", "agent-unknown-fg": "{amber.300}",
        "chrome-bg": "{brand.chrome-bg}", "chrome-fg": "{brand.chrome-fg}", "chrome-fg-muted": "{brand.chrome-fg-muted}",
        "chrome-hover": "{brand.chrome-hover}",
        "nav-bg": "{neutral.900}", "nav-item-fg": "{neutral.200}", "nav-item-active-bg": "{brand.subtle}",
        "nav-item-active-fg": "{brand.text}", "nav-item-active-indicator": "{brand.primary}",
        "skeleton-base": "{neutral.800}", "skeleton-shine": "{neutral.850}",
        "tooltip-bg": "{neutral.100}", "tooltip-fg": "{neutral.900}",
        "dv-gridline": "{neutral.800}", "dv-axis": "{neutral.400}", "dv-label": "{neutral.300}",
    },
}

# ------------------------------------------------------- high contrast (D-03)
# Applied on top of SEM when <html data-contrast="more"> or @media (prefers-contrast: more).
# Only neutral text, borders, nav and data-viz chrome change; brand (tenant) and status/capability/agent
# colours keep their AA-guarded values. Targets: neutral text >= 7:1 (SC 1.4.6 AAA), boundaries >= 4.5:1.
# Both themes MUST define the same keys (the CSS cascade relies on it).
HC = {
    "light": {
        "text-secondary": "{neutral.800}", "text-tertiary": "{neutral.700}", "text-disabled": "{neutral.600}",
        "border-subtle": "{neutral.400}", "border-default": "{neutral.500}", "border-strong": "{neutral.800}",
        "border-input": "{neutral.800}", "action-secondary-border": "{neutral.700}", "status-neutral-border": "{neutral.700}",
        "nav-item-fg": "{neutral.900}", "capability-future-fg": "{neutral.800}", "capability-future-border": "{neutral.700}",
        "dv-gridline": "{neutral.300}", "dv-axis": "{neutral.700}", "dv-label": "{neutral.800}",
    },
    "dark": {
        "text-secondary": "{neutral.100}", "text-tertiary": "{neutral.200}", "text-disabled": "{neutral.400}",
        "border-subtle": "{neutral.600}", "border-default": "{neutral.400}", "border-strong": "{neutral.200}",
        "border-input": "{neutral.200}", "action-secondary-border": "{neutral.300}", "status-neutral-border": "{neutral.300}",
        "nav-item-fg": "{neutral.50}", "capability-future-fg": "{neutral.100}", "capability-future-border": "{neutral.300}",
        "dv-gridline": "{neutral.600}", "dv-axis": "{neutral.300}", "dv-label": "{neutral.100}",
    },
}
HC_FOCUS_WIDTH = 3  # px; --piq-border-focus under high contrast
assert HC["light"].keys() == HC["dark"].keys()

LOCKED_PREFIXES = ["status-", "capability-", "demo-marker-", "agent-", "focus-", "text-primary", "text-secondary",
                   "text-tertiary", "bg-canvas", "bg-surface", "border-input", "dv-"]


def resolve(ref, theme, brand_override=None):
    if not ref.startswith("{"):
        return ref
    group, key = ref[1:-1].split(".", 1)
    if group == "brand":
        src = (brand_override or BRAND)[theme]
        return resolve(src[key], theme, brand_override)
    return P[group][key]


# ---------------------------------------------------------------- contrast
def lum(h):
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# (foreground token, background token, kind)  kind: text=4.5, ui=3.0, large=3.0
PAIRS = []
for fg in ["text-primary", "text-secondary", "text-tertiary", "text-link"]:
    for bg in ["bg-canvas", "bg-surface", "bg-surface-raised", "bg-surface-sunken", "bg-subtle", "bg-selected"]:
        PAIRS.append((fg, bg, "text"))
PAIRS += [
    ("text-inverse", "bg-inverse", "text"),
    ("action-primary-fg", "action-primary-bg", "text"),
    ("action-primary-fg", "action-primary-bg-hover", "text"),
    ("action-primary-fg", "action-primary-bg-active", "text"),
    ("action-secondary-fg", "action-secondary-bg", "text"),
    ("action-secondary-fg", "action-secondary-bg-hover", "text"),
    ("action-ghost-fg", "bg-surface", "text"),
    ("action-ghost-fg", "action-ghost-bg-hover", "text"),
    ("action-danger-fg", "action-danger-bg", "text"),
    ("action-danger-fg", "action-danger-bg-hover", "text"),
    ("chrome-fg", "chrome-bg", "text"), ("chrome-fg-muted", "chrome-bg", "text"),
    ("chrome-fg", "chrome-hover", "text"),
    ("nav-item-fg", "nav-bg", "text"), ("nav-item-active-fg", "nav-item-active-bg", "text"),
    ("tooltip-fg", "tooltip-bg", "text"),
    ("dv-label", "bg-surface", "text"),
    ("demo-marker-fg", "demo-marker-bg", "text"), ("demo-marker-fg", "demo-marker-stripe", "text"),
]
for s in ["success", "warning", "danger", "info", "neutral"]:
    PAIRS.append((f"status-{s}-fg", f"status-{s}-bg", "text"))
    PAIRS.append((f"status-{s}-fg", "bg-surface", "text"))
    if s != "neutral":
        PAIRS.append((f"status-{s}-on-solid", f"status-{s}-solid", "text"))
        PAIRS.append((f"status-{s}-solid", "bg-surface", "ui"))
for c in ["live", "demo", "planned", "future"]:
    bgk = f"capability-{c}-bg" if c != "future" else "bg-surface"
    PAIRS.append((f"capability-{c}-fg", bgk, "text"))
    if c == "future":
        PAIRS.append((f"capability-{c}-fg", "bg-canvas", "text"))
for a in ["working", "review", "blocked", "available", "meeting", "completed", "failed", "disconnected", "unknown"]:
    PAIRS.append((f"agent-{a}-fg", "bg-surface", "text"))
    PAIRS.append((f"agent-{a}-fg", "bg-canvas", "text"))
    PAIRS.append((f"agent-{a}", "bg-surface", "ui"))
PAIRS += [
    ("border-input", "bg-surface", "ui"), ("border-input", "bg-canvas", "ui"),
    ("border-strong", "bg-surface", "ui"), ("border-selected", "bg-surface", "ui"),
    ("focus-ring", "bg-surface", "ui"), ("focus-ring", "bg-canvas", "ui"),
    ("focus-ring-chrome", "chrome-bg", "ui"), ("focus-ring-chrome", "chrome-hover", "ui"), ("dv-axis", "bg-surface", "ui"),
    ("action-primary-bg", "bg-surface", "ui"),
    # A11Y-2/-3 (rev 2026-12-04): secondary-button border, chip border (= border-input), progress-track border (= border-strong)
    ("action-secondary-border", "action-secondary-bg", "ui"), ("action-secondary-border", "action-secondary-bg-hover", "ui"),
    ("action-secondary-border", "bg-surface", "ui"), ("action-secondary-border", "bg-canvas", "ui"),
    ("border-input", "bg-subtle", "ui"), ("border-input", "bg-hover", "ui"),
    ("border-strong", "bg-canvas", "ui"), ("border-strong", "bg-hover", "ui"),
]


# High-contrast pairs (checked against SEM merged with HC). kind: aaa = 7:1 text, hc-ui = 4.5:1 boundaries.
HC_PAIRS = []
for fg in ["text-primary", "text-secondary", "text-tertiary"]:
    for bg in ["bg-canvas", "bg-surface", "bg-surface-raised", "bg-surface-sunken", "bg-subtle"]:
        HC_PAIRS.append((fg, bg, "aaa"))
HC_PAIRS += [
    ("nav-item-fg", "nav-bg", "aaa"), ("dv-label", "bg-surface", "aaa"),
    ("capability-future-fg", "bg-surface", "aaa"), ("capability-future-fg", "bg-canvas", "aaa"),
    ("border-input", "bg-surface", "hc-ui"), ("border-input", "bg-canvas", "hc-ui"),
    ("border-strong", "bg-surface", "hc-ui"), ("border-default", "bg-surface", "hc-ui"),
    ("border-default", "bg-canvas", "hc-ui"), ("action-secondary-border", "action-secondary-bg", "hc-ui"),
    ("status-neutral-border", "status-neutral-bg", "hc-ui"), ("capability-future-border", "bg-surface", "hc-ui"),
    ("dv-axis", "bg-surface", "hc-ui"),
    ("focus-ring", "bg-surface", "hc-ui"), ("focus-ring", "bg-canvas", "hc-ui"),
]
REQ = {"text": 4.5, "ui": 3.0, "aaa": 7.0, "hc-ui": 4.5}


def sem_hex(theme, key, brand_override=None, hc=False):
    ref = HC[theme].get(key, SEM[theme][key]) if hc else SEM[theme][key]
    return resolve(ref, theme, brand_override)


def contrast_report():
    lines, fails = [], []
    sets = [("ProcureIQ default", None), ("Tenant nordic-marine (sample override)", TENANT)]
    for label, bo in sets:
        for theme in ["light", "dark"]:
            lines.append(f"\n=== {label} / {theme} theme ===")
            lines.append(f"{'foreground token':34} {'background token':28} {'fg':8} {'bg':8} {'ratio':>7}  req  result")
            for fg, bg, kind in PAIRS:
                if bo is None or "brand" in SEM[theme][fg] + SEM[theme][bg] or fg.startswith(("action-primary", "chrome", "nav-item-active", "text-link", "action-ghost", "border-selected", "focus-ring")):
                    pass
                else:
                    continue  # tenant section: only pairs touched by brand tokens
                f, b = sem_hex(theme, fg, bo), sem_hex(theme, bg, bo)
                if b == "transparent":
                    continue
                r = ratio(f, b)
                req = 4.5 if kind == "text" else 3.0
                ok = r >= req
                lines.append(f"{fg:34} {bg:28} {f:8} {b:8} {r:7.2f}  {req:3.1f}  {'PASS' if ok else 'FAIL'}")
                if not ok:
                    fails.append(f"{label}/{theme}: {fg} on {bg} = {r:.2f} (< {req})")
            # data viz categorical vs surface (graphical objects, 3:1)
            if bo is None:
                cat = DV_CAT_LIGHT if theme == "light" else DV_CAT_DARK
                surf = sem_hex(theme, "bg-surface")
                lines.append(f"-- data-viz categorical vs bg-surface {surf} (graphical, 3:1) --")
                for n, c in zip(DV_CAT_NAMES, cat):
                    r = ratio(c, surf)
                    ok = r >= 3.0
                    lines.append(f"dv-categorical-{n:24} {c:8} {r:7.2f}  3.0  {'PASS' if ok else 'FAIL'}")
                    if not ok:
                        fails.append(f"{theme}: dv {n} {r:.2f}")
    for theme in ["light", "dark"]:
        label = "High contrast (data-contrast=more / prefers-contrast: more)"
        lines.append(f"\n=== {label} / {theme} theme ===")
        lines.append("Requirement in this layer: neutral text 7:1 (SC 1.4.6 AAA), boundaries and focus 4.5:1.")
        lines.append(f"{'foreground token':34} {'background token':28} {'fg':8} {'bg':8} {'ratio':>7}  req  result")
        for fg, bg, kind in HC_PAIRS:
            f, b = sem_hex(theme, fg, hc=True), sem_hex(theme, bg, hc=True)
            if b == "transparent":
                continue
            r = ratio(f, b)
            req = REQ[kind]
            ok = r >= req
            lines.append(f"{fg:34} {bg:28} {f:8} {b:8} {r:7.2f}  {req:3.1f}  {'PASS' if ok else 'FAIL'}")
            if not ok:
                fails.append(f"{label}/{theme}: {fg} on {bg} = {r:.2f} (< {req})")
    return lines, fails


# ---------------------------------------------------------------- emitters
def css_name(group, key):
    return f"--piq-color-{group}-{key}"


def css_val(ref, theme_brand=True):
    if not ref.startswith("{"):
        return ref
    group, key = ref[1:-1].split(".", 1)
    if group == "brand":
        return f"var(--piq-brand-{key})"
    return f"var({css_name(group, key)})"


FONT_SANS = '"Segoe UI Variable Text", "Segoe UI Variable", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, "Noto Sans", sans-serif'
FONT_DISPLAY = '"Segoe UI Variable Display", "Segoe UI Variable", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, "Noto Sans", sans-serif'
FONT_MONO = '"Cascadia Mono", "Cascadia Code", Consolas, ui-monospace, "SFMono-Regular", Menlo, "Liberation Mono", monospace'

TYPE = {  # name: (size px, line px, weight, tracking em, family)
    "display-xl": (40, 48, 600, -0.02, "display"), "display": (32, 40, 600, -0.015, "display"),
    "heading-xl": (24, 32, 600, -0.01, "display"), "heading-l": (20, 28, 600, -0.005, "sans"),
    "heading-m": (16, 24, 600, 0, "sans"), "heading-s": (14, 20, 600, 0, "sans"),
    "body-l": (16, 24, 400, 0, "sans"), "body": (14, 20, 400, 0, "sans"), "body-s": (13, 18, 400, 0, "sans"),
    "caption": (12, 16, 500, 0.005, "sans"), "overline": (11, 16, 600, 0.08, "sans"),
    "kpi": (28, 32, 600, -0.01, "display"), "kpi-s": (20, 24, 600, -0.005, "display"),
    "code": (13, 20, 400, 0, "mono"),
}
SPACE = {"0": 0, "0-5": 2, "1": 4, "1-5": 6, "2": 8, "2-5": 10, "3": 12, "4": 16, "5": 20, "6": 24, "8": 32, "10": 40,
         "12": 48, "16": 64, "20": 80, "24": 96}
RADIUS = {"none": 0, "xs": 2, "sm": 4, "md": 6, "lg": 8, "xl": 12, "2xl": 16, "pill": 9999}
BORDER = {"hairline": 1, "thick": 2, "focus": 2, "focus-offset": 2}
SHADOW_LIGHT = {
    "0": "none",
    "1": "0 1px 2px 0 rgba(13, 17, 22, 0.06), 0 1px 1px 0 rgba(13, 17, 22, 0.04)",
    "2": "0 2px 6px -1px rgba(13, 17, 22, 0.08), 0 1px 3px 0 rgba(13, 17, 22, 0.06)",
    "3": "0 8px 20px -4px rgba(13, 17, 22, 0.12), 0 3px 6px -2px rgba(13, 17, 22, 0.06)",
    "4": "0 20px 40px -8px rgba(13, 17, 22, 0.20), 0 8px 16px -6px rgba(13, 17, 22, 0.10)",
}
SHADOW_DARK = {
    "0": "none",
    "1": "0 1px 2px 0 rgba(0, 0, 0, 0.40)",
    "2": "0 2px 6px -1px rgba(0, 0, 0, 0.48), 0 1px 3px 0 rgba(0, 0, 0, 0.32)",
    "3": "0 8px 20px -4px rgba(0, 0, 0, 0.56), 0 3px 6px -2px rgba(0, 0, 0, 0.32)",
    "4": "0 20px 40px -8px rgba(0, 0, 0, 0.64), 0 8px 16px -6px rgba(0, 0, 0, 0.40)",
}
DURATION = {"instant": 0, "fast": 100, "base": 160, "moderate": 240, "slow": 360, "deliberate": 480}
EASING = {
    "standard": "cubic-bezier(0.2, 0, 0, 1)", "enter": "cubic-bezier(0, 0, 0, 1)",
    "exit": "cubic-bezier(0.3, 0, 1, 1)", "emphasized": "cubic-bezier(0.3, 0, 0, 1.15)", "linear": "linear",
}
Z = {"base": 0, "raised": 1, "sticky": 100, "header": 200, "dropdown": 300, "overlay": 400, "drawer": 500,
     "modal": 600, "popover": 700, "toast": 800, "tooltip": 900}
# Breakpoints (rev 1.1, D-02): aligned to PRD NFR-RSP-001 (mobile 360-767, tablet 768-1279, desktop >= 1280)
# and to Tailwind's default `screens`, so the Phase 2 preset needs no screens override.
BP = {"xs": 0, "sm": 640, "md": 768, "lg": 1024, "xl": 1280, "2xl": 1536}
GRID = {"xs": (4, 16, 16), "sm": (8, 16, 24), "md": (8, 24, 32), "lg": (12, 24, 32), "xl": (12, 32, 40), "2xl": (12, 32, 48)}
SIZE = {"control-sm": 28, "control-md": 36, "control-lg": 44, "target-min": 24, "target-touch": 44,
        "topbar": 56, "sidenav": 248, "sidenav-collapsed": 64, "content-max": 1600, "icon-sm": 16, "icon-md": 20,
        "icon-lg": 24, "avatar-sm": 24, "avatar-md": 32, "avatar-lg": 40, "table-row-dense": 32,
        "table-row": 40, "table-row-comfortable": 48, "drawer": 480, "modal-sm": 400, "modal-md": 560, "modal-lg": 800}
STATUS_SHAPE = {"working": "circle", "review": "diamond", "blocked": "square", "available": "ring",
                "meeting": "triangle", "completed": "check", "failed": "cross", "disconnected": "ring-dashed",
                "unknown": "ring-question"}


def tok(t, v, desc=None):
    d = {"$type": t, "$value": v}
    if desc:
        d["$description"] = desc
    return d


def build_json():
    j = {
        "$schema": "https://design-tokens.github.io/community-group/format/",
        "$description": "ProcureIQ design tokens v1.1.0 (Phase 1, P1-003). W3C Design Tokens Community Group format (draft). "
                        "Source of truth for design/tokens/tokens.css. References use {group.path} syntax. "
                        "The $schema value is an identifier only; no network access is required.",
        "$extensions": {"com.procureiq": {"version": "1.1.0", "cssPrefix": "--piq-", "owner": "ux-ui-lead (VHQ-010)",
                                          "themes": ["light", "dark"], "themeAttribute": "data-theme", "contrastAttribute": "data-contrast",
                                          "tenantAttribute": "data-tenant"}},
        "primitive": {"color": {}},
    }
    for g, scale in P.items():
        j["primitive"]["color"][g] = {k: tok("color", v) for k, v in scale.items()}
    j["primitive"]["color"]["dataviz"] = {
        "categorical": {"light": {n: tok("color", c) for n, c in zip(DV_CAT_NAMES, DV_CAT_LIGHT)},
                        "dark": {n: tok("color", c) for n, c in zip(DV_CAT_NAMES, DV_CAT_DARK)}},
        "sequential": {str(i + 1): tok("color", c) for i, c in enumerate(DV_SEQ)},
        "diverging": {str(i - 4): tok("color", c) for i, c in enumerate(DV_DIV)},
    }
    j["primitive"]["color"]["dataviz"]["$description"] = (
        "Categorical: max 8 series, order fixed, colour never sole carrier (pair with labels/markers). "
        "Sequential: petrol 1..9 low->high. Diverging: -4 (copper, below target) .. 0 (neutral) .. +4 (petrol, above target).")

    def ref_to_json(ref):
        if not ref.startswith("{"):
            return ref
        group, key = ref[1:-1].split(".", 1)
        return "{brand.%s}" % key if group == "brand" else "{primitive.color.%s.%s}" % (group, key)

    j["brand"] = {"$description": "White-label layer. Tenants may override ONLY these tokens (per theme). "
                                  "Overrides are validated by the contrast guard (see whiteLabel.constraints).",
                  "light": {k: tok("color", ref_to_json(v)) for k, v in BRAND["light"].items()},
                  "dark": {k: tok("color", ref_to_json(v)) for k, v in BRAND["dark"].items()},
                  "logo": {"$type": "asset", "$value": "procureiq-logomark.svg",
                           "$description": "Tenant logo: SVG or PNG asset id resolved by the platform asset service (never a remote URL in CSS). "
                                           "Max height 28 px in top bar; clear-space 8 px; must remain legible on brand.chrome-bg."}}
    j["semantic"] = {"color": {th: {k: tok("color", ref_to_json(v)) for k, v in SEM[th].items()} for th in SEM}}
    j["semantic"]["highContrast"] = {
        "$description": "Applied over semantic.color.<theme> when <html data-contrast=\"more\"> or @media (prefers-contrast: more) "
                        "(opt out with data-contrast=\"no-preference\"). Neutral text >= 7:1, boundaries and focus >= 4.5:1. "
                        "Brand, status, capability and agent colours are unchanged.",
        **{th: {k: tok("color", ref_to_json(v)) for k, v in HC[th].items()} for th in HC},
        "focusWidth": tok("dimension", f"{HC_FOCUS_WIDTH}px"),
    }
    j["semantic"]["agentStatusShape"] = {k: tok("other", v, "Non-colour shape cue; always rendered with text label") for k, v in STATUS_SHAPE.items()}
    j["typography"] = {
        "fontFamily": {"sans": tok("fontFamily", FONT_SANS), "display": tok("fontFamily", FONT_DISPLAY),
                       "mono": tok("fontFamily", FONT_MONO)},
        "fontWeight": {"regular": tok("fontWeight", 400), "medium": tok("fontWeight", 500),
                       "semibold": tok("fontWeight", 600), "bold": tok("fontWeight", 700)},
        "numeric": {"tabular": tok("other", "tabular-nums lining-nums",
                                   "font-variant-numeric for all figures in tables, KPIs, amounts, dates")},
        "scale": {n: tok("typography", {"fontFamily": "{typography.fontFamily.%s}" % f, "fontSize": f"{s / 16:g}rem",
                                         "lineHeight": f"{l / 16:g}rem", "fontWeight": w, "letterSpacing": f"{t}em"})
                  for n, (s, l, w, t, f) in TYPE.items()},
    }
    j["typography"]["scale"]["overline"]["$value"]["textTransform"] = "uppercase"
    j["typography"]["scale"]["kpi"]["$value"]["fontVariantNumeric"] = "tabular-nums lining-nums"
    j["typography"]["scale"]["kpi-s"]["$value"]["fontVariantNumeric"] = "tabular-nums lining-nums"
    j["spacing"] = {"$description": "4 px base unit. Key = multiples of 4 px (0-5 = 2 px, 1-5 = 6 px, 2-5 = 10 px for 10 px status glyphs).",
                    **{k: tok("dimension", f"{v}px") for k, v in SPACE.items()}}
    j["radius"] = {k: tok("dimension", f"{v}px") for k, v in RADIUS.items()}
    j["borderWidth"] = {k: tok("dimension", f"{v}px") for k, v in BORDER.items()}
    j["shadow"] = {"light": {k: tok("shadow", v) for k, v in SHADOW_LIGHT.items()},
                   "dark": {k: tok("shadow", v) for k, v in SHADOW_DARK.items()}}
    j["motion"] = {
        "duration": {k: tok("duration", f"{v}ms") for k, v in DURATION.items()},
        "easing": {k: tok("cubicBezier", v) for k, v in EASING.items()},
        "reducedMotion": {"$description": "When prefers-reduced-motion: reduce, all durations collapse to 0ms except "
                                          "opacity-only fades (max duration.fast). No parallax, no auto-playing motion, no pulsing.",
                          "duration": tok("duration", "0ms"), "fadeDuration": tok("duration", "100ms")},
    }
    j["zIndex"] = {k: tok("number", v) for k, v in Z.items()}
    j["breakpoint"] = {k: tok("dimension", f"{v}px") for k, v in BP.items()}
    j["grid"] = {k: {"columns": tok("number", c), "gutter": tok("dimension", f"{g}px"), "margin": tok("dimension", f"{m}px")}
                 for k, (c, g, m) in GRID.items()}
    j["size"] = {k: tok("dimension", f"{v}px") for k, v in SIZE.items()}
    j["whiteLabel"] = {
        "$description": "Tenant theming contract.",
        "overridable": ["brand.light.*", "brand.dark.*", "brand.logo", "typography.fontFamily.display (optional, licensed self-hosted font only)"],
        "locked": ["semantic.color.*.status-*", "semantic.color.*.capability-*", "semantic.color.*.demo-marker-*",
                   "semantic.color.*.agent-*", "semantic.color.*.focus-*", "semantic.color.*.text-primary|secondary|tertiary|disabled",
                   "semantic.color.*.bg-canvas|bg-surface*|bg-subtle", "semantic.color.*.border-input|border-strong",
                   "semantic.color.*.dv-*", "semantic.highContrast", "primitive.color.dataviz.*", "typography.scale", "spacing", "radius",
                   "motion", "zIndex", "breakpoint", "grid", "size"],
        "constraints": [
            "brand.*.on-primary vs brand.*.primary|primary-hover|primary-active >= 4.5:1",
            "brand.*.text vs semantic bg-surface, bg-canvas, bg-selected (= brand.subtle) >= 4.5:1",
            "brand.*.chrome-fg vs brand.*.chrome-bg and chrome-hover >= 4.5:1; chrome-fg-muted vs chrome-bg >= 4.5:1",
            "brand.*.primary vs bg-surface >= 3:1 (non-text UI)",
            "focus-ring-chrome vs brand.*.chrome-bg and chrome-hover >= 3:1",
            "brand.*.primary must not be within deltaE2000 < 10 of any status-*-solid colour (avoid status confusion)",
            "Overrides failing any constraint are rejected at upload; defaults stay in effect.",
        ],
        "sampleTenant": {"id": "nordic-marine", "name": "Nordic Marine Industries GmbH (fictional demo tenant)",
                         "light": TENANT["light"], "dark": TENANT["dark"]},
    }
    return j


def build_css():
    o = []
    w = o.append
    w("/* ProcureIQ design tokens v1.1.0 - CSS custom properties.")
    w(" * GENERATED from the same source as design/tokens/tokens.json (P1-003). Keep both in sync.")
    w(" * Usage: <html data-theme=\"light|dark\" data-tenant=\"<tenant-id>\">. Set both attributes on <html>")
    w(" * so semantic tokens re-resolve against tenant brand overrides. No external resources. */")
    w("")
    w(":root {")
    w("  color-scheme: light;")
    w("  /* ---- primitive colours (do not use directly in components) ---- */")
    for g, scale in P.items():
        for k, v in scale.items():
            w(f"  {css_name(g, k)}: {v};")
    w("")
    w("  /* ---- data-viz ---- */")
    for n, c in zip(DV_CAT_NAMES, DV_CAT_LIGHT):
        w(f"  --piq-dv-cat-{n}: {c};")
    for i, n in enumerate(DV_CAT_NAMES):
        w(f"  --piq-dv-cat-{i + 1}: var(--piq-dv-cat-{n});")
    for i, c in enumerate(DV_SEQ):
        w(f"  --piq-dv-seq-{i + 1}: {c};")
    for i, c in enumerate(DV_DIV):
        k = i - 4
        w(f"  --piq-dv-div-{'n' + str(-k) if k < 0 else ('0' if k == 0 else 'p' + str(k))}: {c};")
    w("")
    w("  /* ---- brand layer (TENANT-OVERRIDABLE) ---- */")
    for k, v in BRAND["light"].items():
        w(f"  --piq-brand-{k}: {css_val(v)};")
    w("")
    w("  /* ---- semantic colours, light (LOCKED unless they reference --piq-brand-*) ---- */")
    for k, v in SEM["light"].items():
        w(f"  --piq-{k}: {css_val(v)};")
    w("")
    w("  /* ---- typography ---- */")
    w(f"  --piq-font-sans: {FONT_SANS};")
    w(f"  --piq-font-display: {FONT_DISPLAY};")
    w(f"  --piq-font-mono: {FONT_MONO};")
    w("  --piq-font-weight-regular: 400;\n  --piq-font-weight-medium: 500;\n  --piq-font-weight-semibold: 600;\n  --piq-font-weight-bold: 700;")
    w("  --piq-numeric-tabular: tabular-nums lining-nums;")
    for n, (s, l, wt, t, f) in TYPE.items():
        w(f"  --piq-type-{n}-size: {s / 16:g}rem;")
        w(f"  --piq-type-{n}-line: {l / 16:g}rem;")
        w(f"  --piq-type-{n}-weight: {wt};")
        w(f"  --piq-type-{n}-tracking: {t}em;")
        w(f"  --piq-type-{n}-family: var(--piq-font-{f});")
    w("")
    w("  /* ---- spacing (4 px base) ---- */")
    for k, v in SPACE.items():
        w(f"  --piq-space-{k}: {v / 16:g}rem;" if v else f"  --piq-space-{k}: 0;")
    w("  /* ---- radius ---- */")
    for k, v in RADIUS.items():
        w(f"  --piq-radius-{k}: {v}px;")
    w("  /* ---- border ---- */")
    for k, v in BORDER.items():
        w(f"  --piq-border-{k}: {v}px;")
    w("  /* ---- elevation ---- */")
    for k, v in SHADOW_LIGHT.items():
        w(f"  --piq-shadow-{k}: {v};")
    w("  /* ---- motion ---- */")
    for k, v in DURATION.items():
        w(f"  --piq-duration-{k}: {v}ms;")
    w("  --piq-duration-fade: 160ms;")
    for k, v in EASING.items():
        w(f"  --piq-easing-{k}: {v};")
    w("  /* ---- z-index ---- */")
    for k, v in Z.items():
        w(f"  --piq-z-{k}: {v};")
    w("  /* ---- breakpoints (reference only: custom properties cannot be used inside @media) ---- */")
    for k, v in BP.items():
        w(f"  --piq-bp-{k}: {v}px;")
    w("  /* ---- grid (xs default; overridden per breakpoint below) ---- */")
    c, g, m = GRID["xs"]
    w(f"  --piq-grid-columns: {c};\n  --piq-grid-gutter: {g}px;\n  --piq-grid-margin: {m}px;")
    w("  /* ---- sizes ---- */")
    for k, v in SIZE.items():
        w(f"  --piq-size-{k}: {v}px;")
    w("}")
    w("")
    for bp in ["sm", "md", "lg", "xl", "2xl"]:
        c, g, m = GRID[bp]
        w(f"@media (min-width: {BP[bp]}px) {{\n  :root {{\n    --piq-grid-columns: {c};\n    --piq-grid-gutter: {g}px;\n    --piq-grid-margin: {m}px;\n  }}\n}}")
    w("")
    w("/* ================================ dark theme ================================ */")
    w('[data-theme="dark"] {')
    w("  color-scheme: dark;")
    for n, c in zip(DV_CAT_NAMES, DV_CAT_DARK):
        w(f"  --piq-dv-cat-{n}: {c};")
    for k, v in BRAND["dark"].items():
        w(f"  --piq-brand-{k}: {css_val(v)};")
    for k, v in SEM["dark"].items():
        w(f"  --piq-{k}: {css_val(v)};")
    for k, v in SHADOW_DARK.items():
        w(f"  --piq-shadow-{k}: {v};")
    w("}")
    w("")
    w("/* ======================= white-label sample tenant ========================== */")
    w("/* Nordic Marine Industries GmbH - fictional demo tenant. Only --piq-brand-* may be overridden. */")
    w('[data-tenant="nordic-marine"] {')
    for k, v in TENANT["light"].items():
        w(f"  --piq-brand-{k}: {v};")
    w("}")
    w('[data-theme="dark"][data-tenant="nordic-marine"] {')
    for k, v in TENANT["dark"].items():
        w(f"  --piq-brand-{k}: {v};")
    w("}")
    w("")
    w("/* ============================ high contrast (D-03) ========================== */")
    w("/* <html data-contrast=\"more\"> forces it; prefers-contrast: more applies it unless data-contrast=\"no-preference\". */")

    def hc_block(sel, theme, indent=""):
        w(f"{indent}{sel} {{")
        for k, v in HC[theme].items():
            w(f"{indent}  --piq-{k}: {css_val(v)};")
        w(f"{indent}  --piq-border-focus: {HC_FOCUS_WIDTH}px;")
        w(f"{indent}}}")
    hc_block('[data-contrast="more"]', "light")
    hc_block('[data-theme="dark"][data-contrast="more"]', "dark")
    w("@media (prefers-contrast: more) {")
    hc_block(':root:not([data-contrast="no-preference"])', "light", "  ")
    hc_block('[data-theme="dark"]:not([data-contrast="no-preference"])', "dark", "  ")
    w("}")
    w("")
    w("/* ============================ reduced motion =============================== */")
    w("@media (prefers-reduced-motion: reduce) {")
    w("  :root {")
    for k in DURATION:
        if k != "instant":
            w(f"    --piq-duration-{k}: 0ms;")
    w("    --piq-duration-fade: 100ms;")
    w("  }")
    w("}")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    lines, fails = contrast_report()
    header = ["ProcureIQ design system - WCAG 2.2 contrast check (P1-003)",
              "Formula: WCAG 2.x relative luminance; ratio = (L1 + 0.05) / (L2 + 0.05).",
              "Requirement: text 4.5:1 (SC 1.4.3); non-text UI / graphical objects / focus indicators 3:1 (SC 1.4.11).",
              "Generated by tools/gen_tokens.py from the same values written to design/tokens/."]
    out = "\n".join(header + lines + ["", f"TOTAL PAIRS CHECKED: {sum(1 for l in lines if l.endswith(('PASS', 'FAIL')))}",
                                      f"FAILURES: {len(fails)}"] + fails) + "\n"
    print(out)
    if "--write" in sys.argv:
        (ROOT / "design/tokens").mkdir(parents=True, exist_ok=True)
        (ROOT / "design/tokens/tokens.json").write_text(json.dumps(build_json(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        (ROOT / "design/tokens/tokens.css").write_text(build_css(), encoding="utf-8", newline="\n")
        (ROOT / "evidence/phase-1").mkdir(parents=True, exist_ok=True)
        (ROOT / "evidence/phase-1/contrast-check.txt").write_text(out, encoding="utf-8", newline="\n")
        print("written")
