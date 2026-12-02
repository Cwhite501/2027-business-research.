# #06 (overall rank 6 of 65, weighted score 58.0/100) — MarginLeak: a fixed-price margin-leakage audit that converts into a monthly price-realisation monitor (with optional gainshare) for $20–500M B2B distributors

**Idea ID:** 12 | **Weighted score:** 58.0 / 100 after red team (competitive-research pass: 62 stated; 63.0 by formula) | **Verdict in one sentence:** The money is real and measurable (firms realise well under half of planned price increases, and distributors' margins are being squeezed), and gainshare consultancies prove buyers will pay for recovered margin — but this is a high-touch, data-wrangling, relationship sale into an industry the founder doesn't know, at a moment when $60M+ of venture money is flowing into AI tools for distributors, so it works only as an audit-led, single-ERP, single-vertical "productised service that becomes software".

---

## Red-team summary (read first)

1. **Competition at the low end is heavier than "open".** Beyond the enterprise players (PROS, Vendavo, Pricefx — one guide says "from $100,000/yr", unverified — and Zilliant), there are: Valleforge (gainshare after setup fee is paid back — the same model), Revology Analytics (claims 4–6% gross-margin recovery), SparxIQ, Intuilize, Centerprism, Distro; distributor BI vendor **Phocas** runs webinars on "where distributors lose revenue and how to fix it"; ERP ecosystem vendors (Advantive, Cavallo for Acumatica/Sage) publish margin-leakage content and tools [Fact — vendor pages from searches]. Venture-funded AI startups raised heavily in 2025–26: Canals $35M Series A (100+ distributors), Plato $14.5M seed, WizCommerce $8M, Modern Industrials $6M (quote matching that applies pricing rules), Splink $3.5M [Fact — Distribution Strategy Group Dec 2026; TNW; Ventureburn]. Any quoting tool sits at the point where overrides happen and can add leakage alerts.
2. **Data readiness is a real barrier.** Cavallo writes that distributors "that lack standardized pricing processes, governance, and clean operational data will struggle to benefit from advanced analytics or AI-driven pricing tools"; McKinsey's distribution case says "a robust and reliable product data set was the foundation" [Fact — cavallo.com; mckinsey.com]. Expect 30–50% of the audit effort to be data cleaning [Our estimate].
3. **Demand survived.** Simon-Kucher's Global Pricing Study 2025 (n=2,253, 28 countries) finds average price realisation of **43%** — companies capture less than half of planned increases [Fact, verified]. McKinsey reports average distributor EBITDA margins declined from **8.7% to about 8.0%** since 2022 and describes a building-materials distributor that cut manual overrides by 80% and gained **200+ basis points** of margin [Fact — McKinsey "Pricing in distribution" via search summary; not read in full]. NAW-attributed research says overrides cover 20–50% of revenue at 500–1,000 bps below system price [Customer demand evidence — via Centerprism/yggra; primary not read].
4. **Founder fit and sales cycle.** The buyer (CFO/VP pricing at a $50M distributor) is not online-acquirable; expect 2–6 month cycles and a need for invoice-level data trust. The founder has no distribution network.

**Net effect:** competitive opportunity, acquisition, timing, defensibility and capital efficiency trimmed. Score 58.

---

## 1. Business concept

**Step 1 — "Margin Leakage Audit" (2–3 weeks, fixed price).** The distributor exports 24 months of invoice lines (customer, SKU, quantity, price, cost, rep, branch, discounts, rebates, freight) from its ERP. We load it, clean it, and produce a ranked report of where margin leaks:
- **Price-increase pass-through gaps:** supplier raised cost on date X; how many weeks until each customer's price moved, and how much margin was lost meanwhile.
- **Override leakage:** sales-rep overrides below matrix/target price, by rep, branch and customer.
- **Customer-SKU price dispersion:** similar customers paying very different prices for the same item.
- **Rebate/SPA leakage:** special-pricing agreements (supplier-funded discounts) not claimed or expired but still honoured.
- **Freight and small-order leakage:** free freight and minimum-order rules not enforced.
Each finding comes with a dollar estimate and a recommended fix.

**Step 2 — "Margin Monitor" (monthly subscription or gainshare).** A monthly refresh of the same analysis, alerts for new leakage (e.g., "Rep J sold 42 lines below floor last week"), and a tracking report showing recovered margin versus the audit baseline.

**Worked example (illustrative):** *Kevin is CFO of a $70M-revenue electrical distributor running Epicor Prophet 21, 22% gross margin.* The $12,000 audit finds: supplier cost increases took a median 9 weeks to reach 40% of contract customers (est. $310k margin lost per year); overrides by 6 reps below matrix on commodity wire (est. $180k); unclaimed SPA rebates ($95k). Total identified: ~$585k, 0.8% of revenue [Our estimate, illustrative; consistent with vendor claims of 2–5% leakage only if more categories are found]. Kevin fixes the cost-update process and the override policy; he signs the monitor at **$2,500/month**, or alternatively **15% of verified recovered margin** with a $1,000/month floor. If $300k is recovered in year one, gainshare pays $45k.

## 2. Market opportunity

**Total industry context:** US merchant wholesale is a multi-trillion-dollar sector [Assumption — verify with Census Monthly Wholesale Trade]. Pricing software (PROS, Vendavo, Pricefx, Zilliant) is a multi-hundred-million-dollar enterprise market [Assumption]. McKinsey's survey of 400+ B2B pricing executives found **65–85%** expect to adopt gen AI/agentic AI in pricing within 1–3 years, up from **10–30%** today [Consulting forecast — McKinsey, Apr 2026; search summary only].

**Realistic addressable market (bottom-up):**

| Input | Value | Label |
|---|---|---|
| US B2B distributors with $20–500M revenue | ~15,000–25,000; use 18,000 | [Assumption] — verify via Census SUSB (NAICS 423/424) by revenue size, and NAW/vertical associations |
| In verticals with matrix pricing and high SKU/customer counts (electrical, industrial MRO, plumbing/HVAC, building products, foodservice, chemicals) | 50% → 9,000 | [Assumption] |
| On ERPs we support first (P21, Eclipse, NetSuite, Acumatica) | 35% → ~3,150 | [Assumption] |
| Price: audit $12k + monitor $30k/yr | $42k first year | [Our estimate] |
| → Serviceable market | 3,150 × $30k ≈ **$95M ARR** (monitor) | [Our estimate] |
| Realistic 3-year capture (0.5–1%) | 15–30 monitor clients → **$0.5–1M ARR** + audits | [Our estimate] |

**Supporting consulting reports:**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Simon-Kucher | Global Pricing Study 2025 | Jun 2025 | https://www.simon-kucher.com/sites/default/files/media-document/2025-06/COR_GPS_2025_Brochure_Digital_Final.pdf | Average price realisation 43% (down 5 pts in two years); 54% of non-AI-users lack in-house expertise; n=2,253 | Core problem: increases leak; firms lack pricing analysts |
| McKinsey | B2B pricing: Navigating the next phase of the AI revolution | Apr 2026 | https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/b2b-pricing-navigating-the-next-phase-of-the-ai-revolution | 65–85% expect gen/agentic AI in pricing within 1–3 years vs 10–30% today (search summary) | Adoption intent gap |
| McKinsey | Pricing in distribution: A strategic growth engine | n.d. (search result) | https://www.mckinsey.com/industries/industrials/our-insights/pricing-in-distribution-a-strategic-growth-engine | Distributor EBITDA margins 8.7% → ~8.0% since 2022; case: overrides −80%, +200 bps margin | Size of the prize; data foundation needed |
| Bain & Company | Global Private Equity Report 2026 | Feb 2026 | https://www.bain.com/insights/topics/global-private-equity-report/ | PE needs 10–12% annual EBITDA growth | PE-owned distributors (many roll-ups) are a channel |
| L.E.K. Consulting | Top Priorities and Strategic Imperatives for US Manufacturers (2026) | 2026 | https://www.lek.com/insights/industrials/top-priorities-and-strategic-imperatives-us-manufacturers | Tariff mitigation is a top near-term concern; low-capex levers favoured | Cost pass-through urgency |

**Independent cross-check:** Distribution Strategy Group publishes a "State of Distributor Profitability" best-practice study (2026), indicating active practitioner interest [Fact — distributionstrategy.com]. Cavallo estimates up to $1M of recoverable annual margin for a $50M distributor [vendor claim, methodology not verified].

**Contradicting evidence:** Simon-Kucher also finds 77% of companies *increased* profit margins in 2024 — many firms are coping. Vendor-sourced leakage claims (2–6%) are marketing; our own illustrative case found under 1%.

## 3. Customer profile

- **Decision-maker:** CFO, president/owner, or VP Sales/Pricing at a $20–500M distributor, often family-owned or PE-backed roll-up.
- **User:** pricing analyst (if one exists), branch managers, sales managers.
- **Frequency of pain:** every supplier price increase (monthly in tariff-driven categories), every quarter-end margin review.
- **Spend today:** Excel/Power BI built by an analyst or consultant; ERP add-ons; occasional consulting projects. Enterprise tools at ~$100k+/yr are out of reach for most [Customer demand evidence — costloop, unverified].
- **Where to reach:** NAW and vertical associations (NAED for electrical, ISD/IDN for industrial, ASA for plumbing/HVAC); ERP user groups (P21 user conferences, Epicor Insights); ERP consultants/VARs; Distribution Strategy Group and Modern Distribution Management (MDM) audiences; PE operating partners running distribution roll-ups.

## 4. Product and differentiation

| Competitor | Price | Strengths | Weaknesses for $20–150M distributors |
|---|---|---|---|
| PROS, Vendavo, Zilliant | Quote; enterprise | Deep science, ERP integration | Cost and implementation time |
| Pricefx | "From $100k/yr" (one guide; unverified) | Distribution-specific messaging | Too heavy for small firms |
| Valleforge | Setup fee + gainshare | Same commercial model; distributor focus | Consulting-heavy; capacity-limited |
| Revology Analytics | Consulting | Claims 4–6% GM recovery | Project-based |
| Phocas | Subscription | Distributor BI, strong install base | Reporting tool; user must find leakage |
| Canals, Modern Industrials, WizCommerce, Plato | VC-funded | Sit in the quote flow; well funded | Focus on quoting/order automation today; could add leakage analytics |
| ERP add-ons (P21 pricing, Infor CSD, NetSuite) | Bundled | Native data | Generic |
| Excel + Power BI | Analyst time | Flexible | Slow, person-dependent |

**Why switch:** paid diagnosis with a dollar number in 3 weeks; no implementation project; pay-for-results option. **What incumbents could copy:** analytics are easy to replicate; the durable assets are ERP-specific data connectors, a benchmark dataset across clients ("your override rate is in the worst quartile for electrical distributors"), and gainshare trust.

## 5. Business model

| Product | Price | Label |
|---|---|---|
| Margin Leakage Audit | $12,000 fixed (range $7.5–20k by size) | [Our estimate] |
| Margin Monitor (subscription) | $2,500/month ($1,500 under $50M revenue; $4,000 over $200M) | [Our estimate] |
| Gainshare option | 15% of verified recovered margin, $1,000/month floor, 24-month term | [Our estimate] |
| Price-increase campaign support (letters, customer tiers) | $5,000 per campaign | [Our estimate] |

**Gross margin:** audits ~60–70% once an analyst is hired (data cleaning is labour); monitors ~80–85% (hosting, LLM summaries, ~3 analyst hours/month) [Our estimate]. **Operating margin** at ~$1.5M revenue with 5 people: 20–30% [Our estimate].

## 6. Customer acquisition

- **First 10:** pick one vertical and one ERP (e.g., electrical + P21). Outbound to 200 CFOs/owners with a sample anonymised leakage report; offer the first 3 audits at $5k with a money-back guarantee if less than $50k of leakage is found. Partner with 2 P21 consultants who see the data daily (20% referral fee).
- **First 100:** speak at vertical association and ERP user events; publish quarterly "price pass-through lag index" by category (from anonymised client data) through Distribution Strategy Group/MDM-style media; PE roll-up channel (one operating partner → 5–10 distributor portcos).
- **First 1,000:** only via a self-serve, ERP-marketplace product for smaller distributors or white-label through an ERP vendor/VAR — a different product.
- **Google Ads verdict: No (except brand/retargeting).** Group-2 found low volume for "pricing software for distributors" and no CPC data; 2026 benchmarks put Industrial & Commercial average CPC at **$5.87** [Fact — LocaliQ], and the searchers are rarely CFOs.
- **Meta Ads verdict: No.**
- **LinkedIn:** small test targeting distributor CFOs/VP Sales, measure.
- **CAC estimate:** ~40 founder-hours per closed audit (outbound, calls, scoping) + ~$1k events/travel → ~$5k per audit client [Assumption]. Audit revenue $12k covers CAC immediately; monitor conversion (50% assumed) adds $30k/yr. **Payback: at the audit.**

## 7. MVP development

- **Smallest useful product:** a CSV/Excel ingestion pipeline for one ERP's standard invoice-line and cost-history exports; data-cleaning checks; five leakage analyses (pass-through lag, overrides, dispersion, rebates/SPA, freight); auto-generated audit report (PDF + interactive dashboard) with AI-written explanations reviewed by the founder.
- **Excluded:** live ERP connectors, price optimisation/recommendation engine, CPQ (configure-price-quote) integration, multi-ERP support, self-serve onboarding.
- **Stack:** Python (pandas/DuckDB) for analysis; Postgres; a simple dashboard (Streamlit or Next.js); Claude for narrative; secure file transfer (SFTP or signed upload links).
- **Data access:** 24 months of invoice lines and cost history exported by the client; supplier price-change files; rebate/SPA agreements (often PDFs). Needs an NDA and data-processing agreement.
- **Build time with Claude Code:** demo on synthetic data in **7–10 days**; reliable for real P21 exports in **3–5 weeks**; each new ERP adds 1–2 weeks [Our estimate].
- **Costs:** < $3k initial; ~$300–600/month hosting and tools.
- **Legal:** commercially sensitive pricing data — strict access controls, deletion after engagement unless on monitor; antitrust care with benchmarks (aggregate and anonymise; never share competitor-specific prices — get antitrust counsel review before publishing any benchmark).

## 8. Financial potential (scenario model, not a forecast)

Monthly figures. "Paying customers" = active monitor clients (audits shown separately).

**Conservative**

| Month | Monitor clients | Audits that month | ARPA (monitor) | Monthly revenue | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0.5 | — | $6k | $0 | $1k | $0.3k | $0 | $5.7k | $4.7k |
| 6 | 1 | 0.5 | $2.5k | $8.5k | $2.5k | $1k | $0.4k | $0 | $8.1k | $7.1k |
| 12 | 3 | 0.7 | $2.5k | $15.9k | $7.5k | $1.5k | $0.6k | $0 | $15.3k | $13.8k |
| 24 | 7 | 1 | $2.5k | $29.5k | $17.5k | $2k | $1k | $9k | $19.5k | $17.5k |
| 36 | 10 | 1 | $2.5k | $37k | $25k | $2.5k | $1.5k | $10k | $25.5k | $23k |

**Base**

| Month | Monitor clients | Audits/mo | ARPA (incl. gainshare) | Monthly revenue | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1 | — | $12k | $0 | $1.5k | $0.3k | $0 | $11.7k | $10.2k |
| 6 | 2 | 1 | $2.5k | $17k | $5k | $2k | $0.5k | $0 | $16.5k | $14.5k |
| 12 | 6 | 1.5 | $2.5k | $33k | $15k | $3k | $1k | $9k | $23k | $20k |
| 24 | 16 | 2 | $3.0k | $72k | $48k | $5k | $2.5k | $28k | $41.5k | $36.5k |
| 36 | 28 | 2.5 | $3.0k | $114k | $84k | $7k | $4k | $50k | $60k | $53k |

**Optimistic** (PE roll-up channel; gainshare outperforms)

| Month | Monitor clients | Audits/mo | ARPA | Monthly revenue | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.5 | — | $18k | $0 | $2k | $0.4k | $0 | $17.6k | $15.6k |
| 6 | 3 | 2 | $2.7k | $32k | $8k | $3k | $0.8k | $9k | $22.2k | $19.2k |
| 12 | 12 | 2.5 | $3.0k | $66k | $36k | $5k | $2k | $25k | $39k | $34k |
| 24 | 32 | 3.5 | $3.5k | $154k | $112k | $8k | $5k | $60k | $89k | $81k |
| 36 | 50 | 4 | $3.9k | $243k | $195k | $12k | $8k | $95k | $140k | $128k |

**Assumptions:** audit price $12k; 50% of audits convert to a monitor; monitor churn 1.5%/month (sticky once embedded, but some fix the issue and leave); gainshare adds ~$500/month average per client from year 2; first analyst hire (~$9k/month loaded) at month 9–12 in Base; founder unpaid in staffing until month 12; CAC ~$5k per audit. **Initial capital:** ~$5k. **Break-even:** month 1–3 (audits are paid upfront 50%). **$1M ARR (recurring):** ~month 36 in Base ($84k MRR ≈ $1.0M); ~month 22 in Optimistic; not in Conservative.

## 9. Risks and failure scenarios

1. **Long sales cycles and no network** — the founder can't get 20 CFO conversations in 60 days.
2. **Data quality** — exports are incomplete (cost history missing, rebates in PDFs), so findings are weak.
3. **"Fix once and leave" churn** — after the audit, the client fixes the process and cancels the monitor.
4. **Gainshare disputes** — attribution of recovered margin vs market price changes.
5. **Funded entrants** (Canals, Modern Industrials etc.) add leakage dashboards to their quoting tools.
6. **Antitrust** risk if benchmarks are mishandled.

**Abandon if:**
- Fewer than **3 of 20** distributor CFO conversations agree to share invoice-level data for a paid audit.
- First two audits find less than **0.5% of revenue** in credible, fixable leakage.
- Fewer than 1 in 3 audits converts to a monitor or gainshare by month 9.
- Average audit takes more than 60 people-hours after audit #5 (no productisation).

## 10. Scores

| Criterion | Weight | Competitive-pass | Red-teamed | Reason |
|---|---|---|---|---|
| Problem severity | 15 | 7 | 7 | 43% realisation; margin squeeze |
| Willingness to pay | 15 | 7 | 7 | Gainshare consultancies are paid |
| Market size/growth | 15 | 7 | 6 | Reachable segment limited by ERP/vertical focus |
| Competitive opportunity | 10 | 6 | 5 | Phocas, Valleforge, Revology, ERP vendors, $60M+ VC into distributor AI |
| MVP speed/feasibility | 10 | 5 | 5 | — |
| Acquisition feasibility | 10 | 4 | 3 | No founder network; 2–6 month cycles |
| Margins/recurring | 10 | 7 | 7 | — |
| Timing | 5 | 7 | 6 | Tariff pass-through still live, but AI-for-distributors crowding |
| Defensibility | 5 | 5 | 4 | Analytics copyable; benchmark data is the only moat |
| Capital efficiency | 5 | 7 | 6 | Long cycles before monitor revenue compounds |
| **Weighted total** | | **63.0** (stated 62) | **58.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 5 |
| Potential to reach $1M ARR | 5 |
| Potential for $100M company | 3 |
| Potential for $1B company | 1 |
| Confidence in evidence | 5 |

## 11. Sources

1. Simon-Kucher, Global Pricing Study 2025 brochure — https://www.simon-kucher.com/sites/default/files/media-document/2025-06/COR_GPS_2025_Brochure_Digital_Final.pdf ; study page — https://www.simon-kucher.com/en/insights/global-pricing-study-2025
2. McKinsey, B2B pricing: Navigating the next phase of the AI revolution (Apr 2026) — https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/b2b-pricing-navigating-the-next-phase-of-the-ai-revolution
3. McKinsey, Pricing in distribution: A strategic growth engine — https://www.mckinsey.com/industries/industrials/our-insights/pricing-in-distribution-a-strategic-growth-engine
4. McKinsey, Where value is won and lost in distribution — https://www.mckinsey.com/industrials/our-insights/where-value-is-won-and-lost-in-distribution
5. Bain, Global Private Equity Report 2026 — https://www.bain.com/insights/topics/global-private-equity-report/
6. L.E.K., Top Priorities and Strategic Imperatives for US Manufacturers — https://www.lek.com/insights/industrials/top-priorities-and-strategic-imperatives-us-manufacturers
7. Cavallo, How to close the execution gap that's costing distributors millions — https://www.cavallo.com/blog/how-to-close-the-execution-gap-thats-costing-distributors-millions/
8. Advantive, Margin under pressure — https://www.advantive.com/blog/margin-under-pressure-distributors/
9. Phocas, Where distributors lose revenue (webinar) — https://www.phocassoftware.com/resources/webinars/where-distributors-lose-revenue-and-how-to-fix-it
10. Distribution Strategy Group, The State of Distributor Profitability — https://distributionstrategy.com/report/the-state-of-distributor-profitability/
11. Distribution Strategy Group, three AI startups raise $44.5M (Dec 2026) — http://distributionstrategy.com/2026/12/three-ai-startups-raise-44-5-million-for-distributor-quoting-orders-and-payables/
12. TNW, Plato closes $14.5M — https://thenextweb.com/news/plato-closes-14-5m-to-bring-ai-automation-to-wholesale-trade
13. Ventureburn, Canals secures $35M — https://ventureburn.com/canals-secures-35m-to-expand-ai-automation/
14. Pricefx, distribution — https://www.pricefx.com/solutions/distribution-industry
15. Vendavo — https://www.vendavo.com/
16. Valleforge — https://www.valleforge.com/
17. Revology Analytics — https://revologyanalytics.com/capabilities/channel-margin-optimization/
18. costloop, pricing management software — https://costloop.app/blog/pricing-management-software/
19. Guideflow, price optimization software — https://www.guideflow.com/blog/price-optimization-software
20. Centerprism, distributor price management — https://centerprism.com/feeds/blog/distributor-price-management ; yggra, margin leakage — https://www.yggra.eu/en/insights/margin-leakage
21. LocaliQ, 2026 Search Advertising Benchmarks — https://localiq.com/blog/search-advertising-benchmarks/
22. Internal: research/02-competitive-research/group-2-pricing-trade-payments-pe.md (Idea 12); research/01-source-notes/batch-E (SK-1, LEK-7, idea 1), batch-A (M8, N8, idea 7); verification-pass.md (#38, #42, #43)
