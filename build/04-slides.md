# Slide Content — Agentic Campaign Orchestrator

Final on-slide content + speaker notes for all 6 slides. This is the spec for Step 5 (pptx generation).

---

## Design system (Zendesk-aligned)

| Token | Hex | Usage |
|---|---|---|
| **Kale** | `#03363D` | Primary — title bars, hero shapes behind big numbers, accent blocks |
| **Cream** | `#FAFAF7` | Slide background (warm off-white, never pure white) |
| **Ink** | `#11110D` | Body text, table headers |
| **Slate** | `#5D5D59` | Labels, captions, secondary text |
| **Lemon** | `#FFD424` | The single must-read element per slide (used sparingly) |
| **Salmon** | `#F79A8E` | Risk / trigger callouts only |
| **White** | `#FFFFFF` | Card backgrounds on cream |

**Type:** Inter (or system sans-serif fallback). Title 44pt Kale bold · Subtitle 20pt Slate · Body 16pt Ink · Captions 12pt Slate. Tabular nums for all numbers.

**Visual rules:**
- One hero visual per slide (diagram, chart, screenshot, or big-number tile)
- Phrase-length copy only — no sentences on slides
- Every word load-bearing — slide must communicate the idea without speaker notes
- Line-style icons in Kale (Lucide / Heroicons aesthetic — not filled, not multicolor)
- Generous whitespace; 80px margins; 24px gutter between elements

---

# Slide 1 — From creation tool to optimization ecosystem

**Title:** *From creation tool to optimization ecosystem*
**Subtitle:** *Marketforce's next bet.*
**Time:** 1.5 min

### On-slide content

- **Hero number** (rendered very large in Kale): `40–80 hrs`
  - Caption below: *per multi-channel campaign — manual cohorts, variants, A/B, budget shifts*
- **Pivot statement** (centered, prominent): *Marketforce is shifting from **authoring tool → autonomous operating layer**.*
- **Tagline** (bottom, in Lemon highlight on Kale bar): *Your next campaign is one prompt away.*

### Hero visual

Split panel:
- **Left half:** A line-style "before" illustration — a stylized stopwatch overlapping a fragmented dashboard (icons: Cohorts / Copy / A/B / Budget — each in a separate disconnected square). Mono Kale.
- **Right half:** "After" — a single arrow from "Objective" pill → "Campaign live" pill. Clean, single line.

### Supporting visual elements

- Three tiny competitor-style logo placeholders along the bottom border with the caption *"While competitors automate within a channel — we automate across them."* (Optional — only if there's room without crowding.)

### Speaker notes (~90 sec)

> *Marketers at our enterprise customers spend forty to eighty hours on every multi-channel campaign — building cohorts, writing variant copy, configuring A/B tests, then babysitting budget shifts across platforms. That's the problem we're solving.*
>
> *Marketforce has spent a decade as a best-in-class creation tool — the place marketers go to build campaigns. The strategic shift in front of us is to become the **autonomous operating layer** — the place where marketers state objectives and the platform runs them. The Agentic Campaign Orchestrator is the embodiment of that shift, not a feature on top of it.*
>
> *The bet: an agent that takes objectives, not tickets. And the reason this is possible now and wasn't two years ago is the convergence of agentic LLMs with the maturity of real-time channel performance APIs — Meta, Google, the email platforms, SMS gateways. That stack is finally good enough to close the loop.*
>
> *Tagline I'll come back to: type the goal, ship the campaign.*

### Section coverage check

✅ Product Strategy → strategic fit (creation → optimization)

---

# Slide 2 — Agentic Campaign Orchestrator

**Title:** *Agentic Campaign Orchestrator*
**Subtitle:** *Your next campaign is one prompt away.*
**Time:** 4 min (longest slide — includes prototype demo)

### On-slide content

- **Vision** (Kale callout box, top): *Move marketing from campaigns-as-projects to campaigns-as-objectives.*
- **Persona mini-table** (3 rows, clean, no borders):

  | | |
  |---|---|
  | **Growth Marketer** | Primary user *(designed around)* |
  | **Content Creator** | Highest-leverage daily user *(biggest time savings)* |
  | **CMO** | Economic buyer *(authorizes the autonomy)* |

- **Worked example pill** (Lemon highlight bar, bottom): *"Generate 500 enterprise demo requests from tech vertical — $20k budget."*

### Hero visual

**Lovable prototype screenshot** — populated state showing input objective + 5-step reasoning + campaign brief. File path: `prototype/screenshots/hero.png` *(user-provided after running Lovable prompt).*

If screenshot not ready by pptx generation: temporary placeholder rendering the same content as a wireframe in Kale outline style.

### Supporting visual elements

- Beneath the screenshot, a 5-step horizontal flow strip (icons + labels, mono Kale): *Scan → Cohorts → Variants → Channels → Budget*
- Small Slate caption: *"Reasoning visible. Decisions reversible. Brand fine-tuned."*

### Speaker notes (~4 min)

> *The vision in one line: move marketing from campaigns-as-projects to campaigns-as-objectives. Today a marketer files a campaign like a project — scope it, plan it, build it, launch it, monitor it. The Orchestrator inverts that: type the objective, the agent runs the project.*
>
> *On the screen here — the case study's own example. "Generate 500 enterprise demo requests from the tech vertical this quarter with a $20k budget." Watch what the agent produces in roughly 30 seconds of work...*
>
> *[Demo beat — walk through the screenshot, 60–90 sec]*
>
> *Five reasoning steps the agent shows you. It scans historical campaign archetypes — finds the closest BoFu demo-gen comparison and uses it as a baseline. It builds three cohorts — Hot Accounts, ICP look-alikes, Reactivation — with sizing rationale. It generates variants — twelve copy starters across email, LinkedIn, and paid search, with four flagged for brand or legal review. It picks channels — and it **rejects SMS** with a one-line reason, because SMS is the wrong moment in a B2B enterprise journey. Then it allocates the $20k across three channels with four live reallocation triggers — the conditions under which it will move budget mid-flight without asking.*
>
> *Three personas. The Growth Marketer is the primary user — every product tradeoff resolves in their favor because they own the outcome and the budget. The Content Creator is the highest-leverage daily user — they log the most platform hours and get the biggest per-hour time savings, because the agent owns the variant grunt work and finally gives them closed-loop feedback on which copy moved real budget. The CMO is the economic buyer — they don't operate the product, they authorize the autonomy.*
>
> *Reconciliation point: this is **autonomous on budget and channel, collaborative on brand — by design.** The agent is fine-tuned to the customer's brand voice, so brand review is fast by default. Speed and brand fidelity stop being a tradeoff.*

### Section coverage check

✅ Product Strategy → user (with persona prioritization) ✅ Vision and Roadmap → vision statement

---

# Slide 3 — Why incumbents can't match this

**Title:** *Why incumbents structurally can't match this*
**Subtitle:** *The wedge: channel-neutral budget authority, grounded in your first-party data.*
**Time:** 2.5 min

### On-slide content

**4-column comparison matrix** (the hero of the slide):

| | Standalone copy gen | Meta Advantage+ | Insider One / legacy clouds | **Marketforce** |
|---|:---:|:---:|:---:|:---:|
| Channel-neutral budget control | — | ✕ *(Meta-only)* | ◐ *(orchestration, not autonomous)* | **✓** |
| First-party grounded generation | — | ◐ *(Meta data only)* | ◐ *(modular, disconnected)* | **✓** |
| Closed-loop on business objective | — | ✕ *(channel KPI)* | ✕ *(channel KPI)* | **✓** |

- Marketforce column tinted with subtle Kale background; checkmarks rendered in Kale
- Other columns' ✕ marks in Slate (muted)

### Hero visual

The matrix above IS the hero — it occupies ~70% of the slide. Render with:
- Row labels in Kale bold
- Column headers in Slate, with the Marketforce column header in Kale on Lemon background
- Symbol legend hidden — symbols are self-evident

### Supporting visual elements

- Three small Kale-outlined icon callouts above the matrix, one per pillar — labels: *Channel-neutral · First-party grounded · Goal-optimized*
- Bottom Slate caption: *"Each ✕ is a structural lock-in, not a roadmap gap."*

### Speaker notes (~2.5 min)

> *I'll start with the wedge, then walk the comparison. Marketforce's defensible position: the only autonomous agent with channel-neutral budget authority, grounded in your first-party data and brand. Three pillars. Each one is structurally hard for an incumbent to copy — not because they haven't built it yet, but because their business model or architecture prevents it.*
>
> *Channel-neutral budget control. Meta Advantage+ does brilliant in-channel optimization — within Meta. It will literally never move your spend off Meta, because Meta's revenue depends on you not doing that. That's a business-model lock-in, not a feature gap. Same constraint on every walled-garden ad platform.*
>
> *First-party grounded generation. Standalone copy generators — Jasper, Copy.ai, Writer — have no audience data, no performance data, no brand context. They produce generic copy. Legacy clouds — Adobe, Salesforce Marketing Cloud — have all that data, but in disconnected modules with hand-offs between products. Neither closes the loop. Marketforce holds the data and the agent in one place.*
>
> *Closed-loop on business objective. Every competitor optimizes a channel KPI — CTR, CPL, open rate. They can't optimize "500 enterprise demos at $40 CPD" because the objective spans channels and budgets they don't control. We can.*
>
> *Insider One is the closest comparable — they're cross-channel, they're AI-driven. Our differentiator versus them is autonomous budget authority and the agent-owned closed loop. They orchestrate; we operate.*

### Section coverage check

✅ Competitive Landscape → benchmark + UVP + defensible differentiators

---

# Slide 4 — The economic case

**Title:** *The economic case*
**Subtitle:** *Hypotheses — to validate in MVP, not promises.*
**Time:** 2.5 min

### On-slide content

**Four big-number tiles** arranged 2×2 (or 4-across if room):

| | |
|---|---|
| **20–40×** | **+15–25%** |
| Marketer throughput | ROAS lift |
| | |
| **−5 to −10 pp** | **+7–12%** |
| Enterprise churn (adopting accounts) | ARR expansion (Year 1) |

Each tile:
- Big number in Kale (~64pt)
- Label in Ink below
- Tiny mono-Kale icon in top-right (stopwatch · trending-up · trending-down · dollar-sign)

### Hero visual

The 2×2 tile grid IS the hero. Surround with cream whitespace.

### Supporting visual elements

- Bottom strip (Slate, small): *"Throughput from compressing 40–80 hr setup to <2 hr review · ROAS from real-time cross-channel reallocation + variant volume · Retention from first-party data + brand fine-tunes · Revenue from premium SKU at ~30–50% of base ACV"*
- One inline disclaimer in Slate italic above the strip: *"All four numbers are hypotheses to be validated in MVP."*

### Speaker notes (~2.5 min)

> *Four hypotheses. Two on operating leverage, two on revenue.*
>
> *Throughput, twenty to forty times. The math: today's 40–80 hour campaign setup compresses to under 2 hours of human review. Same campaign volume with one marketer instead of four. This is the most defensible number — it's a math problem, not a forecast.*
>
> *ROAS lift, fifteen to twenty-five percent. Two drivers. Ten to fifteen percent from real-time cross-channel reallocation — and the floor here is grounded in Meta Advantage+'s published in-channel auto-optimization studies; cross-channel should be additive. Plus five to ten percent from variant volume enabling better creative discovery — more shots on goal find better creative.*
>
> *Enterprise churn, minus five to ten points annual for adopting accounts. First-party data and brand fine-tunes create real switching costs — once the agent is tuned to your brand and learning from your performance, leaving means losing that.*
>
> *ARR expansion, seven to twelve percent in Year 1. The pricing model assumes Orchestrator ships as a premium SKU at roughly thirty to fifty percent of base ACV, attached by about a quarter of enterprise accounts in the first year. That's a business case earning its own line item, not bundled-in dilution.*
>
> *Again — these are hypotheses. The MVP validates them. The reason I'm willing to put numbers on the slide is that the ROAS floor has external precedent.*

### Section coverage check

✅ Benefit and Revenue → user value + business impact + hypothesis with specific examples (ROAS, LTV-adjacent retention, churn, revenue)

---

# Slide 5 — The 12-month trust progression

**Title:** *The 12-month trust progression*
**Subtitle:** *Each stage de-risks the next.*
**Time:** 4 min (densest slide)

### On-slide content

**4-stage horizontal timeline** (hero):

```
   M0 ────────── M1 ────────── M2 ────────── M3
 Mo 1–3        Mo 4–6        Mo 7–9        Mo 10–12
─────────    ───────────   ─────────────  ─────────────
Objective    Email          Cross-channel  Brand-grounded
→ Brief      autonomous     reallocation   gen at scale
─────────    ───────────   ─────────────  ─────────────
LLM + RAG    A/B + auto-    Live perf      LLM fine-
on history   eval           APIs           tuning
```

Each stage rendered as a card with:
- Stage label in Kale (bold)
- Month range in Slate
- One-line capability description in Ink
- Tech dependency in Slate caption

Stages connected by a horizontal line (kale, with chevron arrows between cards).

**Risk register** (right-side block or bottom strip — 3 Salmon-tinted cards):

| Risk | Mitigation |
|---|---|
| Brand safety / hallucination | Human-in-loop M0+M1 → automated eval M2+M3 |
| Ad-account compliance | Legal + platform reviews before M2 launch |
| GDPR / CCPA | Data residency + segment-level consent in M0 architecture |

**Cross-functional ownership strip** (bottom, single line in Slate):
*Eng + DS = agent & eval · Design = explain-and-override UX · PMM = trust-curve narrative*

### Hero visual

The 4-stage timeline IS the hero. Risk register is the supporting visual.

### Speaker notes (~4 min)

> *Twelve-month roadmap. Four stages. The principle: each stage earns the right to the next. Trust is not declared, it's accumulated.*
>
> *M0, months one through three: Objective-to-Brief. The agent produces the structured campaign brief — the thing you saw on slide two — but the human runs the campaign. Zero production risk. What this proves: the agent's reasoning is actually good. Tech dependency: an LLM with retrieval over the customer's historical campaign data.*
>
> *M1, months four through six: Email autonomous. The agent deploys to email — and only email — and reallocates within-channel based on live performance. **Email is the load-bearing choice here.** Why email: Marketforce owns the delivery infrastructure, brand-safety blast radius is contained, the learning loop is fast. What this proves: the agent actually beats a human-run baseline. Tech: A/B infrastructure plus the automated eval harness.*
>
> *M2, months seven through nine: cross-channel reallocation. Now add paid social and SMS. The agent moves budget across channels live. What this proves: the channel-neutral wedge actually works. Tech dependencies are external — live performance APIs from Meta, Google, SMS gateways — and that's where the ad-account compliance work gates the launch.*
>
> *M3, months ten through twelve: brand-grounded generation at scale. We fine-tune on the customer's brand voice and asset library — and that lets us reduce variant-level human review without losing brand control. What this proves: the first-party-data pillar of the wedge. Tech: the LLM fine-tuning pipeline plus a brand-safety eval harness running continuously.*
>
> *Three top risks — brand safety, ad-account compliance, data privacy. Each mitigation maps to a stage gate. Brand safety is handled by keeping a human in the loop through M1, then graduating to automated eval at M2. Ad-account compliance is a legal-and-partner review per channel before M2 launch. GDPR and CCPA are architected into M0, not retrofitted later.*
>
> *Cross-functional: Engineering and Data Science co-own the agent and the eval harness. Design owns the explain-and-override UX — the surface where users see the agent's reasoning and reverse a decision. Product Marketing owns the trust-curve narrative externally, which is critical because the adoption curve is the leading indicator of the entire bet.*

### Section coverage check

✅ Vision and Roadmap → roadmap with milestones, tech dependencies (LLM fine-tuning called out), learning goals
✅ Execution Strategy → cross-functional + risks + mitigations

---

# Slide 6 — Adoption + the trust curve

**Title:** *Adoption + the trust curve*
**Subtitle:** *The single KPI that proves the autonomous bet.*
**Time:** 2.5 min

### On-slide content

**Trust curve line chart** (hero):
- X-axis: time (M0 launch → +24 months)
- Y-axis: **% of campaigns running autonomously**
- Line starts at 0% at M0 launch, climbs gradually
- Stage thresholds marked vertically: M0, M1, M2, M3
- Target band shaded in Kale: 60–80% autonomous by month 24
- Single Lemon-highlighted data point on the curve labeled *"the bet"*

**KPI breakdown** (right side or below chart — 3 mini-tiles):

| Persona | Metric |
|---|---|
| **Growth Marketer** *(primary)* | Activation · Weekly active orchestrations · Retention |
| **Content Creator** *(guardrail)* | Creator NPS · Brand-violation rate |
| **CMO** *(buyer)* | ROAS lift vs control · Budget-shift latency · % autonomous |

**Trust strategy strip** (bottom — 4 phrase-length icon-led items in Kale):

- Tunable safety rails *(spend caps · approval gates · autonomy tiers)*
- Explain & override *(reasoning shown for every decision)*
- Co-pilot mode for first 90 days *(autonomy unlocks tier-by-tier)*
- Quarterly "agent performance review" *(CMO-tailored report)*

### Hero visual

The trust curve chart IS the hero. Render in Kale line on cream, with Lemon callout dot at the "60% autonomous, month 18" milestone.

### Speaker notes (~2.5 min)

> *Adoption KPIs. The metrics map to personas, and there's one headline KPI above all.*
>
> *Growth Marketer is the primary adoption funnel: activation, weekly active orchestrations, retention. Standard product-led growth instrumentation.*
>
> *Content Creator metrics are guardrails, not co-equal KPIs. Creator NPS and brand-violation rate need to stay flat or improve — if either degrades, the agent is losing the secondary user's trust, and we'd see that early.*
>
> *CMO-facing metrics include ROAS lift versus control and budget-shift latency. But the headline KPI — the one I'd put above the fold — is **percent of campaigns running autonomously over time.** This is the trust curve. It is the leading indicator that the entire autonomous bet is working. If this curve climbs, we win. If it stalls at 20% — customers stay in co-pilot mode and never trust the agent with full autonomy — we have product debt to pay down.*
>
> *Four levers to lower the trust barrier. Tunable safety rails — spend caps, approval gates, autonomy tier toggles, all per-campaign. Explain-and-override — the agent shows reasoning for every budget shift and creative decision; users can reverse anything. Co-pilot mode for the first 90 days per customer, with autonomy unlocking tier-by-tier as the customer earns trust in the system. And a quarterly agent performance review report, written for the CMO, summarizing what the agent did, what it caught, what it saved.*
>
> *Closing line: type the goal, ship the campaign. The real case study is whether marketers actually let us.*

### Section coverage check

✅ Adoption KPIs → metrics + leading indicators + trust-barrier strategy

---

## Coverage audit (all 6 brief sections covered)

| Brief section | Slide(s) | Status |
|---|---|---|
| 1. Product Strategy | 1 (strategic fit) + 2 (user) | ✅ |
| 2. Competitive Landscape | 3 | ✅ |
| 3. Benefit and Revenue | 4 | ✅ |
| 4. Vision and Roadmap | 2 (vision) + 5 (roadmap) | ✅ |
| 5. Execution Strategy | 5 (cross-functional + risks) | ✅ |
| 6. Adoption KPIs | 6 | ✅ |

**Total recording time:** 17 min — fits 15–20 window with 2–3 min buffer for Q&A / transitions.

**Slide count:** 6 — at the cap, used deliberately.
