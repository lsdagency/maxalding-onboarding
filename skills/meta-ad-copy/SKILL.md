---
name: meta-ad-copy
description: Write Meta (Facebook and Instagram) ad copy for an existing Maxalding client, as a standalone task outside a full onboarding. Triggers include "write ad copy", "ad copy for these videos", "Meta ad copy", "post copy and headlines", "more ad variations", "ad copy for [client]", or any request to produce post copy, headlines, or a description for paid social. Produces the AD COPY spreadsheet, never a chat list, using the same format and rules as the onboarding Creative Plan.
---

# Maxalding Meta Ad Copy

This skill produces Meta ad copy for a client who has already been onboarded, when ad copy is requested on its own rather than as part of a full onboarding run (for example, post copy for a batch of filmed videos). It exists because these requests kept arriving outside onboarding, where the AD COPY rules were not being triggered, and the copy came back as a patterned chat list instead of the spreadsheet. See the Onboarding Feedback Log entry dated 2026-06-24.

The rules here are the single AD COPY standard, identical to the onboarding deliverable. The authoritative spec is `../client-onboarding/references/creative-plan-spec.md` (Tab 3). Writing craft lives in `../client-onboarding/references/writing-rules.md`. If anything here ever conflicts with those files, those files win, and update this skill to match.

## Read first, every time
Read the shared Onboarding Feedback Log in full before writing anything. It lives in the workspace folder, not in this package (resolve with the `MAXALDING_WORKSPACE` env var, default `./maxalding-workspace`). Apply every instruction in it. The most recent feedback wins on conflict. Then read the client's memory files (Audience, Brand, Marketing, KPIs) so the copy uses the real ICP, offer, tagline, words-to-use and banned-copy list. If a client tagline was not defined at onboarding, define a short one now and use it for the description.

## Delivering the file (campaign subfolder + do not hand-encode binaries)
Save the built XLSX into the client's campaign subfolder in the workspace: `clients/<Client>/campaigns/<Mon-DD>-<slug>-campaign/ideation/` (the campaign-folder rule in skills/client-onboarding/references/workspace-layout.md; a campaign deliverable never sits loose at the client root). Also copy it into the session outputs directory so the user can open it with Google Drive (the Cowork native upload moves the real bytes). Never hand-encode the workbook as base64 into a Drive create-file call: reproducing thousands of base64 characters corrupts the xlsx and it will not open. If the user wants it in a specific Drive folder, ask which one, but the file still travels via the outputs directory and the open-with-Google-Drive step, not a pasted blob.

## Read-only package, writable workspace
This package is read-only at runtime. Save the generated XLSX into the client's workspace folder (or alongside the client's other deliverables), then upload it to the location the user provided.

## What you produce
One AD COPY spreadsheet, built with the deterministic build module. Never a chat list, never hand-formatted. Layout, columns and styling are fixed by the builder:

- Columns: `# | CONCEPT | POST COPY | CHARS`. No STATUS column, no CTA column or note.
- **Structure follows how the ads run (Feedback 2026-10-26, Oliver Bird).** Every VIDEO gets its own concept row with 5 post copy variations, written against that video. Every STATIC also gets its own row of 5, written against that static, because under the budget-led rollout the statics are tested one by one to find winners (Liam, 2026-12-16, Unstoppable Training Studio). A carousel row also carries one headline per tile, 30 max (`cards`). Only when Liam says the statics run together as one dynamic ad do they share ONE row of 5, named "Statics (Dynamic Ad)"; then every post must make sense above every static in the set and never name one static's subject. Videos first, in tracker order, then the statics. Existing-post ads need no post copy, they run with their own caption. A hook test is still one video, so its variants share one set of 5. Name each video row after the video ("Problem > Solution (Video)").
- A HOOK TEST is ONE concept. When the ads are variants of one video that differ only in their opening hook, write ONE shared set for the whole test: 5 posts, the 5 headlines and 1 description, used on every variant, so the hook stays the only variable. Never write per-variant post copy for a hook test (Fisica Incentive Hook Test, 2026-09-28).
- 5 post copy variations per concept.
- **A carousel is its own format (Liam, 2026-12-16, Unstoppable Training Studio).** It gets its 5 posts like any ad, plus a headline for EVERY tile, 30 characters max, written to sit under that tile's image and add to it rather than repeat it. Put them in the concept as `"cards": [{"card": "1 Cover", "headline": "..."}, ...]`; the builder adds a CAROUSEL CARDS block and the QA gate checks the 30 limit. A carousel row without cards fails the build. The shared HEADLINES block does not apply to a carousel.
- **Never name the ad format in the copy.** Never "carousel" (or "this ad", "these slides"): the audience doesn't know what a carousel is. "Swipe" is fine, people know to swipe (Liam, 2026-12-16).
- **Statics are only a dynamic ad when Liam says so.** When a rollout launches a subset of the pack, each launched static gets its own row of 5 posts (Unstoppable Training Studio, 2026-12-16).
- One shared block of 5 headlines and one shared description that cover all concepts.
- CHARS is a live `=LEN()` formula on every copy cell. Never hardcode a count.

## The rules (apply before writing a single cell)
Apply the `marketing-skills:ads`, `marketing-skills:ad-creative` and `marketing-skills:copywriting` principles. Then:

Post copy
- No longer than 125 characters, with a clear hook in the first line that stops the scroll.
- Each of the five is genuinely unique: a different angle or approach, not a reword of the others.
- One rhetorical question per post maximum.
- Speak to a pain point or desire the ICP already holds. No generic hooks.
- Do not end a post copy with a full stop. It reads unnatural in an ad. End on the last word, a question mark where a question fits, or an emoji.

Headlines
- Exactly 5, shared across all concepts. No more than 40 characters, ideally around 30.
- Always include one audience-addresser variation and one offer variation, plus a few on other angles.

Description
- One only, no more than 25 characters. Use the client tagline where it fits.
- Tie the messaging together. Do not repeat the offer already carried by the post copy and headlines.

Fluid, not patterned (this is the rule that gets missed)
- Vary length on purpose. 125 is a CEILING, not a target, and neither is any other number. The recurring failure is writing every post to roughly the SAME length: first everything near 125, later everything near 65. Both read machine-made. Clustering anywhere is the bug, not just clustering at the limit.
- Enforced by the QA gate (rule `post-copy-variance`): across the whole set the shortest and longest must differ by at least 45 characters, and at least one post must be 50 characters or under. A healthy set mixes genuinely short punchy lines (roughly 20 to 40 characters, often the strongest) with mid-length lines and a few nearer the limit. Write each post at the length its idea needs, then check the spread before saving. If the lengths look like a flat line, rewrite rather than trim.
- Emoji are intentional, not decorative, but lean in: aim for around a third of the posts to carry one, varied in placement, never one-per-row as a pattern, with some posts left bare. Prefer premium, on-brand emoji (sparkle, white heart, warm heart, leaf, location pin, house, sun) and never hype or loud ones (no fire, 100, rocket, heart-eyes). Match the emoji to the AUDIENCE, not only the brand: for a male or masculine audience (men over 30) avoid soft or feminine-coded emoji (white heart, warm heart, leaf, sun) and use a neutral relevant emoji sparingly or none. Where the client has a defined emoji palette (from the onboarding, in the Brand Pack), draw from it and match the emoji to each post's angle.

Banned copy (zero exceptions, scan every cell including build-script strings)
- No em dashes or en dashes anywhere. No exclamation marks.
- The client's own banned list from the Brand memory always applies (for fitness clients this typically includes: structure as a noun, framework, weight-loss-as-headline, burn calories, shred, tone up, bikini/summer body, no pain no gain, beast mode, hack, shortcut, quick fix, game changer, next level, proven system).
- No negative framing of the person, even when negated (no "you are not lazy", "you have not been consistent"). Lead with what becomes available to them. Understanding, not accusation.
- Check every hook, headline and post against Meta's Personal Attributes policy: do not assert or imply the viewer's body, weight or health. Name the offer, not the viewer's flaw.

## Build it deterministically
Assemble the `ad_copy` data dict and build with the module. This guarantees the format, styling and live formulas without hand-formatting:

    python -m build.ad_copy "<ad copy data>.json" --out "<workspace client folder>"

The JSON shape:

    {
      "client_business_name": "FIT Republik",
      "campaign": "Winter Project",
      "ad_copy": {
        "concepts": [
          {"concept": "Concept or video name", "posts": ["p1", "p2", "p3", "p4", "p5"]}
        ],
        "headlines": ["h1", "h2", "h3", "h4", "h5"],
        "description": "Shared description"
      }
    }

The builder reuses the Creative Plan AD COPY tab generator, names the file `MAXALDING - [Client] - [Campaign] - Meta Ad Copy.xlsx` (always set a short `campaign` in the data JSON: a standalone ad copy file is for a specific campaign, and without the campaign segment two Meta Ad Copy files for different campaigns are indistinguishable), and runs a structure and character-limit check (5 posts per concept, post <=125, headline <=40, description <=25) before saving. If the client already has a Creative Plan, the same copy can instead be pasted into that file's AD COPY tab.

Save the file into its own per-campaign subfolder in the workspace, `workspace/clients/[Client]/campaigns/[Mon-DD-descriptor-campaign]/ideation/` (for example `campaigns/Aug-01-anniversary-campaign/ideation/`), never into the client root or another campaign's folder. Create the folder if this is a new campaign and add it to CLIENT.md.

## Run the QA gate (mandatory)
After building, run the deterministic validator over the file and fix every error before handing over:

    python -m validator.cli "<output file>.xlsx"

It checks banned characters, banned words, positive-language, Meta personal-attributes compliance, the length limits, and the naming convention. The gate must pass with 0 errors.

## The self-check (run it before writing, and again before saving)
This list is mirrored from `../client-onboarding/references/creative-plan-spec.md`, which is the source of truth. Keep the two in step.

    AD COPY SELF-CHECK
    [ ] Invoked marketing-skills:ads, marketing-skills:ad-creative and marketing-skills:copywriting
        this session, for this copy. Invoked, not skimmed, and again on every rewrite round.
    [ ] Read the client's Brand memory: emoji palette, words to use, banned list, tagline.
    [ ] One row per VIDEO and one row per STATIC (carousel included). A shared statics row only when Liam says the statics run as one dynamic ad.
    [ ] Every concept has exactly 5 posts, and every post is a genuinely different ANGLE.
        Name the angle of each one to yourself. If two share an angle, one of them is a reword.
    [ ] Each post opens on a pain point or desire the ICP is ALREADY thinking about.
    [ ] Emoji from this client's palette, matched to each post's angle, roughly a third of
        posts, never one per row, some bare. Premium, never hype.
    [ ] Lengths measured: longest minus shortest at least 45, at least one post 50 or under,
        a couple in the 105 to 125 band.
    [ ] Headlines: exactly 5, one audience addresser, one offer, all 40 or under.
    [ ] Every carousel has a headline per tile, 30 or under, and no copy names the format.
    [ ] Description: one, 25 or under, uses the tagline, does not repeat the offer.
    [ ] Physical format correct for this client (an outdoor or online client never gets
        "come inside", "through our doors" or "on the gym floor"), and any seasonal angle
        sits only in the concepts it genuinely serves.
    [ ] Zero em dashes, en dashes, exclamation marks. No trailing full stops.

If a line cannot be ticked honestly, the copy is not finished, whatever the validator says.

## Before you hand over
Run this scan and fix anything that fails:
- Output is the XLSX, not a chat list.
- Lengths are genuinely varied, not clustered near the limit. Emoji is intentional, not one-per-row.
- Each post is a distinct angle. Each concept has exactly 5.
- Headlines: exactly 5, one audience-addresser, one offer, all <=40 (ideally ~30).
- Description: one, <=25, uses the tagline, does not repeat the offer.
- Zero em dashes, en dashes or exclamation marks. Client banned list clear. Meta personal-attributes clear.

Tell the user the file name and remind them to upload it to the client's Google Drive folder.
