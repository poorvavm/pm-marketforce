# Narrative Arc — 6-slide spec

Per-slide scaffolding for the deck. Each slide entry is the spec for Step 4 (slide drafting): title, time budget, brief-section coverage, key visual, on-slide bullets, speaker-notes outline, and any tradeoff notes.

---

## Story spine

> **Problem → Product → Moat → Money → Plan → Proof**

The brief lists six sections in a worksheet order. The deck delivers them in a narrative order so the recording flows as a story, not a checklist.

## Section-to-slide coverage map

| Brief section | Slide(s) |
|---|---|
| 1. Product Strategy | Slide 1 (strategic fit) + Slide 2 (user) |
| 2. Competitive Landscape | Slide 3 |
| 3. Benefit and Revenue | Slide 4 |
| 4. Vision and Roadmap | Slide 2 (vision statement) + Slide 5 (roadmap) |
| 5. Execution Strategy | Slide 5 (cross-functional + risks) |
| 6. Adoption KPIs | Slide 6 |

## Time budget (target: 15–20 min)

| Slide | Time | Why this allocation |
|---|---|---|
| 1. The shift & the bet | 1.5 min | Hook + framing only; don't dwell |
| 2. The product | 4.0 min | Includes prototype demo |
| 3. Why we win | 2.5 min | 3-pillar walk + competitor comparison |
| 4. The economic case | 2.5 min | Four hypotheses, defend the floor |
| 5. How we ship it | 4.0 min | Densest: roadmap + cross-functional + risks |
| 6. How we know it worked | 2.5 min | KPIs + trust strategy + close |
| **Total** | **17.0 min** | Sits comfortably in 15–20 window |

---

# Slide 1 — The shift & the bet

**Title:** *From creation tool to optimization ecosystem*
**Tagline (subtitle):** The hours-per-campaign problem is now the agent's problem.
**Time:** 1.5 min
**Brief coverage:** Product Strategy → strategic fit
**Defers to later slides:** primary user (Slide 2), product mechanics (Slide 2), wedge (Slide 3)

### Key visual
Simple before/after panel — left side: timeline showing 40–80 hours of human work across cohorts, copy, A/B, budget shifts. Right side: same outcome reached in <2 hours of review.

### On-slide bullets (4)
1. Marketers spend **40–80 hours per multi-channel campaign** on cohorts, variant generation, A/B logic, and budget shifts
2. Marketforce's strategic shift: from **authoring tool → autonomous operating layer**
3. The bet: an agent that takes **objectives, not tickets**
4. Why now: agentic LLMs + real-time channel APIs make autonomous orchestration newly possible

### Speaker notes outline
- Open on the 40–80 hour stat — make it visceral
- Position Marketforce's shift in their own language: *creation tool → optimization ecosystem* (lifted directly from the brief)
- Frame the Orchestrator as the *embodiment* of that shift, not a feature on top of it
- Plant the *"Your next campaign is one prompt away."* tagline that returns on Slide 2
- Do **not** introduce product mechanics yet — that's Slide 2

---

# Slide 2 — The product

**Title:** *Agentic Campaign Orchestrator*
**Tagline (subtitle):** Your next campaign is one prompt away.
**Time:** 4.0 min (includes prototype demo)
**Brief coverage:** Product Strategy → primary user; Vision and Roadmap → vision statement
**Defers to later slides:** competitive comparison (Slide 3), roadmap (Slide 5)

### Key visual
Two-panel layout:
- Left: flow diagram — *Objective → [Agent: scan history → generate variants → build cohorts → deploy → reallocate] → Campaign + measurement loop back to agent*
- Right: prototype screenshot (slot reserved; populated in Step 3)

### On-slide bullets
- **Vision:** *Move marketing from campaigns-as-projects to campaigns-as-objectives*
- **Primary user:** Growth Marketer *(who the product is designed around)*
- **Highest-leverage daily user:** Content Creator *(biggest per-hour time savings — agent owns the variant grunt work and closes the feedback loop)*
- **Economic buyer:** CMO *(authorizes the autonomy)*
- **Worked example** (in the visual): *"Generate 500 enterprise demo requests from tech vertical, $20k budget"* → brief, cohorts, variants, channel split, live budget shifts

### Speaker notes outline
- Recite the vision statement once, clearly
- Walk the brief's own example objective end-to-end as a user journey
- **Demo the prototype here** if available (~60–90 sec)
- Name all three personas; lead with Growth Marketer
- Pre-empt the autonomous-vs-collaborative tension: *"Autonomous on budget and channel; collaborative on brand — by design. Brand review is fast-by-default because the agent is fine-tuned to brand, so speed and brand fidelity stop being a tradeoff."*

---

# Slide 3 — Why we win

**Title:** *Why incumbents structurally can't match this*
**Time:** 2.5 min
**Brief coverage:** Competitive Landscape → benchmark + UVP + defensible differentiators

### Key visual
4-column comparison table:

| | Standalone copy gen | Meta Advantage+ | Insider One / legacy clouds | **Marketforce** |
|---|:---:|:---:|:---:|:---:|
| Cross-channel budget control | ✕ | ✕ (Meta-only) | ◐ (orchestration, not autonomous) | **✓** |
| First-party data + brand grounding | ✕ | ◐ (Meta data only) | ◐ (modular, disconnected) | **✓** |
| Closed-loop on business objective | ✕ | ✕ (channel KPI) | ✕ (channel KPI) | **✓** |

### On-slide bullets (the 3 pillars)
1. **Channel-neutral budget control** — Meta Advantage+ can never move spend off Meta. That's business-model lock-in, not a feature gap.
2. **First-party grounded generation** — standalone tools have no audience/performance data; legacy clouds have it in disconnected modules
3. **Closed-loop on business objectives** — every competitor optimizes a channel KPI; we optimize the business goal across channels

### Speaker notes outline
- Name every competitor explicitly (matches the brief's comparison set)
- For each pillar, explain **why** the incumbent structurally can't easily copy (not a roadmap gap — a business-model or architecture lock-in)
- Close with the wedge statement: *"The only autonomous agent with channel-neutral budget authority, grounded in your first-party data and brand."*
- If probed: Insider One is the closest comparable; our differentiator vs. them is **channel-neutral budget authority** and **agent-owned closed loop**

---

# Slide 4 — The economic case

**Title:** *The economic case*
**Tagline (subtitle):** Hypotheses to validate in MVP, not promises.
**Time:** 2.5 min
**Brief coverage:** Benefit and Revenue → user value + business impact + hypothesis

### Key visual
4-bar impact chart (or 2x2 KPI tiles):

| Metric | Hypothesis |
|---|---|
| Marketer throughput | **20–40×** |
| ROAS lift | **+15–25%** |
| Enterprise churn | **−5 to −10 pp annual** |
| ARR expansion | **+7–12% Year 1** |

### On-slide bullets
- **Throughput** — compress 40–80 hr setup to <2 hr review → same campaign volume with 1 marketer instead of 4
- **ROAS** — ~10–15% from real-time cross-channel reallocation + ~5–10% from variant-volume-enabled creative discovery
- **Retention** — first-party data + brand fine-tunes create stickiness for adopting accounts
- **Revenue** — premium SKU at ~30–50% of base ACV × ~25% enterprise attach Y1

### Speaker notes outline
- Lead with **throughput** — most visceral, most defensible (it's a math problem, not a forecast)
- ROAS floor defense: 10–15% reallocation gain references within-channel auto-opt studies (Meta Advantage+ published lifts) as the **floor**; cross-channel is additive
- Frame all four as hypotheses to be validated in MVP, not commitments
- Pricing: premium SKU (not bundled) is part of the business case — Orchestrator earns its own line item

---

# Slide 5 — How we ship it

**Title:** *The 12-month trust progression*
**Tagline (subtitle):** Each stage de-risks the next.
**Time:** 4.0 min (densest slide)
**Brief coverage:** Vision and Roadmap → roadmap + milestones + tech dependencies + learning goals; Execution Strategy → cross-functional + risks + mitigations

### Key visual
4-stage timeline with three swimlanes underneath:

```
M0 (Mo 1–3)        M1 (Mo 4–6)         M2 (Mo 7–9)          M3 (Mo 10–12)
Objective→Brief    Email autonomous    Cross-channel        Brand-grounded gen
─────────────────  ──────────────────  ───────────────────  ────────────────────
Capability   |    |                   |                    |
Tech dep     |    |                   |                    |
Risk gate    |    |                   |                    |
```

### On-slide bullets (the 4 stages)
- **M0 (1–3): Objective → Brief.** Human runs; agent proposes. Proves reasoning, zero prod risk. *Tech: LLM + RAG over customer's historical campaigns.*
- **M1 (4–6): Email autonomous.** Lowest-risk channel. Proves performance lift vs human baseline. *Tech: A/B infra + automated eval.*
- **M2 (7–9): Cross-channel reallocation.** Adds paid + SMS; agent moves budget live. Proves the wedge. *Tech: live performance APIs; ad-account compliance review.*
- **M3 (10–12): Brand-grounded generation at scale.** Fine-tuned to customer brand. Proves the first-party-data pillar. *Tech: LLM fine-tuning pipeline + brand-safety eval harness.*

### Cross-functional + risk register (right-side block)
- **Cross-functional ownership:** Eng + DS = agent + eval | Design = "explain & override" UX | Product Marketing = trust-curve narrative
- **Top risks → mitigations:**
  - Brand safety / hallucination → human-in-loop at M0+M1; automated eval harness at M2+M3
  - Ad-account compliance → legal + platform partner reviews per channel before M2
  - GDPR / CCPA → data residency + segment-level consent baked into M0 architecture

### Speaker notes outline
- Walk the trust progression: each stage **earns** the next
- **Email-first** in M1 is the load-bearing choice — name why (Marketforce owns delivery; brand safety risk is contained; learning loop is fast)
- Call out LLM fine-tuning explicitly (brief asks for it by name)
- Cross-functional in one beat (who owns what)
- Risks: name three, mitigation each. Don't read the slide

---

# Slide 6 — How we know it worked

**Title:** *Adoption + the trust curve*
**Time:** 2.5 min
**Brief coverage:** Adoption KPIs → metrics + leading indicators + trust-barrier strategy

### Key visual
"Trust curve" line chart — **% of campaigns running autonomously** on Y-axis, time on X-axis, with stage thresholds marked (M0 launch, M1, M2, M3). This is the headline KPI for the autonomous bet.

### On-slide bullets
- **Primary funnel (Growth Marketer):** activation rate · weekly active orchestrations · retention
- **Guardrails (Content Creator):** creator NPS · brand-violation rate (must stay flat or improve)
- **CMO-facing:** ROAS lift vs control · budget-shift latency · **% of campaigns running autonomously** (the trust curve)
- **Lowering the trust barrier:**
  - Tunable safety rails — spend caps, approval gates, autonomy-tier toggles
  - **Explain & override** — agent shows reasoning for every budget shift and creative choice
  - **Co-pilot mode for first 90 days** per customer → autonomy unlocks tier-by-tier as customer earns trust
  - Quarterly "agent performance review" report tailored for the CMO

### Speaker notes outline
- Map metrics to personas (one beat each): GM = adoption, CC = guardrails, CMO = ROAS + trust
- Spotlight **the trust curve** as the single most important KPI — it's the leading indicator that the autonomous bet is working
- Trust strategy in one phrase: **graduated autonomy + reasoning transparency + auditable history**
- Close with the tagline: *"Your next campaign is one prompt away. The real case study is whether marketers actually let us."*

---

## What's intentionally deferred to speaker notes (not on slides)

- The Growth-vs-Creator tradeoff resolution (covered in Slide 2 speaker notes)
- ROAS floor-defense reasoning (Slide 4 speaker notes)
- Why email-first in M1 (Slide 5 speaker notes)
- Insider One as closest comparable (Slide 3, if probed)
- AI tools used (Lovable / Replit / Claude / Cursor) — handled as a closing aside in the recording, not a slide
