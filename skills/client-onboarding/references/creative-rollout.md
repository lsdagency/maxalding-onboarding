# Creative rollout: how many assets, and when each one runs

Liam, 2026-12-10: "we need a plugin rule for when we're briefing Lian and creating concepts as we need to be clearer with how many assets we're using."

Every creative pack is sized from the client's monthly ad budget and planned over three months. The counts are worked out by `build/rollout.py`, so never count by hand.

## The rule

**1 concept per £100 of monthly budget, half video, half static.** Always count in £. A budget in another currency uses the £ equivalent: AU$200 = £100. For any currency other than GBP or AUD, set `rollout.budget_gbp` to the £ equivalent. With an odd number of concepts, the extra one is a video. The floor is 3 videos and 3 statics, so a small budget still has winners to pick from.

Modelled on £1,000 a month. A bigger budget scales every number in proportion, so £2,000 doubles everything.

| | £1,000 a month |
|---|---|
| **Month 1** | 5 unique video concepts, Hook 1 of each. 5 unique static concepts. |
| **Month 2** | Scale the 2 winning videos and test their other 2 hooks (4 new hook ads). Lian edits these after month 1. Keep the 2 winning statics and add 3 new statics from the pack. |
| **Month 3** | Scale the winners with ad spend up 50 percent (unless the client has capped spend: `"hold_budget": true` keeps month 3 at the same budget). Test the last 5 statics from the pack. Start the creative pack for months 4 to 6. |
| **Static pack** | 15 statics: 5 in M1, 3 in M2, 5 in M3, and 2 spares to swap in for a rejected or tired ad. At least one is a carousel. |

**Month 1 statics lead with one image static, then one text-only static, then the carousel** (Liam, 2026-12-22, YNR Outdoors: "we should always lead with one image static and one text only static then the carousel"). They are the first three M1 rows, in that order; any further M1 statics follow. Big Type and Text Thread count as text only, a carousel as the carousel, and every other template as an image static. Set `"format": "text"` or `"image"` on a static to override (a Myth Buster on a plain background, for example). `build/rollout.py` refuses a pack that doesn't lead this way.

## Hooks

- **Every video concept is briefed with 3 hooks.** The client films all 3 in the first shoot, so nobody goes back to film after month 1.
  - Hook 1 runs in month 1.
  - Hooks 2 and 3 are edited onto the winners for month 2.
  - The body has to start cleanly from any of the three hooks and flow on from each one, the same as a hook test.
  - Put the strongest hook first. The Creative Plan mirrors Hook 1.
  - This replaces the old default of one hook per script.
- **The interview concept counts as one video concept.** Its 3 interviews stand in for the 3 hooks. It is the only concept where each variation is a different person. Month 1 runs the strongest interview, and month 2 adds the other two if it wins.

## Picking winners

- **The main measure is the lowest cost per lead,** once an ad has had a fair spend (at least twice the target cost per lead).
- **Read it alongside these three:**
  - CTR
  - thumb-stop ratio (3 second views over impressions)
  - hold rate

  They break ties, and they show why a video worked, so the next pack can copy the format.
- Write the call into the client's `memory/performance-learnings.md`.

## In the build

Set the budget in the client data:

    "rollout": {"monthly_budget": 1000, "currency": "GBP"}

`build/asset_tracker.py` then does four things:
1. Refuses to build a pack that doesn't match the budget.
2. Adds a MONTH column to both sheets:
   - VIDEOS: M1, or Extra for existing-post ads and organic content.
   - STATICS: M1, M2, M3, Spare or Extra.
3. Adds a ROLLOUT tab with the month-by-month plan.
4. Fills each video's ADS cell with its 3 hooks, or 3 interviews.

`build/video_ad_scripts.py` lays every scripted video out with all 3 hooks and refuses a video without exactly 3. The validator rule `rollout-counts` re-checks the built workbook. See `evals/cases/rollout_client.json` for a pack that passes.

**Exceptions:** a pack that genuinely sits outside the rule, such as a one-off promo Liam has scoped by hand, sets `"rollout": {"waived": "<reason and who agreed>"}`. Never waive it just to get a build through.

## Briefing Lian

- **Month 1 ticket:** the month-1 videos on Hook 1 only (the interview concept on its strongest interview).
  - Name the hook or person each edit uses, and the total number of edits.
  - At £1,000 a month that is 5 edits.
  - Hooks 2 and 3 are filmed but not edited yet.
- **Month 2 ticket:** raised after the month-1 read.
  - The winning videos with Hooks 2 and 3 cut onto the same body, which is 4 edits at £1,000.
  - Name which videos won, and why, in the ticket.
- **Month 3:** no new video edits, as the winners scale.
- **Statics:** built through the Figma system (skills/meta-static-design), in the month order on the STATICS sheet.
  - When Liam asks Lian to build them, they get their **own static pack ticket**, never a section of the video ticket (Liam, 2026-12-21: "Why have you not created two separate tickets like you've just done for Fisica and CSS?").
  - Copy the format of the latest static pack ticket in ClickUp (read it first, e.g. Fisica 14yk43r97w6), section for section:
    - Brief, where to build, and the worked examples with each "what Liam changed" list carried forward and applied to this client.
    - Setup, photos (named files, which are kit-only and which need stills), and the prompt to paste into Lian's Claude.
    - The process, then what goes on each static by month (M1 first, sent for review on its own), with the template, photo and copy for each.
    - The standard's rules, the client rules, export and upload, and links.
  - Name it `[CLIENT] - [DATE] - [Campaign] Static Pack (Figma, N Statics, M1 First)`.
  - Static copy goes in **word for word from the data file's statics rows**. Never write it from memory or add support lines the pack doesn't have.
  - The video ticket then covers only the edits, in the format of the latest video ticket (e.g. Fisica 14yk43r9788): named takes per edit, what's not in this ticket, and the edit notes.
- Every ticket follows the usual conventions:
  - named `[CLIENT] - [DATE] - [TASK]`
  - a final output Drive folder linked
  - assigned to Lian by his ClickUp ID
