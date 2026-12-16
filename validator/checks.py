"""
Individual deterministic checks for the Maxalding QA gate.

Each check operates on Segment objects and returns a list of Violation objects.
A Segment carries its text, a human-readable location, and a kind that controls
which checks apply. Character checks apply to every kind. Word, phrase, Meta and
premium-framing checks skip rule-statement and code-definition segments, because
those legitimately quote the banned items in order to document them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from . import rules


# ---------------------------------------------------------------------------
# Data containers
# ---------------------------------------------------------------------------
# Segment kinds:
#   content       general audience-facing copy (all checks apply)
#   rule_statement a cell/paragraph that documents a rule (char checks only)
#   code_string   a Python string literal from a build script (char checks only)
#   post_copy     an AD COPY post-copy cell (adds 125 char limit)
#   headline      an AD COPY headline cell (adds 40 char limit)
#   description   the AD COPY description cell (adds 25 char limit)
#   card_headline a carousel tile headline in the CAROUSEL CARDS block (adds 30 char limit)
#   video_hook    a video hook cell (spoken line; adds a generous word limit)
#   static_hook   a static hook cell (adds 5 to 10 word limit)
#   header        a document header paragraph (adds no-date check)

CONTENT_KINDS = {
    "content",
    "post_copy",
    "headline",
    "description",
    "card_headline",
    "video_hook",
    "static_hook",
    "hook_cell",
    "header",
}


@dataclass
class Segment:
    text: str
    location: str
    kind: str = "content"


@dataclass
class Violation:
    rule: str
    message: str
    location: str
    severity: str = "error"   # "error" or "warn"
    snippet: str = ""


@dataclass
class Result:
    violations: list = field(default_factory=list)

    @property
    def errors(self):
        return [v for v in self.violations if v.severity == "error"]

    @property
    def warnings(self):
        return [v for v in self.violations if v.severity == "warn"]

    @property
    def ok(self):
        return len(self.errors) == 0


def _snippet(text: str, idx: int, width: int = 40) -> str:
    start = max(0, idx - width)
    end = min(len(text), idx + width)
    return text[start:end].replace("\n", " ").strip()


def _word_count(text: str) -> int:
    return len([w for w in re.split(r"\s+", text.strip()) if w])


# ---------------------------------------------------------------------------
# Character checks (apply to every segment, including rule statements and code)
# ---------------------------------------------------------------------------
def check_characters(seg: Segment) -> list:
    out = []
    for label, literal in rules.BANNED_CHARACTERS.items():
        idx = seg.text.find(literal)
        if idx != -1:
            out.append(
                Violation(
                    rule="banned-character",
                    message=f"Contains a {label}",
                    location=seg.location,
                    snippet=_snippet(seg.text, idx),
                )
            )
    return out


# ---------------------------------------------------------------------------
# Word and phrase checks (content only)
# ---------------------------------------------------------------------------
def check_banned_words(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    lowered = seg.text.lower()
    for word in rules.BANNED_WORDS:
        for m in re.finditer(r"\b" + re.escape(word) + r"\b", lowered):
            out.append(
                Violation(
                    rule="banned-word",
                    message=f'Banned word "{word}" used in a programme or plan sense',
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
            break  # one report per word per segment is enough
    return out


def check_banned_phrases(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    lowered = seg.text.lower()
    for phrase in rules.BANNED_PHRASES:
        idx = lowered.find(phrase)
        if idx != -1:
            out.append(
                Violation(
                    rule="banned-phrase",
                    message=f'Banned phrase "{phrase}"',
                    location=seg.location,
                    snippet=_snippet(seg.text, idx),
                )
            )
    return out


def check_banned_formula(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    for pat in rules.BANNED_FORMULA_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="banned-formula",
                    message='AI-tell "it is not a X problem, it is a Y problem" construction',
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    if out:
        # Already flagged as an error; do not also warn on the same line.
        return out
    for pat in rules.CONTRASTIVE_CORRECTION_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="contrastive-correction",
                    message=(
                        'reads like the banned "not X, it is Y" formula; '
                        "state the idea directly unless the contrast is doing real work"
                    ),
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                    severity="warn",
                )
            )
            break
    return out


def check_positive_language(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    for pat in rules.POSITIVE_LANGUAGE_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="positive-language",
                    message="Frames the problem as a personal failing (positive-language rule)",
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    return out


# ---------------------------------------------------------------------------
# Meta compliance (content only)
# ---------------------------------------------------------------------------
def check_meta(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    for pat in rules.META_WEIGHT_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="meta-weight-figure",
                    message="Specific weight figure (Meta personal-attributes risk)",
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    lowered = seg.text.lower()
    for phrase in rules.META_BODY_PHRASES:
        idx = lowered.find(phrase)
        if idx != -1:
            out.append(
                Violation(
                    rule="meta-body-phrasing",
                    message=f'Body-attribute phrasing "{phrase}" (Meta personal-attributes risk)',
                    location=seg.location,
                    snippet=_snippet(seg.text, idx),
                )
            )
    for pat in rules.META_YOU_NEGATIVE_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="meta-you-negative",
                    message='"you" plus a negative physical trait (Meta personal-attributes risk)',
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    return out


# ---------------------------------------------------------------------------
# Premium framing (content only)
# ---------------------------------------------------------------------------
def check_premium_framing(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    for pat in rules.PREMIUM_FRAMING_BANNED:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="premium-framing",
                    message="Discount language in audience-facing copy (premium-framing rule)",
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    return out


# ---------------------------------------------------------------------------
# Physical format of the business (content only)
# ---------------------------------------------------------------------------
def check_venue_language(seg: Segment) -> list:
    """Flag copy that asserts an indoor space the client may not have.

    Runs by default, because the failure it catches (an outdoor bootcamp told
    people to "come inside") is invisible to every other check and was only
    found by a human reading the pack. build.build_all waives it for a client
    whose business_format is indoor.
    """
    if seg.kind not in CONTENT_KINDS:
        return []
    out = []
    for pat in rules.VENUE_LANGUAGE_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="venue-language",
                    message=(
                        "asserts an indoor space; confirm the client's physical "
                        "format (outdoor and online clients have no building)"
                    ),
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                    severity="warn",
                )
            )
    return out


# ---------------------------------------------------------------------------
# Length and word-count checks (kind-specific)
# ---------------------------------------------------------------------------
def check_lengths(seg: Segment) -> list:
    out = []
    limits = {
        "post_copy": (rules.POST_COPY_MAX, "post copy"),
        "headline": (rules.HEADLINE_MAX, "headline"),
        "description": (rules.DESCRIPTION_MAX, "description"),
        "card_headline": (rules.CARD_HEADLINE_MAX, "carousel card headline"),
    }
    if seg.kind in limits:
        limit, label = limits[seg.kind]
        n = len(seg.text)
        if n > limit:
            out.append(
                Violation(
                    rule="length-limit",
                    message=f"{label} is {n} characters, limit is {limit}",
                    location=seg.location,
                    snippet=seg.text[:60],
                )
            )
    return out


def check_hooks(seg: Segment) -> list:
    out = []
    if seg.kind == "video_hook":
        m = rules.HOOK_FILLER_OPENER.match(seg.text)
        if m:
            out.append(
                Violation(
                    rule="hook-filler-opener",
                    message=(
                        f'video hook opens on the filler "{m.group(1)}"; '
                        "open on the content, the first word has to earn attention"
                    ),
                    location=seg.location,
                    snippet=seg.text[:60],
                    severity="warn",
                )
            )
        n = _word_count(seg.text)
        if n >= rules.VIDEO_HOOK_MAX_WORDS:
            out.append(
                Violation(
                    rule="hook-length",
                    message=f"video hook is {n} words, must be under {rules.VIDEO_HOOK_MAX_WORDS}",
                    location=seg.location,
                    snippet=seg.text[:60],
                )
            )
    elif seg.kind == "static_hook":
        # Statics leave HOOK GUIDANCE BLANK (Feedback 2026-08-11, Xcelerate
        # Performance). All the on-screen copy for a static, the hook line, any
        # subline or bullets and the CTA, lives in BEATS. Carrying the hook line
        # in both columns just repeats it and reads as confusing. HOOK GUIDANCE
        # is effectively a video-only column now.
        if not seg.text.strip():
            return out
        out.append(
            Violation(
                rule="static-hook-blank",
                message=(
                    "statics leave HOOK GUIDANCE blank; the hook line belongs in "
                    "BEATS with the rest of the on-screen copy"
                ),
                location=seg.location,
                snippet=seg.text[:60],
                severity="warn",
            )
        )
    return out


# ---------------------------------------------------------------------------
# No date in header (header segments only)
# ---------------------------------------------------------------------------
def check_no_date(seg: Segment) -> list:
    if seg.kind != "header":
        return []
    out = []
    for pat in rules.DATE_PATTERNS:
        m = re.search(pat, seg.text, re.IGNORECASE)
        if m:
            out.append(
                Violation(
                    rule="no-date-in-header",
                    message="Date or DATE label found in the document header",
                    location=seg.location,
                    snippet=_snippet(seg.text, m.start()),
                )
            )
    return out


# ---------------------------------------------------------------------------
# Filename naming convention (operates on a filename string)
# ---------------------------------------------------------------------------
def check_naming(filename: str) -> list:
    out = []
    m = re.match(rules.NAMING_REGEX, filename)
    if not m:
        out.append(
            Violation(
                rule="naming-convention",
                message=(
                    "Filename does not match MAXALDING - [Client] - [Campaign] - "
                    "[Deliverable].[ext] (campaign segment optional for client-wide "
                    "files) with the approved deliverable names"
                ),
                location=filename,
            )
        )
        return out
    deliverable, ext = m.group(2), m.group(3)
    expected_ext = rules.DELIVERABLES.get(deliverable)
    if expected_ext and ext != expected_ext:
        out.append(
            Violation(
                rule="naming-convention",
                message=f'"{deliverable}" must be a .{expected_ext} file, found .{ext}',
                location=filename,
            )
        )
    return out


# ---------------------------------------------------------------------------
# Segment runner: applies the right checks based on kind
# ---------------------------------------------------------------------------
def check_post_copy_punctuation(seg: Segment) -> list:
    """Post copy should not end with a full stop; it reads unnatural in an ad.
    Ellipsis is handled by the banned-character check, so a trailing '..' is
    left for that check to flag."""
    if seg.kind != "post_copy":
        return []
    stripped = seg.text.rstrip()
    if stripped.endswith(".") and not stripped.endswith(".."):
        return [
            Violation(
                rule="post-copy-punctuation",
                message="post copy should not end with a full stop",
                location=seg.location,
                snippet=seg.text[-60:],
                severity="warn",
            )
        ]
    return []


_LEGACY_HOOK_LABEL_RE = re.compile(r"^\s*Hook\s*\d*\s*(\([^)]*\))?\s*:", re.IGNORECASE)


def check_hook_single(seg: Segment) -> list:
    """The Creative Tracker HOOK GUIDANCE column holds ONE hook, not three.

    Feedback 2026-08-06 (Kure by Konrad): in practice only one hook was ever
    used off the tracker, so the column was renamed HOOK GUIDANCE and now
    carries the single strongest hook, perfected, to show at a glance how the
    video is likely to open. One line, no "Hook 1:" label, because the column
    name already says what it is.

    This applies to the tracker only. The Video Ad Scripts still carry three
    hook options (Option A, B, C, all filmed) and are unaffected.
    """
    if seg.kind != "hook_cell":
        return []
    lines = [ln for ln in seg.text.splitlines() if ln.strip()]
    out = []
    if len(lines) > 1:
        out.append(
            Violation(
                rule="hook-single",
                message=(
                    f"HOOK GUIDANCE holds {len(lines)} hooks, must hold exactly "
                    f"one. Pick the strongest and perfect it"
                ),
                location=seg.location,
                snippet=seg.text[:80].replace("\n", " / "),
            )
        )
    if lines and _LEGACY_HOOK_LABEL_RE.match(lines[0]):
        out.append(
            Violation(
                rule="hook-single",
                message=(
                    'drop the "Hook 1:" label, the column is already named '
                    "HOOK GUIDANCE and carries a single hook"
                ),
                location=seg.location,
                snippet=lines[0][:60],
            )
        )
    return out


def check_tracker_date(seg: Segment) -> list:
    """The Creative Tracker DATE column must be blank: the agency does not stamp
    a date on deliverables (no implied deadlines). Any value, including the
    literal 'today', is a violation."""
    if seg.kind != "tracker_date":
        return []
    if seg.text.strip():
        return [
            Violation(
                rule="tracker-date-blank",
                message="Creative Tracker DATE column must be blank, no date stamped",
                location=seg.location,
                snippet=seg.text[:60],
            )
        ]
    return []


# ---------------------------------------------------------------------------
# Set-level check: post copy length variance (Feedback 2026-08-06)
# ---------------------------------------------------------------------------
def check_post_copy_variance(segments) -> list:
    """Post copy lengths across a file must look hand-written, not machine-set.

    Unlike every other check this one is SET level: the failure it catches is
    invisible in any single cell. Each post can sit well under the 125 limit and
    still be wrong, because what reads as patterned is the whole set landing on
    roughly the same length. This has been raised repeatedly (copy clustered at
    125, then later clustered at ~65), so it is enforced here rather than left
    to judgement.
    """
    posts = [s for s in segments if s.kind == "post_copy" and s.text.strip()]
    if len(posts) < rules.POST_COPY_VARIANCE_MIN_SET:
        return []
    lengths = [len(s.text.strip()) for s in posts]
    shortest, longest = min(lengths), max(lengths)
    spread = longest - shortest
    location = posts[0].location.split(" [")[0]
    out = []
    if spread < rules.POST_COPY_MIN_RANGE:
        out.append(
            Violation(
                rule="post-copy-variance",
                message=(
                    f"post copy lengths are clustered: {len(lengths)} posts span only "
                    f"{spread} characters ({shortest} to {longest}), need at least "
                    f"{rules.POST_COPY_MIN_RANGE}. Vary length on purpose, the limit "
                    f"is a ceiling not a target"
                ),
                location=location,
            )
        )
    if shortest > rules.POST_COPY_SHORT_MAX:
        out.append(
            Violation(
                rule="post-copy-variance",
                message=(
                    f"no genuinely short post copy: the shortest is {shortest} "
                    f"characters, at least one should be {rules.POST_COPY_SHORT_MAX} "
                    f"or under. Short often reads stronger"
                ),
                location=location,
            )
        )
    return out


SET_CHECKS = [
    check_post_copy_variance,
]


def run_set_checks(segments) -> list:
    violations = []
    for check in SET_CHECKS:
        violations.extend(check(segments))
    return violations


def check_it_starts_with(seg: Segment) -> list:
    if seg.kind not in CONTENT_KINDS:
        return []
    m = rules.IT_STARTS_WITH.search(seg.text)
    if not m:
        return []
    return [
        Violation(
            rule="it-starts-with",
            message=(
                f'stock opener "{m.group(0)}"; say it the way a person would '
                "(First, we'll sit down and...)"
            ),
            location=seg.location,
            snippet=_snippet(seg.text, m.start()),
            severity="warn",
        )
    ]


SEGMENT_CHECKS = [
    check_characters,
    check_banned_words,
    check_banned_phrases,
    check_banned_formula,
    check_positive_language,
    check_meta,
    check_premium_framing,
    check_venue_language,
    check_lengths,
    check_hooks,
    check_hook_single,
    check_tracker_date,
    check_no_date,
    check_post_copy_punctuation,
    check_it_starts_with,
]


def run_segment_checks(segments) -> list:
    violations = []
    for seg in segments:
        for check in SEGMENT_CHECKS:
            violations.extend(check(seg))
    return violations


def is_rule_statement(text: str) -> bool:
    lowered = text.lower()
    return any(marker in lowered for marker in rules.RULE_STATEMENT_MARKERS)
