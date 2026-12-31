# CRM Automation copy guidelines

**The CRM is a tab in the Creative Plan, not its own doc (Liam, 2026-12-31, Bruce Cadogan Total Fitness).** build/asset_tracker.py writes data["crm"] to a CRM worksheet, one row per email or text: WORKFLOW, SEND, TYPE, SUBJECT, MESSAGE, BUTTON. No direction notes and no trigger write-ups. List "CRM Automation" in skip_deliverables so the old doc isn't built. One point per message: emails about 25 to 60 words, texts one or two sentences.

Document 4, built with build/crm_automation.py. Apply email-sequence principles before writing any email. Same typography and header, no date, logo at top.

## Structure
Go straight into AUTOMATION COPY. No overview, no instructions or prompt at the start, no booking-link preamble, no ClickUp contractor brief, no process steps, no quality-control checklist and no Master Copy Prompt. The deliverable is the email and SMS copy itself, nothing else.

## The booked event is a CALL, and platforms must be split first
The four workflows below belong to the lead-gen side of the funnel, which the agency builds in its own GoHighLevel for EVERY client. That is a given, not a question: do not ask which CRM the copy is going into, and do not read a client document that says they have no CRM as a missing input. The only platform question worth asking is whether the client runs a SECOND system of their own, covered below. The thing being booked, confirmed and chased in them is a QUICK CALL with the coach, never the end service itself. Do not write the Booked Call Confirmation as if the lead has booked the session, consultation or class: no studio directions, no what-to-wear notes, no arrival instructions. Confirm a call, set expectations for a call (a relaxed chat, questions answered, decide if the front-end offer is the right next step), and use the meeting link.

Before writing a word, establish at the Stage 2 gate which platform owns which step. Many clients run a second system (WellnessLiving, Mindbody, Calendly) where people can book the end service directly and which already carries its own confirmations, missed-session recovery and member emails. Never duplicate those. State the owning platform inside each workflow's TRIGGER line so the client can see the split at a glance, and scope No Show Rebook and Long Term Nurture to the call funnel explicitly.

When a direct booking path exists, write the copy two-path: the primary CTA books the call, and one or two natural mentions (the welcome email, the FAQ email, the final soft close) tell people who are already sure that they can book the front-end offer straight into the client's own calendar. One CTA button per message still; the second path is an inline sentence, not a second button.

This rule exists because a client (Fisica, 2026-08-11) read a Booked Call Confirmation written as an in-studio consultation confirmation and could not tell where GoHighLevel ended and WellnessLiving began.

## Workflows
Build these four funnel workflows, in this order, every time. Do not add, drop or rename them. The timing and type of each step are fixed; write the copy to fulfil the stated purpose. Booking link in follow-up messages only, never on a cold send.

### 1. LEAD FOLLOW UP
Trigger: New lead enquiry. Goal: contact every lead immediately, build trust over the first week, then hand off to Long Term Nurture if they do not book.

1. Immediately - SMS - Confirm the enquiry, introduce yourself, set expectations, let them know you will call shortly.
2. Immediately - Email - Welcome and thank them for enquiring, explain what happens next, include the booking link.
3. 6 hours - Email - Explain the coaching philosophy and why this approach is different.
4. 24 hours - SMS - Friendly follow up, ask if they saw the email, include the booking link.
5. 2 days - Email - Client success story or testimonial showing real results.
6. 3 days - Email - Educational email solving one common problem the ideal client faces.
7. 4 days - SMS - Zero-pressure check in, offer to answer questions.
8. 5 days - Email - FAQ: pricing, commitment, who the programme is for.
9. 6 days - Email - Another transformation story with social proof and outcomes.
10. 7 days - SMS - Final short-term follow up before moving into nurture.
11. 8 days - Email - Last chance to claim the consultation, with a clear call to action.
12. 10 days - Email - Final follow up: you will stop reaching out, but they are welcome to book anytime.

### 2. BOOKED CALL CONFIRMATION
Trigger: Call booked. Goal: maximise show rate.

1. Immediately - Email - Booking confirmation, what to expect, meeting link, calendar invite.
2. Immediately - SMS - Confirmation with genuine warmth and the calendar link.
3. 24 hours before - Email - Reminder, how to prepare, what you will cover.
4. 24 hours before - SMS - Looking forward to speaking tomorrow.
5. 1 hour before - Email - Quick reminder with the meeting link.
6. 1 hour before - SMS - See you shortly, meeting link.
7. 15 minutes before - Email - Final reminder.
8. 15 minutes before - SMS - We are ready whenever you are, join here.

### 3. NO SHOW REBOOK
Trigger: Booked call missed. Goal: recover the appointment without sounding pushy.

1. 15 minutes after - SMS - Check everything is okay, hope nothing serious came up.
2. 30 minutes after - Email - Sorry we missed you, give an easy link to rebook.
3. 24 hours - SMS - We would still love to help, choose another time here.
4. 2 days - Email - Explain why the consultation is valuable, include the booking link.
5. 5 days - SMS - Final reminder before closing the enquiry.
6. 6 days - Email - Closing the enquiry for now, but welcome to book whenever ready.

### 4. LONG TERM NURTURE
Trigger: Lead Follow Up ended with no booking. Goal: stay top of mind without becoming annoying. One email every two weeks, all email.

1. 2 weeks - Email - The biggest mistake most people make before getting started.
2. 4 weeks - Email - Client success story showing the complete journey.
3. 6 weeks - Email - Educational piece answering one common question or myth.
4. 8 weeks - Email - Coaching philosophy and why sustainable results matter.
5. 10 weeks - Email - Case study with measurable results and testimonials.
6. 12 weeks - Email - Final check in, ask if now is a better time to talk.

For each workflow: the WORKFLOW NAME in caps, a TRIGGER, then each message in order.
- Emails: a number and bold subject, Delay, an italic direction note, then Subject, Body and a single CTA, with body and CTA copy in grey.
- SMS: a number, Delay, an italic note, then the SMS copy in grey.

## Copy rules
Value first, conversational, matches the client tone. Premium positioning of the consultation, with no discount language. Positive-language rule. No banned words or characters. No invented proof.

**No placeholders in CRM copy (Liam, 2026-11-10, Relentless Generation).** The CRM copy goes to the client for approval and into GoHighLevel as written, so it never carries a "[CLIENT ACTION: ...]" placeholder. Write the success story and case study steps from proof already in hand: a real review, a testimonial, a quote on the client's website, the coaches' real backgrounds, or a walk-through of what the front-end session involves. If there is genuinely no proof for a step, give that step a different angle rather than leaving a gap, and ask the user directly at the gate for the one story worth having. Never bury an ask for the client inside a deliverable. The validator errors on it (rule `crm-placeholder`).

**The CRM speaks to every lead, not just the niche (2026-11-12, CSS PER-FIT).** The ads can be built around a niche trait (a condition, an identity, a life stage), but anyone who fills in the form gets the emails, and plenty of them will not share it. So no email or SMS opens on the niche trait or introduces the coach by it. Lead with the training, the offer and what the reader gets. The trait belongs in the coach's own story, placed after what the reader gets, and in an FAQ answer that says plainly you do not need it to train with them. Never write a line that assumes the reader has it ("especially if you've got...").

Every email and every SMS must sign off in the coach's name so the copy has a clear ending, for example "Cheers, Alessandro" on emails and "Cheers, Ale" on SMS. Never leave a message ending mid-thought with nothing closing it.

Use HighLevel custom values naturally: contact first name, appointment start time, appointment start date, appointment meeting link.

When the client takes the GoHighLevel WhatsApp add-on in place of SMS (Relentless Generation, 2026-10-22), set the message type to "whatsapp" and the document labels it WhatsApp. Same steps, timings and short-message rules as SMS; nothing else changes.

SMS under 160 characters where possible, never over 320. One message, one action. The booking link appears only in follow-up messages, not in cold sends.

Each sequence has its own intent: Lead Follow Up pushes to book; Booked Call Confirmation confirms, sets expectations and reminds before the call to maximise show rate; No Show Rebook recovers fast and frictionless; Long Term Nurture delivers value and authority with a soft CTA.
