# #19 (overall rank 29 of 65, weighted score 51.0/100) — "MeterCheck": AI utility-bill audit and tariff optimisation for 5–100-location small chains, paid from savings

**Idea ID:** 61 | **Weighted score:** 51 / 100 after red-teaming (we'll finalise; the competitive pass gave 60) | **Verdict in one sentence:** Customers clearly pay for this (a decades-old contingency industry charges up to 50% of savings), but established cost-reduction networks deliberately set minimum spend thresholds that exclude small accounts. That suggests the economics of the "SMB tail" are thin, while per-utility tariff complexity and slow refunds make the MVP harder than it looks. Validate the error rate on real bills before writing any code.

---

## 1. Business concept

**What it does.** Commercial electricity, gas and water bills are complex. Each utility publishes *tariffs* (rate schedules) with demand charges, time-of-use periods, minimums, taxes and riders. Multi-location businesses are often:
- on the wrong rate schedule;
- billed for estimated rather than actual meter reads;
- charged sales tax they are exempt from;
- billed for closed accounts or duplicate meters;
- paying late fees caused by slow accounts payable.

Utility-bill auditors find these errors, claim refunds (often up to 36 months back [Customer demand evidence, Cost Analysts vendor claim]), switch rates, and take a share of the savings.

MeterCheck automates the grunt work. The customer forwards bills or grants online-account access; AI reads every bill into structured data; a rules engine compares each account to its utility's tariffs and flags anomalies (sudden jumps, estimated reads, tax errors, rate-schedule mismatch); a human analyst files refund claims and rate-change requests with the utility. We charge a share of verified savings plus a small monthly monitoring fee per site.

**A worked example (illustrative).** *Priya, CFO of "FitHaus", a 24-location gym franchisee group in Ohio and Pennsylvania.* Annual utility spend is ~$600k (24 sites × ~$2,100/month) [Assumption]. FitHaus uploads 12 months of bills. We find:
- 3 sites on a small-commercial rate when a demand-based rate is cheaper ($7,200/yr);
- 2 sites charged state sales tax on a portion that qualifies for an exemption ($4,100 refund);
- 1 closed site still billed ($2,600 refund).

Year-one verified value: $13,900 (2.3% of spend) [Assumption]. At 40% we earn $5,560 plus $15/site/month monitoring ($4,320/yr): ~$9,900 in year one, about $825/month equivalent.

## 2. Market opportunity

**Total industry size.** US commercial-sector electricity revenue is well over $100B a year [Assumption; verify from EIA Electric Power Monthly]. The cost-recovery and expense-audit industry is old and fragmented; no market-size figure was found.

**Our realistic addressable market (bottom-up).**
- Target: US chains with 5–100 locations in restaurants, gyms, convenience stores, clinics, self-storage, car washes and childcare; ~60,000–100,000 multi-unit operators and franchisees [Our estimate; verify via franchise-industry data and Census multi-establishment counts].
- Average realistic revenue per customer ~$7,000/yr [Our estimate].
- Theoretical: 80,000 × $7k ≈ **$560M/yr**.
- Realistic for us in 3 years: 30–140 customers ≈ **$0.2–1.3M ARR** [Our estimate].

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| PwC | 29th Annual Global CEO Survey, mid-year snapshot | Aug 2026 | https://www.pwc.com/gx/en/news-room/press-releases/2026/ceo-survey-mid-year-snapshot.html | ~70% of 351 CEOs say energy and non-energy costs rose due to 2026 global shocks [Fact, survey] | Rising energy costs raise interest in cost recovery |
| Arthur D. Little | The Future of Electricity: From Building Capacity to Shaping Flexibility | 1 Jun 2026 | https://www.businesswire.com/news/home/20260601572452/en/ | Grids may cost US$3–4T to prepare (quote attributed to an individual, not the report) [Consulting forecast, weak] | Long-run pressure on tariffs and more complex rate design (time-of-use, demand) |
| Batch E synthesis (L.E.K., A&M, Simon-Kucher) | — | 2026 | (batch E notes) | Stressed buyers favour gainshare pricing and fast-payback cost take-out | Supports contingency pricing |

*Note: idea 61 was added by the lead analyst ([G]); consulting support is indirect.*

**Independent cross-check (demand and pricing).**
- **Schooley Mitchell** (a franchised cost-reduction network) training material dated July 2026 says its utility audit partner bills the client **50% of the savings** after a post-audit [Fact, Schooley Mitchell utilities training PDF].
- The same material sets **minimum thresholds:** electricity $10,000/month (or 10+ locations at over $3,000 each), natural gas $10,000/month, water and sewer $10,000/month [Fact, same]. **Red-team reading:** professional networks deliberately avoid small accounts. Either the tail is underserved (opportunity) or it is uneconomic (warning). An AI-first cost base is the only way the tail works.
- **National Utilities Refund** markets a "purely contingent" audit to towns, counties and public agencies, and is also a licensed energy broker. It claims "80% of organizations are overcharged" [Customer demand evidence; vendor claim, unverified].
- **Gravity** launched an AI "Utility Bill Management" product on 4 Jun 2026 [Fact, VentureBeat headline via search]. AI entrants are arriving, though Gravity aims at enterprises.

**Contradicting evidence.** We found no independent study of billing-error rates for small commercial accounts. Parcel audit (a similar contingency model) showed savings of only 1.8–3.5% of spend once carriers changed terms [Fact, competitive research, idea 62]. Utility savings may be similarly modest. Typical contingency percentages are not publicly listed beyond the 50% example.

## 3. Customer profile

- **Exact customer:** multi-unit franchisees and independent chains with 5–100 sites and $150k–$3M annual utility spend, where accounts payable is centralised but nobody owns energy.
- **Decision-maker:** CFO/controller or owner; the director of operations or facilities is the influencer.
- **How often they feel it:** monthly as an undifferentiated cost; acutely when a bill spikes or a rate increase is announced.
- **What they spend today:** nothing on auditing (most); some use energy brokers paid by suppliers in deregulated states [Assumption]; larger chains use bill-pay services (Arcadia, EnergyCAP, ENGIE Impact) [Fact, names].
- **Where to reach them:** franchisee associations and franchise expos, multi-unit franchisee events (e.g., Multi-Unit Franchising Conference [Assumption]), CPA firms serving franchisees, accounts-payable automation platforms, restaurant and fitness trade associations, LinkedIn (CFOs of multi-unit operators).

## 4. Product and differentiation

**What we build:** bill ingestion (PDF/email/online-account scraping or a data provider), a structured bill database, a tariff-rule library for the top ~30 utilities by target-customer density, anomaly detection, a savings ledger, and a refund-claim workflow handled by an analyst.

**Competitor table**

| Name | Price | Strengths | Weaknesses (for SMB tail) |
|---|---|---|---|
| Cost Analysts | Contingency, "no savings no fee"; rate not public [Fact] | Established multi-category expense audit | Minimums likely; consultative sale |
| Schooley Mitchell (UMS partner) | 50% of savings [Fact] | Franchise network of local consultants; trusted | Excludes accounts under ~$10k/month [Fact] |
| National Utilities Refund | Contingent; broker commissions [Fact] | Public-sector focus; brokerage | Conflict of interest (broker income) |
| ENGIE Impact, EnergyCAP, Arcadia (Urjanet), BidEnergy, Utility InSite | Not public | Enterprise data plus bill-pay | Too heavy/expensive for 10-site chains |
| Gravity Utility Bill Management (AI) | Not public | AI agents; launched Jun 2026 [Fact] | Enterprise carbon/energy focus |
| Energy brokers | Paid by suppliers | Free to the customer for supply | Don't audit delivery/tariff errors |
| AP automation (Bill.com, Ramp) | Bundled | Already sees the bills | No tariff intelligence (could add anomaly flags) |

**Why switch / buy:** a zero-risk free audit and 30–40% instead of 50%; we take accounts the networks reject.

**What incumbents could copy:** cost-reduction networks could lower minimums once they adopt AI. AP platforms could add basic anomaly alerts. Our potential moat is the tariff library plus a dataset of resolved refund claims by utility.

## 5. Business model

- **Recovery share:** 35–40% of refunds and 12 months of verified forward savings [Our estimate; undercuts the 50% example].
- **Monitoring:** $15–25 per site per month (continuous bill checking, budget alerts, a portfolio dashboard).
- **Optional:** fixed-fee "health check" of $750 for chains under 5 sites.
- **Costs** [Our estimate]: bill data access via a data provider (e.g., Arcadia/UtilityAPI-type APIs) at roughly $1–5 per meter per month [Assumption, price unknown; get quotes]; analyst time for claims (2–6 hours per refund claim at $35/hr); LLM/OCR ~$0.05 per bill. **Gross margin ≈ 50–60%.** Operating margin 15–25% at scale.
- **Cash-flow note:** refunds often arrive as bill credits 1–6 months after a claim. We invoice only after credit, so revenue lags work by about a quarter.

## 6. Customer acquisition

- **First 10:** outbound to 200 multi-unit franchisees in 2–3 states served by a few large regulated utilities, offering: "send 12 months of bills for 5 sites; we'll show you errors in 10 days, free". Partner with 2 franchise-focused CPA firms. Expect 8–12% to send bills and 40% of those to sign if we find more than $5k [Assumption].
- **First 100:** franchisor partnerships (one franchisor endorsement reaches dozens of franchisees), franchise expos, case-study content per brand category, referral fees for CPAs.
- **First 1,000:** AP-automation and franchise-management software integrations (bill data flows in automatically) and white-labelling through cost-reduction consultants who lack AI tooling.

**Google Ads verdict: weak.** No CPC was found for "utility bill audit". The overall average is ~$5.26–$5.42 [Fact, WordStream summary]. Searchers are often residential or utility-company employees; the intent is mixed. Use only for retargeting and narrow terms ("commercial utility bill audit"). **Meta Ads: no.** LinkedIn to multi-unit CFOs: test.

**CAC and payback** [Our estimate]: CAC $1,500–3,000 (long free audits cost analyst time; many audits find little). With ~$350/month gross profit per customer, **payback is 5–9 months**, worse if refund credits are slow.

## 7. MVP development

- **Smallest useful product:** a "free audit" factory: upload PDFs → AI extraction to a structured schema → spreadsheet-level rules for the top 5 utilities in one state (rate eligibility, tax exemptions, estimated reads, duplicates) → analyst review → findings report.
- **Essential:** bill parser robust across utilities; tariff rules with effective dates; savings calculator; claim tracker; client report.
- **Excluded:** energy supply brokerage (conflict and licensing), demand-response, solar/efficiency projects, all-US tariff coverage.
- **Stack:** Python, an LLM plus OCR for bill extraction, Postgres, a rules engine (YAML tariffs), a simple dashboard. Optional data APIs for automated bill access.
- **Data access:** customer bills (PDF) or delegated online-account credentials; utility tariff books (public, but PDF-heavy and frequently revised by state commissions).
- **Build time with Claude Code:** demo (one utility, PDFs) in ~2 weeks; reliable multi-utility product in 8–12 weeks, because tariff modelling per utility takes days each [Our estimate]. This is the main reason MVP feasibility was cut.
- **Costs:** build $3–8k; data API fees $200–1,000/mo at pilot scale; running $300–600/mo.
- **Legal/regulatory:** refund claims go through each utility's dispute process and, if contested, the state public utility commission; limitation periods vary by state [Assumption]. Avoid acting as an energy broker without a licence. Handling account credentials securely is essential.

## 8. Financial potential (scenario model, not a forecast)

ARPA = recovery share (amortised over 12 months) plus monitoring fees, per chain.

**Conservative** (monthly figures at the month shown, US$)

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 1 | $400 | $400 | $800 | $300 | $0 | $-100 | $-900 |
| 6 | 3 | $450 | $1,350 | $1,000 | $400 | $0 | $275 | $-725 |
| 12 | 8 | $500 | $4,000 | $1,500 | $600 | $1,500 | $1,400 | $-1,600 |
| 24 | 18 | $550 | $9,900 | $2,000 | $900 | $4,000 | $4,050 | $-1,950 |
| 36 | 30 | $600 | $18,000 | $2,500 | $1,200 | $6,000 | $7,800 | $-700 |

**Base**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $500 | $1,000 | $1,000 | $300 | $0 | $250 | $-750 |
| 6 | 6 | $550 | $3,300 | $1,500 | $500 | $1,000 | $1,315 | $-1,185 |
| 12 | 15 | $600 | $9,000 | $2,500 | $800 | $3,000 | $4,150 | $-1,350 |
| 24 | 40 | $650 | $26,000 | $4,500 | $1,500 | $9,000 | $12,800 | $-700 |
| 36 | 75 | $700 | $52,500 | $6,500 | $2,400 | $16,000 | $26,475 | $3,975 |

**Optimistic**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $600 | $1,800 | $1,500 | $400 | $0 | $644 | $-856 |
| 6 | 9 | $650 | $5,850 | $2,500 | $700 | $2,000 | $2,693 | $-1,807 |
| 12 | 25 | $700 | $17,500 | $4,500 | $1,200 | $6,000 | $8,950 | $-1,550 |
| 24 | 70 | $750 | $52,500 | $9,000 | $2,500 | $18,000 | $27,950 | $950 |
| 36 | 140 | $800 | $112,000 | $14,000 | $4,500 | $35,000 | $60,460 | $11,460 |

**Assumptions** [all Assumption / Our estimate]:
- Average chain of 15–25 sites.
- Verified savings plus refunds of 2–3% of utility spend.
- 35–40% share; $15–25/site/month monitoring.
- Delivery margin 50–58%.
- 40–60% of free audits convert.
- Annual churn 20–30% (once the backlog is recovered, the value drops to monitoring only).
- Refund cash arrives 1–6 months after work.

**Initial capital required:** ~$25–40k, including working capital for the refund lag [Our estimate]. **Break-even** (excluding founder pay): around months 26–34 in base and around month 24 in optimistic; not within 36 months in conservative. $1M ARR is reached only in the optimistic case, around month 36.

## 9. Risks and failure scenarios

1. **The tail is uneconomic.** Incumbents' $10k/month minimums may reflect that small accounts don't yield enough savings to cover analyst time, even with AI.
2. **Tariff-library cost.** Thousands of US utilities and frequent tariff revisions make coverage a slow, manual data project.
3. **Revenue is lumpy and front-loaded.** Once past errors are recovered, only monitoring remains, so churn is high.
4. **Cash-flow lag.** Credits take months; disputed claims go to the state utility commission.
5. **Incumbent reaction:** cost-reduction networks adopt AI and drop minimums; AP platforms add anomaly alerts.
6. **Data access:** utilities' online portals vary, and credential-based scraping is fragile.

**Abandon if:**
- audits of the first 10 chains find verified savings or refunds below 2% of spend on average;
- the median time from claim to credit exceeds 6 months;
- modelling a new utility's commercial tariffs takes more than 1 day of analyst time;
- fewer than 4 of the first 10 audited chains sign.

## 10. Scores

| Criterion (weight) | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 6 | 5 | Low-attention cost line; error rate unproven for small accounts |
| Willingness to pay (15) | 7 | 6 | Contingency proven (50% example), but only on found savings |
| Market size / growth (15) | 6 | 5 | Value per chain is small; backlog value is one-off |
| Competitive opportunity (10) | 6 | 5 | Franchised cost-reduction networks plus AI entrants (Gravity) |
| MVP speed / feasibility (10) | 7 | 5 | Tariff modelling per utility is slow |
| Acquisition feasibility (10) | 5 | 4 | Free audits are costly; diffuse buyers |
| Margins / recurring (10) | 5 | 5 | Unchanged |
| Timing (5) | 5 | 5 | Energy-cost pressure (PwC) but no deadline |
| Defensibility (5) | 4 | 4 | Tariff and claim data could compound |
| Capital efficiency (5) | 8 | 7 | Refund lag needs working capital |
| **Weighted total (Σ score × weight / 10)** | **60.0** | **51.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 4 |

## 11. Sources

1. Competitive research file: research/02-competitive-research/group-4-commerce-realestate-verticals.md (Idea 61; idea 62 for the parcel-audit analogy)
2. Schooley Mitchell, Utilities Training (Jul 2026): https://training.schooleymitchell.com/wp-content/uploads/2026/07/Utilities-Training-July-2026.pdf
3. National Utilities Refund, Municipal Flyer 2026 (NY Towns): https://www.nytowns.org/common/Uploaded%20files/NUR%20Municipal%20Flyer%20%202026.pdf
4. Cost Analysts, Utility Auditing Services: https://www.costanalysts.com/services/utility-auditing/
5. ENGIE Impact, utility bill audit services: https://www.engieimpact.com/capabilities/utility-bill-audit-services
6. VentureBeat, Gravity launches AI utility product: https://venturebeat.com/business/many-companies-overpay-on-utilities-gravity-just-launched-an-ai-product-to-fix-that
7. Food Industry Executive, Are utility providers overbilling your company?: https://foodindustryexecutive.com/2023/06/are-utility-providers-overbilling-your-company/
8. FirstService Energy utility bill audits: https://www.fsresidential.com/new-york/what-we-do/additional-services/firstservice-energy/utility-bill-audits
9. PwC CEO Survey mid-year snapshot (Aug 2026): https://www.pwc.com/gx/en/news-room/press-releases/2026/ceo-survey-mid-year-snapshot.html
10. Arthur D. Little, The Future of Electricity (Business Wire, 1 Jun 2026): https://www.businesswire.com/news/home/20260601572452/en/
11. WordStream 2026 Google Ads benchmarks (via search summary): https://www.wordstream.com/blog/2026-google-ads-benchmarks
