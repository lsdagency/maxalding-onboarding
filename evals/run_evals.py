"""
Regression evals for the Maxalding onboarding plugin.

Two layers:
  1. Rule evals: known-bad strings MUST be caught with the right rule id, and
     known-good strings MUST pass. This locks the validator behaviour so the
     prompt and rules can change without silently regressing.
  2. Build eval: build every deliverable from evals/cases/sample_client.json,
     then run the QA gate over the outputs and assert zero errors. Skipped with
     a clear message if openpyxl / python-docx are not installed.

Run:
    python -m evals.run_evals
Exit code is non-zero if any eval fails.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile

# Make the package importable when run from the repo root.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from validator import validate_text, validate_paths  # noqa: E402

DASH = chr(0x2014)
ELLIPSIS = chr(0x2026)

# (description, text, kind, expected_rule_id)
BAD_CASES = [
    ("em dash", "Strength" + DASH + "that lasts", "content", "banned-character"),
    ("exclamation", "Book now!", "content", "banned-character"),
    ("ellipsis glyph", "Wait for it" + ELLIPSIS, "content", "banned-character"),
    ("ellipsis dots", "Wait for it...", "content", "banned-character"),
    ("banned word structure", "Our structure keeps you on track", "content", "banned-word"),
    ("banned word framework", "A framework for busy people", "content", "banned-word"),
    ("banned phrase", "Here's the truth about training", "content", "banned-phrase"),
    ("ai formula", "It is not a time problem, it is a focus problem", "content", "banned-formula"),
    ("positive language", "You are not lazy, you just need a plan", "content", "positive-language"),
    ("meta weight kg", "Lose 5 to 10kg for good", "content", "meta-weight-figure"),
    ("meta body phrasing", "Feel confident in your body again", "content", "meta-body-phrasing"),
    ("premium framing free", "Book your free consultation today", "content", "premium-framing"),
    ("post copy too long", "x" * 130, "post_copy", "length-limit"),
    ("headline too long", "x" * 45, "headline", "length-limit"),
    ("description too long", "x" * 30, "description", "length-limit"),
    ("video hook too long", "Hook 1: this spoken video hook is written to run well beyond twenty five words on purpose so the length check still fires for an overlong opening line today", "video_hook", "hook-length"),
    ("populated static hook", "Strength that fits a packed week", "static_hook", "static-hook-blank"),
    ("date in header", "DATE: 19/06/2026", "header", "no-date-in-header"),
    ("three hooks in one tracker cell", "Hook 1: one\nHook 2: two\nHook 3: three", "hook_cell", "hook-single"),
    ("legacy hook label in tracker cell", "Hook 1: Training keeps falling off your week", "hook_cell", "hook-single"),
    ("tracker date stamped", "today", "tracker_date", "tracker-date-blank"),
    ("contrastive correction, isnt/its", "The bit I love isn't the sprint times. It's the week he turns up early", "content", "contrastive-correction"),
    ("contrastive correction, not just", "Not just a group plan, an actual program built for him", "content", "contrastive-correction"),
    ("contrastive correction, not a/an", "Not a group plan with his name on the top, an actual program built for him", "content", "contrastive-correction"),
    ("hook filler opener, okay", "Okay, twenty percent off your first block with me", "video_hook", "hook-filler-opener"),
    ("hook filler opener, real quick", "Real quick, because I see this with almost every busy professional I meet", "video_hook", "hook-filler-opener"),
    ("venue language, come inside", "Come inside and see what a session feels like", "content", "venue-language"),
    ("venue language, our studio", "Step inside our studio and meet the team", "content", "venue-language"),
    ("venue language, through our doors", "The moment you come through our doors we know your name", "content", "venue-language"),
    ("venue language, under one roof", "Everything you need is under one roof", "content", "venue-language"),
    ("venue language, our facility", "Sessions run in our facility seven days a week", "content", "venue-language"),
    ("stock opener it starts with", "It starts with your week. We go through your working hours", "content", "it-starts-with"),
    ("stock opener it all starts with", "It all starts with a consultation call with me", "content", "it-starts-with"),
]

# (description, text, kind) that must produce zero violations
GOOD_CASES = [
    ("clean content", "Strength that fits the life you already lead", "content"),
    ("structure exempt in rule cell", "Avoid the words structure and framework", "rule_statement"),
    ("clean post copy", "A plan built around your week, so progress finally holds.", "post_copy"),
    ("clean headline", "Strength built around your week", "headline"),
    ("clean description", "Strength that lasts", "description"),
    ("clean video hook", "Training keeps falling off your week", "video_hook"),
    ("blank static hook cell", "", "static_hook"),
    ("single unlabelled tracker hook cell", "Training keeps falling off your week", "hook_cell"),
    ("hook opening on the offer", "Twenty percent off your first block of personal training with me", "video_hook"),
    ("okay later in a hook is not an opener", "See this plate? Okay, twenty kilos", "video_hook"),
    ("clean header", "CLIENT: Northside Strength Co", "header"),
    ("plain negation is not a contrastive correction", "There is no guarantee attached to this and I would not offer you one", "content"),
    ("negation across a full stop stays clean", "Club training builds the side. Nobody is building him", "content"),
    ("not-clause with no corrective pair", "Not everyone is ready for this, and that is completely fine", "content"),
    ("naming a competitor's building is not venue language", "Without the intimidation of a traditional gym", "content"),
    ("a lapsed gym membership is not venue language", "She had a gym membership for two years and used it twice", "content"),
    ("outdoor copy stays clean", "Training outdoors at Glenhaven Oval, rain or shine", "content"),
    ("come and train is not come inside", "Come and train with us on Saturday morning", "content"),
    ("a session that starts with a warm-up is fine", "Every session starts with a proper warm-up", "content"),
    ("first, we'll sit down is the spoken version", "First, we'll sit down and go through what your week actually looks like", "content"),
]


def run_rule_evals():
    failures = []
    for desc, text, kind, expected in BAD_CASES:
        result = validate_text(text, kind=kind)
        rules_hit = {v.rule for v in result.violations}
        if expected not in rules_hit:
            failures.append(f"BAD  [{desc}] expected '{expected}', got {sorted(rules_hit) or 'none'}")
    for desc, text, kind in GOOD_CASES:
        result = validate_text(text, kind=kind)
        if not result.ok:
            hit = [(v.rule, v.message) for v in result.errors]
            failures.append(f"GOOD [{desc}] expected clean, got {hit}")
    return failures


def run_set_evals():
    """Set-level checks look at a whole file at once, so validate_text (single
    segment) cannot exercise them. Post copy variance is the case that matters:
    every cell can be individually legal and the SET still be patterned."""
    from validator.checks import Segment, run_set_checks

    def rules_for(lengths):
        segs = [
            Segment("x" * n, f"f.xlsx [AD COPY!C{i}]", kind="post_copy")
            for i, n in enumerate(lengths, start=2)
        ]
        return {v.rule for v in run_set_checks(segs)}

    failures = []

    # Clustered near the 125 limit: the original failure mode.
    if "post-copy-variance" not in rules_for([118, 120, 121, 123, 124]):
        failures.append("SET [clustered at limit] expected 'post-copy-variance'")

    # Clustered in the middle: the 2026-08-06 failure mode, every cell legal.
    if "post-copy-variance" not in rules_for([51, 58, 63, 67, 72]):
        failures.append("SET [clustered mid-range] expected 'post-copy-variance'")

    # Wide spread but nothing genuinely short.
    if "post-copy-variance" not in rules_for([60, 75, 90, 105, 118]):
        failures.append("SET [no short post] expected 'post-copy-variance'")

    # A healthy hand-written spread must pass clean.
    if rules_for([21, 34, 62, 89, 104]):
        failures.append("SET [varied spread] expected clean")

    # Below the minimum set size the spread is not judged.
    if rules_for([60, 62]):
        failures.append("SET [tiny set] expected clean")

    return failures


def run_carousel_card_evals():
    """Carousel tiles each carry a headline, 30 max (Liam 2026-12-16)."""
    failures = []
    r = validate_text("x" * 31, kind="card_headline")
    if "length-limit" not in {v.rule for v in r.violations}:
        failures.append("CARD [31 char tile headline] expected 'length-limit'")
    if not validate_text("First session just £29", kind="card_headline").ok:
        failures.append("CARD [22 char tile headline] expected clean")
    try:
        import openpyxl  # noqa: F401
    except Exception:
        return failures
    from build.ad_copy import validate as ad_validate, build_ad_copy
    posts = ["Short one here", "A second post that runs a fair bit longer than the first one does",
             "Third", "Fourth post, mid length for the spread check", "Fifth post copy line"]
    data = {"client_business_name": "Sample Studio", "campaign": "Eval",
            "ad_copy": {"concepts": [{"concept": "Carousel (Static)", "posts": posts,
                                      "cards": [{"card": "1 Cover", "headline": "Private PT in town"},
                                                {"card": "2 End", "headline": "First session just £29"}]}],
                        "headlines": ["One", "Two", "Three", "Four", "Five"], "description": "Tagline"}}
    if ad_validate(data):
        failures.append(f"CARD [valid carousel data] expected clean, got {ad_validate(data)}")
    bad = json.loads(json.dumps(data)); del bad["ad_copy"]["concepts"][0]["cards"]
    if not any("no cards" in p for p in ad_validate(bad)):
        failures.append("CARD [carousel without cards] expected a build error")
    with tempfile.TemporaryDirectory() as out_dir:
        path = build_ad_copy(data, out_dir)
        from validator.validate import scan_xlsx as collect_segments
        kinds = [s.kind for s in collect_segments(path)]
        if kinds.count("card_headline") != 2:
            failures.append(f"CARD [built file] expected 2 card_headline cells, got {kinds.count('card_headline')}")
    return failures


def run_build_eval():
    try:
        import openpyxl  # noqa: F401
        import docx  # noqa: F401
    except Exception as exc:
        print(f"  build eval SKIPPED (missing dependency: {exc})")
        return []

    from build.build_all import build_all

    case_path = os.path.join(ROOT, "evals", "cases", "sample_client.json")
    with open(case_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    failures = []
    with tempfile.TemporaryDirectory() as out_dir:
        outputs = build_all(data, out_dir, workspace=out_dir)  # no logo present, fine
        result = validate_paths(list(outputs.values()))
        if not result.ok:
            for v in result.errors:
                failures.append(f"BUILD [{v.rule}] {v.message} at {v.location}")
    return failures


def run_other_client_eval():
    """other-client-name needs a workspace/clients tree, so build a tiny one."""
    import tempfile
    from validator.checks import Segment
    from validator.validate import other_client_names, check_other_clients

    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("AMPWR Coaching", "Xcelerate Performance", "Unstoppable Training Studio"):
            os.makedirs(os.path.join(tmp, "clients", name, "Oct-13-campaign"))
        path = os.path.join(tmp, "clients", "AMPWR Coaching", "Oct-13-campaign", "x.docx")
        names = other_client_names(path)
        cases = [
            ("full name is an error", "As we did for Xcelerate Performance last month", "error"),
            ("short form is a warning", "Cut anything that asks for sympathy, the Xcelerate rule", "warn"),
            ("ordinary word is not a client", "Feel unstoppable after forty", None),
            ("own client is fine", "AMPWR Coaching online coaching", None),
        ]
        for desc, text, expected in cases:
            hits = check_other_clients([Segment(text, "<eval>", kind="content")], names)
            sev = {v.severity for v in hits}
            if expected is None and hits:
                failures.append(f"OTHER-CLIENT [{desc}] expected clean, got {sorted(sev)}")
            elif expected and expected not in sev:
                failures.append(f"OTHER-CLIENT [{desc}] expected {expected}, got {sorted(sev) or 'none'}")
        outside = other_client_names(os.path.join(tmp, "x.docx"))
        if outside:
            failures.append("OTHER-CLIENT a file outside workspace/clients should get no names")
    return failures


def run_rollout_evals():
    """Budget rollout (Liam, 2026-12-10): 1 concept per 100 GBP, half video,
    half static, 15-static pack per 5, 3 hooks per video, one carousel."""
    import copy
    from build.rollout import counts, plan, check

    failures = []
    expect = {
        1000: dict(videos=5, statics_m1=5, static_pack=15, statics_m2_new=3,
                   statics_m3_new=5, static_spares=2, video_winners=2, static_winners=2),
        2000: dict(videos=10, statics_m1=10, static_pack=30, statics_m2_new=6,
                   statics_m3_new=10, static_spares=4, video_winners=4, static_winners=4),
        300: dict(videos=3, statics_m1=3),
    }
    for gbp, want in expect.items():
        got = counts(gbp)
        for k, v in want.items():
            if got[k] != v:
                failures.append(f"ROLLOUT counts({gbp}) {k} = {got[k]}, expected {v}")
    if plan({"monthly_budget": 2000, "currency": "AUD"})["videos"] != 5:
        failures.append("ROLLOUT AU$2,000 should size like £1,000 (5 videos)")
    try:
        plan({"monthly_budget": 1500, "currency": "USD"})
        failures.append("ROLLOUT a currency with no fixed rate should ask for budget_gbp")
    except ValueError:
        pass

    case_path = os.path.join(ROOT, "evals", "cases", "rollout_client.json")
    with open(case_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    if check(data):
        failures.append(f"ROLLOUT sample case should match its budget: {check(data)}")

    no_carousel = copy.deepcopy(data)
    no_carousel["statics"] = [dict(s, concept="Benefits", template="Benefits")
                              if "Carousel" in s["template"] else s for s in no_carousel["statics"]]
    if not any("carousel" in p for p in check(no_carousel)):
        failures.append("ROLLOUT a pack with no carousel should be flagged")
    wrong_lead = copy.deepcopy(data)
    m1 = [x for x in wrong_lead["statics"] if x["month"] == "M1"]
    m1[0], m1[2] = m1[2], m1[0]   # carousel first
    wrong_lead["statics"] = m1 + [x for x in wrong_lead["statics"] if x["month"] != "M1"]
    if not any("lead with an image static" in p for p in check(wrong_lead)):
        failures.append("ROLLOUT month-1 statics not led image, text-only, carousel should be flagged")
    override = copy.deepcopy(data)
    override["statics"][1] = dict(override["statics"][1], template="Myth Buster", format="text")
    if check(override):
        failures.append(f"ROLLOUT a row marked format text should count as text only: {check(override)}")
    one_hook = copy.deepcopy(data)
    one_hook["scripts"]["concepts"][0]["hooks"] = one_hook["scripts"]["concepts"][0]["hooks"][:1]
    if not any("hooks" in p for p in check(one_hook)):
        failures.append("ROLLOUT a video with 1 hook should be flagged")
    if check({"videos": [], "statics": []}) == []:
        failures.append("ROLLOUT a pack with no rollout block should be flagged")
    if check({"rollout": {"waived": "single-offer promo"}}):
        failures.append("ROLLOUT a waived rollout should pass")

    try:
        import openpyxl
    except Exception as exc:
        print(f"  rollout build eval SKIPPED (missing dependency: {exc})")
        return failures
    from build.asset_tracker import build_asset_tracker
    with tempfile.TemporaryDirectory() as out_dir:
        crm = copy.deepcopy(data)
        crm["crm"] = {"workflows": [{"name": "Lead Follow Up", "messages": [
            {"type": "sms", "delay": "Immediately", "body": "[CLIENT ACTION: add a story]"}]}]}
        path = build_asset_tracker(crm, out_dir)
        if "CRM" not in openpyxl.load_workbook(path).sheetnames:
            failures.append("CRM copy should build into a CRM tab of the Creative Plan")
        if not any(v.rule == "crm-placeholder" for v in validate_paths([path]).errors):
            failures.append("CRM tab placeholder should be flagged")
        path = build_asset_tracker(copy.deepcopy(data), out_dir)
        result = validate_paths([path])
        for v in result.errors:
            failures.append(f"ROLLOUT BUILD [{v.rule}] {v.message} at {v.location}")
        wb = openpyxl.load_workbook(path)
        wb["STATICS"]["B16"] = "M3"   # move a spare into month 3
        wb.save(path)
        if not any(v.rule == "rollout-counts" for v in validate_paths([path]).errors):
            failures.append("ROLLOUT validator should flag a static pack that no longer matches the budget")
        try:
            build_asset_tracker(no_carousel, out_dir)
            failures.append("ROLLOUT build should refuse a pack with no carousel")
        except ValueError:
            pass
    return failures


def run_version_eval():
    """The plugin has two version strings (plugin.json and rules/rules.yaml).
    They drifted once (rules.yaml sat on 0.9.0 until 0.13.1); this locks them
    together so a bump cannot miss one."""
    try:
        import yaml
    except Exception as exc:
        print(f"  version eval SKIPPED (missing dependency: {exc})")
        return []
    with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as fh:
        plugin_version = json.load(fh)["version"]
    with open(os.path.join(ROOT, "rules", "rules.yaml"), encoding="utf-8") as fh:
        rules_version = yaml.safe_load(fh).get("version")
    if plugin_version != rules_version:
        return [
            f"VERSION plugin.json is {plugin_version} but rules/rules.yaml is "
            f"{rules_version}; bump both together"
        ]
    return []


def main():
    print("Running rule evals...")
    failures = run_rule_evals()
    print("Running set-level evals...")
    failures += run_set_evals()
    print("Running carousel card evals...")
    failures += run_carousel_card_evals()
    print("Running build eval...")
    failures += run_build_eval()
    print("Running other-client eval...")
    failures += run_other_client_eval()
    print("Running budget rollout evals...")
    failures += run_rollout_evals()
    print("Running version eval...")
    failures += run_version_eval()
    from evals.edit_evals import run_unit_evals, run_render_eval
    print("Running video edit evals...")
    failures += run_unit_evals()
    print("Running video edit render eval...")
    failures += run_render_eval()
    from evals.static_evals import run_static_evals
    print("Running statics evals...")
    failures += run_static_evals()

    if failures:
        print(f"\n{len(failures)} eval failure(s):")
        for f in failures:
            print(f"  {f}")
        return 1
    print("\nAll evals passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
