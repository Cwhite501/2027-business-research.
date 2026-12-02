# #20 (overall rank 36 of 65, weighted score 48.5/100) — PowerPath: large-load utility interconnection requirements, queue and tariff tracker for data-center and industrial developers

**Idea ID:** 50 | **Weighted score:** 48.5 / 100 after red-team (competitive-research pass: 74.0 weighted / 73 unweighted). We'll finalise. | **Verdict in one sentence:** The pain is real, but the core product (a utility-by-utility database of large-load tariffs) is already given away free by at least five organisations. What is left is a thin paid layer of alerts and diligence memos for a few hundred buyers, so this should drop out of the #1 slot.

> **Red-team summary (read first).** The earlier pass found "no consolidated commercial requirements + tariff + process database" in two searches. This pass found the opposite. The following were all live as of November–December 2026:
> - **DELTa** (Database of Emerging Large-Load Tariffs), run by the NC Clean Energy Technology Center and the Smart Electric Power Alliance (SEPA). Free, updated quarterly, 104 tariffs and service rules across 70+ utilities, used by 1,400+ people.
> - **BlackForge's** free tracker: 43 utilities, 32 states, CSV download, "Why we give this away".
> - **Metro Colo Advisory**: 105 utilities, 45 states, docket numbers, CC BY 4.0 licence.
> - **Electron Economics**: 60 US and 5 international utilities, with a severity index and regulatory calendar.
> - **Kensington Sales Group**: 56 tariffs in 35 states.
> - **Genloop's** "Data Center Rulebook": RTO-by-RTO rules and queue figures.
> - **Interconnection.fyi / GridTracker**: free generation-queue data plus 15,483 data-center records; paid exports and an MCP server.
>
> Consultancies and brokers use tracker data as a **lead magnet** for paid site-specific work. That is the opposite of a paywall. The only established paid policy-tracking anchor found, DSIRE Insight (the same NCCETC team), sells state-policy trackers for **$1,500–$15,500 a year**. The buyer base is also smaller than it looks: Texas has paused new large-load interconnections to audit a 474 GW queue that regulators call largely speculative, and the serious buyers (hyperscalers and large developers) have in-house energy teams and outside counsel. Scores are cut sharply below.

## 1. Business concept

**What it does.** "Large load" means a single new electricity customer that needs tens to thousands of megawatts (MW): a data center, battery or chip plant, steel mini-mill, hydrogen electrolyser. Before building, the developer must ask the local utility for power. Each utility now has its own rules:
- the MW threshold that triggers special treatment;
- study fees and deposits (ERCOT requires at least $100k plus proof of land control);
- collateral;
- minimum-bill or "take-or-pay" terms, such as AEP Ohio's 85% minimum demand charge;
- contract length and exit fees.

These rules change monthly through state regulatory proceedings ("dockets").

The original idea was a paid database of these rules plus queue statistics and change alerts. After the red team, the only defensible version is narrower: **PowerPath Pro**, a paid alert and diligence layer on top of the free public data. It would offer:
1. Docket-level change alerts filtered to a customer's watch-list of utilities and parcels.
2. A one-page "power path" memo per site that combines tariff terms, the queue situation in that utility or RTO (regional transmission organisation, the grid operator such as PJM, ERCOT or MISO), recent approvals and denials, and an estimated timeline and collateral bill.
3. A cost calculator that turns tariff terms into a dollar commitment, for example "a 100 MW load at 85% minimum demand for 12 years = $X of take-or-pay exposure".

**Example customer.** Dana runs land acquisition at a 12-person powered-land fund. "Powered land" means buying farmland near substations, securing a power commitment, then reselling it to a data-center operator at a premium. Dana has 9 parcels under option in Ohio, Indiana, Oklahoma and Georgia.

Today she:
- reads the free DELTa and BlackForge trackers monthly;
- pays an energy lawyer about $650–$900 an hour [Assumption; typical big-firm energy-regulatory rates, not verified] to check any utility she is serious about.

With PowerPath Pro at $400 a month she gets:
- a Monday email when a docket for any of her 6 utilities moves (Public Service Company of Oklahoma's interim 75 MW rate class in November 2026 would have triggered one);
- a collateral and minimum-bill estimate per parcel.

She orders two $3,500 diligence memos a quarter before paying option extensions. Annual spend: about $4,800 + $28,000 = $32,800 [Our estimate]. That is cheaper than counsel, but **the memos are consulting, not software**.

## 2. Market opportunity

**Total industry context.**
- [Consulting forecast] Deloitte projects US data-center power demand could reach 176 GW by 2035, up from 33 GW in 2024 (Deloitte 2026 Engineering & Construction Outlook; figure possibly from a companion study).
- [Consulting forecast] Deloitte projects US peak demand growth of about 26% by 2035 (2026 Power & Utilities Outlook).
- [Fact] Texas has paused new large-load interconnections pending an audit of a 474 GW queue, more than five times its roughly 90 GW all-time peak (Utility Dive, 23 Sep 2026).
- [Fact] SEPA/NCCETC count 104 large-load tariffs and rules in July 2026, up from 41 in July 2025, with 25 new ones proposed in 2026 alone (DSIRE Insight blog, 1 Sep 2026).
- [Fact] Kensington, citing EEI (Edison Electric Institute, the trade group for investor-owned utilities): 25 states have approved at least one large-load tariff and 8 more have tariffs pending.

The rules really are fragmenting and changing fast, which is the core of the pain.

**Realistic addressable market (bottom-up).** The relevant number is not "data-center capex". It is the number of organisations that would pay for *rules intelligence they cannot get free*.

| Segment | # organisations (US) | Likely paid tier | Annual value |
|---|---|---|---|
| Hyperscaler / large colo site teams | ~15–25 [Our estimate] | Enterprise, but have in-house teams and counsel; low conversion | $15k |
| Independent DC developers and powered-land funds | ~300–600 [Our estimate; verify via DCD and datacenter.fyi company lists] | Pro | $4.8k |
| Energy-regulatory law firms and site-selection consultancies | ~100–200 [Our estimate] | Pro/Team | $4.8–9.6k |
| Industrial large loads (battery, chips, steel, H2) | ~100–300 active projects/year [Our estimate] | Memo-driven | $3.5k per memo |
| Utility vendors and equipment sellers (the Kensington audience) | 1,000s | Low WTP; want leads, not rules | <$1.5k |

- Theoretical subscription pool: about (450 × $4.8k) + (150 × $7k) + (20 × $15k) ≈ $2.2M + $1.05M + $0.3M ≈ **$3.5M ARR if every buyer paid** [Our estimate].
- At 10–15% realistic penetration against free substitutes: **$350k–$550k ARR**, plus memo revenue.

That is a good lifestyle business at best, not a $10M+ ARR software company.

**Supporting consulting and research reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Deloitte | 2026 Power and Utilities Industry Outlook | Late 2025 (unverified) | https://www.deloitte.com/us/en/insights/industry/power-and-utilities/power-and-utilities-industry-outlook.html | [Consulting forecast] Peak demand +~26% by 2035; large-load requests rising, reserve margins tightening (search-summary level; not in verification pass) | Establishes the bottleneck |
| Deloitte | 2026 Engineering and Construction Industry Outlook | Late 2025 (unverified) | https://www.deloitte.com/us/en/insights/industry/engineering-and-construction/engineering-and-construction-industry-outlook.html | [Consulting forecast] DC power demand 33 GW (2024) → 176 GW (2035) | Size of the build-out creating requests |
| SEPA / NCCETC | DELTa Q2 2026 update ("Stretching the Possibilities…") | 1 Sep 2026 | https://www.dsireinsight.com/blog/2026/9/1/stretching-the-possibilities-where-large-load-tariffs-fit-in-the-future-of-data-center-flexibility | [Fact] 104 tariffs and rules, 70+ utilities, 37 states; 69 approved, 35 pending | Proves fragmentation, **and proves a free incumbent** |
| Utility Dive (Grid Strategies cited) | Efforts to curb data center speculation gain ground across the US | 23 Sep 2026 | https://www.utilitydive.com/news/efforts-to-curb-data-center-speculation-gain-ground-across-the-us/830495/ | [Fact] Texas pause and 474 GW audit; Grid Strategies says utility DC forecasts are ~40% above credible projections | Rules are changing (pro), but much demand is speculative (con) |
| Utility Dive (Enverus research cited) | Large-load tariffs could streamline interconnection by shrinking queues | 2025–26 | https://www.utilitydive.com/news/large-load-tariffs-could-streamline-interconnection-by-shrinking-queues-en/808190/ | [Fact] AEP Ohio queue fell from 30 GW to 13 GW after its tariff; ERCOT fee ≥$100k | Tariffs materially change project economics |
| LBNL | Large Loads: Speed to Power | Jun 2026 | https://eta-publications.lbl.gov/sites/default/files/2026-06/lbnl_large_loads_speed_to_power_final_1.pdf | Free national-lab synthesis of large-load processes | Another free substitute |

**Independent cross-check.** Goldman Sachs (via Utility Dive) expects US DC power demand to more than double from 2025 to 66 GW in 2027, but only about half of capacity scheduled for the next 1–2 years to arrive on time. Activity is real and messy, which supports demand for diligence.

**Contradicting evidence.**
1. At least six free trackers exist, several from firms that monetise site-specific consulting (BlackForge, Metro Colo Advisory) or sales services (Kensington). They have every incentive to keep the data free.
2. DELTa has a government and non-profit audience (1,400+ users) and is cited in regulatory filings, so it is the "source of record".
3. The DSIRE Insight price list caps comparable policy-tracker subscriptions at $1.5k–$15.5k a year.
4. More than $170B of DC capacity has been blocked or stalled by community opposition since Jan 2024 (Relae via Utility Dive).
5. Texas has paused interconnections. A speculative bust would shrink the buyer base.

## 3. Customer profile

- **Exact customer:** directors of development, land or energy at independent data-center developers and powered-land funds (10–200 staff), and associates at energy-regulatory law firms and site-selection consultancies.
- **Decision-maker:** VP Development or a managing partner. Budget comes from pursuit costs (money spent before a project is approved).
- **How often they feel the problem:** at every parcel go/no-go decision and every option extension, typically monthly to quarterly per active site [Our estimate].
- **What they spend today:**
  - outside counsel and engineering consultants (the bulk; unknown per firm);
  - interconnection study fees (≥$100k in ERCOT [Fact]);
  - broad data subscriptions from Enverus or S&P (enterprise-priced, not public).
- **Where to reach them:** LinkedIn (titles: "Director of Energy", "Power Procurement", "Land Acquisition"); DCD and datacenterHawk events; state regulatory dockets (intervenor lists name the active developers and law firms); substacks such as Electron Economics.

## 4. Product and differentiation

**What we would build.** Watch-lists by utility, RTO and parcel; LLM-assisted docket monitoring (scrape commission e-filing systems, summarise each new filing, flag rule changes); a take-or-pay and collateral calculator; and memo templates. Base data would be reconciled against DELTa and free trackers with citations, not rebuilt from scratch.

| Competitor | Price | Strengths | Weaknesses |
|---|---|---|---|
| DELTa (SEPA/NCCETC) | Free | Authoritative, quarterly, 104 rules, cited by regulators | Quarterly cadence; policy framing, not developer economics |
| BlackForge tracker | Free (sells site reports) | CSV, monthly "what changed" log, sources per row | 43 utilities only; a funnel for its consulting |
| Metro Colo Advisory | Free (CC BY 4.0; sells fixed-fee consulting) | 105 utilities, docket numbers | Consulting-led |
| Electron Economics | Free web app plus substack | Severity index, regulatory calendar, international | Analyst project; durability unknown |
| Genloop Data Center Rulebook | Free | RTO-level rules and queue proxies | Side content for an equipment dealer |
| Interconnection.fyi / GridTracker | Free; paid exports (price not retrieved) | Daily generation-queue data; DC records; MCP server | Generation-focused, not load rules |
| Paces | Not public | Site diligence software plus services for power and DC developers | Broader; enterprise sales |
| GridCare | Not public; $64M Series A (May 2026) | Finds actual spare grid capacity with utilities | Capacity, not rules; could add rules trivially |
| Enverus Intelligence Research, S&P, Wood Mackenzie | Enterprise subscriptions (not public) | Existing relationships with developers | Expensive, broad |
| Energy law firms (White & Case, Orrick, etc.) | Hourly | Trust, liability cover | Expensive, slow |
| DSIRE Insight (paid trackers) | $1.5k–$15.5k/yr | Proven paid model by the same team as DELTa | No large-load package found yet; could launch one |

**Why switch?** Only for speed (weekly alerts instead of quarterly), a parcel-level dollar translation, and convenience. None of these is a strong moat.

**What incumbents could copy.** All of it. DSIRE Insight could add a "50 States of Large Loads" subscription in a quarter. GridCare or Paces could add a rules layer as a feature.

## 5. Business model

| Tier | Price | Includes |
|---|---|---|
| Free | $0 | Weekly newsletter summarising tariff changes (needed to compete with free trackers) |
| Pro | $400/mo or $4,800/yr | 10-utility watch-list, docket alerts, calculator, export |
| Team | $800/mo or $9,600/yr | Unlimited watch-lists, 5 seats, API/MCP |
| Enterprise | from $15,000/yr | Custom coverage (co-ops, munis), analyst Q&A |
| Diligence memo | $2,500–$5,000 each | Site-specific power-path memo (analyst plus LLM) |

- **Gross margin:** software about 90% (hosting, LLM summarisation of perhaps 2,000 filings a month at an estimated $300–$1,000/mo [Our estimate]). Memos about 50–60% if an energy analyst contractor writes them at $75–$100/hr [Assumption].
- **Operating margin:** 20–40% at steady state if founder-led [Our estimate].
- **Cost lines:** docket scraping and maintenance (commission sites break often), analyst QA, LLM, hosting, E&O insurance (errors-and-omissions cover; important because a wrong tariff reading could cost a client millions).

## 6. Customer acquisition

- **First 10:** pull intervenor and commenter lists from 10 active large-load dockets (Ohio, Georgia, Virginia, Oklahoma, Indiana). Email development leads directly with a free one-page memo on their own utility. Offer founding pricing of $2,400/yr.
- **First 100:** run a weekly newsletter ("What changed in large-load rules this week"); publish SEO pages per utility (the free trackers already rank for these; see competition); co-market with 2–3 site-selection consultancies that lack in-house trackers; take a booth at regional DC events.
- **First 1,000:** probably not reachable. There are not 1,000 paying buyers in the US [Our estimate]. The path to scale would be adjacent geographies (UK/EU grid connection reform) or expanding into generation-side diligence, which is Paces' and GridTracker's territory.

**Channel evaluation.**
- **Google Ads: no.** [Fact] Median Industrial & Commercial CPC is $5.87 and Business Services $5.87 (WordStream/LocaliQ 2026 via Focus Digital). Search volume for "[utility] large load tariff" is tiny (unknown; check in Keyword Planner), and free trackers own the organic and intent results.
- **Meta Ads: no.** There is no reliable audience targeting for utility-interconnection professionals.
- **LinkedIn outbound plus content: yes.** This is the main channel.
- **Partnerships with consultancies and law firms: moderate.** They may see the product as a competitor.

**CAC estimate [Assumption-based].**
- Outbound: about 1 founder-day per qualified meeting (half a day valued at $400), 5 meetings per close. Sales cost ≈ $2,000 plus about $500 of tools and content = **CAC ≈ $2,500**.
- Payback at $400/mo and 90% gross margin: about **7 months**.
- At $4.8k ACV (annual contract value) with annual prepay, the payback is effectively immediate cash.

## 7. MVP development

- **Smallest useful product:** a weekly email plus a watch-list web app covering the 40 utilities with the most DC activity, built on public sources with citations; a calculator; and a memo order form.
- **Essential features:** source citation on every field; change log; alerting; CSV export.
- **Deliberately excluded:** a capacity map (GridCare's territory), generation-queue analytics, application auto-fill (utilities use bespoke portals and NDAs), and international coverage.
- **Tech stack:** Next.js + Postgres (Supabase), Python scrapers per commission e-filing system, an LLM for filing summarisation with human review, and Resend for email.
- **APIs and data:** state PUC e-filing systems (mostly scrapeable, inconsistent formats), FERC eLibrary, RTO stakeholder pages, DELTa (check its licence before reuse), CC BY 4.0 data from Metro Colo (attribution required).
- **Build time with Claude Code:** demo in about 7–10 days. A reliable paid product with 40 utilities, tested scrapers and a QA workflow takes 4–6 weeks. **The ongoing work is curation, not code.**
- **Costs:** dev $1–3k (tools, data entry contractor); monthly operations $500–$1,500 [Our estimate].
- **Legal and risk:** add disclaimers that this is not legal or engineering advice. E&O insurance is about $1.5–4k/yr [Assumption]. There are no privacy issues, since everything is public data.

## 8. Financial potential (scenario model, not a forecast)

Gross profit = MRR − infrastructure. Operating profit = gross profit − marketing − staffing. Founder salary is excluded.

| Scenario | Month | Paying customers | ARPA ($/mo) | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| Conservative | 3 | 2 | 450 | 900 | 500 | 300 | 0 | 600 | 100 |
| | 6 | 5 | 450 | 2,250 | 1,000 | 400 | 1,000 | 1,850 | −150 |
| | 12 | 10 | 450 | 4,500 | 1,500 | 500 | 2,000 | 4,000 | 500 |
| | 24 | 20 | 450 | 9,000 | 2,000 | 700 | 3,000 | 8,300 | 3,300 |
| | 36 | 28 | 450 | 12,600 | 2,000 | 900 | 3,000 | 11,700 | 6,700 |
| Base | 3 | 3 | 550 | 1,650 | 1,000 | 300 | 1,000 | 1,350 | −650 |
| | 6 | 8 | 550 | 4,400 | 1,500 | 400 | 2,000 | 4,000 | 500 |
| | 12 | 20 | 550 | 11,000 | 2,500 | 600 | 3,000 | 10,400 | 4,900 |
| | 24 | 45 | 550 | 24,750 | 4,000 | 900 | 8,000 | 23,850 | 11,850 |
| | 36 | 70 | 550 | 38,500 | 6,000 | 1,200 | 12,000 | 37,300 | 19,300 |
| Optimistic | 3 | 5 | 700 | 3,500 | 1,500 | 400 | 2,000 | 3,100 | −400 |
| | 6 | 15 | 700 | 10,500 | 3,000 | 600 | 4,000 | 9,900 | 2,900 |
| | 12 | 40 | 700 | 28,000 | 5,000 | 1,000 | 8,000 | 27,000 | 14,000 |
| | 24 | 100 | 700 | 70,000 | 10,000 | 2,000 | 20,000 | 68,000 | 38,000 |
| | 36 | 160 | 700 | 112,000 | 15,000 | 3,000 | 35,000 | 109,000 | 59,000 |

**Assumptions:**
- [Assumption] ARPA blends Pro subscriptions with memo revenue spread monthly.
- [Assumption] 10–20% of qualified conversations convert.
- [Assumption] Annual churn is 20–30%, because powered-land funds exit when the cycle turns.
- [Assumption] CAC is $2,500.
- [Assumption] Staffing is a part-time energy analyst, growing to one FTE in the base case.

**Results:**
- Base case reaches about **$460k ARR at month 36**.
- The optimistic case reaches about $1.34M ARR, which requires roughly 160 paying organisations, about a third of the realistic buyer pool.
- Initial capital required: about $5–10k.
- Break-even (excluding founder pay): about month 6 in the base case.

## 9. Risks and failure scenarios

1. **Free substitutes (highest risk).** Six or more free trackers, plus a non-profit database with regulator credibility. Paying for a tariff table is like paying for weather data that is already on TV.
2. **Buyer count is small, and the best-funded buyers use counsel.** Hyperscalers and large developers have internal energy teams and pay law firms for judgment, not data. The red team found **no evidence of developers paying for a standalone rules tracker**. Every tracker found is free and used to sell consulting.
3. **Speculative bubble.** Texas's 474 GW queue audit and anti-speculation tariffs (collateral, minimum bills) will weed out many small speculators, who are our core Pro segment.
4. **Liability.** A misread minimum-bill clause could cost a client millions. We would need E&O insurance and careful disclaimers.
5. **Fast-follower incumbents.** DSIRE Insight, GridCare ($64M), Paces or Enverus could each add this as a feature.
6. **Curation treadmill.** Value decays weekly without analyst time, so margins look like a research firm's, not a SaaS company's.

**Abandon if (within 60 days):**
- Fewer than 5 of 30 developer or law-firm conversations agree to pay at least $2,400/yr *after being shown the free trackers*.
- Or memo demand is below 3 paid memos in 60 days.
- Or DSIRE Insight or another established vendor launches a paid large-load package at or below $5k/yr.

**Possible pivot worth testing instead:** a "power-path diligence memo" service for *industrial* (non-DC) large loads, such as battery, chip and electrolyser projects. Those teams are less served by DC-focused free trackers. It would be services-led.

## 10. Scores

| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Severity of problem (15) | 8 | 7 | Pain is real, but much of the queue is speculative and partly solved by free tools |
| Willingness to pay (15) | 8 | 3 | Every tracker found is free; the paid anchor (DSIRE Insight) is $1.5–15.5k/yr; no evidence developers pay for rules data separately from counsel |
| Market size/growth (15) | 8 | 4 | Bottom-up realistic pool is ~$3.5M ARR if everyone paid; few hundred buyers |
| Competitive opportunity (10) | 6 | 2 | DELTa, BlackForge, Metro Colo, Electron Economics, Kensington, Genloop, GridTracker all exist |
| MVP speed/feasibility (10) | 7 | 7 | Unchanged; buildable in weeks, though the curation burden is ongoing |
| Acquisition feasibility (10) | 6 | 4 | Free trackers own search intent; outbound only |
| Margins/recurring (10) | 8 | 7 | Analyst curation and memos lower the margin |
| Timing (5) | 9 | 6 | Timely, but the Texas pause and anti-speculation rules may shrink the speculator segment |
| Defensibility (5) | 5 | 2 | Public data; incumbents have the same sources |
| Capital efficiency (5) | 8 | 7 | Still cheap to start |
| **Weighted total (Σ score × weight / 10)** | **74.0** | **48.5** | |

**Ratings (/10):**
- Overall attractiveness: **4**
- Potential to reach $1M ARR: **4**
- Potential for a $100M company: **2**
- Potential for a $1B company: **1**
- Confidence in evidence: **7** (competitor existence verified by direct page reads; buyer count is our estimate)

## 11. Sources

1. SEPA, DELTa: Database of Emerging Large-Load Tariffs — https://sepapower.org/large-load-tariffs-database/ (Cloudflare-blocked to curl; contents confirmed via #2)
2. DSIRE Insight / NCCETC & SEPA, "Stretching the Possibilities: Where Large-Load Tariffs Fit…", 1 Sep 2026 — https://www.dsireinsight.com/blog/2026/9/1/stretching-the-possibilities-where-large-load-tariffs-fit-in-the-future-of-data-center-flexibility
3. DSIRE Insight subscription pricing — https://www.dsireinsight.com/subscriptions
4. BlackForge Data Centers, Data Center Large-Load Power Tracker (checked 23 Nov 2026) — https://www.blackforgedatacenters.com/data-center-power-tracker
5. Electron Economics, Data Center Power Intelligence / Tariff Tracker — https://ee-tariff-tracker.netlify.app/
6. Metro Colo Advisory, Data Center Electric Rates by Utility (2026 Tracker) — https://metrocoloadvisory.com/data-center-electric-rates/
7. Kensington Sales Group, Data Center Power Tracker (updated 8 Nov 2026) — https://www.kensingtonsalesgroup.com/resources/data-center-power-tracker.html
8. Genloop, MISO Data Center Rules (Data Center Rulebook) — https://www.genloop.energy/insights/data-center-rulebook/miso
9. Interconnection.fyi by GridTracker — https://www.interconnection.fyi/ and https://www.interconnection.fyi/data-centers
10. Paces — https://www.paces.com/
11. Utility Dive, "Efforts to curb data center speculation gain ground across the US", 23 Sep 2026 — https://www.utilitydive.com/news/efforts-to-curb-data-center-speculation-gain-ground-across-the-us/830495/
12. Utility Dive, "Large-load tariffs could streamline interconnection by shrinking queues" — https://www.utilitydive.com/news/large-load-tariffs-could-streamline-interconnection-by-shrinking-queues-en/808190/
13. SiliconANGLE, GridCare $64M Series A — https://siliconangle.com/2026/05/15/gridcare-raises-64m-speed-ai-data-center-projects/
14. LBNL, Large Loads: Speed to Power (Jun 2026) — https://eta-publications.lbl.gov/sites/default/files/2026-06/lbnl_large_loads_speed_to_power_final_1.pdf
15. Deloitte, 2026 Power and Utilities Industry Outlook — https://www.deloitte.com/us/en/insights/industry/power-and-utilities/power-and-utilities-industry-outlook.html
16. Deloitte, 2026 Engineering and Construction Industry Outlook — https://www.deloitte.com/us/en/insights/industry/engineering-and-construction/engineering-and-construction-industry-outlook.html
17. Focus Digital, Average Google Ads CPC by Industry 2026 (WordStream/LocaliQ data) — https://focus-digital.co/average-google-ads-cost-per-click-by-industry/
18. ERCOT Large Load Integration — https://www.ercot.com/services/rq/large-load-integration
19. Group-6 competitive research file (internal): research/02-competitive-research/group-6-industrial-cyber-workforce.md
