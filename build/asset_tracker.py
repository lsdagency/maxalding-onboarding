"""
Creative Plan as an asset tracker (Liam, 2026-12-02, Unstoppable Training Studio).

The Creative Plan is no longer a brief for an editor: we film-check, edit and design
in-house, so the plan only tracks whether each asset is filmed, in edit or design,
signed off and live, and where the final file is. Everything the client films lives
in the Video Ad Scripts; static copy and design notes live in the build data.

Two worksheets, VIDEOS and STATICS, no DATE column, vertically centred, # centred.

data["videos"]:  [{"concept", "on_camera", "ads", "filmed" (To film | Filmed | Not needed), "notes"}]
data["statics"]: [{"concept", "template", "headline", "photo", "notes"}]

    from build.asset_tracker import build_asset_tracker
    build_asset_tracker(data, out_dir)
"""

from __future__ import annotations

import os

from . import template as T

VIDEO_COLUMNS = ["#", "CONCEPT", "ON CAMERA", "ADS", "FILMED", "STATUS", "FINAL ASSET", "NOTES"]
VIDEO_WIDTHS = {"A": 5, "B": 34, "C": 16, "D": 34, "E": 14, "F": 14, "G": 30, "H": 44}
# "HEADLINE (ON GRAPHIC)", never bare "HEADLINE": the validator reads a HEADLINE column as Meta ad headlines (40 chars).
STATIC_COLUMNS = ["#", "CONCEPT", "FIGMA TEMPLATE", "HEADLINE (ON GRAPHIC)", "PHOTO", "STATUS", "FINAL ASSET", "NOTES"]
STATIC_WIDTHS = {"A": 5, "B": 22, "C": 24, "D": 40, "E": 34, "F": 14, "G": 30, "H": 40}

FILMED_OPTIONS = ["To film", "Filmed", "Not needed"]
VIDEO_STATUS = ["Briefed", "In Edit", "Feedback", "Signed Off", "Live"]
STATIC_STATUS = ["Briefed", "In Design", "Feedback", "Signed Off", "Live"]
ROW_HEIGHT = 60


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


def build_asset_tracker(data, out_dir):
    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    ws.title = "VIDEOS"
    video_rows = [[v["concept"], v.get("on_camera", ""), v.get("ads", ""),
                   v.get("filmed", "To film"), v.get("status", "Briefed"), "", v.get("notes", "")]
                  for v in data.get("videos", [])]
    _sheet(ws, VIDEO_COLUMNS, VIDEO_WIDTHS, video_rows, "F", VIDEO_STATUS,
           extra_dropdowns=[("E", FILMED_OPTIONS)])

    ws2 = wb.create_sheet("STATICS")
    static_rows = [[s["concept"], s.get("template", ""), s.get("headline", ""),
                    s.get("photo", ""), s.get("status", "Briefed"), "", s.get("notes", "")]
                   for s in data.get("statics", [])]
    _sheet(ws2, STATIC_COLUMNS, STATIC_WIDTHS, static_rows, "F", STATIC_STATUS)

    path = os.path.join(out_dir, T.deliverable_filename(
        data["client_business_name"], "Creative Plan", campaign=data.get("campaign")))
    wb.save(path)
    return path
