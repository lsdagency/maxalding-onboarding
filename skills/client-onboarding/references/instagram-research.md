# Instagram Research (Stage 1, compulsory)

The client's Instagram account is a required onboarding input, exactly like the Brand Campaign Document. The account shows how the client actually speaks, moves and films, which no questionnaire captures. Every onboarding scans it before anything is written, so hooks, scripts and copy sound like the client and the scripts are filmable in the spaces the client really trains in.

## Required input

The user must supply the client's Instagram handle or profile URL at the hard input gate. If it is missing, stop and ask for it alongside the brand documents. The only waiver is the user explicitly stating the client has no Instagram account; note the waiver in the Onboarding memory and flag that voice and visual-style findings will be thinner.

## Tooling

All tools run from the plugin repo's venv (`.venv/bin`), with transcription via `mlx_whisper`:

- `.venv/bin/yt-dlp`: metadata, captions and video download for individual post and reel URLs. Works anonymously on single-post URLs. It does NOT support profile pages (`/username/reels/`), so recent posts are collected with the browser first.
- `.venv/bin/ffmpeg` / `ffprobe`: frame extraction and audio checks (installed via the `static-ffmpeg` pip package, symlinked into `.venv/bin`).
- `mlx_whisper --model mlx-community/whisper-small-mlx`: transcription. Use the small model; the base model can return an empty file on music-heavy audio without saying why.

If the venv is missing the tools, install them: `.venv/bin/pip install yt-dlp static-ffmpeg`, then fetch and symlink the ffmpeg binaries. Never log into Instagram, never ask for or use credentials or browser cookies. If anonymous access is blocked or the account is private, stop the scan, tell the user what was blocked, and ask them to send the videos directly.

## Procedure

1. Collect the recent posts. Open the profile's `/reels/` page in the browser and read the grid. Note pinned posts separately; "most recent" means most recently published, not pinned-first. Collect the URLs of the five most recent videos, plus any posts the user has nominated (for example as existing-post ads).
2. Pull metadata and captions. For each URL run `yt-dlp --skip-download --dump-json <url>`. Record the caption in full, the uploader's real name, upload date, duration, and like and comment counts. Captions are first-party voice evidence: harvest recurring words, phrases, themes and CTA habits.
3. Download the five most recent videos into the client research folder: `workspace/clients/[Client]/research/instagram/`. Research is client-wide reference, so it lives at the client root, never inside a campaign subfolder. Pass `--ffmpeg-location .venv/bin` so formats merge cleanly.
4. Transcribe every video with `mlx_whisper`. A transcript that comes back empty or as just "Music" means a music-only reel; that is a finding, not a failure. Record it as text-overlay-led rather than spoken. Music-only reels and reels of counting reps carry no voice, so five videos is the floor, not the target: keep going down the grid (audio only is fine) until at least ten have the client properly talking, or the grid runs out. Run one file per `mlx_whisper` call, because a multi-file call can write every transcript to the same filename.
5. Read the visual style. Extract two or three frames per video with ffmpeg and view them. Note the setting (studio, home, outdoors), lighting, who appears, equipment visible, on-screen text styling, editing pace, and whether the client talks to camera or lets overlays carry the message.
6. Synthesise. Write a short research summary into `workspace/clients/[Client]/research/instagram/` covering: how the client actually speaks (spoken and caption voice, recurring phrases), what they film and where, the balance of talking-head versus b-roll-with-overlay, posting themes, and anything that contradicts the onboarding documents (surface contradictions at the Stage 2 gate).

## Feeding the results forward

- Brand memory: real voice patterns, recurring phrases, natural content formats, visual grammar.
- **The client-only vocabulary list is MANDATORY.** While the transcripts and captions are open, write down the specialist terms the client uses WITH THE AGENCY (in the onboarding document, on a call) that appear NOWHERE in their own audience-facing content. Grep the transcripts and captions for each candidate; a zero count puts the term on the list. That list is banned from every hook, headline, static overlay, lead form intro and VSL opener for the whole build. Such a term may appear only where the asset explains it in the same breath, for example a Benefit concept whose job is answering "what am I buying". Record the list in the Brand memory next to the "How [name] actually talks" block. This is the third recurrence of the same failure (Xcelerate 2026-08-11 two registers, Max Potential 2026-08-26 HYROX, Oliver Bird 2026-09-07 force plates, where a term with zero occurrences across every transcribed reel had reached 9 of 35 posts, a headline, two video hooks and the lead form intro), so build the list mechanically rather than trusting judgement. The "words to use" list should prefer words the client demonstrably uses.
- A "How [name] actually talks" block is MANDATORY in the Brand memory and in the Brand Pack TONE OF VOICE, written from the transcripts rather than from the questionnaire's tone section. Cover: typical sentence length, their standard opener, tag questions, filler words, what they repeat for emphasis, and a handful of phrases quoted verbatim. Count the recurring words off the transcript rather than guessing at them. Every spoken line in the scripts and VSL is then written against that block and read back in their voice Tie each spoken beat to a real line of theirs, with the reel id noted in the build data, and where the client's speech habits clash with the house style (repeating a word three times, run-on sentences, a comic phrase), the client's habit wins on scripts and CRM messages, used about once per script so it doesn't turn into an impression (Feedback 2026-12-31, Bruce Cadogan: four spoken reels and a summary gave a smoothed-out voice Liam spotted at once). (Feedback 2026-08-11, Xcelerate Performance: the transcripts were taken but the scripts were written in a generic voice anyway, and Liam spotted the AI cadences immediately).
- Scripts and hooks: video hooks must sound like this person speaking, and scripts must be filmable in the environments seen in the reels. If the client never talks to camera, flag that before scripting a talking-head concept.
- Creative Plan: existing-post ads nominated by the user get their captions and transcripts pulled in this step so the plan can reference them accurately.
