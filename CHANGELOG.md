# Changelog

All notable changes to the Maxalding Onboarding plugin. Each rule change is traceable to the client and date it came from via rules/rules.yaml and the Onboarding Feedback Log.

## [0.54.1] - 2026-12-31

### Changed
- The asset tracker takes existing organic posts as ready-made ads (kind "existing", month Extra, link in FINAL ASSET).
- script-guidelines.md: no label tacked onto a spoken line. Both from Liam on Bruce Cadogan Total Fitness.

## [0.54.0] - 2026-12-31

### Changed
- The CRM copy is a CRM tab in the Creative Plan, one row per message. The placeholder check covers it.
- Leaner docs: no shape strip in the scripts doc, shorter ADS and ROLLOUT wording, "Keep it lean" rules in script-guidelines.md.
- instagram-research.md: keep the client's sentence length.
All from Liam on Bruce Cadogan Total Fitness.

## [0.53.6] - 2026-12-31

### Changed
- instagram-research.md: the client's best-performing posts decide the ad format and at least one angle; organic sign-offs stay out of ad endings. From Liam on Bruce Cadogan Total Fitness.

## [0.53.5] - 2026-12-31

### Changed
- instagram-research.md: keep transcribing reels until at least ten have the client talking; tie each spoken beat to a real line; the client's speech habits beat the house style on scripts and CRM. From Liam on Bruce Cadogan Total Fitness.

## [0.53.4] - 2026-12-22

### Changed
- script-guidelines.md: a Myth Buster's middle names each myth out loud and answers it with a sourced fact, numbered, after one shared loop-opening line. From Liam on YNR Outdoors.

## [0.53.3] - 2026-12-22

### Changed
- script-guidelines.md: invoke short-form-video-script and ad-creative before writing script bodies, every round; about 75 spoken words including the hook. From Liam on YNR Outdoors ("These don't seem very social friendly").

## [0.53.2] - 2026-12-22

### Changed
- script-guidelines.md: hook mechanisms are checked across the whole pack, so a mechanism (for example share with a friend) appears once in the picks. From Liam on YNR Outdoors.

## [0.53.1] - 2026-12-22

### Changed
- script-guidelines.md: the New Year touch stays subtle, about one hook per video, reversing the 0.53.0 wording that had it run through most hooks (Liam: "way too far"). From YNR Outdoors.

## [0.53.0] - 2026-12-22

### Added
- Month 1 statics lead with one image static, then one text-only static, then the carousel (first three M1 rows). build/rollout.py classifies each static (Big Type and Text Thread are text only; `"format"` overrides) and refuses any other lead; evals cover the order and the override. creative-rollout.md and rules.yaml `m1_static_lead`. From Liam on YNR Outdoors.

### Changed
- script-guidelines.md: New Year campaigns lean into the new year across the hooks (shelf-life rule still holds); name places a cold viewer recognises, not niche landmarks; a front-end price always says it is the first session only; the "gyms won't notice, we will" accountability line is out unless Liam asks. From Liam on YNR Outdoors.

## [0.52.2] - 2026-12-21

### Changed
- creative-rollout.md, Briefing Lian: when Lian builds the statics they get their own static pack ticket in the format of the latest one (Fisica 14yk43r97w6), never a section of the video ticket. Static copy goes in word for word from the data file. From the NSF Personal Training New Year Refresh brief (Liam).

## [0.52.1] - 2026-12-18

### Added
- `rollout.hold_budget`: a client who has capped spend keeps month 3 at the same budget instead of scaling up 50 percent (build/rollout.py, creative-rollout.md). From Eugene's £700 cap on the Colossus PT New Year Refresh.
- writing-rules.md: for clients with English as a second language, take their content, never their grammar quirks. Scripts read as natural native English (Liam, Colossus PT).

## [0.52.0] - 2026-12-16

### Added
- Carousel ad copy: a concept can carry `cards` (one headline per tile, 30 max). build/creative_plan.py writes a CAROUSEL CARDS block with live =LEN; build/ad_copy.py refuses a carousel row without cards; the validator tags tile headlines as card_headline with a 30 character limit. Evals cover the limit, the build error and the built file (Liam, Unstoppable Training Studio).

### Changed
- meta-ad-copy skill: never call it a "carousel" in copy ("swipe" is fine); statics get one row each unless Liam says the set runs as a dynamic ad.

## [0.51.2] - 2026-12-14

### Changed
- Video ads keep the ongoing price and trial-fee crediting off (corrects 0.50.4, which put the ongoing price in the middle). Five-beat problem videos may swap "why it keeps happening" for "how it feels" when the cause is obvious. Whole-session filming is asked for once: a Live Session page replaces a separate "Filming your sessions" page. script-guidelines.md and rules.yaml offer_and_condition_hooks. From Liam on the Relentless Generation New Year Refresh.

## [0.51.1] - 2026-12-14

### Changed
- Multi-site Creative Plans keep budgets split: rollout {"currency", "sites": {name: monthly budget}} sizes each site on its own budget inside one workbook. rollout.check, the ROLLOUT tab (a block per site, with a "BUDGET (GBP EQUIVALENT): <site>" row) and the validator's rollout-counts rule all count site by site using the SITE column. Rows marked with a site that has no budget are an error. Replaces 0.51.0's combined-budget sizing, per Liam ("keep the budgets split, all I meant is put both plans into one").

## [0.51.0] - 2026-12-14

### Added
- asset_tracker: optional "site" on any video or static adds a SITE column after MONTH on both sheets, and data["sites"] adds a SITES row to ROLLOUT. A multi-site client gets one Creative Plan sized on the combined budget, each row marked Feltham, Camberley or Both, instead of a plan per site. Dropdowns are now placed by column name. From Liam on the Relentless Generation New Year Refresh.

## [0.50.4] - 2026-12-14

### Changed
- script-guidelines.md and rules.yaml offer_and_condition_hooks: a low front-end price reads as a trial in the hook itself; name the category in the offer line ("their own football coach"); weather and other conditions are future tense; performance data picks the leading hook but never narrows the audience ("parents", not "dads"); the Myth Buster states the belief really held, then turns it. From Liam on the Relentless Generation New Year Refresh hooks.

## [0.50.3] - 2026-12-11

### Changed
- handover-email.md: every handover message opens with "Hi [first name]," (email, WhatsApp and nudges). The template now starts with it. From Liam on the NSF Personal Training refresh handover.

## [0.50.2] - 2026-12-11

### Changed
- script-guidelines.md: hooks must hold for the whole run (no dated lines like a late Christmas present in a January ad), never hand the viewer the coach's space ("it's all yours"), never invent a worry the viewer doesn't have ("nobody's watching you"), and a seasonal Myth Buster uses the belief of that moment (January: resolutions and quitting). From Liam's two hook rounds on the NSF Personal Training New Year Refresh.

## [0.50.1] - 2026-12-11

### Changed
- static-design-standard: the 60% scrim peak applies to carousel cards too; check a template's built-in scrim before use; reframe dark photos to the action (UTS carousel, Liam Dec-11).

## [0.50.0] - 2026-12-10

### Added
- build/rollout.py: budget-led creative rollout (Liam). 1 concept per £100 a month (£ equivalent, AU$200 = £100), half video, half static. M1 5 videos and 5 statics, M2 the 2 winning videos with their other 2 hooks plus 3 new statics, M3 the winners at plus 50 percent spend and the last 5 statics. Static pack of 15 with 2 spares and at least one carousel. Scales in proportion with budget.
- references/creative-rollout.md: the rule, the 3 hooks per video (the interview concept has 3 people instead), how winners are picked (cost per lead with CTR, thumb-stop ratio and hold rate), and what goes in each Lian ticket.
- Validator rule rollout-counts: a Creative Plan with a ROLLOUT tab must match its budget.
- evals: rollout counts, currency, carousel, hook count, build and validator checks; evals/cases/rollout_client.json.

### Changed
- build/asset_tracker.py: a MONTH column on VIDEOS and STATICS, a ROLLOUT tab, and a default ADS cell per video. Refuses a pack that doesn't match the budget (or has no rollout block; set rollout.waived with a reason to opt out).
- build/video_ad_scripts.py: with a rollout, every scripted video shows its 3 hooks over one body and must have exactly 3.
- SKILL.md preflight, creative-plan-spec.md, onboarding-orchestrator.md (Lian briefs) and rules.yaml creative_rollout.

## [0.49.1] - 2026-12-10

### Changed
- static-design-standard.md: UTS statics round 3. No copy over in-photo signage, head check on both sizes, human phrasing examples, Meet the Coach 9:16 quote below the face. figma-system.md: bottom-align the Meet the Coach 9:16 Content.

## [0.49.0] - 2026-12-10

### Changed
- skills/meta-static-design static-design-standard.md: Unstoppable Training Studio statics round 2. Offer lines stand out with "for just £X"; not every static carries the offer; Audience Addresser names the audience; Benefit is a real differentiator; Myth Buster truth tied to the audience's life; no review source line; Social Proof with a photo format; Text Thread reply box answers the message above, no "Hi"; sticker padding; formulaic carousel (one card type, fixed line counts, never open on a CTA, benefits carousel); Meet the Coach role line allowed (reverses round 6) with no credential pills; HDR stills tone-mapped.
- figma-system.md: Photo Top Text=Top renders mid-frame (gotcha), swapComponent keeps position overrides.

## [0.48.0] - 2026-12-02

### Added
- build/asset_tracker.py: the Creative Plan as a plain asset tracker, two worksheets (VIDEOS: concept, on camera, ads, filmed, status, final asset, notes; STATICS: concept, Figma template, headline on graphic, photo, status, final asset, notes), dropdowns on FILMED and STATUS, no brief columns. Liam (Unstoppable Training Studio): the plan is no longer a brief for an editor, it's for us to check assets are filmed, done and live.

### Changed
- creative-plan-spec.md and rules.yaml creative_plan_is_a_tracker.

## [0.47.2] - 2026-12-02

### Changed
- script-guidelines.md: bodies are labelled beats in chat drafts too; a Myth Buster uses a belief the audience genuinely holds; never compare a fitness price to a takeaway or junk food; spelling a price out in words does not make it human (use £29). From Liam's second review of the Unstoppable Training Studio refresh.

## [0.47.1] - 2026-12-02

### Changed
- script-guidelines.md: text-on-screen and POV videos carry one line of text the whole way through (never a sequence of text cards); an Audience Addresser is built on the audience's own reasons, not the business's features; process lines are rewritten as what the person gets; scripts for a second-language speaker are read back in that voice and never repeat the hook's words. editing-playbook.md gets the one-line rule for the edit arm. rules.yaml one_line_on_screen and audience_reasons_not_features. From Liam's review of the Unstoppable Training Studio refresh scripts.

## [0.47.0] - 2026-12-01

### Changed
- B-Roll moved out of the Creative Plan into the Video Ad Scripts: a B-ROLL TO FILM section after the videos (clip number with a tick box, what to film and who's in shot, where and how, length) and a B-Roll row on the page-one table. build_creative_plan no longer adds a B-ROLL LIST tab. Liam (EssorNoir Fitness): the Creative Plan is the team's internal asset tracker, not a briefing tool; everything the client films lives in the scripts doc.
- creative-plan-spec.md, script-guidelines.md and rules.yaml updated to match; build_broll_sheet kept only for older per-client scripts.

## [0.46.0] - 2026-12-01

### Added
- Validator rule `it-starts-with` (warning): flags the stock opener "It starts with" / "It all starts with" in any copy. From EssorNoir Fitness, where Liam flagged it as a line the writer always reaches for. Evals added (two bad, two good).
- writing-rules.md AI cadences: the "It starts with" opener, and talking a prospect through the offer in the future tense (I'll coach you, not I coach you).
- script-guidelines.md Storytelling: the opening line establishes the coach as they are now before the backstory, and the story says why they switched to coaching, from a source.

## [0.45.0] - 2026-11-27

### Changed
- Fixed client folder layout, set out in skills/client-onboarding/references/workspace-layout.md: CLIENT.md index, memory/, onboarding/, research/, campaigns/<Mon-DD-slug-campaign>/ (with ideation/ and production/), performance/, _build/, _archive/. Client memory now lives in the client folder, not the assistant's own memory store.
- Campaign folders moved one level down into campaigns/. The intake-research agent, orchestrator, client-onboarding SKILL.md, meta-ad-copy, meta-lead-form, meta-video-edit and the README now save into the new paths.
- Workspace tidied to match on the same day: 488 moves across 30 clients, nothing deleted, path references rewritten, undo script in workspace/Maxalding/_tidy/2026-11-27/.

## [0.44.4] - 2026-11-27

### Changed
- client-onboarding SKILL.md feedback loop: a correction that adds a validator rule is not closed until the rule has been run across the whole workspace and every existing hit is fixed or named to the user. From AMPWR Coaching, whose CRM reached GoHighLevel with three placeholder emails after the crm-placeholder rule had already listed the pack as outstanding. The same sweep found Max Potential Fitness (2) and Oliver Bird (3) still carrying them.

## [0.44.3] - 2026-11-26

### Fixed
- render.py proxies: the half-second padding on a cached span stops at the end of the source, so a cutaway running to a clip's last second no longer fails as a cut-off span.

## [0.44.2] - 2026-11-26

### Fixed
- render.py: B-roll overlays hold their last frame to the end of their window (eof_action repeat), so back-to-back cutaways no longer flash the interview for a frame between clips.

### Changed
- editing-playbook.md: B-roll runs back to back with cuts to the face only on key moments; lighter caption glow. From Liam's round 9 notes on the 1 TO 360 interviews.

## [0.44.1] - 2026-11-26

### Changed
- editing-playbook.md Learned from feedback: interview B-roll held 3.5 to 4 s and covering a third or more of the body, cutaway quality rules (no flashes, soft shots, repeated angles, other interviewees' sets, filler), and never grade the whole clip to fix caption contrast. From Liam's round 8 notes on the 1 TO 360 interviews.

## [0.44.0] - 2026-11-26

The statics arm. Liam, after 13 rounds on the 1 TO 360 Figma set: "can we save that whole process now for statics moving forwards".

### Added
- `skills/meta-static-design`: the process (client theme, photo mapping, build, fit, standing checks, export, feedback loop), `references/static-design-standard.md` (every rule from the pilot: feed not website, safe zones, type, scrim and text shadow, CTA, concepts, copy, export, standing checks) and `references/figma-system.md` (file, variables, templates, gotchas, scripts for the scrim, text shadow, photo swaps and exports).
- `design/export_statics.py`: Figma 2x PNGs to 1080px JPGs at quality 95, full chroma, foldered by placement (4x5 Feed, 9x16 Stories and Reels, 1x1 Carousel), with size and aspect checks.
- The `static-designer` agent and the orchestrator's Stage 7: Statics.
- `evals/static_evals.py`: export naming, sizes, folders and refusals, and the standard's signed-off rules.
- rules.yaml `static_design`.

### Changed
- Photo statics: the scrim sits behind the text block only at about 60 percent (was 86 to 94 percent over most of the frame), fades below the CTA on 9:16, with a soft shadow on text over photos and dark photos lifted. Myth Buster uses drawn 3px strike rules. Problem Solution's problem line is Bold.

## [0.43.0] - 2026-11-25

The video editing arm. Liam: "whenever a client's raw footage is ready we edit the videos in the best possible way for paid social", and the process learns from feedback over time.

### Added
- `editor/` engine: word-level transcription (mlx-whisper), footage index with frame strips, a JSON edit plan per ad, tightening into jump cuts with alternating punch-ins, eye-line reframing for 9x16 and 4x5, B-roll overlays, burned-in captions and hook titles (ASS), multi-line end cards with a voice line, music beds with sidechain ducking, two-pass loudness to -14 LUFS, contact sheets and first frames for review.
- Edit QA gate (`python -m editor.cli qa`): frame size, frame rate, codec, audio, loudness and true peak, black opening, dead air, safe zones, text size, caption lines, brand font fallback, hook text, captions present, CTA close, concept length, and every on-screen word through the copy validator.
- House font TikTok Sans for all on-screen text (Black for titles and cards, Bold for captions), cut to static instances so libass cannot fall back to Helvetica.
- `skills/meta-video-edit` (process, playbook, caption style, specs and safe zones, QA checklist, plan format) and the `video-editor` agent. The orchestrator gets a Stage 6: Edit.
- `evals/edit_evals.py`: tightening, caption chunking, safe-zone layout, QA catches, and an end-to-end render that must pass the gate.

## [0.42.1] - 2026-11-20

### Changed
- writing-rules.md: never undermine the coach's own skills (say a trained service with its credential and what it involves), and say what's actually included rather than gesturing at it.
- script-guidelines.md: a rework round gets the full writing-rules pass; B-Roll stays inside the client's filming limits (no clients on camera when the coach can't get them); every static headline traces to a concept in the current round.
- rules.yaml coach_skills_and_rework. From Liam's review of the CSS PER-FIT rework.

## [0.42.0] - 2026-11-20

From Liam's review of the Fisica New Year Refresh scripts: "a big document of text is really hard to read".

### Changed
- Video Ad Scripts is laid out as a shoot sheet on A4. Page one is the whole shoot as one table (# | VIDEO | WHERE | WHAT YOU FILM | DONE box), then BEFORE YOU FILM as a grid of tip boxes kept together. Every video starts on its own page with a black title banner, an at-a-glance strip (on camera, where, you film, finished ad), the line on what it is, numbered filming steps, a strip showing the shape of the video when its takes are labelled steps, then the takes.
- Takes print one sentence per line at 11.5pt with a Filmed box per take. A hook-test opening can carry a `carry_on` note ("Then carry straight on: ... and stop."). Interview questions are numbered.
- The Whole video row is dropped when the at-a-glance strip already shows the finished length. A hook test with a reused middle shows Total to film instead of a misleading whole-video figure.

### Added
- Optional concept fields `where`, `you_film`, `ad_length` and `carry_on`. Without them the builder works out what it can (number of takes, questions per person, the finished length from the script).

## [0.41.0] - 2026-11-19

From Liam's review of the Fisica New Year Refresh pack.

### Added
- Video Ad Scripts: spoken lines can carry a `label`, and a labelled middle prints one row per beat, so a single-problem video shows its framework (The problem, How people notice it, Why it keeps coming back, What we do, Proof, Ending). `opening_label` renames the opening row. New `kind: "brief"` for a filming brief with nothing to say on camera (for example recording whole sessions): title, what and how to film, no table.
- Landing Page Copy as a wireframe: `landing_page.overview` prints THE PAGE AT A GLANCE, and a section with `layout` and `elements` prints as a numbered BLOCK with a "How it looks" line and a labelled ELEMENT | COPY table. Booking and thank-you pages take the same shape. Older section data still renders as before.
- Takes and wireframe tables use a fixed layout, so short tables keep the same column widths.

### Changed
- B-Roll List leads with whole-session recordings (phone on a tripod, set up once, left running), with the specific clips as a guide to what the editor pulls out. More authentic footage for less of the client's time (creative-plan-spec.md, script-guidelines.md, rules.yaml broll_list.whole_sessions).
- script-guidelines.md: single-problem videos are written in five labelled beats; a variation of a winning ad keeps the winner's hook style, with any seasonal theme said in passing.
- landing-page-structure.md: lay the document out like the page, and send a quick visual mockup when the page is being rebuilt.
- Canonical sample: a whole-session B-Roll row first, and a landing page overview plus one wireframe block.

## [0.40.1] - 2026-11-12

### Changed
- automation-copy-guidelines.md, agents/lifecycle-crm.md, rules.yaml crm_speaks_to_every_lead: the CRM goes to every form lead, so no message opens on the ad's niche trait or introduces the coach by it; the trait sits in the coach's story and an FAQ saying you do not need it. From the CSS PER-FIT welcome email, which opened on Charlie having ADHD.

## [0.40.0] - 2026-11-10

### Added
- validator rule `crm-placeholder` (error): a [CLIENT ACTION] placeholder in a CRM Automation document fails the QA gate.

### Changed
- automation-copy-guidelines.md, agents/lifecycle-crm.md, rules.yaml crm_no_placeholders: story and case study emails are written from proof already in hand (reviews, testimonials, website quotes, coach bios, a walk-through of the first session), the angle changes where there is no proof, and anything genuinely missing is asked of the user directly, never left as a gap in the copy. From Liam on the Relentless Generation CRM, which shipped four placeholder emails.

## [0.39.3] - 2026-11-04

### Changed
- Hooks say the real point and are literally true to a stranger, and the niche is why the line matters, never bolted on the end (script-guidelines.md, rules.yaml script_craft.hook_says_the_real_point). From Liam on two CSS PER-FIT hooks.

## [0.39.2] - 2026-11-04

### Changed
- A hook never comments on the ad or excuses itself with the talent's own trait ("I've got ADHD, so I'll keep this quick", Liam: "no one asked"). Every hook gives the viewer the offer, the gain or a prop that shows it (script-guidelines.md creative hooks, rules.yaml script_craft.no_one_asked_hook).

## [0.39.1] - 2026-11-04

### Added
- script-guidelines.md and rules.yaml script_craft: a client's own listed pain points each become the spine of a script; Meta caution bans only telling the viewer they have the condition, so the niche is said plainly in first or third person; a home studio never shows its street, pin, exterior or address. From client feedback on the CSS PER-FIT pack.

## [0.39.0] - 2026-11-03

### Added
- Video Ad Scripts: the scripted takes table gains a LENGTH column and a Whole video row, worked out from each take's word count at about 150 words a minute (build/video_ad_scripts.py), so lengths always match the script. WHAT WE NEED FROM YOU now states the ask in plain terms and never quotes seconds the table contradicts (script-guidelines.md, rules.yaml scripts_layout.lengths, canonical sample summary). From Liam on the CSS PER-FIT scripts.

## [0.38.2] - 2026-11-03

### Changed
- Video Ad Scripts: WHAT WE NEED FROM YOU states how long everything is (seconds per scripted video, hooks a sentence or two, interview minutes) and each video's what line repeats its length (script-guidelines.md, rules.yaml scripts_layout.lengths, canonical sample now carries a scripts.summary). A client had to ask how long the clips needed to be (CSS PER-FIT).

## [0.38.1] - 2026-10-27

### Changed
- A biographical line that goes past its source is rewritten to what the source says, never sent to the client to confirm (writing-rules.md, rules.yaml never_fabricate_biography.rewrite_not_confirm). From Liam on the CSS PER-FIT draft.

## [0.38.0] - 2026-10-27

### Added
- Draft craft rules from Liam's review of the CSS PER-FIT working draft (script-guidelines.md new section, rules.yaml script_craft): bodies written in named beats; every body line must give the viewer a reason to keep watching, even when sourced; every video names its filming location in a table at the top of the draft and the pack varies locations (walk and talk for attention-led audiences); the niche goes in every hook including Incentive; education videos are spoken, never a slideshow of citations; a split-screen attention loop is never mentioned; a creative hook is an action the talent performs, never an edit-only graphic.

## [0.37.0] - 2026-10-26

### Changed
- Meta Ad Copy structure follows how the ads run. Every VIDEO gets its own row of 5 post copy variations, written against that video. ALL the statics share ONE row of 5 ("Statics (Dynamic Ad)"), because they run together as one dynamic ad and Meta pairs any post with any image, so each statics post must work above every static. Videos first in tracker order, then the statics row; existing-post ads get no post copy; a hook test stays one video with one shared set. Updated creative-plan-spec.md (rule plus a self-check tick), skills/meta-ad-copy/SKILL.md, agents/creative-plan.md, rules.yaml ad_copy_structure, and the canonical sample's ad copy reshaped to match. From Liam on the Oliver Bird finals.

## [0.36.3] - 2026-10-22

### Changed
- Reverses 0.36.2. The handover is a Gmail draft (CC Chad) plus a short paste-ready WhatsApp nudge telling the client to check their email. Liam sent the email draft after all and liked that approach.

## [0.36.2] - 2026-10-22

### Changed
- handover-email.md and rules.yaml handover_message: the client handover is WhatsApp text ready to paste, never a Gmail draft unless an email is explicitly asked for. An optional short "what's inside" block may follow the link line when the user asks for it. From Liam on the Relentless Generation handover.

## [0.36.1] - 2026-10-22

### Removed
- Video Ad Scripts: the take checklist, the interview "ends on" CTA line, and the organic concept's extra notes and "when a post runs as an ad" line. Liam removed them from the Relentless Generation doc as AI commentary. Rule: if the client doesn't film it or say it, it isn't in the scripts doc; edit notes live in the Creative Plan and designer ticket.

## [0.36.0] - 2026-10-22

### Added
- Creative Plan B-ROLL LIST worksheet (build_broll_sheet, data["broll"]): specific clips for the client to film, each tied to the ads it feeds, with a To film / Filmed / Uploaded status dropdown.

### Changed
- Video Ad Scripts rebuilt around the client: WHAT WE NEED FROM YOU, BEFORE YOU FILM, then per video a plain title, who is on camera, one line on what it is, how to film, and a takes table (TAKE | WHAT TO SAY, QUESTION | GET THEM TALKING ABOUT, or PILLAR | EXAMPLE OPENING LINE | MORE IDEAS), ending on a tick-box take checklist. Timestamps, beat labels, Audience and Angle lines are gone. New optional data fields: title, what, how_to_film, kind, question/steer, checklist. Old data files still build. Both from Liam on the Relentless Generation pack.

## [0.35.0] - 2026-10-22

### Changed
- Onboarding no longer ships Meta Ad Copy or Meta Lead Form Copy. They are written when the finished ads come back, against the delivered creative, because they were being reworked to the cuts every time anyway. build_all honours "Meta Ad Copy" and "Meta Lead Form Copy" in skip_deliverables; SKILL.md Stage 4, creative-plan-spec.md and rules.yaml copy_timing say so. From Liam on the Relentless Generation pack.

## [0.34.1] - 2026-10-22

### Added
- build/video_ad_scripts.py: `organic: true` on a scripts concept marks it ORGANIC CONTENT, NOT AN AD SCRIPT, prints one labelled example opening line per content pillar (`hook_labels`), and frames the ending as what happens when a post runs as an ad. script-guidelines.md documents it. From Liam on the Relentless Generation pack, where the organic concept showed only one pillar's line.

## [0.34.0] - 2026-10-22

### Changed
- Creative Plan: the DATE column is removed from the tracker (and from the VIDEOS and STATICS layout used by per-client scripts). FORMAT is now column B, so FILE TYPE is =IF(B{row}="STATIC","JPG","MP4"); STATUS and PLATFORM dropdowns move to D and E.
- Creative Plan alignment: every cell, headers included, is vertically centred, and the first column (#) is centred horizontally. New build/template.py plan_align helper; style_body_cell and style_header_cell take optional alignment (defaults unchanged, so the ad copy and lead form workbooks are untouched).
- creative-plan-spec.md, rules.yaml, SKILL.md and agents/creative-plan.md updated to match. From Liam, for all future creative packs.

## [0.33.3] - 2026-10-22

### Added
- build/video_ad_scripts.py: scripts.recording_best_practice overrides the default RECORDING BEST PRACTICE list, which assumed an indoor room with a window. Outdoor clients now get outdoor filming advice. script-guidelines.md documents it. Found building the Relentless Generation pack (filmed on a pitch).

## [0.33.2] - 2026-10-22

### Added
- build/crm_automation.py: message type "whatsapp", labelled WhatsApp, for clients on the GoHighLevel WhatsApp add-on instead of SMS. Same rules as SMS. automation-copy-guidelines.md documents it. First used on Relentless Generation.

## [0.33.1] - 2026-10-22

### Changed
- writing-rules.md and rules.yaml ai_cadences: two new banned shapes. Stating the obvious (a body line or CTA that only restates the offer's name, "every session is one coach and one player" for a one-to-one coach) and a credential with no so-what (a past academy or club named without what the coach was missing then and what the customer gets now). From Liam on the Relentless Generation working draft v1.
- writing-rules.md and rules.yaml: youth sport motivation (kids play for enjoyment, mates and winning; parents want the next step and are more invested; no adult performance psychology on children, even when the client said it) and venue phrasing (we train at / come down to, never "it's at"). Read-back checks, no validator rule.

## [0.33.0] - 2026-10-21

### Changed
- references/handover-email.md: replaced the four-part handover email with Liam's standard client message, used word for word with every scripts and creative pack handover. It offers two ways to get the scripts filmed: record them yourself, or the 2 hour professional content session (GBP 600, or 250 a month for three months). Only the pack link line may be edited. Client asks now go in a separate short follow-up. If the content session is already booked, the user is asked before anything is sent. The orchestrator Stage 5 note, SKILL.md and rules.yaml (handover_message) point at it.

## [0.32.7] - 2026-10-20

### Changed
- writing-rules.md and rules.yaml ai_cadences: the comma-tacked fragment joins the banned shapes. A short qualifier bolted onto a finished sentence after a comma ("free, at home"), a label-comma-fragment line, and comma triplets of fragments. Applies to ad copy and lead forms, not only spoken lines. From Liam on a reconciled lead form, where the same tic was in 13 ad copy posts. Read-back check, no validator rule.

## [0.32.6] - 2026-10-13

### Added
- validator rule `other-client-name`: a .docx or .xlsx under workspace/clients/<Client>/ that names another client folder is an ERROR (full name, any case), or a WARNING for a short form with a generic suffix removed (matched only as written, since some are ordinary words). No configuration, the sibling folders are the list. Swept the whole workspace on adding it: one real leak (a Rails MMA Brand Pack titled "Mindful Strength Lab Brand Pack"), two sentence-start "Freedom" warnings, nothing else.
- writing-rules.md and rules.yaml other_clients: a deliverable never names another agency client; describe the lesson, not the client. From Liam on the AMPWR Coaching working draft, which named Xcelerate in the Founder Story brief.

## [0.32.5] - 2026-10-07

### Changed
- agents/intake-research.md: client questions at the Stage 2 gate are the exception. Only ask the client what blocks the build (for example a lead form privacy policy URL); default everything else in the internal gate file. From Liam on NSF Personal Training, who cut eight client questions down to one.

## [0.32.4] - 2026-10-01

### Changed
- writing-rules.md, rules.yaml ai_cadences: four more patterns Liam flagged as recurring, from his rewrites of the 1 TO 360 working draft. The comma-tacked filler ("My clients are busy, you know"), the explainer tacked onto a hook, process where the gain should be ("we work backwards from the date" becomes "we'll get you feeling your best in time"), and losing the gain while fixing a line's shape. Read-back checks, no validator rules.

## [0.32.3] - 2026-09-30

### Changed
- script-guidelines.md: a guessing game or number-led hook needs an answer that impresses. "Guess how many people can train in here. Four." undersold a private studio and was rejected by Liam (Unstoppable Training Studio). Where small or private is the selling point, show the benefit, not the number.

## [0.32.2] - 2026-09-30

### Changed
- writing-rules.md, rules.yaml ai_cadences: the comma-stacked repeat joins the banned spoken shapes ("we write down every rep, every weight"). A word repeated across a comma with no "and" is a written device; in speech, join the two things or say it once. Client slogans in that shape stay on statics and captions only. From Liam on the Unstoppable Training Studio working draft, flagged as a recurring habit. Read-back check, no validator rule.

## [0.32.1] - 2026-09-28

### Changed
- meta-ad-copy: a HOOK TEST is one concept. When the ads are variants of one video that differ only in their opening hook, write one shared set (5 posts, 5 headlines, 1 description) for every variant so the hook stays the only variable. Never per-variant post copy for a hook test. From Liam on the Fisica Incentive Hook Test (2026-09-28).

## [0.32.0] - 2026-09-25

### Added
- Validator rule `hook-filler-opener` (WARNING) on video hooks: flags a hook that opens on a filler word (okay, so, look, right, honestly, real quick, here's the thing and similar). From Liam on the Colossus PT draft: filler at the start of a hook loses attention.

### Changed
- script-guidelines.md, creative-plan-spec.md, rules.yaml hook_style: the "real spoken opener where it fits (Okay, Real quick, Here's the thing)" suggestion is REVERSED. Hooks open on the content; the spoken feel comes from sentence shape and contractions, and the client's fillers belong in the body. writing-rules.md notes counted fillers are register evidence for bodies only.
- evals/cases/sample_client.json: the Pattern Interrupt hook no longer opens "Real quick".

## [0.31.3] - 2026-09-25

### Changed
- writing-rules.md: the list of three joins the banned AI cadences (one per script at most, pairs or single ideas, three-step CTAs split into two sentences), and positive connotations now explicitly run through bodies, CTAs, static sublines and interview questions, not only hooks and post copy. From Liam's review of the Colossus PT working draft, where five lists of three and a body full of low-grade negativity survived gain-led hooks.
- rules.yaml ai_cadences: list_of_three and positive_throughout. No validator rule: a trial detector matched legitimate lists across every existing pack, so this stays a read-back check.

## [0.31.2] - 2026-09-18

### Changed
- script-guidelines.md: a creative hook must be filmable by the talent alone in a quiet space, with no members in shot. Replaces the "have a look behind me" example added in 0.31.1, which Liam rejected as unfilmable (trainers will not film in front of members, members are awkward on camera, a live session ruins the audio). New example: a guessing game that the body's first line answers.

## [0.31.1] - 2026-09-18

### Changed
- writing-rules.md, two new banned shapes from Liam's Edge Fit Stanmore hook review: the negative to positive arc (a hook that opens on what is wrong and resolves into the offer, fine once, a tell when most of a set does it) and the tongue twister (say spoken offer lines out loud, "three one on one sessions for the price of one" has four ones in nine words).
- script-guidelines.md: a multi-hook set needs real type spread, gain led hooks, and at least one genuinely creative, camera native or local option, with its filming need written into FILMING DIRECTION.

## [0.31.0] - 2026-09-18

### Added
Three OPT-IN build switches, all off by default, so a pack on the three-concept structure Liam is testing (Edge Fit Stanmore) can still go through build.build_all. None of them changes a standing rule: one hook per concept stays the default, and the tracker still mirrors a single hook.
- `hook_test: true` on a script concept renders every hook in `hooks` as "Hook 1" to "Hook N" under "Hooks (film all N, one at a time)". For a hook test, several openings filmed over one fixed body and one CTA. The Creative Tracker still takes only the first hook, so put the strongest first.
- `skip_deliverables: ["VSL Script"]` at the top level skips the VSL, for a lead-form campaign with no landing page for it to sit on.
- `scripts.summary` (a list of plain lines) renders a WHAT WE NEED FROM YOU block at the top of the Video Ad Scripts document, so the client sees the whole shoot at a glance before the detail.

## [0.30.1] - 2026-09-18

### Changed
- CRM Automation copy always goes into the agency's own GoHighLevel, for every client. intake-research and automation-copy-guidelines now say so outright: never ask at the Stage 2 gate which CRM the automations are for, and never treat "CRM: NA" in a client document as a gap. The client CRM field is recorded only to split platforms when they run a second system of their own. From the Edge Fit Stanmore gate (2026-09-18), where the question was asked because the client's document said he had no CRM.

## [0.30.0] - 2026-09-18

### Added
- Filming Sheet deliverable (build/filming_sheet.py, registered in the validator naming rules): the client-facing shoot doc for a SMALL ask, a handful of takes rather than a full concept batch. Canonical case is a hook test: several new openings plus a fresh CTA take against a winning ad's reused body. Structure: what we need, how to film every take, then the takes as one spoken line each, in the house docx style. Editor instructions never appear on the sheet, they go in the designer ticket. From Liam's Fisica Incentive hook-test review (2026-09-18): the full Video Ad Scripts format buried a six-take ask in per-concept structure.

## [0.23.0] - 2026-08-12

Three corrections from the Evolve Fitness Glenhaven run (June 2026), recovered from a handoff note and codified now. None of the three had ever reached the feedback log, which is itself the fourth change below.

### Added
- **Physical format is established at Stage 1 and drives language everywhere.** New `business_format` field on the client data: outdoor, indoor gym, studio, online, or mixed. Evolve is an outdoor bootcamp that trains at Glenhaven Oval all year, and its copy told readers to "come inside" and described the business as though it had a building. Captured in intake-research.md, ruled in writing-rules.md, surfaced at the Stage 2 confirm gate and in the preflight checklist.
- **New validator rule `venue-language`, a WARNING.** Matches copy that asserts the client's OWN indoor space ("come inside", "through our doors", "on the gym floor", "in our studio", "under one roof", "air conditioned"). A bare "gym" is deliberately not matched: "without the intimidation of a traditional gym" is correct copy for an outdoor bootcamp, and banning the word would break the line the rule exists to protect. build.build_all waives the rule when `business_format` is an indoor format, the same pattern as `premium_lead_magnet` waiving `premium-framing`. Left unset, the check stays on and build_all says so.
- **Seasonal and environmental context is identified at Stage 1 and woven through where it belongs.** The Evolve campaign ran into a Sydney winter, where the real obstacle is getting out of bed in the cold and the real proof is that the group does it anyway, and that sat only in the Pattern Interrupt concept. It belongs across Problem to Solution and the Social Proof concepts too, and never in Incentive, which is the offer and nothing else. If a campaign has no meaningful seasonal angle, say so at the gate rather than forcing one.
- **An AD COPY self-check that has to be run before writing and before saving.** Ten explicit lines covering skill invocation, the Brand memory read, one distinct angle per post, the emoji palette, the measured length spread, headlines, description, physical format and season, and banned characters. In creative-plan-spec.md as the source of truth and mirrored into the meta-ad-copy skill. The Evolve AD COPY tab was written without invoking ads, ad-creative or copywriting, with no emoji palette applied and rows that were not meaningfully different. These same rules have now had to be restated across eight clients, which says the problem is not that they are unwritten.

### Changed
- **The feedback loop closes on three things, not one.** A correction is not closed until the deliverable is rebuilt, a dated entry is in the workspace feedback log, and anything that should bind future clients is in the package (reference file, rules.yaml, a validator rule where the failure is mechanically detectable, version bump, and the canonical sample updated to match). Write the log entry when the correction lands, not at the end of the session. The Evolve run took three corrections, rebuilt all three deliverables, and logged none of them; they surfaced two months later, after the ad copy failure had recurred elsewhere. Fixing the client's file alone fixes one pack and teaches the system nothing.
- evals/cases/sample_client.json now carries `business_format` and `seasonal_context`, so runs learn the new shape from the canonical example.

## [0.24.1] - 2026-08-11

### Changed
- CRM Automation: the booked event in the four workflows is a CALL, never the end service. New section in automation-copy-guidelines.md: split platforms at the Stage 2 gate (GoHighLevel call funnel versus the client's own booking system such as WellnessLiving), state the owning platform in each TRIGGER, never duplicate the client system's existing confirmations and nurture, and write two-path copy (call CTA primary, direct service booking as an inline mention) when a direct booking path exists. From Rafa's Fisica feedback (2026-08-11); the Fisica CRM Automation was rebuilt to the call model.

## [0.24.0] - 2026-08-13

### Added
- writing-rules: "Biography is the easiest thing to fabricate and the worst to get wrong". The hero story invites invention because a vivid origin reads better than a plain one, and it is still fabrication. Every biographical claim about the client must be traceable to the onboarding documents or their own transcripts, and the check is to name the source before it ships. Worked example: the Xcelerate Storytelling concept, VSL and two ad copy posts were all built on the coach having been "the kid who got stuck on the wing". He had never played rugby; the word appears nowhere in his document or his nine transcribed reels. It would have gone into a VSL he had to read out loud about his own life (Feedback 2026-08-13).
- writing-rules: "Write to the whole audience, not the half you pictured". Do not narrow an audience's gender, or any other attribute, further than the client and the brief did. Check pronouns in the finished draft against the agreed ICP rather than against whoever appears in the client's proof. Neutral audience-facing language costs nothing and keeps the proof intact, because named real people keep their own pronouns. The Xcelerate pack said "your son" and "he" throughout, halving the audience on a small budget.

## [0.23.0] - 2026-08-13

### Added
- Stage 2 hard gate: when a client delivers both online and in person, ASK which side of the business the campaign is meant to GROW, and ask what capacity they actually have. The questionnaire lists what they do now, not what they want more of. On Xcelerate the entire pack was built around a one-to-one in-person session the client was in the middle of stopping, because nobody asked. A coach already full in person cannot take the leads an in-person campaign generates.
- creative-plan-spec: SPORT AGNOSTIC OFFER, SPORT SPECIFIC PROOF. When a client's community is narrower than the offer they want to sell, keep the offer broad and let the proof stay specific. Testimonials, existing-post ads and the coach's own story can name one code; the concepts, hooks and CTAs must work for any. Do not sand the proof down to match the offer, the specificity is what makes it believable.

## [0.22.2] - 2026-08-11

### Changed
- Handover email: TWO folders, always, and never the same one. The pack folder holds the deliverables; a separate upload folder takes the client's returned footage. Pointing uploads back at the pack folder buries the deliverables under raw B-Roll. Ask the user for both.
- Handover email: ask softly and only for what we genuinely need. Liam trims this section every time. On the Xcelerate handover he cut the booking-link ask outright and softened the privacy policy to "no worries if you don't have one". Do not stack a long shopping list on a client who has just been handed a pack, and do not attach a consequence to an ask ("the form cannot go live without the first two") unless the user has confirmed they want the client pushed that hard. Where an ask is dropped, check nothing downstream depended on it and flag it, rather than quietly leaving a placeholder in a deliverable.
- Handover email: prices use the client's currency symbol ($95 a week), not spelled out. B-Roll line is "nothing polished, just raw footage".

## [0.22.1] - 2026-08-11

### Changed
- Refined the v0.21.0 register rule, which was too absolute. The transcript governs the SHAPE of the client's speech (sentence length, openers, tag questions, cadence, repetition, the technical vocabulary of their craft). Audience-facing VOCABULARY is a separate question and may legitimately come from the AUDIENCE's own language, provided the client would plainly say it in life. Evidence the shape from the transcript and the vocabulary from the transcript OR the ICP, and be able to say which; what is never acceptable is reaching for a word because it merely sounds like the region or the trade. Read literally, the old rule would have stripped a correct word. Worked example now in writing-rules: "footy" appears in none of Zack's nine transcribed reels, where his on-camera sport vocabulary is all coaching technical (contact, bumpers, post contact metres, play the ball), but every Sydney league parent says it and Liam kept it on exactly that ground (2026-08-11).

## [0.22.0] - 2026-08-11

### Changed
- The funnel destination deliverable now follows the funnel. New `funnel_type` field (`lead_form` or `landing_page`, default `landing_page`): build.build_all produces Meta Lead Form copy OR Landing Page copy, never the wrong one. The onboarding SKILL.md hard gate now says to ASK at the Stage 2 gate which one the campaign runs, every time, even when the documents imply one. The Xcelerate campaign ran a Meta Instant Form and was handed a landing page (Feedback 2026-08-11).
- landing-page-structure.md: the document covers the LANDING PAGE only and does not automatically include the funnel's second step. If the funnel uses separate pages, the booking page (calendar above the fold, short what-to-expect, reassurance testimonial placeholder) and thank-you page are written as their own clearly titled sections so nobody has to guess whether they were covered. On a lead-form funnel the completion screen is the equivalent second step.

### Removed
- The EDITING BEST PRACTICE section from the Video Ad Scripts document, and the instruction to web-search editing tips before each build. That document is the TALENT'S filming brief: generic Reels editing guidance belongs with the editor, and per-concept editing direction already lives in the Creative Plan EDITING DIRECTION column. From Liam's Xcelerate Performance feedback (2026-08-11).

### Added
- creative-plan-spec.md, post copy: USE THE CEILING WHERE THE IDEA EARNS IT. The variance rule was being read as a licence to write everything short, and a set whose longest post is only 100 characters under-uses the space just as much as one clustered at 125. Expect a couple of posts in the 105 to 125 band in a healthy set. Never pad to reach the limit, never clip to manufacture variety.
- creative-plan-spec.md: EXPLAIN ANY NUMBER A COLD READER CANNOT DECODE. A performance figure carries no meaning alone ("6.4 seconds in week four, 5.19 in week fifteen" tells a stranger nothing about what was measured). Name the test the first time the number appears in any asset. Applies to ad copy, scripts, CRM and the landing page alike.

## [0.21.0] - 2026-08-11

### Added
- writing-rules.md: an AI CADENCES section listing the banned SHAPES rather than banned words. The significance clause bolted on to explain why what you just said matters ("and that's the whole reason I ended up coaching", "because nobody ever spells this out", "which is exactly why it works"); the neat balanced summary ("coached as one of twenty"); the "not X, it is Y" contrast; stacked subordinate clauses in a spoken line; and explaining your own point straight after making it. Liam flagged three of these in the Xcelerate scripts as "obvious Claude AI lines, I've seen them over and over again" (2026-08-11).
- writing-rules.md: a "Write in the client's actual register" section. Every onboarding already transcribes the client's Instagram at Stage 1, and that transcript IS the register. Mine it for sentence length, openers, tag questions, filler words and repeated phrases, and write every spoken line against it.
- instagram-research.md: a "How [name] actually talks" block is now MANDATORY in the Brand memory and in the Brand Pack TONE OF VOICE, written from the transcripts rather than the questionnaire's tone section, with the recurring words counted off the transcript rather than guessed at.

### Why
The Xcelerate run transcribed nine reels at Stage 1 and then wrote the scripts in a generic voice anyway. The research existed and went unused, which is a process failure the rules did not previously catch: the register rule was there but soft, buried in a sentence about hook slang. It is now its own requirement with a named artefact.

## [0.20.0] - 2026-08-11

### Changed
- Statics now leave the HOOK GUIDANCE cell BLANK. All of a static's on-screen copy, hook line included, already lives in BEATS alongside the subline or bullets and the CTA, so carrying the hook in both columns just repeated it and read as confusing. HOOK GUIDANCE is effectively a video-only column now: it exists to show at a glance how a VIDEO opens, which a static does not need because its whole copy is written out in BEATS. From Liam's Xcelerate Performance feedback (2026-08-11), raised as a forward-looking rule, so no existing deliverable was rebuilt.
- The static overlay hook is still written to the 5 to 10 word rule, it just lives as the first line of BEATS rather than in its own column.
- evals/cases/sample_client.json: the seven static hooks are blanked and their hook lines folded into BEATS, so the canonical example teaches the new shape.

### Added
- Validator rule `static-hook-blank` (WARNING): a populated static HOOK GUIDANCE cell is flagged with a pointer to put the line in BEATS. A warning rather than an error so older packs still build.

### Removed
- The static hook length check. A blank static hook cell used to fail `hook-length` for being under five words, which would have made the new rule unusable. Video hooks are unaffected and still capped at 25 words.

### Fixed
- creative-plan-spec.md still said "the canonical 13 rows" and "the build mirrors the script's Option A hook", both stale since 0.18.0 and 0.17.0 respectively.

## [0.19.0] - 2026-08-11

### Added
- Validator rule `contrastive-correction` (WARNING, not an error): flags the wider "not X, it is Y" shape that the banned formula belongs to, for example "the bit I love isn't the sprint times, it's the week he turns up early" or "not just a group plan, an actual program". The existing `banned-formula` rule only ever matched the literal "X problem / Y problem" wording, so writing round that one while reaching for the same rhythm went completely unflagged: four instances survived into a finished Xcelerate Performance build on 2026-08-11 and were only caught by reading. Deliberately a warning, because plenty of legitimate copy contrasts two things and an error would block good work; the warning exists to make the author look at the line. Verified at 6 of 6 on real failures with 0 false positives across 12 legitimate negatives, and locked in with three bad cases and three good cases in the evals.

## [0.18.0] - 2026-08-11

### Changed
- Statics: ONE graphic per static row, never three variations. The tracker moved to a single perfected hook in 0.16.0 but the BEATS column was never brought in line and kept suggesting Graphic 1 / Graphic 2 / Graphic 3. BEATS now describes the elements on that one graphic, each on its own line, and must say what the static IS rather than reciting a generic layout. From Liam's Xcelerate Performance feedback (2026-08-11).
- The canonical static set is now the COACH template, seven statics rather than five: Problem > Solution (two lines, the pain point and the solution, plus a CTA), Incentive (hook line and a clear CTA to the offer, no subline), Benefit (hook line, a checklist of three to four bullets on what comes in the package, then a CTA), Social Proof Review (five star rating, who it is from, one key quote pulled from the review), Social Proof Progress (50:50 split, before and after from a client or the coach himself), Location (annotated map of the catchment, a hook asking the local question, clear CTA) and Audience Addresser (hook calls the audience out directly). Gyms are likely to differ, so adapt rather than force. Statics carry B-Roll imagery by default. CANONICAL_TRACKER is now 14 rows, seven statics then seven videos.
- Social Proof (Before & After) renamed Social Proof (Progress) and specified as a 50:50 split graphic.
- Video concept purposes are now written down, because they had bled into each other: Storytelling is the COACH'S own story (why they started coaching, how long, what they love about it), Benefit explains the OFFER and what comes in the package, and Incentive is the offer or price short and sweet with no explanation of the package. From the same feedback round, where the Incentive video had drifted into explaining the offer and left Incentive with nothing of its own.
- Pattern Interrupt is now explicitly the first concept to drop when the plan already carries strong existing-post ads, because a proven organic post interrupts the scroll better than a concept written to do it.

### Added
- Child-safety rule for any client whose end user is a minor: never run a body before-and-after on the Progress static. Use the coach's own transformation or a documented performance figure instead. Recorded in creative-plan-spec.md and rules/rules.yaml.

### Fixed
- rules/rules.yaml `tracker_rows` said "5 statics then 8 videos (13 total)", which had been stale since the tracker dropped to 12 rows. Now correct at 14.
- plugin.json and rules/rules.yaml were both still on 0.16.0 despite a 0.17.0 changelog entry. Both bumped to 0.18.0.

## [0.17.0] - 2026-08-07

### Changed
- Video Ad Scripts: ONE hook per concept, and it must CHAIN into the script body. The Option A/B/C menu is retired. The hook is the first spoken line of the take and the body's first line continues the thought, never restates it (hook "One of my clients came to me tired" followed by body "He came to me tired" is the failure). Three swappable hooks over one fixed body could never truly chain: hooks either disconnected from the body (Amir's original flag) or, once tied in, duplicated the body's opening line (Liam's follow-up flag). Write hook plus body as one continuous spoken piece, read aloud back to back before accepting. Updated in agents/scriptwriting.md, skills/client-onboarding/references/script-guidelines.md, rules/rules.yaml (hook_style.video, new hook_body_chaining), build/video_ad_scripts.py (renders "Hook (the opening line)" from the single hook; legacy hook lists fall back to the first entry), build/build_all.py docstring, and the handover email template. The Audience Addresser hook is now one callout built from the strongest of age, role or situation. Creative Tracker HOOK GUIDANCE mirroring is unchanged and now trivially identical to the script hook. From Liam's BodyShaping feedback (2026-08-07).

## [0.16.0] - 2026-08-06

### Changed
- Creative Tracker: the HOOK column is renamed HOOK GUIDANCE and now carries ONE hook on a single line, unlabelled, instead of three labelled variations. In practice only one hook was ever used off the tracker, so the column is now guidance: it shows at a glance how the video is likely to open and set up. Generate several angles with the ad-hooks skill, then pick the strongest and perfect it. From Liam's Kure by Konrad feedback (2026-08-06).
- The Video Ad Scripts document is deliberately UNCHANGED and still carries three spoken hook options (Option A, B, C, all filmed). Option A must now be written as the strongest of the three, because build_all mirrors Option A into the tracker's HOOK GUIDANCE cell.

### Added
- Validator rule `hook-single`: a tracker hook cell holding more than one line, or carrying a legacy "Hook 1:" label, is an error. Uses a new `hook_cell` segment kind for the whole cell, because a per-line segment cannot tell how many hooks a cell holds. Replaces the old `hook-label` rule, which enforced the three-option format.

### Fixed
- build_all._sync_video_hooks assumed the canonical five statics came first (`_STATIC_TRACKER_ROWS = 5`) and mapped script concepts onto tracker rows by that fixed offset. Any plan scoped through `tracker_concepts` with fewer statics, or none, had its hooks written onto the wrong rows. Video rows are now derived from `tracker_concepts`, so the mapping follows the actual plan. Caught by the new hook-single rule on a zero-static plan.
- Tracker and script hooks could silently diverge when a pack was built by calling the generators directly instead of going through `build_all`, which is what happened on the first Kure build. The sync is now documented in script-guidelines as mandatory: never hand-write the tracker hook cell.

## [0.15.0] - 2026-08-06

### Changed
- The Creative Plan is now TWO tabs (BRAND PACK, CREATIVE TRACKER). Ad copy is no longer a tab in it and always ships as its own workbook, built by build/ad_copy.py. build.build_all now builds the Meta Ad Copy workbook alongside the Creative Plan whenever ad_copy.concepts is present, so a full onboarding run still produces the copy. From Liam's Kure by Konrad feedback (2026-08-06).

### Added
- Deterministic post copy LENGTH VARIANCE rule (validator rule `post-copy-variance`). The character limit is a ceiling, not a target: a set of posts all written to roughly the same length reads machine-made whether it clusters at 125 or at 65. Across a file, post copy must span at least 45 characters end to end and at least one post must be 50 characters or under. Waive with `--skip-rules post-copy-variance`.
- First SET-LEVEL check in the validator (checks.run_set_checks, wired into validate.scan_file). Every previous check judged one cell at a time, which is why this failure was invisible to the QA gate: each cell was individually legal and only the whole set was wrong.
- Set-level evals in evals/run_evals.py covering both clustering modes (at the limit and mid-range), the no-short-post case, a healthy spread, and a below-threshold set.

### Fixed
- The canonical AD COPY example in evals/cases/sample_client.json was itself clustered (35 posts spanning 40 to 85 characters), so it taught the very pattern the fluidity rule forbids. Rewritten with a genuine spread (18 to 104 characters, 19 posts at or under 50). This was the root cause of the rule being missed repeatedly.
- The length-variance guidance was buried inside a long emoji bullet in creative-plan-spec.md. It now has its own explicit, measurable bullet, and the meta-ad-copy skill carries the same wording.

## [0.14.0] - 2026-07-16

### Added
- Client handover email template (references/handover-email.md), used at Stage 5 when the user asks to "draft me the email". Always a Gmail draft for review, never sent; To the client contact, CC chad@maxaldingagency.com; WhatsApp ("drop me a WhatsApp") as the questions channel, never "call me"; keeps the this-week push on the part 1 assets; points everything at one content upload folder and pushes B-Roll volume hard with client-specific categories and voiceover script-beat pairings (archival footage ask where the client's history offers one). From Liam's Fisica handover email review (2026-07-16).

### Changed
- Corrected the previous commit's guidance: never tell the client to upload as they go or that work starts with whatever lands first. Work starts once the full content set is in (script-guidelines.md, handover-email.md).

## [0.13.1] - 2026-07-16

### Fixed
- rules/rules.yaml version string had sat on 0.9.0 since the first packaged release while plugin.json was bumped each release (flagged by Liam). Both now read 0.13.1, and a new version eval in evals/run_evals.py fails whenever the two version strings differ, so a future bump cannot miss one.

## [0.13.0] - 2026-07-16

### Changed
- Social Proof video is now ONE concept in the client-interview format, for all coach and gym clients: the brand asks questions off camera, the script is a question set with guided responses (what to get the client to mention per answer), Hook 1 is always the client's introduction line ("Hi, I'm [NAME] and I've been training at [Client] for the past year"), Hooks 2 and 3 are pulled from the strongest answer moments in the edit (written as example pull-lines). The client records the same question set with several different clients or members, each interview becoming its own ad variant; the second Social Proof video concept is removed from the canonical set. From Liam's Fisica creative plan review (2026-07-16).
- One video concept per plan runs as a full voiceover over B-Roll with no talking head, Storytelling by default. Its FILMING DIRECTION is a concrete B-Roll shot list that doubles as the client's filming brief, deliberately pushing clients to supply B-Roll.
- Canonical tracker is now 12 rows (5 statics + 7 videos): build/creative_plan.py CANONICAL_TRACKER, references/creative-plan-spec.md and references/script-guidelines.md updated, evals/cases/sample_client.json restructured to match (interview-format social proof, voiceover storytelling, second social proof removed).
- Pattern Interrupt stays canonical but may be dropped via tracker_concepts when it does not serve the plan (dropped for Fisica).

## [0.12.0] - 2026-07-16

### Added
- Compulsory Instagram research step in Stage 1 (new references/instagram-research.md). The client's Instagram handle or profile URL is now a hard-gate input alongside the Brand Campaign Document / Creative Strategy Brief (waivable only by the user explicitly stating the client has no Instagram). intake-research scans the profile, captions and metadata, downloads and transcribes the five most recent videos (yt-dlp + ffmpeg + mlx_whisper), reads the visual style from extracted frames, saves everything under workspace/clients/[Client]/research/instagram/, and feeds real voice, recurring phrases, content formats and visual grammar into the Brand memory. An empty or "Music" transcript is recorded as a text-overlay-led reel, not a failure. Never log in or use credentials; if anonymous access fails, ask the user for the videos. Requested by Liam at the start of the Fisca onboarding (2026-07-16).
- Preflight checklist item: Instagram scan completed (or explicitly waived) with findings fed into the Brand memory.
- requirements.txt gains yt-dlp and static-ffmpeg for the research step; ffmpeg/ffprobe are symlinked into .venv/bin from the static-ffmpeg package.

### Changed
- SKILL.md hard input gate, Stage 1, preflight and reference list; agents/onboarding-orchestrator.md gate and Stage 1; agents/intake-research.md gains the scan procedure and prefers demonstrated Instagram language in the Brand "words to use".

## [0.11.2] - 2026-06-26

### Changed
- Ad copy emoji guidance strengthened: lean further into emoji (around a third of posts carry one, varied, never one-per-row, some left bare) and make them premium and on-brand (sparkle, white heart, warm heart, leaf, location pin, house, sun), never hype or loud ones (no fire, 100, rocket, heart-eyes). Updated in rules/rules.yaml, skills/meta-ad-copy/SKILL.md and references/creative-plan-spec.md. Liam had given this before and it was being lost, so it is now codified in all three places plus the feedback log. From the Peak with Hamza run (2026-06-26).
- Document logo width set to at least 1 inch (build/template.py DEFAULT_LOGO_WIDTH_CM 1.0 to 3.0, about 1.18 inches).

## [0.11.1] - 2026-06-26

### Added
- Per-client `premium_lead_magnet` flag (client data, default true). For a low-ticket, local, in-person client whose genuine front end is a free trial or session (for example a $50 to $60 per session PT offering a free starter session), set it to false. build/build_all then waives the premium-framing QA rule for that client so a legitimately named free offer passes the gate, and the standalone validator can waive it with `python -m validator.cli ... --skip-rules premium-framing`. High-ticket clients are unaffected (default true keeps the premium "no free" framing). From the Peak with Hamza run (2026-06-26).

### Changed
- validator/validate.py: `validate_paths` gains an optional `skip_rules` argument that drops violations of the named rules from the result. validator/cli.py gains `--skip-rules`. rules/rules.yaml and references/premium-positioning.md document the flag and that premium framing is scoped to high-ticket offers only.

### Reaffirmed
- No KPIs anywhere in the client-facing Creative Plan (section, tab or rows). Already enforced (references/creative-plan-spec.md, rules.yaml brand_pack_no_kpis), recorded as a deliberate standing rule (Peak with Hamza, 2026-06-26).

## [0.11.0] - 2026-06-26

### Changed
- CRM Automation deliverable now produces the fixed funnel: four workflows in a set order every time (Lead Follow Up, Booked Call Confirmation, No Show Rebook, Long Term Nurture), with the timing and message type of every step locked to the funnel spec. Replaces the old flexible menu that let the agent pick and rename workflows, which was producing the wrong automation copy. Updated in agents/lifecycle-crm.md and references/automation-copy-guidelines.md.
- CRM Automation deliverable drops the OVERVIEW section: no overview, no instructions or prompt and no booking-link preamble at the start, just the automation copy. build/crm_automation.py renders straight into AUTOMATION COPY.

### Folded in from the funnel spec
- Standard funnel automations defined by the Automation Workflow doc: Lead Follow Up (12 steps), Booked Call Confirmation (8 steps), No Show Rebook (6 steps), Long Term Nurture (6 fortnightly emails) (2026-06-26).

## [0.10.3] - 2026-06-24

### Fixed
- meta-ad-copy and meta-lead-form skills now say to save the built file into the client's campaign subfolder (clients/<Client>/<Mon-DD>-<slug>-campaign/), not just the outputs directory, so standalone deliverables follow the campaign-subfolder rule.

## [0.10.2] - 2026-06-24

### Changed
- Ad copy rules: post copy must not end with a full stop (it reads unnatural in an ad), and lean a little more into emoji (a few across the set where they fit, some posts with none, never one-per-row). Updated in the meta-ad-copy skill and the Creative Plan AD COPY spec.

### Added
- Validator: post copy ending with a full stop is now flagged as a warning (rule post-copy-punctuation), scoped to the AD COPY POST COPY column.

## [0.10.1] - 2026-06-24

### Added
- meta-lead-form: the lead form QUESTIONS section now includes the Meta data-use description, the small box that sits with the form fields and tells people how their information will be used or shared.

## [0.10.0] - 2026-06-24

### Added
- meta-ad-copy skill: standalone Meta ad copy requests (outside a full onboarding) now trigger the AD COPY rules and produce the spreadsheet directly. build/ad_copy.py reuses the Creative Plan AD COPY builder, so the format and live =LEN formulas are identical to the onboarding deliverable.
- meta-lead-form skill: standalone Meta Lead Form (Instant Form) copy, with best practices folded in (higher-intent form type, prefilled fields plus one or two qualifying questions, an expectation-setting intro aligned with the ad, and a completion screen with one CTA). build/lead_form.py builds a branded LEAD FORM tab and a combined Ad & Lead Form workbook.
- Mandatory QA gate step in both new skills, plus an ask-for-the-upload-location step before any file is uploaded to Google Drive.

### Changed
- Registered the new deliverables (Meta Ad Copy, Meta Lead Form Copy, Meta Ad & Lead Form Copy) in the filename helper, validator/rules.py and rules/rules.yaml so the QA gate accepts and checks them.

### Folded in from the feedback log
- Standalone ad copy must be delivered as the AD COPY spreadsheet (never a chat list) and the variations must be fluid, not length-clustered near the limit. Ask for the upload location before uploading (2026-06-24).

## [0.9.0] - 2026-06-19

First packaged release as an installable Claude Code plugin. Consolidates every rule and correction to date into one read-only package with writable state held in the workspace folder.

### Added
- Plugin manifest and loadable structure (agents and skills auto-discovered).
- Orchestrator agent that runs the four-stage workflow, the hard input gate, the Stage 2 confirm step and the QA approval gate.
- Six specialist subagents: intake-research, creative-plan, scriptwriting, conversion-copy, lifecycle-crm, and a separate compliance-qa reviewer.
- Python build module with one shared template (fonts, header, logo, styling) plus generators for the Creative Plan XLSX and the four .docx documents, implementing every formatting and content rule in the System Prompt.
- Deterministic validator (the QA gate): scans outputs and build-script strings for em and en dashes, exclamation marks, ellipses, banned words, Meta risk patterns (weight figures, body-attribute phrasing), length limits (post copy 125, headline 40, description 25), the naming convention, no date in the header, and the premium-framing check. Wired as the QA step and as a git pre-commit hook.
- Machine-readable rules file (rules/rules.yaml) derived from the feedback log, with provenance.
- Regression eval set so the prompt can change without regressions.
- README, this changelog, and .gitignore that keeps writable state out of the package.

### Folded in from the feedback log
- File naming convention MAXALDING - [Client] - [Deliverable] with spaces and standard hyphens, superseding the older em-dash Brand Pack convention (2026-06-18).
- Brand Pack KPIs section removed; CAMPAIGN column removed from the Creative Tracker; FILE TYPE formula references the FORMAT column (2026-06-18).
- Static per-concept layouts and imagery direction, including the imageless ugly-ad option (2026-06-18).
- Meta compliance standing pass for all paid creative (2026-06-18).
- Video Ad Scripts refinements: vertical 9:16 only, one firm CTA per concept, direction notes only where needed, guidance-only context block (2026-06-18).
- AD COPY tab restructure: distinct concepts, 5 posts each, shared headlines and one description, no STATUS or CTA columns (2026-06-18).
- Documents: no date in headers, premium positioning of the lead magnet, social-proof-led landing page, CRM reduced to overview plus automation copy, logo from the workspace folder (2026-06-18).
- Audience Addresser concept and its age, role and situation hooks (2026-05-21).
- Helvetica Neue set explicitly on every run (2026-05-20).
- Positive-language rule and the document gate (2026-05-19).
- Feedback log moved to the workspace folder (2026-05-19).
