# Lovable prompt — Agentic Campaign Orchestrator UI

## How to use this file

1. Open [lovable.dev](https://lovable.dev) and create a new project
2. Paste the **PROMPT TO PASTE INTO LOVABLE** section below as the initial prompt
3. Iterate with 1–2 follow-up prompts (suggested follow-ups at the bottom)
4. Take screenshots — one per persona tab: Growth Marketer (populated), Content Creator (variants flagged), Legal (review queue), CMO (authorization screen)
5. Drop the Growth Marketer screenshot into Slide 2; use the tab click-through during the recording demo

The prompt is intentionally **detailed** so the first generation is screenshot-quality. Lovable handles dense specs better than vague briefs.

---

## PROMPT TO PASTE INTO LOVABLE

```
Build a single-page web app for a B2B marketing platform feature called the "Agentic Campaign Orchestrator" — an autonomous AI agent that takes a marketing objective and produces a structured campaign brief.

VISUAL STYLE
- Modern B2B SaaS aesthetic: clean, confident, premium (think Linear, Vercel, Notion, Stripe dashboard)
- Primary brand color: deep indigo (#4F46E5) with a subtle violet accent (#7C3AED)
- Background: soft off-white (#FAFAFA), cards on pure white with subtle shadows
- Typography: Inter or similar geometric sans-serif. Tabular nums for numbers.
- Generous whitespace; no clutter

LAYOUT (single page, no routing)

TOP BAR (sticky, 64px tall):
- Left: bold wordmark "Marketforce" in indigo, with a small pill badge reading "Agentic Campaign Orchestrator" in violet
- Right: a small "Autonomy: Co-pilot mode" toggle pill

PERSONA TAB BAR (below top bar, sticky, 48px tall, full width, light gray background):
- Four tabs, horizontally arranged:
  • "Growth Marketer" with sub-label "Campaign Lead"
  • "Content Creator" with sub-label "Brand Voice"
  • "Legal" with sub-label "Approver"
  • "CMO" with sub-label "Economic Buyer"
- Active tab: indigo bottom border (3px) + indigo text, bold. Inactive: muted gray.
- Default active tab on load: "Growth Marketer"
- Clicking each tab switches the main content area to that persona's view. All four views should be fully built.

---

TAB 1 — GROWTH MARKETER VIEW

MAIN AREA (two-column layout, 30% left / 70% right, ~24px gap, max-width 1400px centered):

LEFT COLUMN — "Objective" card:
- Card title: "Your campaign objective"
- Large textarea (8 rows) with placeholder: "Generate 500 enterprise demo requests from tech vertical this quarter using a $20k budget"
- Below textarea: a small "Autonomy settings" sub-panel with three toggles:
  • "Auto-deploy approved campaigns" (off)
  • "Live budget reallocation" (on)
  • "Auto-generate copy variants" (on)
- Fine-print line: "Brand guardrails: ON (fine-tuned to your brand)"
- Primary button: "Generate brief →" full-width, indigo background

RIGHT COLUMN — two stacked cards:

CARD 1 — "Agent reasoning":
- Card title: "Agent reasoning" with a small pulsing indigo dot
- 5 numbered reasoning steps as a vertical list connected by a thin indigo vertical line:
  1. "Scan history" — "Closest archetype: Q3 BoFu demo-gen (612 demos at $57 CPD). Implies bias to warm cohorts."
  2. "Build cohorts" — "3 segments identified: Hot Accounts (~18k), ICP look-alikes (~10k), Reactivation (~6k)."
  3. "Generate variants" — "12 copy starters across email, LinkedIn, paid search. 4 flagged for brand or legal review."
  4. "Channel split" — "Email + LinkedIn + Google paid search. SMS rejected (wrong moment in B2B journey)."
  5. "Allocate budget" — "$10k LinkedIn / $7k Google / $2k email / $1k reserve. 4 live reallocation triggers set."

CARD 2 — "Campaign brief":
- Card title: "Campaign brief" with a small "Ready for review" green pill
- Sub-header: "Target: $40 cost per demo · 90-day quarter · Q1 launch"
- Three sub-sections:

  (a) "Target audiences" — clean table:
    | Segment | Est. size | Strategy |
    | Hot Account Engagement | ~18k individuals | Email + LinkedIn — anchor for CPD efficiency |
    | ICP-Match Look-alikes | ~10k accounts | LinkedIn paid social — net-new pipeline |
    | Reactivation | ~6k contacts | Email-only, low-touch |

  (b) "Channel allocation" — clean table with horizontal bar showing budget share:
    | Channel | Budget | KPI |
    | LinkedIn paid social | $10,000 (50%) | Cost per demo booked |
    | Google paid search | $7,000 (35%) | Cost per demo booked |
    | Email | $2,000 (10%) | Open → CTR → demo rate |
    | Reserve | $1,000 (5%) | Held for week-4 reallocation |

  (c) "Live reallocation triggers" — 3 yellow-tinted callout cards in a row with a warning icon:
    • "LinkedIn CPL > $400 by day 14 → shift 30% to Google"
    • "Email open rate < 15% by day 7 → pause, flag for creator review"
    • "Demo show rate < 60% → shift budget to Reactivation cohort"

- Bottom buttons: "Adjust brief" (secondary) + "Approve & launch →" (primary indigo)

---

TAB 2 — CONTENT CREATOR VIEW

MAIN AREA (single-column, max-width 900px centered):

HEADER CARD:
- Title: "Variant Review Queue"
- Sub-label: "12 variants generated · 4 flagged for review · Est. time: 15 min"
- Small stat row: "97% less time writing variants  ·  Avg. approval: 1 round (down from 4–5)"

VARIANT LIST — 4 cards stacked vertically. Each card has:
- Top row: channel badge (e.g. "LinkedIn" in blue pill, "Email" in gray pill) + flag reason badge ("Brand tone" in yellow, "Legal claim" in red, "Competitive ref" in orange)
- Copy text block (the actual ad copy or subject line), styled like a real message preview
- Below copy: one-line "Agent note" in muted italic (why it was flagged)
- Bottom row: three action buttons — "Approve as-is" (green outline) · "Edit" (gray outline) · "Reject" (red outline)

The 4 flagged variants are:
  1. Channel: LinkedIn · Flag: Brand tone
     Copy: "Tired of campaign ops eating your week? Marketforce runs it for you."
     Agent note: "Informal tone — may conflict with enterprise brand voice guidelines."

  2. Channel: Email · Flag: Legal claim
     Copy: "Guaranteed 2× more demos from the same budget."
     Agent note: "Performance guarantee language requires legal sign-off before deployment."

  3. Channel: Google Search · Flag: Competitive ref
     Copy: "Better than Meta Advantage+. Cross-channel, not just Meta."
     Agent note: "Direct competitor mention — requires legal and brand approval."

  4. Channel: LinkedIn · Flag: Brand tone
     Copy: "Your campaigns are running you. Time to flip that."
     Agent note: "Colloquial phrasing — check against brand voice guidelines."

BOTTOM BAR (sticky):
- Left: "4 items need review · 0 approved"
- Right: "Submit approved variants →" (indigo, disabled until at least 1 is approved)

---

TAB 3 — LEGAL VIEW

MAIN AREA (single-column, max-width 800px centered):

HEADER CARD:
- Title: "Approval Request — Q1 Demo Campaign"
- Sub-label: "Submitted by Growth Marketer · Est. review time: 5 min"
- Small indigo banner at top: "Approvers see this summary — not the full campaign brief"

REVIEW QUEUE — 4 items as a clean numbered list. Each item:
- Bold item title
- One-line risk reason in muted gray
- Status badge on the right: "Pending review" (gray pill)

The 4 items:
  1. "Performance guarantee copy — 'Guaranteed 2× demos'"
     Risk: Makes a measurable performance claim; requires legal sign-off.
  2. "Competitor reference — 'Better than Meta Advantage+'"
     Risk: Direct competitive naming; trademark and comparative advertising review needed.
  3. "LinkedIn audience targeting — VP-level seniority filter"
     Risk: Seniority-based targeting may conflict with EEOC guidelines in some regions.
  4. "Reactivation email cohort — lapsed contacts list"
     Risk: Confirm GDPR re-consent status for contacts inactive > 12 months.

COMPLIANCE CHECK CARD (below queue):
- Title: "Automated compliance pre-check"
- Status: green checkmark — "GDPR consent flags: 0 · CCPA opt-outs excluded · Ad platform policy: Passed"

BOTTOM BAR (sticky):
- Left: "4 items pending · 0 approved"
- Right: two buttons — "Request revisions" (gray outline) + "Approve all & sign off →" (indigo)

---

TAB 4 — CMO VIEW

MAIN AREA (single-column, max-width 600px centered — deliberately narrow, mobile-screen feel):

AUTHORIZATION CARD (full-width, white, generous padding, prominent):
- Small muted label at top: "AUTHORIZATION REQUEST"
- Large bold heading: "$20,000 Campaign Deployment"
- Sub-label: "Q1 · Tech vertical · 90-day window"

STATS ROW (3 figures, large and prominent):
- "480–520" with label "Projected demos"
- "~$40" with label "Cost per demo"
- "24 hrs" with label "Time to launch"

DETAIL LIST (clean, left-label / right-value rows with a divider line between each):
- Objective: Generate 500 enterprise demo requests
- Budget: $20,000 total ad spend
- Channels: LinkedIn · Google Search · Email
- Human review: Legal approved · Brand approved
- Agent autonomy: Co-pilot mode (reallocation proposals surface for your review)
- Projected return: +$24,000 equivalent value at 15% ROAS lift

AUTHORIZATION BUTTON — large, full-width, indigo, prominent:
"Authorize $20k Deployment →"

Below button: small muted text — "You will receive a weekly performance summary. Budget shifts above $2,000 require re-authorization."

SECONDARY OPTION — text link below button:
"Request changes before authorizing"

---

INTERACTIVITY
- Tab switching: clicking each tab replaces the main content area with that persona's view. No page reload.
- "Generate brief →" (Growth Marketer): show a 1-second thinking state then reveal the right column. Right column appears populated on page load so the page is demo-ready as a screenshot.
- Autonomy toggles: functional switch state on click.
- Variant action buttons (Content Creator): clicking "Approve as-is" on a card marks it approved (green checkmark badge replaces buttons, counter in bottom bar updates).
- All other buttons are cosmetic.

DETAILS THAT MATTER
- Use real, specific numbers throughout — no lorem ipsum or placeholder text
- Tables: alternating row tint, padded cells, right-aligned numbers
- Trigger callout cards: yellow tint with a ⚠ warning icon — they should look like live monitoring alerts
- Variant cards: copy text should look like real ad creative, not a description of ad creative
- CMO view: deliberately clean and minimal — one decision, no campaign mechanics visible
- No "Powered by Lovable" or template footers
```

---

## Suggested follow-up prompts (after first generation)

If the first output needs tightening:

1. **"Make the persona tab bar more prominent — increase height to 56px, add the role sub-label in smaller muted text under each tab name, and make the active tab feel clearly selected with a stronger indigo underline."**
2. **"On the Content Creator tab, when I click 'Approve as-is' on a variant card, animate the buttons out and replace with a green 'Approved ✓' badge. Update the bottom bar counter in real time."**
3. **"On the CMO tab, make the three stats (480–520 demos, ~$40 CPD, 24 hrs) larger and more prominent — treat them like a dashboard headline metric, not a detail row."**
4. **"Make the autonomy settings toggles in the left column look like a control panel — add a subtle 'Trust level: Stage 1 of 4' progress bar above them, with stages labeled M0 / M1 / M2 / M3."** *(ties to the trust-progression roadmap on Slide 5)*

## Screenshots to capture

Capture one screenshot per persona tab — these map directly to the four user cards on Slide 2:

| Tab | What to show | Used for |
|---|---|---|
| Growth Marketer | Populated state — reasoning + brief visible | Slide 2 hero screenshot |
| Content Creator | Variant queue with 1–2 items approved (green badge) | Recording demo beat |
| Legal | Full review queue, all items pending | Recording demo beat |
| CMO | Authorization card, big stats visible | Recording closing beat |

For the recording, the click-through sequence is: Growth Marketer → show agent reasoning → Content Creator → approve a variant → Legal → show the 5-min queue → CMO → hit Authorize.

## What to do if Lovable produces something off-brand

- If the output is too "AI demo"-feeling (purple gradients, futuristic vibe): say *"Make it look like Stripe dashboard or Linear — restrained, premium B2B, not consumer-AI flashy."*
- If the tables are visually weak: say *"Replace the tables with cleaner cards-style layouts, but keep the same data."*
- If the tab bar looks like a browser tab bar: say *"Style the persona tabs like a segmented nav bar — pill-style active state with indigo fill, not browser-style tabs."*
- If the CMO view has too much detail: say *"CMO tab should feel like a mobile authorization screen — remove any campaign mechanics, keep only the three headline numbers and the Authorize button."*
