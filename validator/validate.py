"""
File scanners and orchestration for the Maxalding QA gate.

Turns each input file into a list of Segment objects, then runs the deterministic
checks over them. Supports:

  .py            build-script string literals (character checks only)
  .md / .txt     documentation, treated as rule statements (character checks only)
  .docx          generated deliverables (full checks, header no-date check)
  .xlsx          the Creative Plan (full checks, tab-aware length and hook checks)

python-docx and openpyxl are imported lazily so the character and text checks
still work in environments where they are not installed.
"""

from __future__ import annotations

import ast
import os

from . import rules
from .checks import (
    Segment,
    Result,
    run_segment_checks,
    run_set_checks,
    check_naming,
    is_rule_statement,
)

TEXT_EXTS = {".md", ".txt", ".markdown"}
CODE_EXTS = {".py"}
DOCX_EXTS = {".docx"}
XLSX_EXTS = {".xlsx"}
SCANNABLE = TEXT_EXTS | CODE_EXTS | DOCX_EXTS | XLSX_EXTS

# Directories never scanned by default (they hold the rule definitions
# themselves and would produce documentation-only matches).
DEFAULT_SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}


# ---------------------------------------------------------------------------
# Scanners
# ---------------------------------------------------------------------------
def scan_py(path: str) -> list:
    """Every string literal in a build script (character checks only)."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    segments = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        # Fall back to whole-file text so a broken script still gets char checks.
        return [Segment(source, f"{path}", kind="code_string")]
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            line = getattr(node, "lineno", "?")
            segments.append(
                Segment(node.value, f"{path}:{line}", kind="code_string")
            )
    return segments


def scan_text(path: str) -> list:
    """Markdown and text docs: char checks only (they quote banned items)."""
    segments = []
    with open(path, "r", encoding="utf-8") as fh:
        for i, line in enumerate(fh, start=1):
            stripped = line.rstrip("\n")
            if stripped.strip():
                segments.append(
                    Segment(stripped, f"{path}:{i}", kind="rule_statement")
                )
    return segments


def scan_docx(path: str) -> list:
    from docx import Document  # lazy import

    doc = Document(path)
    segments = []
    for idx, para in enumerate(doc.paragraphs):
        text = para.text
        if not text.strip():
            continue
        loc = f"{path} [p{idx}]"
        if idx < rules.HEADER_SCAN_PARAGRAPHS:
            segments.append(Segment(text, loc, kind="header"))
        kind = "rule_statement" if is_rule_statement(text) else "content"
        segments.append(Segment(text, loc, kind=kind))
    # Tables (CRM, landing page grids) are content too.
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                text = cell.text
                if not text.strip():
                    continue
                loc = f"{path} [table{t_idx} r{r_idx} c{c_idx}]"
                kind = "rule_statement" if is_rule_statement(text) else "content"
                segments.append(Segment(text, loc, kind=kind))
    return segments


def _col_letter(idx: int) -> str:
    from openpyxl.utils import get_column_letter

    return get_column_letter(idx)


def scan_xlsx(path: str) -> list:
    import openpyxl  # lazy import

    wb = openpyxl.load_workbook(path, data_only=False)
    segments = []
    for ws in wb.worksheets:
        sheet = ws.title
        sheet_lower = sheet.lower()

        # Build an override map of (row, col) -> kind for tab-aware tagging.
        overrides = {}

        # Locate a header row by scanning the first rows for known labels.
        header_row = None
        headers = {}  # column index -> label (upper)
        for r in range(1, min(ws.max_row, 6) + 1):
            row_labels = {}
            for c in range(1, ws.max_column + 1):
                v = ws.cell(row=r, column=c).value
                if isinstance(v, str):
                    row_labels[c] = v.strip().upper()
            has_hook = any(lbl.startswith("HOOK") for lbl in row_labels.values())
            if has_hook or "POST COPY" in row_labels.values():
                header_row = r
                headers = row_labels
                break

        if header_row:
            label_to_col = {lbl: col for col, lbl in headers.items()}
            # The hook column is "HOOK GUIDANCE" (renamed from "HOOK",
            # Feedback 2026-08-06). Match either so older files still scan.
            hook_label = next(
                (lbl for lbl in label_to_col if lbl.startswith("HOOK")), None
            )

            # Creative Tracker: tag hook cells as static_hook / video_hook by
            # the FORMAT column on the same row.
            if hook_label and "FORMAT" in label_to_col:
                hook_col = label_to_col[hook_label]
                fmt_col = label_to_col["FORMAT"]
                for r in range(header_row + 1, ws.max_row + 1):
                    fmt = ws.cell(row=r, column=fmt_col).value
                    if not isinstance(fmt, str):
                        continue
                    fu = fmt.strip().upper()
                    if fu not in ("STATIC", "VIDEO"):
                        continue  # existing-post or other rows are not hook-checked
                    kind = "static_hook" if fu == "STATIC" else "video_hook"
                    overrides[(r, hook_col)] = ("hooklines", kind)

            # Creative Tracker: the DATE column must be blank. Tag any non-empty
            # DATE cell so the QA gate flags a stamped date (no implied deadlines).
            if "DATE" in label_to_col:
                date_col = label_to_col["DATE"]
                for r in range(header_row + 1, ws.max_row + 1):
                    overrides[(r, date_col)] = ("kind", "tracker_date")

            # AD COPY: tag the POST COPY column.
            if "POST COPY" in label_to_col:
                pc_col = label_to_col["POST COPY"]
                for r in range(header_row + 1, ws.max_row + 1):
                    v = ws.cell(row=r, column=pc_col).value
                    if isinstance(v, str) and v.strip():
                        overrides[(r, pc_col)] = ("kind", "post_copy")

        # AD COPY headline / description blocks: find label cells anywhere.
        for r in range(1, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                v = ws.cell(row=r, column=c).value
                if not isinstance(v, str):
                    continue
                label = v.strip().lower()
                target = None
                if label.startswith("carousel cards"):
                    # Tile headlines sit in the POST COPY column, rows below the
                    # label, until a blank row (Liam 2026-12-16).
                    rr = r + 1
                    while rr <= ws.max_row:
                        nv = ws.cell(row=rr, column=c + 1).value
                        if not (isinstance(nv, str) and nv.strip()):
                            break
                        overrides[(rr, c + 1)] = ("kind", "card_headline")
                        rr += 1
                    continue
                if label in ("headline", "headlines"):
                    target = "headline"
                elif label in ("description", "descriptions"):
                    target = "description"
                if target:
                    # Tag subsequent non-empty cells in the same column.
                    rr = r + 1
                    while rr <= ws.max_row:
                        nv = ws.cell(row=rr, column=c).value
                        if not (isinstance(nv, str) and nv.strip()):
                            break
                        overrides[(rr, c)] = ("kind", target)
                        rr += 1

        # Emit segments for every non-empty string cell, applying overrides.
        for r in range(1, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                v = ws.cell(row=r, column=c).value
                if not isinstance(v, str) or not v.strip():
                    continue
                coord = f"{_col_letter(c)}{r}"
                loc = f"{path} [{sheet}!{coord}]"
                ov = overrides.get((r, c))
                if ov and ov[0] == "hooklines":
                    # One segment per hook line for word-count checking, plus a
                    # whole-cell segment. The whole cell is tagged hook_cell so
                    # the one-hook-per-concept rule can see every line at once
                    # (a per-line segment cannot tell how many hooks there are);
                    # hook_cell is in CONTENT_KINDS so it still gets the
                    # char/meta/premium checks the old "content" tag gave it.
                    for line in v.splitlines():
                        if line.strip():
                            segments.append(Segment(line.strip(), loc, kind=ov[1]))
                    segments.append(Segment(v, loc, kind="hook_cell"))
                elif ov and ov[0] == "kind":
                    segments.append(Segment(v, loc, kind=ov[1]))
                else:
                    kind = "rule_statement" if is_rule_statement(v) else "content"
                    segments.append(Segment(v, loc, kind=kind))
    return segments


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------
def _dedupe(violations: list) -> list:
    seen = set()
    out = []
    for v in violations:
        key = (v.rule, v.location, v.message, v.snippet)
        if key not in seen:
            seen.add(key)
            out.append(v)
    return out


# ---------------------------------------------------------------------------
# Other clients named in a deliverable (Feedback 2026-10-13, AMPWR Coaching)
# ---------------------------------------------------------------------------
# A deliverable for one client must never name another client. Working notes
# carry the agency's history ("the Xcelerate rule", "as on Edge Fit"), and that
# history leaks into briefs the client reads. The other clients are the sibling
# folders of the deliverable's own folder under workspace/clients/, so the check
# needs no configuration and only runs when the file lives there.
_GENERIC_SUFFIXES = (
    "personal training", "training studio", "strength and fitness",
    "nutrition & fitness", "fitness", "performance", "coaching", "training",
    "studio", "pt", "academy", "lab",
)


def _client_root(path: str):
    """(clients_dir, own_client_folder) when path sits under .../clients/<Client>/."""
    parts = os.path.abspath(path).split(os.sep)
    for i in range(len(parts) - 2, 0, -1):
        if parts[i] == "clients" and i + 1 < len(parts) - 1:
            return os.sep.join(parts[: i + 1]), parts[i + 1]
    return None, None


def _short_form(name: str):
    low = name.lower()
    for suffix in _GENERIC_SUFFIXES:
        if low.endswith(" " + suffix):
            short = name[: -len(suffix) - 1].strip()
            return short if len(short) >= 3 else None
    return None


def other_client_names(path: str) -> list:
    """[(name, severity)] for every OTHER client folder: full name = error, short form = warn."""
    clients_dir, own = _client_root(path)
    if not clients_dir or not os.path.isdir(clients_dir):
        return []
    own_low = own.lower()
    out = []
    for entry in sorted(os.listdir(clients_dir)):
        full = os.path.join(clients_dir, entry)
        if entry == own or entry.startswith(".") or not os.path.isdir(full):
            continue
        out.append((entry, "error"))
        short = _short_form(entry)
        if short and short.lower() not in own_low and short.lower() != entry.lower():
            out.append((short, "warn"))
    return out


def check_other_clients(segments, names) -> list:
    import re
    from .checks import Violation

    found = []
    for name, severity in names:
        # Full folder names match in any case. Short forms match only as written
        # (a proper noun), because several are ordinary words ("feel unstoppable").
        flags = re.IGNORECASE if severity == "error" else 0
        pattern = re.compile(r"(?<![\w])" + re.escape(name) + r"(?![\w])", flags)
        for seg in segments:
            m = pattern.search(seg.text or "")
            if m:
                lo = max(0, m.start() - 30)
                found.append(Violation(
                    rule="other-client-name",
                    message=(
                        f'Names another agency client ("{name}"). A deliverable never '
                        "mentions other clients. Remove it."
                        if severity == "error" else
                        f'May name another agency client ("{name}"). Check it is not a '
                        "reference to that client, and remove it if it is."
                    ),
                    location=seg.location,
                    severity=severity,
                    snippet=seg.text[lo: m.end() + 30].replace("\n", " "),
                ))
    return found


def check_crm_placeholders(segments, path) -> list:
    """CRM Automation copy goes to the client and into GoHighLevel as written, so a
    placeholder ("[CLIENT ACTION: ...]") must never ship in it. Story and case study
    emails are written from proof already in hand; anything genuinely missing is
    raised with the user as a direct question (Liam, 2026-11-10, Relentless
    Generation)."""
    import re
    from .checks import Violation

    # The CRM doc, or the CRM tab of a Creative Plan (since 0.54.0).
    if "crm automation" not in os.path.basename(path).lower():
        segments = [seg for seg in segments if " [CRM!" in seg.location]
    found = []
    pattern = re.compile(r"\[\s*CLIENT ACTION", re.IGNORECASE)
    for seg in segments:
        m = pattern.search(seg.text or "")
        if m:
            found.append(Violation(
                rule="crm-placeholder",
                message=("A [CLIENT ACTION] placeholder in CRM copy. Rewrite the message "
                         "from proof already in hand, and ask the user directly for "
                         "anything genuinely missing."),
                location=seg.location,
                severity="error",
                snippet=seg.text[m.start(): m.start() + 80].replace("\n", " "),
            ))
    return found


def check_rollout(path) -> list:
    """rollout-counts: a Creative Plan with a ROLLOUT tab must carry exactly the
    assets its budget calls for (build/rollout.py, Liam, 2026-12-10): 1 concept
    per 100 GBP, half video, half static, a static pack of 3x the month-1
    statics split M1 / M2 / M3 / Spare, and at least one carousel. Workbooks
    without a ROLLOUT tab (older packs, ad copy) are not judged."""
    from .checks import Violation
    try:
        import openpyxl
    except Exception:
        return []
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    if "ROLLOUT" not in wb.sheetnames or "STATICS" not in wb.sheetnames or "VIDEOS" not in wb.sheetnames:
        return []
    try:
        from build.rollout import counts, CAROUSEL_WORD
        from build.asset_tracker import BUDGET_LABEL
    except Exception:
        return []
    gbp, sites = None, {}
    for row in wb["ROLLOUT"].iter_rows(values_only=True):
        if row and row[0] == BUDGET_LABEL:
            gbp = row[1]
        elif row and str(row[0] or "").startswith(BUDGET_LABEL + ": "):
            sites[str(row[0])[len(BUDGET_LABEL) + 2:]] = row[1]
    if not sites and not isinstance(gbp, (int, float)):
        return [Violation(rule="rollout-counts", severity="error", location=f"{path}:ROLLOUT",
                          message=f"ROLLOUT tab has no numeric {BUDGET_LABEL} row", snippet="")]

    def rows(name):
        it = wb[name].iter_rows(values_only=True)
        header = [str(h or "") for h in next(it)]
        return [dict(zip(header, r)) for r in it if any(c not in (None, "") for c in r)]

    found = []

    def flag(msg):
        found.append(Violation(rule="rollout-counts", severity="error",
                               location=f"{path}", message=msg, snippet=""))

    all_videos, all_statics = rows("VIDEOS"), rows("STATICS")
    groups = ([(f"{s}: ", float(b), [r for r in all_videos if r.get("SITE") == s],
                [r for r in all_statics if r.get("SITE") == s]) for s, b in sites.items()]
              if sites else [("", float(gbp), all_videos, all_statics)])
    for tag, budget, v_rows, s_rows in groups:
        _rollout_group(tag, budget, v_rows, s_rows, flag)
    return found


def _rollout_group(tag, gbp, v_rows, statics, flag):
    from build.rollout import counts, CAROUSEL_WORD
    want = counts(gbp)
    videos = [r for r in v_rows if str(r.get("MONTH") or "M1") == "M1"]
    if len(videos) != want["videos"]:
        flag(f"{tag}{len(videos)} month-1 video concepts; a budget of £{gbp:,.0f} calls for {want['videos']} "
             "(1 concept per £100, half video)")
    targets = {"M1": want["statics_m1"], "M2": want["statics_m2_new"],
               "M3": want["statics_m3_new"], "Spare": want["static_spares"]}
    for month, n in targets.items():
        got = len([r for r in statics if str(r.get("MONTH") or "") == month])
        if got != n:
            flag(f"{tag}{got} statics marked {month}; a budget of £{gbp:,.0f} calls for {n} "
                 f"(pack of {want['static_pack']}: {want['statics_m1']} M1, {want['statics_m2_new']} M2, "
                 f"{want['statics_m3_new']} M3, {want['static_spares']} spare)")
    if statics and not any(CAROUSEL_WORD in f"{r.get('CONCEPT') or ''} {r.get('FIGMA TEMPLATE') or ''}".lower()
                           for r in statics):
        flag(f"{tag}the static pack has no carousel; at least one static is a carousel")


def scan_file(path: str, check_names: bool = True) -> list:
    ext = os.path.splitext(path)[1].lower()
    violations = []
    if ext in CODE_EXTS:
        segments = scan_py(path)
    elif ext in TEXT_EXTS:
        segments = scan_text(path)
    elif ext in DOCX_EXTS:
        segments = scan_docx(path)
        if check_names:
            violations.extend(check_naming(os.path.basename(path)))
    elif ext in XLSX_EXTS:
        segments = scan_xlsx(path)
        if check_names:
            violations.extend(check_naming(os.path.basename(path)))
    else:
        return []
    violations.extend(run_segment_checks(segments))
    # Set-level checks look at the whole file at once (for example post copy
    # length variance, which no single cell can reveal).
    violations.extend(run_set_checks(segments))
    if ext in DOCX_EXTS or ext in XLSX_EXTS:
        violations.extend(check_other_clients(segments, other_client_names(path)))
    if ext in DOCX_EXTS or ext in XLSX_EXTS:
        violations.extend(check_crm_placeholders(segments, path))
    if ext in XLSX_EXTS:
        violations.extend(check_rollout(path))
    return violations


def _iter_files(paths, skip_dirs):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in skip_dirs]
                for name in files:
                    ext = os.path.splitext(name)[1].lower()
                    if ext in SCANNABLE and not name.startswith("~$"):
                        yield os.path.join(root, name)
        elif os.path.isfile(p):
            yield p


def validate_paths(paths, check_names: bool = True, skip_dirs=None, skip_rules=None) -> Result:
    """Scan paths and return a Result.

    skip_rules: an optional iterable of rule ids to waive (their violations are
    dropped from the result). Used for per-client exceptions, for example a
    low-ticket free-trial client that legitimately names a "free" offer, which
    waives "premium-framing". See build.build_all and the premium_lead_magnet
    client flag.
    """
    skip_dirs = DEFAULT_SKIP_DIRS if skip_dirs is None else skip_dirs
    skip_rules = set(skip_rules or ())
    result = Result()
    for path in _iter_files(paths, skip_dirs):
        try:
            result.violations.extend(scan_file(path, check_names=check_names))
        except Exception as exc:  # keep scanning the rest of the set
            result.violations.append(_scan_error(path, exc))
    result.violations = _dedupe(result.violations)
    if skip_rules:
        result.violations = [v for v in result.violations if v.rule not in skip_rules]
    return result


def _scan_error(path, exc):
    from .checks import Violation

    return Violation(
        rule="scan-error",
        message=f"Could not scan file: {exc}",
        location=path,
        severity="warn",
    )


def validate_text(text: str, kind: str = "content", location: str = "<text>") -> Result:
    """Convenience entry point for unit tests and the eval harness."""
    result = Result()
    result.violations = _dedupe(run_segment_checks([Segment(text, location, kind=kind)]))
    return result
