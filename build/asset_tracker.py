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
data["videos"]:  [{"concept", "month" (M1 | Extra), "kind" (script | interview),
                   "on_camera", "ads", "filmed" (To film | Filmed | Not needed), "notes"}]
data["statics"]: [{"concept", "month" (M1 | M2 | M3 | Spare | Extra), "template",
                   "headline", "photo", "notes"}]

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
    if video.get("month", "M1") != "M1":
        return ""
    if video.get("kind") == "interview":
        return (f"{R.INTERVIEWS_PER_CONCEPT} interviews, 3 different people. "
                "Strongest runs in M1, the other 2 in M2 if it wins")
    return f"{R.HOOKS_PER_VIDEO} hooks. Hook 1 runs in M1, Hooks 2 and 3 in M2 if it wins"


def _sheet(ws, columns, widths, rows, status_col, status_options, extra_dropdowns=()):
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
    T.add_dropdown(ws, f"{status_col}2:{status_col}{last}", status_options)
    for col, options in extra_dropdowns:
        T.add_dropdown(ws, f"{col}2:{col}{last}", options)


def _rollout_sheet(wb, rollout):
    ws = wb.create_sheet("ROLLOUT")
    T.set_column_widths(ws, {"A": 26, "B": 90})
    p = R.plan(rollout)
    rows = [
        ("MONTHLY BUDGET", R.money(p["monthly_budget"], p["currency"])),
        (BUDGET_LABEL, p["budget_gbp"]),
        ("CONCEPTS", f"{p['concepts']} ({p['videos']} video, {p['statics_m1']} static), "
                     f"1 per £{R.CONCEPT_GBP} a month"),
        ("VIDEO HOOKS", f"Every video concept is briefed and filmed with {R.HOOKS_PER_VIDEO} hooks. "
                        "The interview concept films 3 different people instead"),
        ("STATIC PACK", f"{p['static_pack']} statics, at least one a carousel"),
    ] + p["months"]
    for i, name in enumerate(["ROLLOUT", ""], start=1):
        T.plan_align(ws.cell(row=1, column=i, value=name), i, header=True)
    ws.row_dimensions[1].height = T.XLSX_MIN_ROW_HEIGHT
    for idx, (label, value) in enumerate(rows, start=2):
        T.plan_align(ws.cell(row=idx, column=1, value=label), 2)
        T.plan_align(ws.cell(row=idx, column=2, value=value), 2)
        lines = str(value).count("\n") + 1
        ws.row_dimensions[idx].height = max(T.XLSX_MIN_ROW_HEIGHT, 16 * lines + 8)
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
                   v.get("filmed", "To film"), v.get("status", "Briefed"), "", v.get("notes", "")]
                  for v in data.get("videos", [])]
    _sheet(ws, VIDEO_COLUMNS, VIDEO_WIDTHS, video_rows, "G", VIDEO_STATUS,
           extra_dropdowns=[("F", FILMED_OPTIONS), ("B", VIDEO_MONTHS)])

    ws2 = wb.create_sheet("STATICS")
    static_rows = [[s.get("month", ""), s["concept"], s.get("template", ""), s.get("headline", ""),
                    s.get("photo", ""), s.get("status", "Briefed"), "", s.get("notes", "")]
                   for s in data.get("statics", [])]
    _sheet(ws2, STATIC_COLUMNS, STATIC_WIDTHS, static_rows, "G", STATIC_STATUS,
           extra_dropdowns=[("B", STATIC_MONTHS)])

    if R.active(data):
        _rollout_sheet(wb, data["rollout"])

    path = os.path.join(out_dir, T.deliverable_filename(
        data["client_business_name"], "Creative Plan", campaign=data.get("campaign")))
    wb.save(path)
    return path
