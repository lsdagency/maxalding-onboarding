# Creative Plan XLSX, detailed spec

Build with the Python build module (build/creative_plan.py). TWO tabs: BRAND PACK and CREATIVE TRACKER.

**It is a plain tracker now, not an editor brief** (Liam, 2026-12-02, Unstoppable Training Studio): we edit and design in-house, so build it with build/asset_tracker.py. VIDEOS: #, CONCEPT, ON CAMERA, ADS (the files that come out of it), FILMED (To film, Filmed, Not needed), STATUS (Briefed, In Edit, Feedback, Signed Off, Live), FINAL ASSET, NOTES. STATICS: #, CONCEPT, FIGMA TEMPLATE, HEADLINE (ON GRAPHIC), PHOTO, STATUS (Briefed, In Design, Feedback, Signed Off, Live), FINAL ASSET, NOTES. No BEATS, DETAILS, EDITING DIRECTION or FILMING DIRECTION columns; beats and filming notes live in the Video Ad Scripts, static copy and design notes in the build data. The older VIDEOS/STATICS brief layout below is kept for reference only.

**Sized from the budget** (Liam, 2026-12-10, references/creative-rollout.md). Set `rollout` in the client data and the asset tracker adds a MONTH column to both sheets and a ROLLOUT tab with the three-month plan. It refuses to build a pack whose counts don't match the budget: 1 concept per £100, half video and half static, 15 statics per 5 (M1, M2, M3, Spare), at least one carousel, and 3 hooks per video. The validator rule `rollout-counts` checks the built file. This replaces the fixed 14-row set below and the three-concept local PT count; the budget decides how many concepts, and the offer still decides which ones.

**The Creative Plan is the team's internal asset tracker, not a briefing tool** (Liam, 2026-12-01). It tracks every asset in the campaign (status, final asset, what each concept is for). Everything the client films, scripts and B-Roll alike, lives in the Video Ad Scripts.

Ad copy is NOT a tab in the Creative Plan. It always ships as its own workbook, built with build/ad_copy.py and named "MAXALDING - [Client] - [Campaign] - Meta Ad Copy.xlsx" (Feedback 2026-08-06, Kure by Konrad). The AD COPY section below is the content spec for that separate workbook, and remains the single source of truth for the ad copy rules.

## XLSX formatting (mandatory)
- Font: Helvetica Neue throughout, not Arial, not Calibri.
- Header rows: black background (000000), white bold text, size 8.
- Body rows: white background, text colour 434343, size 8, wrap text on.
- Alignment (Liam, 2026-10-22): every cell in the Creative Plan, headers included, is vertically centred, and the first column (#) is also centred horizontally. Every other column stays left-aligned. build/template.py plan_align does this; per-client Creative Plan scripts must use it too.
- Column widths generous; all content readable without horizontal scrolling.
- Row heights: minimum 45pt for short rows; 120 to 150pt for Creative Tracker data rows.
- Freeze the top row on the Creative Tracker and Ad Copy tabs.

## Tab 1, BRAND PACK (label and value, black section headers)
Sections in order. Do NOT include a KPIs section.
1. CHANNELS: platforms in use, website, socials.
2. AUDIENCE: ICP summary, demographics, psychographics, pain points, locations, exclusions.
3. TONE OF VOICE: voice, words to use, words to avoid, emotional direction, an Emoji palette row (a short per-client emoji set chosen to fit the ICP, see the emoji rule under Tab 3), and a BANNED IN COPY row (em dashes, en dashes, structure as a noun, framework, exclamation marks, plus the positive-language note).
4. OFFER: offer tiers and pricing, inclusions, payment, exact lead magnet name, funnel, guarantee.
5. BRAND POSITIONING: Core Message, Tagline and support line, positioning statement, unique mechanism, hero story, proof assets, messaging rules, and a Meta compliance row.

## Tab 2, CREATIVE TRACKER
Apply ad-creative principles before writing any cell. Columns left to right:
number, FORMAT, RESOLUTION, STATUS, PLATFORM, FILE TYPE, AUDIENCE, CONCEPT, HOOK GUIDANCE, BEATS, DETAILS, EDITING DIRECTION, FILMING DIRECTION, SCRIPT, FINAL ASSET.

- No DATE column (Liam, 2026-10-22). It used to sit second and was always left blank to avoid implying deadlines; it is now gone from every Creative Plan, including the VIDEOS and STATICS layout. FILE TYPE references FORMAT, which is column B.
- FORMAT: STATIC or VIDEO.
- RESOLUTION: the fixed string "1080 x 1350 (4:5) / 1080 x 1920 (9:16)".
- STATUS: dropdown Briefed, Filmed, In Edit, Signed Off, Live. Default Briefed.
- PLATFORM: dropdown FACEBOOK + INSTAGRAM, FACEBOOK, INSTAGRAM, TIKTOK. Default FACEBOOK + INSTAGRAM.
- FILE TYPE: a formula referencing the FORMAT column on every row, never hardcoded.
- AUDIENCE: one consistent line, identical on every row.
- CONCEPT: the exact concept name. No codes.
- SCRIPT: blank for statics; the Video Ad Scripts filename for video rows after Stage 4.
- FINAL ASSET: blank.

14 rows: 7 statics then 7 videos, concepts in the spec order (static Problem to Solution, Incentive, Benefit, Social Proof Review, Social Proof Progress, Location, Audience Addresser, then video Problem to Solution, Social Proof (Client Interview), Pattern Interrupt, Storytelling (Full Voiceover B-Roll), Benefit, Incentive, Audience Addresser).

There is ONE social proof video concept, in the client-interview format (see script-guidelines). The client records the same question set with a few different clients or members, and each interview becomes its own ad variant; do not add a second social proof video concept. Storytelling runs as the full voiceover B-Roll concept by default (one per plan, see script-guidelines); its FILMING DIRECTION is a concrete B-Roll shot list that doubles as the client's filming brief. Pattern Interrupt stays canonical but drop it via tracker_concepts when it does not serve the plan (Fisica, 2026-07-16). It is the first concept to drop when the client has strong existing-post ads in the plan, because a proven organic post interrupts the scroll better than a concept written to do it (Feedback 2026-08-11, Xcelerate Performance).

The canonical 14 rows are the default, not a cage. A client may scope or extend the set through the `tracker_concepts` data list ([FORMAT, CONCEPT] pairs, statics first), for example adding an extra objection-angle video such as a "Tried PT Before" concept aimed at the same ICP who has bought personal training before and had it not stick (proven buyers, a strong warm angle). Every video concept in the tracker must have a matching concept block, in the same order, in the Video Ad Scripts document; the build mirrors the script's single hook into the tracker HOOK GUIDANCE cell (video rows only, statics stay blank).

Existing post ads. In the asset tracker (build/asset_tracker.py) an organic post run as an ad is a `videos` row with kind "existing", month "Extra" and its link in `final_asset`; it doesn't count towards the budget's concepts. Offer the client's breakout posts for this at the gate (Liam, 2026-12-31, Bruce Cadogan). In the older tracker: if the client has a proven organic post to run as a paid ad (Meta's Use Existing Post), add it as an extra tracker row through the `existing_posts` data list, numbered after the canonical rows. Set FORMAT to EXISTING POST, STATUS to Signed Off, put the post URL in FINAL ASSET, describe it in DETAILS (a proven organic post to boost, run as is, do not re-edit) with the beats and editing notes saying no filming or editing is required, and leave SCRIPT blank. The hook lives in the existing post, so keep the HOOK GUIDANCE cell a short reference, not new copy; the validator does not apply the single-hook or hook-length rules to non STATIC or VIDEO rows. When the client shares a link to a post that performed well, that is the signal to add an existing-post-ad row.

Physical format and season run through every row. Before writing a cell, know the client's `business_format` and the season the campaign launches into (references/writing-rules.md). An outdoor client never gets an indoor line in BEATS, DETAILS or FILMING DIRECTION, and the seasonal angle belongs in the concepts it genuinely serves, typically Problem to Solution, the Social Proof concepts and Pattern Interrupt, never in Incentive, which is the offer and nothing else (Feedback 2026-06-03, Evolve Fitness Glenhaven).

### Sport agnostic offer, sport specific proof
When a client's community is narrower than the offer they want to sell (a coach whose proof is all rugby league selling athletic development to any sport), keep the OFFER broad and let the PROOF stay specific. Testimonials, existing-post ads and the coach's own story can all name one code; the concepts, hooks and CTAs must work for a parent whose kid plays anything. Do not sand the proof down to match the offer, it is the specificity that makes it believable (Feedback 2026-08-13, Xcelerate Performance).

## B-Roll lives in the Video Ad Scripts, not the Creative Plan (Liam, 2026-12-01)
There is no B-ROLL LIST tab any more. The clip checklist is the last section of the Video Ad Scripts, "B-ROLL TO FILM", built from data["broll"] by build/video_ad_scripts.py: # with a tick box, WHAT TO FILM (with who's in shot), WHERE AND HOW, LENGTH, and a B-Roll row on the page-one WHAT WE NEED FROM YOU table. Liam: the B-Roll is something the client films, so it belongs with everything else they film; the Creative Plan is the team's internal asset tracker. Each clip still keeps its fields (clip, where, how, length, used_in, who): used_in is for the team (the editor and the Creative Plan FILMING DIRECTION cells point at clip numbers) and does not print in the scripts doc. Around 15 to 20 clips, each one concrete (the shot, the angle, the moment) and filmable by the client on a phone in their real space. Where a child could be in shot, say how to film them safely (from behind, feet and ball only) and that a parent's written OK is needed. Lead the list with whole-session recordings (a full one-to-one first consultation, a full session with a regular client, a second phone close on hands and feet), set up once and left running, then the specific clips as a guide to what the editor pulls from that footage (Liam, 2026-11-19, Fisica). build/creative_plan.build_broll_sheet stays only for older per-client scripts.

## Statics, the coach template

ONE graphic per static row, not three variations (Feedback 2026-08-11, Xcelerate Performance: the tracker moved to a single perfected hook, and the BEATS column has to match it). BEATS describes the elements that appear on that one graphic, each on its own line. Do not write Graphic 1 / Graphic 2 / Graphic 3, and do not list hook variations anywhere.

**Statics leave HOOK GUIDANCE BLANK.** All of a static's on-screen copy, the hook line included, lives in BEATS alongside the subline or bullets and the CTA. Putting the hook line in both columns just repeats it and reads as confusing (Feedback 2026-08-11, Xcelerate Performance). HOOK GUIDANCE is effectively a video-only column: it exists to show at a glance how a VIDEO opens, which a static does not need because its entire copy is already written out in BEATS. The validator warns on a populated static hook cell (rule `static-hook-blank`).

BEATS must say what the static IS, not just recite a generic layout. Use these per-concept layouts. They are written for coaches; gyms are likely to differ, so adapt rather than force them.

- **Problem > Solution**: two lines, the exact pain point the ICP is facing and the coach's solution to it, then a clear CTA. B-Roll imagery behind.
- **Incentive**: a clear ad hook line and a clear CTA pointing at the offer or incentive the coach has available. No subline. B-Roll imagery.
- **Benefit**: a hook line at the top, then a checklist of three to four bullets maximum covering what comes in the package and the standout benefits a client can expect, then a CTA. B-Roll imagery.
- **Social Proof (Review)**: literally a review. A five star rating, who it is from, and one key quote pulled out of that review. Client supplies the review and any client photo.
- **Social Proof (Progress)**: a 50:50 split graphic showing before on one side and after on the other, from a client or from the coach himself, with a hook naming the change ("X went from this to this", or whatever suits the brief and coach). Client supplies the transformation photos.
- **Location**: an annotated map of the area the coach serves, a hook that asks the local question ("Are you looking for a coach in Sydney?" or similar), and a clear CTA. B-Roll imagery with the map graphic over the top.
- **Audience Addresser**: the hook calls the audience out directly, with a clear CTA. B-Roll of the ICP audience.

Use FILMING DIRECTION to describe the imagery for every static, matched to the concept above. An imageless ugly-ad text-only treatment is still worth offering on Problem to Solution and Incentive.

Where the client's end user is a MINOR, do not run a body before-and-after on the Progress static. Use the coach's own transformation, or a documented performance figure instead (Feedback 2026-08-11, Xcelerate Performance).

HOOK GUIDANCE column format: ONE hook per row, on a single line, with NO label. Do not write "Hook 1:"/"Hook 2:"/"Hook 3:" and do not list variations; the column name already says what it is, and the QA gate rejects a multi-line cell (rule `hook-single`). This column is GUIDANCE: it shows the team at a glance how the video is likely to open and set up, not a menu to choose from. Write the single strongest hook and perfect it. Because the Video Ad Scripts still carry three spoken options, the tracker line is the script's Option A, so write Option A as the best of the three and let the build mirror it. A static hook is an on-screen overlay: keep it 5 to 10 words. A video hook is a SPOKEN opening line and may be a full sentence or two, up to about 25 words, not a short fragment. Apply the ad-creative and ad-hooks craft before writing: generate several angles (problem callout, question, empathy, social proof, bold statement, pattern interrupt, curiosity gap), then pick the strongest and sharpen it rather than shipping the set.

Video hook rules: one hook per row, specific to this client. It must sound like a voicenote said out loud to camera, not a written slogan: natural spoken English and contractions, opening on the content itself. No filler opener ("Okay", "Real quick", "So", "Look", "Honestly", "Here's the thing"): the first word is the most valuable second of the ad and a warm-up word spends it on nothing (Feedback 2026-09-25, Colossus PT; validator warning hook-filler-opener). Fillers belong in the body where the client genuinely uses them. Never "you" plus a negative attribute. Static hook rules: the HOOK GUIDANCE cell is left blank; write the overlay hook line as the first line of BEATS instead, keeping it to 5 to 10 words. Audience Addresser: one hook that calls the viewer out, by age range, job or role, or daily-life situation, whichever lands hardest for this ICP; a question is encouraged.

BEATS: statics describe the ONE graphic using the per-concept layout above; videos use Clip 1 opening, Clip 2 main content, Clip 3 close and CTA. Put every element on its OWN line inside the cell (line breaks, not a single run-on line). Any Subline, Quote, checklist bullet or CTA note also goes on its own line.
DETAILS: 4 to 5 dashed bullets, specific to the client.
EDITING DIRECTION and FILMING DIRECTION: bullet format with a dash prefix on every point, per the templates in the System Prompt.

## AD COPY (separate workbook, build/ad_copy.py)
Written when the finished ads come back, not at onboarding (Liam, 2026-10-22). The onboarding data file lists Meta Ad Copy and Meta Lead Form Copy in skip_deliverables; both are written against the delivered creative and shared with the client at that stage.

Apply ads, ad-creative and copywriting before writing. Columns: number, CONCEPT, POST COPY, CHARS. No STATUS column, no CTA column or note.

**Run the self-check below before a single cell is written, and again before saving.** The AD COPY tab is the deliverable that gets rushed, because it looks like the small one at the end of the build. It is not. The rules here have had to be restated after Mindful Strength Lab, BM6, FIT Republik, Peak with Hamza, Built By Brun, Kure by Konrad, Xcelerate Performance and Evolve Fitness Glenhaven, which is the clearest signal in this repo that reading them is not the same as applying them.

    AD COPY SELF-CHECK
    [ ] Invoked marketing-skills:ads, marketing-skills:ad-creative and marketing-skills:copywriting
        this session, for this copy. Not "read the rules", invoked, on this pass and on every
        rewrite (Feedback 2026-06-29 and 2026-07-15, Built By Brun).
    [ ] Read the client's Brand memory: emoji palette, words to use, banned list, tagline.
    [ ] Checked every specialist term against the client-only vocabulary list in the Brand
        memory. A term the client never uses with their own audience does not go in a hook,
        a headline or a static overlay unless the asset explains it in the same breath.
        Sell what the customer LEARNS or GETS; the mechanism is proof, not the hook.
    [ ] One row per VIDEO and one row per STATIC (carousel included). A shared statics row only when Liam says the statics run as one dynamic ad.
        Every statics post works above any static in the set, never just one of them.
    [ ] Every concept has exactly 5 posts, and every post is a genuinely different ANGLE.
        Name the angle of each one to yourself. If two share an angle, one of them is a reword.
    [ ] Each post opens on a pain point or desire the ICP is ALREADY thinking about, in their
        words, not a generic fitness opener.
    [ ] Emoji drawn from this client's palette, matched to each post's angle, on roughly a
        third of the posts, never one per row, some posts bare. Premium, never hype.
    [ ] Lengths: measure the spread before saving. Longest minus shortest at least 45, at
        least one post 50 or under, at least a couple in the 105 to 125 band.
    [ ] Headlines: exactly 5, shared, one audience addresser, one offer, all 40 or under.
    [ ] Description: one, 25 or under, uses the tagline, does not repeat the offer.
    [ ] Physical format and seasonal context both reflected correctly (writing-rules.md).
    [ ] Zero em dashes, en dashes, exclamation marks. No trailing full stops.

If any line above cannot be ticked honestly, the copy is not finished, whatever the validator says. The QA gate checks characters and lengths; it cannot see a reworded angle, a missing skill invocation or an emoji that does not fit the audience.

- **Structure follows how the ads run (Feedback 2026-10-26, Oliver Bird).** Every VIDEO gets its own concept row with 5 post copy variations, written against that video. Every STATIC also gets its own row of 5, written against that static, because under the budget-led rollout the statics are tested one by one to find winners (Liam, 2026-12-16, Unstoppable Training Studio). A carousel row also carries one headline per tile, 30 max (`cards`). Only when Liam says the statics run together as one dynamic ad do they share ONE row of 5, named "Statics (Dynamic Ad)"; then every post must make sense above every static in the set and never name one static's subject. Videos first, in tracker order, then the statics. Existing-post ads need no post copy, they run with their own caption. A hook test is still one video, so its variants share one set of 5.
- 5 post copy variations per concept row.
- One shared block of 5 headlines and one shared description that cover all concepts.
- CHARS is a live LEN formula on the copy cell.
- Post copy no longer than 125 characters, built to stop the scroll with a clear hook in the first line. Each of the five is unique: a genuinely different angle or approach, not a reworded version of the others. Maximum one rhetorical question per post. Do not end a post copy with a full stop, it reads unnatural in an ad.
- LENGTH VARIANCE (enforced by the QA gate, rule `post-copy-variance`). 125 is a CEILING, not a target, and neither is any other number. The repeated failure here is writing every post to roughly the same length: first everything near 125, then later everything near 65. Both read machine-made. Write each post at the length its idea needs and let the set land unevenly. Concretely, across the whole set: the shortest and longest must differ by at least 45 characters, and at least one post must be 50 characters or under. A healthy set mixes genuinely short punchy lines (roughly 20 to 40 characters, often the strongest) with mid-length lines and a few longer ones near the limit. Check the spread before saving; if the lengths look like a flat line, rewrite rather than trim.
- USE THE CEILING WHERE THE IDEA EARNS IT. The variance rule is not a licence to write everything short: a set whose longest post is only 100 characters is under-using the space just as much as a set clustered at 125 (Feedback 2026-08-11, Xcelerate Performance). Never pad to reach the limit and never clip to manufacture variety. Write each post at the length its idea needs, and if an angle genuinely needs the full 125, take it. Expect at least a couple of posts in the 105 to 125 band in a healthy set.
- EXPLAIN ANY NUMBER A COLD READER CANNOT DECODE. A performance figure carries no meaning on its own: "6.4 seconds in week four, 5.19 in week fifteen" tells a stranger nothing about what was measured. Name the test the first time the number appears in any asset ("his 20 metre sprint"). This applies to ad copy, scripts, CRM and the landing page alike (Feedback 2026-08-11, Xcelerate Performance).
- Headlines no more than 40 characters, ideally 30. Always include one audience-addresser variation and one offer variation, plus a few others on different angles.
- Description one only, no more than 25 characters. Use the client tagline where it fits. It should tie the messaging together, not repeat the offer already carried by the post copy and headlines.
- Emoji and length are fluid and intentional, never a pattern. Lean into emoji: aim for around a third of the posts to carry one, varied and never one-per-row, with some left bare. Prefer premium, on-brand emoji (sparkle, white heart, warm heart, leaf, location pin, house, sun) over hype or loud ones (no fire, 100, rocket, heart-eyes), subject to brand tone. Match the emoji to the AUDIENCE, not only the brand: for a male or masculine audience (for example men over 30), avoid soft or feminine-coded emoji such as white heart, warm heart, leaf or sun; use a neutral, relevant emoji like a location pin sparingly, or none. The set above is a menu, not a mandate, and fewer emoji often reads better for a masculine audience. Draw the emoji from the client's emoji palette (defined at intake from the ICP and shown in the Brand Pack TONE OF VOICE), matched to each post's angle (for example a time emoji on a no-time post, a location pin on a local post). Do not pad copy to reach the character limit: if shorter reads stronger, keep it shorter.

These AD COPY rules are the single standard. They also apply to standalone ad-copy requests made outside a full onboarding, which are handled by the `meta-ad-copy` skill and built with `build/ad_copy.py` (it reuses `_build_ad_copy` here, so the format is identical). Keep this section and that skill in sync; this section is the source of truth.
