---
name: client-onboarding
description: Onboard a new Maxalding Agency fitness client. Triggers include "onboard new client", "run onboarding", "set up client", "process onboarding docs", "new client setup", or when the user uploads a Brand Campaign Document or Creative Strategy Brief. Runs the four-stage workflow: read documents, build memory and the campaign spine, build the Creative Plan XLSX, and produce the four deliverable documents, all gated by the deterministic QA validator.
---

# Maxalding Client Onboarding

This skill runs the full onboarding for a new fitness client and produces a complete, ready-to-use campaign asset set: a Creative Plan spreadsheet and four campaign documents, every one looking and reading like it came from the same agency on the same campaign.

The work is split across an orchestrator and specialist subagents (see the agents folder). The orchestrator owns the workflow and the gates; the specialists own one craft each; a separate compliance and QA reviewer holds the final line. This file is the operating spec. The reference files carry the detailed rules.

## Read first, every time
Read the shared Onboarding Feedback Log in full before doing anything. It lives in the workspace folder, not in this package. Resolve the workspace with the MAXALDING_WORKSPACE environment variable (default ./maxalding-workspace). Apply every instruction in it. The most recent feedback wins on any conflict. If you cannot read it, stop and tell the user.

## Read-only package, writable workspace
This package is read-only at runtime. All writable state lives in the workspace folder: the logo (Maxalding Logo.png), the feedback log, per-client brand kits, and the generated client outputs. Never write into the package.

## Hard input gate
Required: at least one of the Brand Campaign Document or the Creative Strategy Brief, AND the client's Instagram handle or profile URL. If neither document is present, stop and say: "To run the onboarding I need at least one of the following: the Brand Campaign Document or the Creative Strategy Brief. Please upload one or both and I will get started." If the Instagram account is missing, stop and ask for it in the same breath; the only waiver is the user explicitly stating the client has no Instagram (note the waiver in the Onboarding memory). Do not work from memory. If only one document is present, proceed but flag what is missing and recommend a human creative review. If the funnel goal is not stated anywhere, ask before proceeding. ALWAYS ask, at the Stage 2 gate, **which side of the business the campaign is meant to grow** whenever a client delivers both online and in person, and ask what capacity they actually have. A coach who is already full in person cannot take the leads an in-person campaign generates, and the questionnaire will not tell you this: it lists what they do now, not what they want more of (Feedback 2026-08-13, Xcelerate Performance, where the whole pack was built around a one-to-one in-person session the client was in the middle of stopping). Also ALWAYS ask whether this campaign runs a **Meta Lead Form (Instant Form)** or a **landing page**, even when the documents imply one. The answer changes which deliverable is produced: a lead-form funnel gets Meta Lead Form copy (skills/meta-lead-form) and a landing-page funnel gets Landing Page copy. Set `funnel_type` to `lead_form` or `landing_page` in the client data and build.build_all produces the matching file. Writing the wrong one wastes the deliverable (Feedback 2026-08-11, Xcelerate Performance, which ran an Instant Form and was handed a landing page).

## The four stages
1. Read everything (intake-research): the feedback log, every document, any transcript, and the client's Instagram (compulsory, see references/instagram-research.md): scan the profile, captions and metadata, download and transcribe the five most recent videos, and read the visual style and language. Mine a transcript for the real voice, the genuine offer focus, real objections and authentic story. Reconcile conflicts, including anything the Instagram contradicts.
2. Extract and confirm (intake-research): extract the five categories (Audience, Onboarding, Brand, Marketing, KPIs), save the memory files, establish the client's physical format and the campaign's seasonal context, and define the campaign spine: a single Core Message, a short Tagline, one support line. Then PAUSE and confirm the spine, ICP, offer, funnel, physical format, seasonal angle and any conflicts with the user before building.
3. Build the Creative Plan XLSX (creative-plan): three tabs, using the Python build module.
4. Produce the documents (scriptwriting, conversion-copy, lifecycle-crm): Video Ad Scripts, VSL Script, Landing Page Copy when `funnel_type` is landing_page, and the CRM copy (a CRM tab in the Creative Plan, not its own doc, since 0.54.0), using the Python build module. After the Video Ad Scripts file is named, the Creative Plan SCRIPT column references it on the video rows.

**Hold the Meta Ad Copy and the Meta Lead Form Copy until the finished ads come back** (Liam, 2026-10-22: "at this point in the process the most important deliverables are the video ad scripts and creative pack"). They are reworked against the delivered creative every time anyway, so the client never needs them at onboarding. Put both in `skip_deliverables` in the onboarding data file. When the finals arrive, write them with the meta-ad-copy and meta-lead-form skills against what was actually shot, and share them then.

Then run the QA gate (compliance-qa) over every output, fix anything it flags, and only then hand over.

## Preflight checklist (hard gate before Stage 3)
A green QA gate is necessary but NOT sufficient. The deterministic validator only checks mechanical rules (characters, lengths, Meta patterns, naming and the labelled-hook format). It cannot check craft, voice, or whether you actually applied the mandated skills. Do not let a passing validator stand in for following the process. Before building anything, confirm every item:

- Read the feedback log in full this session and applied it.
- Instagram scan completed per references/instagram-research.md (or explicitly waived by the user) and the findings fed into the Brand memory.
- `business_format` established and set in the client data (outdoor, indoor gym, studio, online, or a mix), and no output asserts a space the client does not have. See references/writing-rules.md.
- Seasonal and environmental context identified, and either woven through the concepts it genuinely serves or explicitly ruled out at the Stage 2 gate.
- The AD COPY self-check in references/creative-plan-spec.md run in full, not skimmed.
- Invoked the mandated craft skill for each deliverable (see Skill invocations below). The skills inform craft (angles, PAS and BAB, value before ask, voice of customer); the plugin reference rules win on any conflict (no weight figures or invented stats, no exclamation marks, fixed AD COPY and CRM structures, the framing decision, no "guarantee" if the client bans it).
- The pack is sized from the monthly budget per references/creative-rollout.md: 1 concept per £100 (the £ equivalent for other currencies, AU$200 = £100), half video and half static, a static pack of 3x the month-1 statics split M1, M2, M3 and Spare with at least one carousel. `rollout` set in the client data. Ask for the monthly budget at the Stage 2 gate if the documents don't give it.
- Every video concept has exactly 3 hooks, all filmed in the first shoot. The interview concept has 3 people instead. The hooks are drawn from varied Meta hook angles, not three rewordings of one idea, the strongest goes first, and the body flows on from each of them.
- Creative Plan has no DATE column, every cell vertically centred, the # column centred.
- Offer framing decided at the Stage 2 gate (premium versus a named free offer) and premium_lead_magnet set to match.
- No KPIs anywhere in the Creative Plan, no date in any document header, naming convention correct.

## Building the files
Do not hand-format documents or spreadsheets. Assemble the structured data dict (see evals/cases/sample_client.json for the shape) and call the build module:

    python -m build.build_all "<client data>.json" --out "<workspace client folder>" --workspace "<workspace>"

The build module enforces Helvetica Neue on every run, the no-date header, the logo, grey script colour, the XLSX styling, dropdowns and live formulas. Tell the user to upload the Creative Plan to Google Drive manually (a Drive MCP cannot write Sheets).

## The QA gate
Run the deterministic validator before delivery:

    python -m validator.cli "<output dir>"

It enforces, with zero tolerance: no em or en dashes, exclamation marks or ellipses anywhere including build-script strings; no banned words outside rule-statement cells; no Meta risk patterns; length limits (post copy 125, headline 40, description 25); hook word counts; the naming convention; no date in headers; and premium framing. Fix every error and re-scan before sharing.

## Naming convention and saving
MAXALDING - [Client Business Name] - [Campaign] - [Deliverable], with spaces and standard hyphens with a space either side. Include a short campaign name on every campaign-specific deliverable so the file is identifiable away from its folder; omit it only for genuinely client-wide files. Deliverables: Creative Plan (xlsx), Video Ad Scripts, VSL Script, Landing Page Copy, CRM Automation (docx).

Save each campaign's deliverables into its own campaign folder, workspace/clients/[Client]/campaigns/[Mon-DD-descriptor-campaign]/ideation/ (for example campaigns/Aug-01-anniversary-campaign/ideation/), and finished creative into that campaign's production/. Never drop a new campaign's files into the client root or another campaign's folder. Memory goes in memory/, source documents and gate decisions in onboarding/, research in research/, audits and reviews in performance/reviews/. The full layout is in references/workspace-layout.md; keep CLIENT.md current.

## Feedback loop
If the user gave any correction during the session, append a dated entry to the workspace feedback log:

    ## [YYYY-MM-DD] - [Client name] - [brief summary]
    [What the feedback was, in plain language]
    [How to apply it in future runs]

If no feedback was given, append nothing. Confirm what was logged.

**Log it when it lands, not at the end.** The failure mode is a session that fixes the deliverable, moves on, and never writes the entry, so the next client hits the same correction. The Evolve Fitness Glenhaven run in June 2026 took three corrections, rebuilt the deliverables for all three, and logged none of them; they were only recovered from a handoff note two months later, after the same ad copy failure had recurred on other clients. Write the entry as soon as a correction is given and the fix is applied, while the reasoning is still in front of you.

A correction is not closed until three things are true, so state all three back to the user:
1. The affected deliverable is rebuilt.
2. A dated entry is in the workspace feedback log.
3. Anything that should bind FUTURE clients is in this package (the relevant reference file, rules/rules.yaml, and a validator rule where the failure is mechanically detectable), version bumped, with the canonical example in evals/cases/sample_client.json updated to match. Runs learn from that sample, so leaving it in the old shape quietly keeps the old behaviour alive.

Fixing the client's file alone is the failure. It fixes one pack and teaches the system nothing.

**A new validator rule only guards files built after it lands.** Deliverables already handed over are never re-scanned, so the same hole stays live in older packs (Feedback 2026-11-27, AMPWR Coaching: the crm-placeholder rule landed on 2026-11-10 and named AMPWR as an older pack with placeholders, yet the CRM copy reached GoHighLevel with three empty emails, and two more packs the sweep never listed were still carrying them). So whenever a correction adds a validator rule, run it across the whole workspace the same day (`python -m validator.cli <workspace>/clients`), fix every hit or put each one to the user by name, and only then call the correction closed.

## Reference files
- references/workspace-layout.md: the fixed client folder layout every phase reads from and writes to.
- references/writing-rules.md: global writing rules, banned characters, words, phrases, the positive-language rule.
- references/meta-compliance.md: Meta advertising policy pass for all paid creative.
- references/instagram-research.md: the compulsory Stage 1 Instagram scan (tooling, procedure, what feeds forward).
- references/premium-positioning.md: premium framing of the lead magnet.
- references/creative-rollout.md: how many assets a pack gets from the monthly budget, the three-month rollout, 3 hooks per video, picking winners and what goes in each Lian ticket.
- references/creative-plan-spec.md: the Creative Plan XLSX detailed spec.
- references/script-guidelines.md: Video Ad Scripts and the Audience Addresser concept.
- references/vsl-guidelines.md: the VSL five-step formula.
- references/landing-page-structure.md: the conversion landing page structure.
- references/automation-copy-guidelines.md: CRM email and SMS copy rules.
- references/handover-email.md: the standard Stage 5 message that goes with every scripts and creative pack handover, used word for word (two filming options, £600 content session). Gmail draft only, CC Chad.

## Skill invocations (mandatory points)
Apply the relevant expertise before writing each asset: ad-creative before any Creative Tracker content; ads, ad-creative and copywriting before Ad Copy; ad-creative before Video Ad Scripts; ads (funnel-stage thinking) before the VSL; copywriting before Landing Page Copy; email-sequence before any CRM email copy.
