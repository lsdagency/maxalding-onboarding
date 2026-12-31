"""
Creative Plan as an asset tracker (Liam, 2026-12-02, Unstoppable Training Studio).

The Creative Plan is no longer a brief for an editor: we film-check, edit and design
in-house, so the plan only tracks whether each asset is filmed, in edit or design,
signed off and live, and where the final file is. Everything the client films lives
in the Video Ad Scripts; static copy and design notes live in the build data.

Three worksheets, VIDEOS, STATICS and ROLLOUT, no DATE column, vertically centred,
# centred. The pack is sized from the monthly budget (build/rollout.py, Liam,
2026-12-10): MONTH says when each asset runs, ROLLOUT says the month-by-month plan.

data["rollout"]: {"monthly_budget", "currency"} or {"waived": "<reason>"}
data["videos"]:  [{"concept", "month" (M1 | Extra), "kind" (script | interview | existing),
                   "on_camera", "ads", "filmed" (To film | Filmed | Not needed), "final_asset", "notes"}]
                  An existing organic post run as an ad: kind "existing", month "Extra", its link in final_asset.
data["statics"]: [{"concept", "month" (M1 | M2 | M3 | Spare | Extra), "template",
                   "headline", "photo", "notes"}]
Multi-site clients: rollout {"currency", "sites": {name: monthly budget}} and a "site"
on every video and static. Both sheets get a SITE column after MONTH, and ROLLOUT shows
each site's plan on its own budget. One workbook, budgets kept split (Liam, 2026-12-14). One plan for the whole budget, each row
marked with the site it runs for (Liam, 2026-12-14, Relentless Generation).

    from build.asset_tracker import build_asset_tracker
    build_asset_tracker(data, out_dir)
"""

from __future__ import annotations

import os

from . import template as T
from . import rollout as R

VIDEO_COLUMNS = ["#", "MONTH", "CONCEPT", "ON CAMERA", "ADS", "FILMED", "STATUS", "FINAL ASSET", "NOTES"]
VIDEO_WIDTHS = {"A": 5, "B": 9, "C": 34, "D": 16, "E": 34, "F": 14, "G": 14, "H": 30, "I": 44}
# "HEADLINE (ON GRAPHIC)", never bare "HEADLINE": the validator reads a HEADLINE column as Meta ad headlines (40 chars).
STATIC_COLUMNS = ["#", "MONTH", "CONCEPT", "FIGMA TEMPLATE", "HEADLINE (ON GRAPHIC)", "PHOTO", "STATUS", "FINAL ASSET", "NOTES"]
STATIC_WIDTHS = {"A": 5, "B": 9, "C": 22, "D": 24, "E": 40, "F": 34, "G": 14, "H": 30, "I": 40}

FILMED_OPTIONS = ["To film", "Filmed", "Not needed"]
VIDEO_STATUS = ["Briefed", "In Edit", "Feedback", "Signed Off", "Live"]
STATIC_STATUS = ["Briefed", "In Design", "Feedback", "Signed Off", "Live"]
VIDEO_MONTHS = ["M1", "Extra"]
STATIC_MONTHS = ["M1", "M2", "M3", "Spare", "Extra"]
ROW_HEIGHT = 60

# The validator reads this label to size-check the pack (rule rollout-counts).
BUDGET_LABEL = "BUDGET (GBP EQUIVALENT)"


def _default_ads(video):
    if video.get("kind") == "existing":
        return "Run the post as is"
    if video.get("month", "M1") != "M1":
        return ""
    if video.get("kind") == "interview":
        return (f"{R.INTERVIEWS_PER_CONCEPT} interviews, 3 different people")
    return f"{R.HOOKS_PER_VIDEO} hooks"


def _letter(i):
    from openpyxl.utils import get_column_letter
    return get_column_letter(i)


def _with_site(columns, widths, rows, items):
    """Insert a SITE column after MONTH when any row names a site."""
    if not any(x.get("site") for x in items):
        return columns, widths, rows
    named = {name: widths[_letter(i)] for i, name in enumerate(columns, start=1)}
    named["SITE"] = 14
    cols = columns[:2] + ["SITE"] + columns[2:]
    new_widths = {_letter(i): named[name] for i, name in enumerate(cols, start=1)}
    new_rows = [r[:1] + [x.get("site", "")] + r[1:] for r, x in zip(rows, items)]
    return cols, new_widths, new_rows


def _sheet(ws, columns, widths, rows, status_options, extra_dropdowns=()):
    """extra_dropdowns: (column name, options). STATUS gets status_options."""
    T.set_column_widths(ws, widths)
    for i, name in enumerate(columns, start=1):
        T.plan_align(ws.cell(row=1, column=i, value=name), i, header=True)
    ws.row_dimensions[1].height = T.XLSX_MIN_ROW_HEIGHT
    ws.freeze_panes = "A2"
    for idx, values in enumerate(rows):
        r = idx + 2
        for c, value in enumerate([idx + 1] + values, start=1):
            T.plan_align(ws.cell(row=r, column=c, value=value), c)
        ws.row_dimensions[r].height = ROW_HEIGHT
    last = max(len(rows) + 1, 2)
    for name, options in [("STATUS", status_options)] + list(extra_dropdowns):
        col = _letter(columns.index(name) + 1)
        T.add_dropdown(ws, f"{col}2:{col}{last}", options)


def _plan_rows(p, site=None):
    label = f"{BUDGET_LABEL}: {site}" if site else BUDGET_LABEL
    return [
        ("MONTHLY BUDGET", R.money(p["monthly_budget"], p["currency"])),
        (label, p["budget_gbp"]),
        ("CONCEPTS", f"{p['concepts']} ({p['videos']} video, {p['statics_m1']} static), "
                     f"1 per £{R.CONCEPT_GBP} a month"),
        ("STATIC PACK", f"{p['static_pack']} statics, at least one a carousel"),
    ] + p["months"]


def _rollout_sheet(wb, rollout):
    ws = wb.create_sheet("ROLLOUT")
    T.set_column_widths(ws, {"A": 26, "B": 90})
    hooks = ("VIDEO HOOKS", f"{R.HOOKS_PER_VIDEO} per video, or 3 people on the interview concept")
    sites = R.site_budgets(rollout)
    if sites:
        rows = [hooks]
        for site in sites:
            rows += [(site.upper(), "Its own budget and its own plan. SITE on VIDEOS and STATICS says which rows")]
            rows += _plan_rows(R.plan(R.site_rollout(rollout, site)), site)
    else:
        rows = [hooks] + _plan_rows(R.plan(rollout))
    for i, name in enumerate(["ROLLOUT", ""], start=1):
        T.plan_align(ws.cell(row=1, column=i, value=name), i, header=True)
    ws.row_dimensions[1].height = T.XLSX_MIN_ROW_HEIGHT
    for idx, (label, value) in enumerate(rows, start=2):
        T.plan_align(ws.cell(row=idx, column=1, value=label), 2)
        T.plan_align(ws.cell(row=idx, column=2, value=value), 2)
        lines = str(value).count("\n") + 1
        ws.row_dimensions[idx].height = max(T.XLSX_MIN_ROW_HEIGHT, 16 * lines + 8)
    return ws


CRM_COLUMNS = ["#", "WORKFLOW", "SEND", "TYPE", "SUBJECT", "MESSAGE", "BUTTON"]
CRM_WIDTHS = {"A": 5, "B": 20, "C": 18, "D": 11, "E": 32, "F": 80, "G": 22}
CRM_TYPES = {"sms": "SMS", "whatsapp": "WhatsApp"}


def _crm_sheet(wb, crm):
    """The CRM copy, one row per email or text (Liam, 2026-12-31, Bruce Cadogan
    Total Fitness). The copy only: no direction notes, no trigger write-ups."""
    ws = wb.create_sheet("CRM")
    T.set_column_widths(ws, CRM_WIDTHS)
    for i, name in enumerate(CRM_COLUMNS, start=1):
        T.plan_align(ws.cell(row=1, column=i, value=name), i, header=True)
    ws.row_dimensions[1].height = T.XLSX_MIN_ROW_HEIGHT
    ws.freeze_panes = "A2"
    r = 2
    for workflow in crm["workflows"]:
        for m in workflow.get("messages", []):
            body = m.get("body", "")
            values = [r - 1, workflow.get("name", ""), m.get("delay", ""),
                      CRM_TYPES.get(m.get("type", "email").lower(), "Email"),
                      m.get("subject", ""), body, m.get("cta", "")]
            for c, value in enumerate(values, start=1):
                T.plan_align(ws.cell(row=r, column=c, value=value), c)
            lines = sum(len(p) // 75 + 1 for p in body.split("\n"))
            ws.row_dimensions[r].height = max(T.XLSX_MIN_ROW_HEIGHT, 15 * lines + 12)
            r += 1
    return ws


def build_asset_tracker(data, out_dir):
    from openpyxl import Workbook

    problems = R.check(data)
    if problems:
        raise ValueError("The pack does not match the budget rollout (build/rollout.py):\n  - "
                         + "\n  - ".join(problems))

    wb = Workbook()
    ws = wb.active
    ws.title = "VIDEOS"
    video_rows = [[v.get("month", "M1"), v["concept"], v.get("on_camera", ""),
                   v.get("ads") or _default_ads(v),
                   v.get("filmed", "Not needed" if v.get("kind") == "existing" else "To film"),
                   v.get("status", "Signed Off" if v.get("kind") == "existing" else "Briefed"),
                   v.get("final_asset", ""), v.get("notes", "")]
                  for v in data.get("videos", [])]
    cols, widths, video_rows = _with_site(VIDEO_COLUMNS, VIDEO_WIDTHS, video_rows, data.get("videos", []))
    _sheet(ws, cols, widths, video_rows, VIDEO_STATUS,
           extra_dropdowns=[("FILMED", FILMED_OPTIONS), ("MONTH", VIDEO_MONTHS)])

    ws2 = wb.create_sheet("STATICS")
    static_rows = [[s.get("month", ""), s["concept"], s.get("template", ""), s.get("headline", ""),
                    s.get("photo", ""), s.get("status", "Briefed"), "", s.get("notes", "")]
                   for s in data.get("statics", [])]
    cols, widths, static_rows = _with_site(STATIC_COLUMNS, STATIC_WIDTHS, static_rows, data.get("statics", []))
    _sheet(ws2, cols, widths, static_rows, STATIC_STATUS,
           extra_dropdowns=[("MONTH", STATIC_MONTHS)])

    if R.active(data):
        _rollout_sheet(wb, data["rollout"])

    if data.get("crm", {}).get("workflows"):
        _crm_sheet(wb, data["crm"])

    path = os.path.join(out_dir, T.deliverable_filename(
        data["client_business_name"], "Creative Plan", campaign=data.get("campaign")))
    wb.save(path)
    return path
