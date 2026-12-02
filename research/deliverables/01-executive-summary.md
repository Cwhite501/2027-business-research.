# 01 — Executive Summary

*Global Consulting Intelligence: where the next business opportunities are, and which one to start first. Research completed 2026-12-02. About a 10-minute read.*

---

## 1. What we did

| Step | What happened | Output |
|---|---|---|
| Consulting research sweep | 6 parallel research teams covered all 20 required firms, plus regulators and independent data | **182 consulting-firm entries** + **44 regulatory/independent sources** = 226 indexed (deliverable 06) |
| Fact-check | Re-read the primary reports for the 57 most decision-relevant claims | 46 verified, 7 corrected, 3 not found, 1 inaccessible |
| Idea generation | Turned ~90 raw ideas into **65 distinct business concepts** | Deliverable 02 (spreadsheet) |
| Competitive research | 6 teams checked competitors, pricing, funding, complaints and acquisition channels for all 65 | `research/02-competitive-research/` |
| Red-team | Separate analysts tried to *disprove* the top 30 ideas | Every one lost points (median −5.8; up to −25.5) |
| Deep dives | 20 full business profiles with 36-month scenario models | Deliverable 03 |
| Execution plans | 5 detailed 30-day MVP plans with product specs and build prompts | Deliverable 04 |

**Limitations you should know about:**
- During the first pass, this research environment's network blocked the firms' websites, so source notes were built from search extracts of the firms' own pages. The fact-check later read the primary documents for the key claims, and most numbers held up.
- Gartner and Forrester full reports are paywalled, so we used their public press releases.
- Reddit blocked automated access, so customer-complaint evidence leans on review sites, vendor pages and trade press.
- No keyword-level Google Ads cost data was available, only industry averages.

## 2. What the consulting firms agree on (the cross-firm patterns)

These themes appear across **multiple independent firms**. "Verified" means we re-read the number in the primary source.

1. **AI spending is outrunning AI results.**
   - McKinsey (State of AI 2026): only ~37% of companies attribute any profit (EBIT) impact to AI, unchanged on the year [verified].
   - BCG: 60% of companies get minimal value; only 5% were "future-built" in 2025 [verified].
   - Bain: AI captures only ~38% of its potential value, vs ~52% for traditional automation [verified].
   - Gartner predicts over 40% of agentic AI projects will be cancelled by end-2027 [verified].
   - IBM: 85% of tech leaders lack real-time AI-spend visibility [verified].
2. **The bottleneck is implementation, not technology.** McKinsey, BCG and Bain all say value comes from redesigning whole workflows, not adding tools. Mid-market firms lag: McKinsey finds agent scaling at smaller organizations flat at 22% [verified].
3. **Humans stay in the loop.** KPMG finds firms requiring human validation of AI-agent outputs rose from 22% to 63% [verified]. Gartner expects no Fortune 500 company to fully remove human customer service by 2028.
4. **Healthcare and insurance paperwork is the most-cited area of proven AI return.**
   - McKinsey reports a 30–60% reduction in revenue-cycle cost-to-collect [verified].
   - BCG reports a 40% cut in payer admin and a €5B insurance automation gap [verified].
5. **Pricing power is leaking.**
   - Simon-Kucher: companies realize only **43%** of planned price increases [verified].
   - Only 7% of AI vendors use outcome-based pricing [verified].
   - Bain: PE firms need 10–12% annual EBITDA growth to hit returns [verified].
6. **Regulation is a forcing function, but an unreliable one.** Many US rules were delayed or rescinded in 2025–26: beneficial-ownership reporting, the FTC's click-to-cancel rule, Colorado's AI Act and CMMC Phase 2. Tax-driven e-invoicing and digital reporting mandates are the dependable deadlines.

**Skeptical evidence we weighed.**
- Consulting surveys are mostly of $1B+ companies.
- The firms sell transformation services, so their "readiness gap" findings double as marketing.
- Results conflict: EY reports 98% positive AI ROI; PwC says most CEOs see no return yet.
- US Census data shows ~17–20% of US firms using AI (37% of firms with 250+ staff). That is far below consultant survey figures [verified; note the Census question changed in Nov 2025].
- McKinsey found **32% of companies skipped buying software because they could build it themselves with AI coding agents** [verified]. That is a real headwind for any new software product.

## 3. The most important finding: the "obvious" gaps were already taken

When we checked the market, **most opportunities suggested by 2025–26 consulting reports already had funded startups or incumbent features by late 2026**. Examples:

- **AI governance tools** (spend tracking, shadow-AI discovery): absorbed by Ramp, 1Password, Microsoft Agent 365 and others.
- **AI visibility for online stores:** Profound (reportedly valued at $1.8B), Peec, 12+ Shopify apps, and Shopify itself now syndicating catalogs to ChatGPT and Google for free.
- **Prior authorization and denial management:** athenahealth plus 6+ funded startups.
- **Insurance submission intake:** Vertafore and Applied shipped native agents; FurtherAI raised $25M.
- **Large-load power tariff data:** our first-pass #1 idea, but the core database is free from non-profits.

**What remains** are opportunities that are **narrower, more boring, more service-heavy, or one step to the side of a crowded category**. They are good businesses ($1–5M revenue, high margins), but rarely billion-dollar ones. We have been explicit about this throughout rather than inflating the scores.

## 4. The top 10 (after red-teaming)

Weighted score out of 100 (weights: severity 15, willingness to pay 15, market 15, competition 10, MVP speed 10, acquisition 10, margins 10, timing 5, defensibility 5, capital efficiency 5).

| Rank | Opportunity | Who pays | Score | $1M ARR potential /10 | One-line verdict |
|---|---|---|---|---|---|
| 1 | **30-day AI deployment sprint** (fixed-price implementation) | Mid-market companies / PE portfolios | 61.0 | 6 (revenue 8) | Fastest route to $1M revenue; a services business, so go vertical |
| 2 | **AP exception desk**: an AI clerk that resolves invoice mismatches with suppliers | AP managers at $50M–1B distributors/manufacturers | 60.5 | 6 | Real budgeted pain; narrowing window; one ERP via resellers |
| 3 | **13-week cash-flow & lender pack**, white-labelled for turnaround advisors | Restructuring advisors, lenders | 58.5 | 4 | The cleanest white space found, but a small niche |
| 4 | **Lender early-warning monitor** | Small private-credit funds, regional banks | 58.5 | 4 | Best market, worst founder fit (needs credit co-founder) |
| 5 | **Cyber continuity plan + AI tabletop exercises** via IT service providers (MSPs) | MSPs serving small businesses | 58.0 | 5 | Fast and cheap; crowded; win the small-MSP tier |
| 6 | **Margin-leakage audit → monitor** | $20–500M B2B distributors | 58.0 | 5 | Measurable dollars; relationship sale |
| 7 | **Aged-denial recovery** for one medical specialty | Independent specialty practices | 56.5 | 6 | Real money; legal structure and funded rivals |
| 8 | **"Catch the AI's mistakes" assessment** | Staffing agencies, HR | 55.5 | 4 | Cheap test; big assessment vendors can copy |
| 9 | **Short-term-rental permit tracker** | Multi-city rental property managers | 55.0 | 5 | Tax half taken; permit renewals still open |
| 10 | **Accessible public-meeting documents** (ADA Title II / Section 504) | Local governments, schools, HHS-funded providers | 54.5 | 5 | Real deadline; prices collapsing; 2028 wave politically at risk |

All 65 ideas, with scores, competitors, pricing, MVP time and cost, and sources, are in **deliverable 02**.

## 5. Our recommendation

**Start a vertical "AI profit sprint" business for mid-market wholesale distributors.**

1. Lead with a **fixed-price, money-back Margin-Leakage Audit** ($5k founding offer for the first 3 clients, then $7.5–18k by distributor size). It analyzes the distributor's own invoice data to show, in dollars, where margin is lost: late pass-through of supplier price increases, rep overrides, unclaimed rebates, free freight.
2. Sell a **30-day automation sprint** ($15k founding, $24k standard, $35k for PE-owned companies, per plan 01) to fix what the audit found, starting with supplier-email exception handling in accounts payable.
3. Convert clients to a **monthly monitor and automation retainer** ($1.5–4k/month). Over time, turn the reusable pieces into software sold through ERP resellers.

**Why:**
- It combines our #1, #2 and #6 ideas.
- It gets paid upfront, so break-even comes within months 1–3 excluding founder pay.
- It sells a measurable dollar outcome.
- The vertical focus sidesteps the crowded generic AI-agency market.
- It uses the founder's AI-building and marketing skills.

**Realistic outcome:** a profitable $1–5M revenue business. $1M annual revenue within 12–24 months is plausible in the base scenario; $1M of *recurring* revenue takes about 24–36 months. Larger outcomes depend on the software component scaling, which is not yet proven.

**Cost to validate:** about $6–10k over 30 days, mostly outreach, legal templates, insurance and a sample report.

**Go if** by day 30 we have at least 3 paid audits (≥ $5k each) or 2 audits plus a sprint, and one delivered audit finds ≥ 10× its price in leakage.

**Kill if** we have zero paid audits, fewer than 15 conversations from 300+ outreach attempts, or clients refuse to share data.

**Also run in parallel, as cheap backups** (mostly conversations, minimal code):
- The **13-week cash-flow pack** (20 advisor calls; pre-sell 3).
- The **small-MSP cyber tabletop kit** (20 MSP calls; confirm whether insurers actually ask for tabletop evidence).

Full reasoning, budget and a day-by-day first week are in **deliverable 07**.

## 6. Ideas that looked good but should be avoided

- **Large-load utility tariff tracker:** free databases exist.
- **AI visibility (GEO) for Shopify:** platform-native and venture-saturated.
- **Payee bank-change verification:** bundled by Ramp and Bill.
- **AI spend, shadow-AI and outcome-metering tools:** absorbed by giants.
- **France/Germany e-invoicing and UK Making Tax Digital:** free tools.
- **Parcel audit:** the carrier refund pool collapsed.
- **IEEPA tariff-refund recovery:** mostly processed already, with the rest lawyer-gated.
- **Prior-auth copilot:** athenahealth plus heavy funding.
- **Automated-decision / AI-hiring compliance:** the regulation weakened.

Details are in deliverable 07, question 9.

## 7. Overlooked opportunities worth watching

These are smaller niches that broad platforms ignore. Details in **deliverable 05**.
- **UK CBAM compliance:** only 4 of 39 CBAM software vendors cover the UK scheme, which starts 1 Jan 2027.
- **Battery-passport data collection from non-EU e-bike makers:** EU deadline 18 Feb 2027.
- **HHS Section 504 web accessibility** for health and social-services providers: 11 May 2027.
- **Covenant monitoring as a service** for small private-credit funds.
- **Master-data clean-up** for mid-size manufacturers not on SAP.

## 8. Where everything is

| # | Deliverable | File |
|---|---|---|
| 01 | Executive Summary | `research/deliverables/01-executive-summary.md` (this file) |
| 02 | Master Rankings (sortable) | `research/deliverables/02-master-business-opportunity-rankings.xlsx` (+ `.csv`) |
| 03 | Top 20 Opportunity Reports | `research/deliverables/03-top-20-opportunity-reports/` (start with `README.md`) |
| 04 | Top 5 MVP Implementation Plans | `research/deliverables/04-top-5-mvp-implementation-plans/` |
| 05 | Overlooked & Emerging Opportunities | `research/deliverables/05-overlooked-and-emerging-opportunities.md` |
| 06 | Research Library | `research/deliverables/06-research-library.md` (+ `.csv`) |
| 07 | Final Founder Recommendation | `research/deliverables/07-final-founder-recommendation.md` |
| — | Raw source notes, fact-check, competitive research | `research/01-source-notes/`, `research/02-competitive-research/` |

*Nothing has been built. Per your instructions, no MVP work starts until you approve an opportunity.*
