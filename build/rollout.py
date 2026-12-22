"""
Budget-led creative rollout (Liam, 2026-12-10).

Every creative pack is sized from the client's monthly ad budget, so the team
and Lian always know how many assets a campaign uses and when each one runs.

The rule, modelled on 1,000 GBP a month and scaled in proportion:

    1 concept per 100 GBP of monthly budget, half video, half static.
    Budgets in another currency use the GBP equivalent (AUD 200 = GBP 100).

    MONTH 1  5 unique video concepts (Hook 1 of each) and 5 unique static concepts.
    MONTH 2  Scale the 2 winning videos and test their other 2 hooks (Lian edits
             these after month 1). Keep the 2 winning statics and add 3 new
             statics from the pack.
    MONTH 3  Scale the winners with ad spend up 50 percent. Test the last 5
             statics from the pack. Start the creative pack for months 4 to 6.

    Every video concept is briefed with 3 hooks, all filmed in the first shoot.
    The interview concept counts as one video concept: its 3 interviews (3
    different people) stand in for the 3 hooks.

    The static pack is 15 (3 per month-1 static): 5 in month 1, 3 in month 2,
    5 in month 3 and 2 spares to swap in for a rejected or tired ad. At least
    one static in the pack is a carousel.

    Month 1 statics lead with one image static, then one text-only static,
    then the carousel, in that order as the first three M1 rows (Liam,
    2026-12-22, YNR Outdoors: "we should always lead with one image static and
    one text only static then the carousel"). A static's format comes from its
    template (Big Type and Text Thread are text only, a carousel is a
    carousel, everything else is an image static); set "format": "text" or
    "image" on the row to override it.

    Winners are picked on lowest cost per lead, read alongside CTR, thumb-stop
    ratio (3 second views over impressions) and hold rate.

The client data carries:

    "rollout": {"monthly_budget": 1000, "currency": "GBP"}
    "rollout": {"monthly_budget": 2000, "currency": "AUD"}         # = 1,000 GBP
    "rollout": {"monthly_budget": 1500, "currency": "USD", "budget_gbp": 1150}
    "rollout": {"waived": "single-offer promo, Liam agreed 2026-12-12"}
    "rollout": {"currency": "GBP", "sites": {"Feltham": 1000, "Camberley": 500}}

Multi-site (Liam, 2026-12-14, Relentless Generation): one Creative Plan holds
every site's plan, but each site keeps its own budget and is sized on it. Every
video and static carries "site", and the counts are checked site by site.

    from build.rollout import plan, check
    p = plan(data["rollout"])
"""

from __future__ import annotations

import math

CONCEPT_GBP = 100          # 1 concept per 100 GBP a month
HOOKS_PER_VIDEO = 3        # every video concept is briefed with 3 hooks
INTERVIEWS_PER_CONCEPT = 3 # the interview concept: 3 people stand in for 3 hooks
MIN_EACH = 3               # floor so a small budget still has winners to pick
WINNER_SHARE = 0.4         # 2 winners from 5
M2_NEW_SHARE = 0.6         # 3 new statics in month 2 per 5 in month 1
PACK_MULTIPLE = 3          # 15 statics per 5 in month 1
M3_SPEND_UPLIFT = 0.5      # month 3 ad spend up 50 percent

# GBP per unit of each currency. Liam, 2026-12-10: "I think GBP always, so for
# AUD it's equivalent of $200". Any other currency needs budget_gbp set.
GBP_PER_UNIT = {"GBP": 1.0, "AUD": 0.5}
SYMBOL = {"GBP": "£", "AUD": "AU$", "USD": "US$", "EUR": "€", "NZD": "NZ$", "CAD": "CA$"}

MONTHS = ["M1", "M2", "M3", "Spare"]
CAROUSEL_WORD = "carousel"
# Templates with no photo (Figma ad system). Anything else counts as an image static.
TEXT_ONLY_TEMPLATES = ("big type", "text thread", "ugly")
M1_LEAD = ("image", "text", "carousel")


def _half_up(x: float) -> int:
    return int(math.floor(x + 0.5))


def waived(rollout) -> bool:
    return bool(rollout) and bool(rollout.get("waived"))


def active(data) -> bool:
    r = data.get("rollout")
    return bool(r) and not waived(r)


def site_budgets(rollout) -> dict:
    """{site: monthly budget} for a multi-site rollout, otherwise {}."""
    return dict((rollout or {}).get("sites") or {})


def site_rollout(rollout, site) -> dict:
    """The single-site rollout for one site of a multi-site rollout."""
    return {"monthly_budget": site_budgets(rollout)[site],
            "currency": rollout.get("currency", "GBP")}


def budget_gbp(rollout) -> float:
    if site_budgets(rollout):
        return sum(budget_gbp(site_rollout(rollout, s)) for s in site_budgets(rollout))
    if rollout.get("budget_gbp") is not None:
        return float(rollout["budget_gbp"])
    currency = str(rollout.get("currency", "GBP")).upper()
    if currency not in GBP_PER_UNIT:
        raise ValueError(
            f"rollout: no fixed GBP rate for {currency}. Set rollout.budget_gbp to the "
            "GBP equivalent of the monthly budget (concepts are always counted in GBP)."
        )
    return float(rollout["monthly_budget"]) * GBP_PER_UNIT[currency]


def counts(gbp: float) -> dict:
    """Asset counts for a monthly budget in GBP."""
    concepts = int(gbp // CONCEPT_GBP)
    videos = max(MIN_EACH, (concepts + 1) // 2)   # an odd concept goes to video
    statics = max(MIN_EACH, concepts // 2)
    m2_new = _half_up(statics * M2_NEW_SHARE)
    pack = statics * PACK_MULTIPLE
    return {
        "budget_gbp": gbp,
        "concepts": videos + statics,
        "videos": videos,
        "statics_m1": statics,
        "static_pack": pack,
        "statics_m2_new": m2_new,
        "statics_m3_new": statics,
        "static_spares": pack - statics - m2_new - statics,
        "video_winners": max(1, _half_up(videos * WINNER_SHARE)),
        "static_winners": max(1, _half_up(statics * WINNER_SHARE)),
    }


def money(amount: float, currency: str) -> str:
    sym = SYMBOL.get(currency.upper())
    return f"{sym}{amount:,.0f}" if sym else f"{amount:,.0f} {currency.upper()}"


def plan(rollout) -> dict:
    """Counts plus the month-by-month lines for the Creative Plan ROLLOUT tab."""
    gbp = budget_gbp(rollout)
    c = counts(gbp)
    currency = str(rollout.get("currency", "GBP")).upper()
    budget = float(rollout.get("monthly_budget", gbp))
    v, s, wv, ws = c["videos"], c["statics_m1"], c["video_winners"], c["static_winners"]
    c["currency"] = currency
    c["monthly_budget"] = budget
    # hold_budget: the client has capped spend, so month 3 keeps the same budget
    c["hold_budget"] = bool(rollout.get("hold_budget"))
    c["m3_budget"] = budget if c["hold_budget"] else budget * (1 + M3_SPEND_UPLIFT)
    c["months"] = [
        ("MONTH 1", (
            f"{v} unique video concepts, Hook 1 of each (the interview concept runs its strongest interview)\n"
            f"{s} unique static concepts")),
        ("MONTH 2", (
            f"Scale the {wv} winning videos and test their other 2 hooks ({wv * 2} new hook ads, "
            "Lian edits these after month 1)\n"
            f"Keep the {ws} winning statics and add {c['statics_m2_new']} new statics from the pack")),
        ("MONTH 3", (
            (f"Keep spend at {money(budget, currency)} a month (the client's cap) and put it behind the winners\n"
             if c["hold_budget"] else
             f"Scale the winners with ad spend up 50 percent, to {money(c['m3_budget'], currency)} a month\n")
            + f"Test the last {c['statics_m3_new']} statics from the pack\n"
            "Start the creative pack for months 4 to 6")),
        ("SPARES", (
            f"{c['static_spares']} {'static' if c['static_spares'] == 1 else 'statics'} held back to swap in for a rejected or tired ad")),
        ("PICKING WINNERS", (
            "Lowest cost per lead, read alongside CTR, thumb-stop ratio and hold rate")),
    ]
    return c


def _is_carousel(static) -> bool:
    text = f"{static.get('concept', '')} {static.get('template', '')}".lower()
    return CAROUSEL_WORD in text


def static_format(static) -> str:
    """image, text or carousel. An explicit "format" on the row wins."""
    fmt = str(static.get("format", "")).strip().lower()
    if fmt in M1_LEAD:
        return fmt
    if _is_carousel(static):
        return "carousel"
    template = f"{static.get('template', '')} {static.get('concept', '')}".lower()
    if any(t in template for t in TEXT_ONLY_TEMPLATES):
        return "text"
    return "image"


def _check_m1_lead(statics, tag) -> list:
    m1 = [x for x in statics if str(x.get("month", "")) == "M1"]
    if len(m1) < len(M1_LEAD):
        return []
    got = [static_format(x) for x in m1[:len(M1_LEAD)]]
    if got != list(M1_LEAD):
        return [f"{tag}month-1 statics must lead with an image static, then a text-only static, "
                f"then the carousel (first three M1 rows are {', '.join(got)})"]
    return []


def _check_counts(videos, statics, c, tag) -> list:
    problems = []
    m1 = [x for x in videos if str(x.get("month", "M1")) == "M1"]
    if len(m1) != c["videos"]:
        problems.append(f"{tag}{len(m1)} month-1 video concepts, the budget calls for {c['videos']}")
    want = {"M1": c["statics_m1"], "M2": c["statics_m2_new"],
            "M3": c["statics_m3_new"], "Spare": c["static_spares"]}
    for month, n in want.items():
        got = len([x for x in statics if str(x.get("month", "")) == month])
        if got != n:
            problems.append(f"{tag}{got} statics marked {month}, the budget calls for {n}")
    unplaced = [x.get("concept", "?") for x in statics if str(x.get("month", "")) not in MONTHS + ["Extra"]]
    if unplaced:
        problems.append(f"{tag}statics with no month (M1, M2, M3 or Spare): " + ", ".join(unplaced))
    if statics and not any(_is_carousel(x) for x in statics):
        problems.append(f"{tag}the static pack has no carousel")
    problems += _check_m1_lead(statics, tag)
    return problems


def check(data) -> list:
    """Problems with a pack against its budget. Empty list means it matches."""
    r = data.get("rollout")
    if not r:
        return ["rollout is missing: set rollout.monthly_budget and currency (or rollout.waived with a reason)"]
    if waived(r):
        return []
    problems = []
    all_videos, all_statics = data.get("videos", []), data.get("statics", [])
    sites = site_budgets(r)
    if sites:
        stray = sorted({str(x.get("site", "")) for x in all_videos + all_statics} - set(sites))
        if stray:
            problems.append(f"rows marked with a site that has no budget in rollout.sites: {', '.join(stray)}")
        for site in sites:
            problems += _check_counts([x for x in all_videos if x.get("site") == site],
                                      [x for x in all_statics if x.get("site") == site],
                                      plan(site_rollout(r, site)), f"{site}: ")
    else:
        problems += _check_counts(all_videos, all_statics, plan(r), "")
    for concept in data.get("scripts", {}).get("concepts", []):
        if concept.get("organic") or concept.get("kind") in ("brief", "organic"):
            continue
        beats = concept.get("script", [])
        interview = concept.get("kind") == "interview" or (beats and not any(b.get("line") for b in beats))
        if interview:
            continue
        hooks = [h for h in concept.get("hooks", []) if h]
        if len(hooks) != HOOKS_PER_VIDEO:
            problems.append(f"video '{concept.get('name', '?')}' has {len(hooks)} hooks, every video is briefed with {HOOKS_PER_VIDEO}")
    return problems
