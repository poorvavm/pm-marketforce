# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The full brief is in `Senior Product Manager Case Study .md` (and the matching PDF). Read it before doing any work — everything below is sourced from it.

## Commands

**Generate the deck** (run from project root):
```bash
pip install python-pptx lxml
python3 working-docs/05-generate-deck.py
```

**Run the brief generator** (proof-of-concept agent):
```bash
pip install anthropic
export ANTHROPIC_API_KEY=...
python3 working-docs/generate_brief.py "Generate 500 enterprise demo requests from tech vertical, $20k budget"
# Pipe to file for a reusable demo asset:
python3 working-docs/generate_brief.py "..." > working-docs/example_outputs/my-run.md
```

## Repository Layout

```
Marketforce-ACO-Deck.pptx                          Submission deck
Marketforce-presentation-demo-recording-PoorvaM.mp4 Submission recording
Notebookllm-Demo-Agentic_Orchestrator-PoorvaM.mp4   NotebookLM research video
Senior Product Manager Case Study .md / .pdf        Original brief
README.md                                           Submission overview

working-docs/                                       Preparation pipeline
  01-positioning.md       Strategic decisions — LOCKED
  02-narrative-arc.md     Slide structure + time budget — LOCKED
  03-prototype-notes.md   Process narrative for the "AI tools" recording beat
  04-slides.md            On-slide content spec → input to the pptx generator
  05-generate-deck.py     Reads 04-slides.md spec; emits Marketforce-ACO-Deck.pptx
  06-speaker-script.md    18:30 storytelling script + Q&A pre-empts
  07-recording-prep.md    Record-day operational checklist
  08-remaining-work.md    Punch list
  10-market-benchmarks.md Market benchmark data
  generate_brief.py       Python + Anthropic SDK; one objective → structured brief
  lovable-prompt.md       Paste-ready prompt for the Lovable UI mockup
  example_outputs/        Sample briefs — fallback demo asset
```

**Iteration loop:** edit the relevant markdown in `working-docs/` → rerun `05-generate-deck.py` → review `Marketforce-ACO-Deck.pptx`.

`01-positioning.md` and `02-narrative-arc.md` are locked — changes cascade into all downstream artifacts. Prefer editing `04-slides.md` and `06-speaker-script.md` for content revisions.

## The role and the product

You are the **Senior Product Manager at Marketforce**, a B2B marketing automation and customer engagement platform used by mid-market and enterprise brands to orchestrate email, SMS, paid media, and web personalization. The pain point named in the brief: marketers spend dozens of hours manually segmenting audiences, writing copy variants, setting up A/B testing logic, and adjusting budgets across platforms to avoid ad-spend waste.

The product under evaluation is the **"Agentic Campaign Orchestrator"** — an end-to-end autonomous marketing assistant. Given a high-level business objective (the brief's example: *"Generate 500 new enterprise demo requests from our tech vertical this quarter using a $20k budget"*), it scans historical asset performance → generates brand-compliant copy and design variants → synthesizes target audience cohorts → deploys cross-channel campaigns → dynamically shifts budgets in real time via live performance APIs.

## The six required sections

The response must address all six. Each has specific prompts in the brief — re-read them before drafting any section.

1. **Product Strategy** — fit within Marketforce's shift from *creation tool* to *optimization ecosystem*; pick a primary target user from **Growth Marketers, Content Creators, or CMOs** and name the specific problems the Orchestrator solves for them.
2. **Competitive Landscape** — benchmark against **standalone copy generators**, **Meta Advantage+**, **Insider One**, and **legacy enterprise clouds**; state UVP and defensible differentiators for Marketforce's native solution.
3. **Benefit and Revenue Improvements** — user value + business revenue/retention impact; ground hypotheses in examples the brief names: **ROAS improvement, subscriber lifetime value expansion, churn reduction**.
4. **Product Vision and Roadmap** — a vision statement plus a 12-month roadmap with milestones, technical dependencies (the brief explicitly calls out **LLM fine-tuning**), and learning goals.
5. **Execution Strategy** — cross-functional work with **engineering, design, data science, product marketing**; address the risks the brief names — **brand safety / hallucinations in public-facing copy, ad account compliance, data privacy (GDPR/CCPA)** — and mitigations.
6. **Adoption KPIs** — metrics and leading indicators for success, adoption, continuous improvement; how to lower the **"trust barrier"** so marketing teams hand over budget control to an autonomous agent.

## Submission constraints (from the brief)

- **4–6 slides, hard ceiling.** When asked to expand a section, prefer denser slides or speaker notes over adding slides.
- **Recording of the presentation: 15–20 minutes.**
- **Due within 48 hours** of receiving the brief.
- **Structure logically; use frameworks, specific examples, and practical considerations.**
- **Use AI tools (Lovable, Replit, Claude, or Cursor) to build prototypes**, and **describe how the tools helped** in the process.
