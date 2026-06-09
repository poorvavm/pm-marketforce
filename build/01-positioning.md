# Positioning One-Pager — Agentic Campaign Orchestrator

Locked strategic decisions. Every later artifact (narrative, prototype, slides, script) must trace back here.

---

## 1. Personas

Three roles, three distinct labels — each chosen to mean a precise thing.

### Primary user: Growth Marketer *(who the product is designed around)*

The agent's core workflow — *type the objective → ship the campaign → autonomously reallocate budget* — is built around the Growth Marketer. They own the outcome (ROAS), the budget, and the campaign brief. Every product tradeoff resolves in their favor.

Three problems the Orchestrator solves:
1. **40–80 hours per campaign** on cohort building + variant generation + A/B logic + channel setup
2. **Cross-channel budget reallocation too slow to matter** — by the time underperformance is spotted, the budget is gone
3. **Variant proliferation unmanageable past ~3 channels** (copy × channels × segments scales multiplicatively)

### Highest-leverage daily user: Content Creator *(biggest per-hour time savings)*

Content Creators log the most platform hours and get the largest per-user productivity gain. The product spec — *"generates brand-compliant copy and design variants"* — is built for them.

What changes for them:
- **Hours producing N variants per channel × segment evaporate** — the lower-creative-value work (subject line #17, ad headline #23) that today crowds out strategic creative
- **Brand-voice review cycles shrink** — M3 fine-tuning on the customer's brand assets removes the per-variant human brand check
- **They finally get the closed-loop feedback they've never had** — which copy actually moved budget, fed back as input to the next campaign brief. This is Marketforce-specific (the agent owns the loop), not the generic AI-copilot pitch.

### Economic buyer: CMO

Owns budget and the "trust barrier" — must authorize letting an agent move ad spend. Doesn't operate the product; signs the contract. The Adoption KPIs slide is written for this audience.

### Framing reconciliation (for speaker notes)

The deck must hold two stories without contradicting itself:
> **Autonomous on budget and channel; collaborative on brand — by design.**

That's how the CMO trust story (autonomous agent moving spend) coexists with the Content Creator value story (creator stays in the loop on brand voice). It's also the answer to *"when the Growth Marketer wants to ship fast and the Content Creator wants more brand review, what wins?"* → **brand review is fast-by-default because the agent is fine-tuned to brand; speed and brand fidelity stop being a tradeoff.**

---

## 2. Competitive wedge

> **"The only autonomous agent with channel-neutral budget authority, grounded in your first-party data and brand."**

Three pillars, each structurally hard for an incumbent to copy:

| Pillar | Why competitors can't match |
|---|---|
| **Channel-neutral budget control** | Meta Advantage+ can never move spend off Meta — business-model lock-in, not a feature gap |
| **First-party grounded generation** | Standalone copy tools (Jasper, Copy.ai) have no audience / performance / brand data; legacy clouds have it but in disconnected modules |
| **Closed-loop on business objectives** | Every competitor optimizes a channel KPI; Marketforce optimizes the business goal across channels |

Comparison set (from brief): standalone copy generators · Meta Advantage+ · Insider One · legacy enterprise clouds (Adobe, Salesforce Marketing Cloud).

---

## 3. Vision statement

> **"Move marketing from campaigns-as-projects to campaigns-as-objectives — typed in, run autonomously, optimized to the outcome that matters."**

**Tagline form** (for slide titles / hooks): *Your next campaign is one prompt away.*

---

## 4. ROI hypotheses

Hypotheses to be tested in MVP, not promises. Defensible directional ranges:

| Metric | Hypothesis | Reasoning |
|---|---|---|
| **Marketer throughput** | **20–40× campaigns per marketer** | Compress 40–80 hr setup to <2 hr human review |
| **ROAS lift** | **+15–25%** | ~10–15% from real-time cross-channel reallocation + ~5–10% from variant-volume-enabled creative discovery |
| **Enterprise churn** | **−5–10 pp annual** for adopting accounts | First-party data + brand fine-tunes create stickiness |
| **Revenue expansion** | **+7–12% ARR Year 1** | Premium SKU at ~30–50% of base ACV, ~25% enterprise attach |

**Floor defense** (likely challenge in recording): the 10–15% reallocation gain references within-channel auto-optimization studies (e.g., Meta Advantage+ published lifts) as the conservative floor — cross-channel is additive.

---

## 5. 12-month roadmap: 4-stage trust progression

Each stage de-risks the next; tech dependencies surface naturally.

| Stage | Months | Scope | Trust unlock | Tech dependency |
|---|---|---|---|---|
| **M0 — Objective-to-Brief** | 1–3 | Agent produces structured campaign brief (audience, channel mix, copy starts, budget split, KPIs). Human approves & runs. | Proves agent reasoning without prod risk | LLM + RAG over customer's historical campaigns |
| **M1 — Single-channel autonomous** | 4–6 | Agent deploys to **email** (Marketforce-owned, lowest brand-safety risk) and reallocates within-channel | Proves performance lift vs. human baseline | A/B infra + automated eval |
| **M2 — Cross-channel orchestration** | 7–9 | Add paid media + SMS; agent moves budget across channels live | Proves the channel-neutral wedge | Live performance APIs (Meta / Google / SMS); ad-account compliance review |
| **M3 — Brand-grounded generation at scale** | 10–12 | Fine-tuned on customer's brand voice & assets; reduces variant-level human review | Proves the first-party-data pillar | **LLM fine-tuning pipeline** + brand-safety eval harness |

**Load-bearing choice:** email-first in M1. Lowest-risk channel to prove autonomy before touching paid spend.

---

## 6. KPI instrumentation note

- **Primary adoption funnel: Growth Marketer.** Activation, weekly active orchestrations, retention.
- **Content Creator metrics: guardrails, not co-equal KPIs.** Track creator NPS and brand-violation rate to ensure the agent isn't degrading trust with the secondary user — but don't muddy the headline adoption story with a second funnel.
- **CMO-facing metrics:** ROAS lift vs. control, budget-shift latency, % of campaigns running autonomously (the "trust barrier" curve over time).
