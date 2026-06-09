# Remaining Work — Punch List

Working doc. Check items off as you go. Designed so you can pick up where you left off after any pause.

> **Deadline:** 48 hours from receipt of the case-study brief. Brief was opened ~2026-06-06 18:00 local — submission window closes ~2026-06-08 18:00 local. (Update this line if your start time was different.)

---

## 🔥 Do these two first — they block everything else

- [ ] **Run the Lovable prompt.** Open `prototype/lovable-prompt.md`, paste the prompt into [lovable.dev](https://lovable.dev), iterate 1–2 times until it looks clean. Screenshot the populated state. Save as `prototype/screenshots/hero.png`.
- [ ] **Rerun the deck generator.** From the project root: `python3 05-generate-deck.py`. Slide 2 will swap the wireframe placeholder for the real screenshot.

*Why first:* the deck isn't visually final without the screenshot — and everything downstream (dry run, recording, submission) assumes a final deck.

---

## ✅ Must-do — can't submit without these

| # | Task | Reference | Est. time | Done |
|---|---|---|---|---|
| 1 | Visually review all 6 slides — text not clipped, tables clean, trust curve renders | `Marketforce-ACO-Deck.pptx` | ~10 min | ☐ |
| 2 | If any slide needs change → tell Claude which slide, get edit, regenerate | `05-generate-deck.py` | varies | ☐ |
| 3 | Read script end-to-end **in your own voice** — flag phrasing or facts that don't fit | `06-speaker-script.md` | ~20 min | ☐ |
| 4 | Send flagged items to Claude for revision | — | varies | ☐ |
| 5 | **Pass 1 timing dry-run** — full delivery, no recording, stopwatch on 2nd device | `07-recording-prep.md` §5 | ~20 min | ☐ |
| 6 | Adjust pacing (not content) for any section 20+ sec over/under target | — | — | ☐ |
| 7 | Set up recording environment — mic, lighting, do-not-disturb, files open | `07-recording-prep.md` §1–4 | ~10 min | ☐ |
| 8 | Verify Lovable URL loads in <3 sec; open fallback brief in 2nd tab | `prototype/example_outputs/canonical-brief.md` | ~5 min | ☐ |
| 9 | **Pass 2 — final recording** (consider 2 takes, pick the better one) | — | ~25 min | ☐ |
| 10 | Trim leading/trailing silence; verify audio levels even, no clipping | — | ~10 min | ☐ |
| 11 | Rename video: `Marketforce-ACO-[YourName].mp4` | — | 1 min | ☐ |
| 12 | Test video playback on a *different* machine | — | ~5 min | ☐ |
| 13 | Submit deck + video within the 48-hour window | — | 5 min | ☐ |
| 14 | (Recommended) 3–4 sentence cover note in submission email | — | ~5 min | ☐ |

### Same items, grouped by phase (for working through one phase at a time)

**Deck finalization**
- [ ] Open `Marketforce-ACO-Deck.pptx` and **visually review all 6 slides** — verify text isn't clipped, tables read clean, the trust curve renders properly on Slide 6
- [ ] If any slide needs a wording or layout change → tell Claude which slide, get the script edited, regenerate the deck

**Script review**
- [ ] Read `06-speaker-script.md` end-to-end **in your own voice**
- [ ] Flag any phrasing that doesn't sound like you
- [ ] Flag any factual angle you'd take differently
- [ ] Send flagged items to Claude for revision before recording

**Dry run**
- [ ] **Pass 1 timing dry-run** per `07-recording-prep.md` §5. Full delivery, no recording, stopwatch on a second device.
- [ ] Note any section that ran 20+ seconds over or under target — adjust *pacing*, not content

**Recording**
- [ ] Set up environment per `07-recording-prep.md` §1–4 (audio is the #1 lever)
- [ ] Verify the Lovable URL loads in <3 sec from a separate browser tab
- [ ] Open the fallback file (`prototype/example_outputs/canonical-brief.md`) in case Lovable fails on tape
- [ ] **Pass 2 — final recording** (consider taking 2 takes; pick the better one)
- [ ] Trim leading/trailing silence
- [ ] Verify audio levels are even throughout — no clipping, no fade-out

**Submission**
- [ ] Rename video: `Marketforce-ACO-[YourName].mp4`
- [ ] Test playback on a *different* machine
- [ ] Submit deck + video within the 48-hour window
- [ ] (Recommended) Include a 3–4 sentence cover note in the submission email — what was delivered, your approach, where the prototype/process notes live

---

## ⭐ Should-do — real quality wins

- [ ] **Test `prototype/generate_brief.py` actually runs** — set `ANTHROPIC_API_KEY`, run `python3 prototype/generate_brief.py "your test objective"`. If output looks good, mention in the recording: *"the working version is a Python script — generates a brief like this for any objective."* Strong "I really built it" signal.
- [ ] **Generate a 2nd sample brief** with a different objective (e.g., *"Reduce churn 10% in SMB tier with $50k retention budget"*) — backup demo asset if Lovable fails mid-recording
- [ ] **Get someone to watch the recording before submission** — fresh eyes catch what you'll miss (audio glitches, weird pacing, a slide that hangs)
- [ ] **Practice the Q&A pre-empts out loud once** — they're scripted to be *delivered*, not read silently

---

## 💎 Nice-to-do — polish if time permits

- [ ] **Print-ready PDF** alongside .pptx — some reviewers prefer PDF
- [ ] **Verify speaker notes show in presenter mode** when you start PowerPoint
- [ ] **Iterate the Lovable mock 1–2 times** using the suggested follow-up prompts at the bottom of `prototype/lovable-prompt.md`
- [ ] **Take 2 real recordings** (not just 1+backup) and pick the better one — cheap insurance

---

## Where to come back if you pause

The workspace is self-documenting — every artifact has a numbered name corresponding to a step:

```
01-positioning.md          Step 1 — strategic decisions (locked)
02-narrative-arc.md        Step 2 — slide structure (locked)
03-prototype-notes.md      Step 3 — process narrative for the "tools" beat
04-slides.md               Step 4 — slide content spec
05-generate-deck.py        Step 5 — pptx generator (rerun to refresh deck)
06-speaker-script.md       Step 6 — 18:30 storytelling script + Q&A pre-empts
07-recording-prep.md       Step 7 — operational checklist for record day
08-remaining-work.md       (this file) — what's left
Marketforce-ACO-Deck.pptx  THE DELIVERABLE
prototype/
  generate_brief.py            Working agent (Python + Anthropic API)
  example_outputs/             Sample outputs for slides + demo backup
  lovable-prompt.md            Paste-ready prompt for the UI mock
```

**Iteration loop:** open Claude → say which file/slide/line you want changed → it edits → rerun the relevant script if needed. No file is precious; everything regenerates from these source-of-truth markdowns.
