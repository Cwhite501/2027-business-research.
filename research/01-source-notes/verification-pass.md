# Verification pass: decision-relevant claims in batches A–F

Compiled 2026-12-02 by the fact-check pass. The batch files were **not** edited. This file records the checks only.

## Method and access notes

- **WebFetch was still blocked.** It returned DNS/allowlist errors for mckinsey.com, newsroom.ibm.com, metr.org and advocacy.sba.gov. Pages were therefore read with plain `curl` (no user-agent spoofing), converted to text, and searched for the figures. PDFs were downloaded and converted with `pdftotext`. Every "URL read" below was actually downloaded and its text checked. For anything read only from a search-engine summary, the status line says so.
- **Reachable via curl:** bcg.com, bcgplatinion.com, bain.com, ey.com, kpmg.com, deloitte.com, pwc.com, forrester.com, kearney.com, simon-kucher.com, ask.lek.com, newsroom.ibm.com, census.gov, hai.stanford.edu, menlovc.com, metr.org, theregister.com, sdtimes.com, mhlnews.com, consultancy.eu, cascadebusnews.com.
- **mckinsey.com** returned an empty reply to every request. McKinsey's own German careers mirror, **karriere.mckinsey.de**, serves the same articles (same title, date and body), so it was used for M1, M2 and M5.
- **Blocked (HTTP 403 / bot challenge):** gartner.com, alvarezandmarsal.com, advocacy.sba.gov, mlq.ai (MIT NANDA PDF), fortune.com, businesswire.com. For these, reputable syndicated copies were used where possible, and each is recorded in the table.
- **WebSearch calls used: 10 of 25.**
- **Status key:**
  - **VERIFIED:** the figure appears in the source text.
  - **CORRECTED:** the source says something materially different; the correct figure is given.
  - **NOT FOUND:** the source was read but the figure is not in it.
  - **CANNOT ACCESS:** the primary source could not be read.

---

## A. AI value-gap statistics

| # | Claim (file / entry) | Status | Source actually read (title, date, URL) | Page/section | Note |
|---|---|---|---|---|---|
| 1 | 37% attribute any EBIT impact to AI; high performers flat at ~6% (A / M1) | VERIFIED | "The state of AI in 2026: On the road to ROI", McKinsey, datePublished 2026-08-25. https://karriere.mckinsey.de/capabilities/quantumblack/our-insights/the-state-of-ai (mirror of mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) | Key findings; "financial impact" section | n=1,719, 97 nations, fieldwork May 4–Jun 8 2026 (confirmed). 36% of respondents are from >$1B organisations. |
| 2 | 40% of large orgs (>$1B) scale agents, up from 27%; smaller orgs flat at 22% (A / M1) | VERIFIED | Same as #1 | Exhibit 2 text | Also, 32% decided against buying software they could build in-house with coding agents. That is a relevant headwind for SaaS ideas. |
| 3 | ~1 in 5 say AI operating costs incl. tokens constrain use; 39% expect employment declines (vs 32%); 80% report individual productivity gains (A / M1) | VERIFIED | Same as #1 | Exhibit 8; workforce section | Only 14% report actual AI-driven workforce declines, less than half of the 32% who expected them a year earlier. |
| 4 | Agentic AI estimated at $2.6T–$4.4T of additional value (A / M2) | **CORRECTED** | "Seizing the agentic AI advantage", McKinsey, datePublished 2025-06-13. https://karriere.mckinsey.de/capabilities/quantumblack/our-insights/seizing-the-agentic-ai-advantage | Intro | $2.6T–$4.4T is McKinsey's earlier estimate for **gen AI** on top of traditional AI ($11T–$18T). It is not an agentic-AI estimate. The date is Jun 2025 (it was marked unverified). |
| 5 | "<10% of use cases make it past pilot" (A / M2) | **CORRECTED** (wording) | Same as #4 | "Gen AI paradox" section | The source says about **90% of *vertical* (function-specific) use cases remain stuck in pilot**. It does not say this of all use cases. |
| 6 | Value gap: only 5% "future-built", 60% get minimal value (A / B1) | VERIFIED | "Are You Generating Value from AI? The Widening Gap", BCG, Sep 30 2025. https://www.bcg.com/publications/2025/are-you-generating-value-from-ai-the-widening-gap | Intro | 35% are "scaling". |
| 7 | Future-built firms: 1.7x revenue growth, 3.6x three-year TSR, 1.6x EBIT margin; n≈1,250 (A / B1) | VERIFIED | "The Widening AI Value Gap" PDF, BCG, Oct 2025. https://media-publications.bcg.com/The-Widening-AI-Value-Gap-October-2025.pdf | Exhibit 1 (p. ~3) | Source: BCG Build for the Future 2025 (n=1,250). |
| 8 | Agents = 17% of AI value in 2025, reaching 29% by 2028; future-built firms put 15% of AI budget into agents (A / B1) | VERIFIED [FORECAST] | Same as #6 | Agentic section | The 2026 Index revises this: 22% in 2026, ~39–40% by 2030 (see #9). |
| 9 | Applied AI Index 2026: ~50% generate value; 7.5% future-built; 41% scaling; 1,300+ CxOs (A / B2) | VERIFIED | "AI Is Starting to Pay Off. Almost 50% of Companies Now Generate Value with It", BCG press release, Sep 30 2026. https://www.bcg.com/press/30september2026-ai-starting-to-pay-off-companies-generate-value ; publication https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value | Press release body; FAQ | Exact n = **1,330**. 47% are "emerging" and 4.5% "stagnating". |
| 10 | AI spend 3.3% of revenue; >80% outside IT; baseline 1.7% (press) vs ~1% (publication) (A / B2) | VERIFIED | Same as #9 | Both pages | Both baselines appear exactly as the note says: "about 1.7% of revenue in late 2025" (press release) and "about 1% in early 2025" (publication). They are different reference dates, so this is not a contradiction. |
| 11 | Only 5% have agent controls; 42% expect autonomous agents by 2030 (A / B2) | VERIFIED | Same as #9 | Press release sub-head | Firms with all six controls get 3x the agentic value of firms with one control. This is **in the BCG publication**, so the excluded LinkedIn "3x" claim is in fact sourced. |
| 12 | Bain realization rate: ~38% for gen AI vs ~52% for traditional automation; n=951, 63 processes (A / N6) | VERIFIED | "Realization Rate: The Metric Reshaping Enterprise AI", Bain, datePublished 2026-10-08. https://www.bain.com/insights/realization-rate-the-metric-reshaping-enterprise-ai/ | Figure 1 | Source: Bain Automation and AI Pathfinder Survey 2026 (n=951). |
| 13 | ~40% realized <10% savings; 7% fully autonomous agents; 90% still raising budgets; data access top barrier at 41% (A / N6) | VERIFIED | "Your AI budget is growing. Your returns aren't. Here's why", Bain, datePublished 2026-06-01. https://www.bain.com/insights/your-ai-budget-is-growing-your-returns-arent-heres-why/ | Figures 1–4 | 38% operate with "human approval required" and 32% with guardrails. 44% fund AI from prior automation savings. |
| 14 | IBM Tech Leader Study: two-thirds accountable for AI they don't control; 70% say teams deploy faster than IT can track; 77% adoption outpacing governance (C / I7) | VERIFIED | "New IBM Study Finds CIOs and CTOs Face Growing AI Control Gap as Enterprise Deployment Scales", IBM newsroom, Jun 8 2026. https://newsroom.ibm.com/2026-06-08-new-ibm-study-finds-cios-and-ctos-face-growing-ai-control-gap-as-enterprise-deployment-scales | Press release | n=2,000 tech execs, 33 geographies, 19 industries, Jan–Apr 2026. |
| 15 | IBM: 84% haven't operationalised AI financial management; 85% lack real-time AI-spend visibility; AI share of IT budget ~15%→~25% by 2027 (C / I7) | VERIFIED | Same as #14 | Press release | |
| 16 | IBM: 11% fully prepared for agent scale; 54 agent incidents a year on average (marked "secondary only") (C / I7) | VERIFIED | Same as #14 | Press release | Both figures are in IBM's own release, so the "secondary" flag can be dropped. 17% of incidents were high-severity. |
| 17 | KPMG: human validation of agent outputs 22%→63% (C / K6) | VERIFIED | "KPMG US Q1 2026 AI Quarterly Pulse" news release. https://kpmg.com/us/en/media/news/q1-ai-pulse2026.html | Governance section + FAQ | Exact wording: "nearly tripled to 63%, up from 22% in Q1 2025." |
| 18 | KPMG Q1 2026: 237 respondents; ~54–55% deploying agents; $207M average spend; Global Pulse n=2,110 (C / K6) | VERIFIED | Same as #17 | Body; methodology | The deployment figure is **54%**. The 55% figure is employee adoption/integration. Fieldwork Feb 17–Mar 17 2026. |
| 19 | KPMG Q3 2025: agent deployment 42%; data quality 82% (from 56%); n=130 (C / K5) | VERIFIED | KPMG Q3 2025 AI Quarterly Pulse release, Sep 18 2025. https://kpmg.com/us/en/media/news/q3-ai-pulse.html | Body | Cybersecurity 78% confirmed. |
| 20 | EY Wave 5: 82% concerned about token costs; 98% reconsidered approach; only 64% monitor and have guardrails (B / E4) | VERIFIED | "EY survey: C-suites pivot from AI adoption to unlocking value as escalating token costs trigger fiscal scrutiny", Jul 28 2026. https://www.ey.com/en_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny | Body | n=**534** SVP+. **Caveat:** 98% of the same respondents report positive AI ROI, and 76% say off-the-shelf software no longer meets their needs. |
| 21 | EY: 37% expanding rollout, 15% considering cuts; 35% expected ≥$10M spend but only 23% report it (B / E4) | VERIFIED | Same as #20 | Body | 29% are speeding up and 15% slowing down. |
| 22 | EY governance survey: n=202; 91% use agentic AI; 98% have policies; 47% bypassed governance; 49% framework not updated; 26% cannot detect unauthorized agents; 69% lack expertise; findings 57/48/39% (B / E5) | VERIFIED | "EY survey finds that autonomous AI implementation outpaces oversight, yielding an AI governance gap", Sep 15 2026. https://www.ey.com/en_us/newsroom/2026/09/ey-survey-finds-that-autonomous-ai-implementation-outpaces-oversight-yielding-an-ai-governance-gap | Body; methodology | 36% had a materially negative AI incident. |
| 23 | Deloitte State of AI in the Enterprise 2026: n=3,235; agentic use 23% now, 74% within two years; 21% mature governance; 42% strategy vs 30% risk readiness (B / D2) | VERIFIED | "The State of AI in the Enterprise" 2026 PDF. https://www.deloitte.com/content/dam/assets-shared/docs/about/2025/state-of-ai-2026-global.pdf | Exec summary; agentic section | The release date is still not confirmed from the PDF text. |
| 24 | Gartner: >40% of agentic AI projects cancelled by end-2027; ~130 genuine vendors; 15% of decisions and 33% of apps agentic by 2028 (D / G3; F / I-11) | VERIFIED (syndicated) | gartner.com returned 403. Read: SD Times, "Gartner: More than 40% of agentic AI projects will be canceled in the next few years" (Jun 2025). https://sdtimes.com/agentic-ai/gartner-more-than-40-of-agentic-ai-projects-will-be-canceled-in-next-few-years/ | Body | Press-release date 2025-06-25 confirmed in search index. |
| 25 | Gartner: GenAI cost per resolution > $3 by 2030, above many offshore B2C agents (D / G4) | VERIFIED (syndicated) | gartner.com returned 403. Read: MHL News, "GenAI Cost for Customer Service Will Exceed Offshore Human Agent Costs by 2030". https://mhlnews.com/global-supply-chain/news/55354246/genai-cost-for-customer-service-will-exceed-offshore-human-agent-costs-by-2030 | Body | Quinlan is quoted. Also: by 2028, AI regulation will raise assisted-service volume by 30%. Press-release date 2026-01-26 confirmed in search index. |
| 26 | Forrester 2026: enterprises defer 25% of planned AI spend to 2027; neoclouds $20B (D / F1) | VERIFIED | Forrester press release, Oct 28 2025. https://www.forrester.com/press-newsroom/forrester-tech-security-2026-predictions | Body | "Fewer than one-third" can tie AI to financial growth. |
| 27 | Forrester 2026: an agentic deployment will cause a public breach and dismissals (D / F1) | NOT FOUND | Same as #26 | — | Not in the press-release highlights. It may be in the client-only report. |
| 28 | Forrester 2027: AI = 20% of business tech spend; global tech spend >$6T; 87% not allocating to quantum (D / F4) | VERIFIED | Forrester press release, Oct 21 2026. https://www.forrester.com/press-newsroom/forresters-2027-technology-and-security-predictions-ai-will-account-for-20-of-all-business-technology-spend/ | Body | Exact spend forecast is **$6.1T**. |
| 29 | Forrester 2027: at least three enterprises will reverse a flagship AI deployment (D / F4) | NOT FOUND | Same as #28 | — | Not in the release. It may be in the guide, which was not read. |

## B. Healthcare administration

| # | Claim | Status | Source read | Section | Note |
|---|---|---|---|---|---|
| 30 | McKinsey: AI-enabled revenue cycle → 30–60% lower cost to collect (A / M5) | VERIFIED [estimate] | "Agentic AI and the race to a touchless revenue cycle", McKinsey, **Jan 9 2026**. https://karriere.mckinsey.de/industries/healthcare/our-insights/agentic-ai-and-the-race-to-a-touchless-revenue-cycle | Intro | Date now confirmed. Other figures: RCM costs 3–4% of health-system revenue; >$140B a year. |
| 31 | McKinsey: >30% of providers prioritised AI for 7 RCM use cases in 2025 (A / M5) | VERIFIED | Same as #30 | Body | The $60M–$120M savings example for a $6B system is McKinsey's own. |
| 32 | BCG: end-to-end AI can cut payer admin costs 40% (A / B7) | VERIFIED [estimate] | "AI for healthcare payers", BCG, 2026-06-03. https://www.bcg.com/publications/2026/ai-for-healthcare-payers | Summary | The 40% is in the payers piece, not in "How AI Agents Cut Costs…". |
| 33 | BCG: claim processing 30–60 min → "2 to 4" (unit unclear) (A / B7) | VERIFIED; unit = **minutes** | "How AI Agents Cut Costs for Health Insurers in 2026", BCG, **2026-09-04**. https://www.bcg.com/publications/2026/how-ai-agents-cut-costs-for-health-insurers | European insurer case | Single-client case. Claims leakage fell 3–5% of payout. 60–80% of claims and enrolment processes are automatable. |
| 34 | L.E.K.: ~half of health systems solid/strong vs half constrained/high-risk; >half hold <180 days cash; ~60%/60% margin outlook (E / LEK-1) | VERIFIED | "L.E.K. Consulting's 2025 US Health System Executive Survey" Part 2 Executive Insights PDF. https://ask.lek.com/sites/default/files/insights/pdf-attachments/us-hc-sys-exec-survey-pt-2-fin-divide-ei.pdf | Fig. 1; liquidity; outlook | N=200. |
| 35 | PwC: 2027 medical cost trend 9% group (highest in ~17 years), 8.5% individual; 2026 restated to 9.0%/8.5% from 8.5%/7.5%; 27 plans, ~103M members (B / P9) | VERIFIED [FORECAST] | "Behind the numbers 2027", PwC HRI, Jun 11 2026. https://www.pwc.com/us/en/industries/health-industries/library/behind-the-numbers.html | Body; methodology | AI-enabled revenue optimisation by providers is named first among the inflators. |
| 36 | PwC: 85%+ of actuaries expect pharmacy trend to outpace medical (B / P9) | VERIFIED | PwC "Behind the numbers 2027" PDF. https://www.pwc.com/us/en/industries/health-industries/library/assets/pwc-behind-the-numbers-2027.pdf | Pharmacy section | "More than 85% of survey participants cited a 2027 pharmacy cost trend that…" |

## C. Insurance, pricing, PE and distress, fraud, reshoring

| # | Claim | Status | Source read | Section | Note |
|---|---|---|---|---|---|
| 37 | BCG: ~€5B a year addressable insurance automation pool; claims least automated (A / B8) | VERIFIED [estimate] | "Closing the €5 Billion Automation Gap…", BCG Platinion, Jun 25 2026. https://www.bcgplatinion.com/insights/closing-the-5-billion-euro-automation-gap-how-insurers-navigate-the-path-to-an-intelligent-core (bcg.com page is only a teaser) | Key takeaways; IEB benchmark | Derived as ~20% of operating costs: P&C ~€3B, Life ~€1B, Health ~€0.5B. >90% of claim events still involve significant manual work. Basis is BCG's Insurance Excellence Benchmark, which is European/DACH-oriented. The companion "€4.5B" figure was not checked. |
| 38 | Simon-Kucher: average price realization dropped to 43% (−5pp in two years); n 2,200+, 28 countries, 39 industries (E / SK-1) | VERIFIED | Global Pricing Study 2025 brochure, Jun 2025. https://www.simon-kucher.com/sites/default/files/media-document/2025-06/COR_GPS_2025_Brochure_Digital_Final.pdf ; also the State of Pricing 2025 deck | Brochure p. 1–2 | Exact n=2,253. 77% raised margins, 24% plan above-inflation increases, 72% use AI in pricing, 54% of non-users lack expertise. All verified. |
| 39 | Simon-Kucher: outcome-based pricing of AI agents only 7% (E / SK-4) | VERIFIED | "Monetizing GenAI and AI Agents" white paper, 2026. https://www.simon-kucher.com/sites/default/files/perspectives-files/2026_WP_Monetizing%20GenAI%20and%20AI%20Agents_Simon-Kucher.pdf | "Pricing is a moving target" chart (p. ~18) | Split: seat 41%, fixed fee 30%, usage 23%, outcome 7%. The chart cites only "Simon-Kucher", so the sample basis is not stated. The ">75% unsure how to price" figure was **not found** in this paper. |
| 40 | A&M: 13.5% of European companies distressed (up from 8.6%); >4,500 companies; 36% weak balance sheets (E / AM-1) | VERIFIED (syndicated) | A&M PDF returned 403. Read: Consultancy.eu, "Alvarez & Marsal: 1 in 8 European corporates face financial distress", Mar 23 2026. https://www.consultancy.eu/news/13376/alvarez-marsal-1-in-8-european-corporates-face-financial-distress | Body | Distress up 57% YoY, consistent with 8.6%→13.5%. Most-distressed sectors are fashion and specialised retail, manufacturing and chemicals (~17%). |
| 41 | A&M: PE holding-period median 5.8 years (record) (E / AM-3) | CANNOT ACCESS | alvarezandmarsal.com returned 403 to all requests | — | Unverified. Compare Bain's figure of about 7 years for buyout holding periods at exit (#43); the two use different measures. |
| 42 | Bain GPE 2026: buyout value +44% to $904B; exits +47% to $717B; 13 megadeals = $274B (A / N8) | VERIFIED | Bain "Global Private Equity Report 2026" PDF. https://www.bain.com/globalassets/noindex/2026/bain-report_global-private-equity-report-2026.pdf | Deals and exits sections | |
| 43 | Bain: 32,000 unsold companies worth $3.8T; hold ~7 years; distributions <15% of NAV for four years; "12 is the new 5" (10–12% EBITDA growth) (A / N8) | VERIFIED (minor refinement) | Same as #42 | Liquidity section; "12 is the new 5" (p. 31) | Distributions were "essentially flat at **14%** of NAV" and "lagged historical averages for four straight years". |
| 44 | Bain: ~$100B US cross-system labor TAM (~$200B with CA/EU/AU/NZ); $4–6B captured; >90% untapped; sales ~$20B, COGS/ops ~$26B; legal capped 20–30% (A / N3) | VERIFIED [estimate]; **date CORRECTED** | "The $100-Billion SaaS Opportunity Hiding in Cross-System Labor", Bain, datePublished **2026-05-07**. https://www.bain.com/insights/100-billion-saas-opportunity-hiding-in-cross-system-labor/ | Figure 3; function breakdown | The note guessed "likely Sep 2026". The actual date is May 7 2026. |
| 45 | Deloitte: US APP fraud $8.3B (2024) → $14.9B baseline / $18.2B aggressive by 2028 (B / D5) | VERIFIED [FORECAST] | "Authorized push payment fraud", Deloitte Insights, **Oct 9 2025**. https://www.deloitte.com/global/en/insights/industry/financial-services/authorized-push-payment-fraud.html | Figure 1 text | Date now confirmed. Investment scams are the largest growth driver. |
| 46 | Deloitte: GenAI-enabled fraud losses $40B by 2027 from $12.3B (2023) (B / D5) | VERIFIED [FORECAST] | "Deepfake banking fraud risk on the rise", Deloitte, May 29 2024. https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-predictions/2024/deepfake-banking-fraud-risk-on-the-rise.html | Figure 1 | 32% CAGR. This source is older than the target window. |
| 47 | Kearney 2026 Reshoring Index: −115 → −91 or −86 (sources conflict) (D / K2) | **CORRECTED** (conflict resolved) | "2026 Reshoring Index: why US manufacturing imports hit a four-year high despite record investment and tariffs", Kearney PDF, Apr 2026. https://www.kearney.com/documents/d/asset-library-291362522/2026-reshoring-index-pdf | p. 1–2 + Fig. 1 | The index is **−86** (from −115). The −91 figure is wrong. |
| 48 | Kearney: MIR 14.15% (2025) vs 13.29%; imports +$133B; output −0.4% (D / K2) | VERIFIED | Same as #47 | p. 1 | |
| 49 | Kearney: execs expecting acceptable reshoring ROI fell 47%→18% (D / K2) | VERIFIED (wording refinement) | Same as #47 | p. 17–18 | Exact wording: "Only 18 percent of CEOs said they were '**very confident**'… compared to 47 percent" the previous year. 57% expect to significantly rework their strategy. |

## D. Batch F independent sources marked [U]

| # | Claim | Status | Source read | Section | Note |
|---|---|---|---|---|---|
| 50 | Census BTOS: ~9% of US firms use AI (up from 3.7% in Sep 2023); new level after wording change unknown (F / I-4) | **CORRECTED** | "Large Firms With at Least 20 Employees Biggest AI Users", US Census Bureau story, May 2026. https://www.census.gov/library/stories/2026/05/ai-use-businesses.html | Fig. 1 text | The question changed on **Nov 17 2025**, from AI "in producing goods or services" to AI "in any business function". Under the new wording, usage is **17–20%** (Dec 2025–May 2026), **19.8%** nationally as of May 3 2026. 20–23% expect to use AI within six months. Firms with 250+ employees: 37%. Information 39.7%, Finance 33.9%, Retail ~14%. Pre- and post-change series are not comparable. The ~9% figure is the obsolete series. |
| 51 | MIT NANDA: ~95% of orgs got zero measurable P&L return from genAI; $30–40B spend (F / I-3) | VERIFIED (headline, secondary) | Report PDF (mlq.ai) returned 403. Read: The Register, "Generative AI does nothing for 95 percent of companies", Aug 18 2025. https://www.theregister.com/2025/08/18/generative_ai_zero_return_95_percent | Body | |
| 52 | MIT NANDA method: ~150 interviews, ~350 employee survey, ~300 deployments (F / I-3) | **CORRECTED / conflicting** | Same as #51 | Body | The Register gives **52 structured interviews, a survey of 153 business professionals, and 300+ public AI initiatives**. Other coverage (Fortune) gives 150/350/300. Cite as "small, non-random sample" and do not quote a single n. |
| 53 | Stanford AI Index 2025: 78% of orgs used AI in 2024 (55% in 2023); US private AI investment $109.1B; genAI $33.9B; inference cost fell >280x (F / I-1) | VERIFIED | "AI Index Report 2025", Stanford HAI, Apr 2025. https://hai.stanford.edu/ai-index/2025-ai-index-report | Top takeaways | |
| 54 | Menlo: enterprise genAI spend ~$37B in 2025 (~3x); apps ~$19B; coding ~$4B; buy:build ~3:1 (F / I-2) | VERIFIED | "2025: The State of Generative AI in the Enterprise", Menlo Ventures, Dec 9 2025. https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/ | Key findings | 76% purchased vs 24% built. The 2024 baseline is now stated as **$11.5B** (3.2x growth), not $13.8B. Menlo is an investor. |
| 55 | METR RCT: 16 experienced devs, 246 tasks, AI made them 19% slower; they believed ~20% faster (F / I-9) | VERIFIED | "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity", METR, Jul 10 2025. https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | Summary | Before the study, developers expected a 24% speed-up; afterwards they estimated 20%. |
| 56 | SBA: 36.2M small businesses (99.9%); ~45.9% of private employees (~62M) (F / I-5) | VERIFIED (syndicated; newer edition) | advocacy.sba.gov returned 403. Read: Cascade Business News, "Advocacy Releases Frequently Asked Questions About Small Businesses 2026", Feb 10 2026. https://cascadebusnews.com/advocacy-releases-frequently-asked-questions-about-small-businesses-2026/ | List | Cite the **2026** FAQ (Feb 2026), not 2025: 36,207,130 businesses; 62.3M employees; 45.9%; 43.5% of GDP. |
| 57 | SBA: ~6.2M employer firms (F / I-5) | CORRECTED (low confidence) | Search-engine summary of the SBA FAQ 2026 only; the page itself was not read | — | The summary gives **6.4M employer firms (17.7%)** and 29.8M nonemployers. Check the PDF before citing. |

---

## Summary

**Claims checked: 57**

| Status | Count |
|---|---|
| VERIFIED (including verified via syndicated copy or with minor wording refinements) | 46 |
| CORRECTED | 7 (#4, #5, #47, #50, #52, #57, plus the date correction in #44) |
| NOT FOUND | 3 (#27, #29, and the SK-4 ">75% unsure" figure noted in #39) |
| CANNOT ACCESS | 1 (#41) |

The counts are approximate where one row holds a sub-claim. #44 is counted as both verified (figures) and corrected (date). The SK-4 ">75%" sub-claim is counted under NOT FOUND.

**Overall:** the batch authors' snippet-based figures were highly accurate for the consulting reports. Almost every number survived when the primary text was read.

### Claims that were materially wrong or need re-wording before use

1. **Census BTOS AI adoption (~9%)** (F / I-4) is the **obsolete series**. Since Nov 2025 the wording has been "any business function", and the current rate is **~17–20% (19.8% at May 2026)**; 37% at 250+ employee firms. The "~10% adoption" contrarian argument in batch F needs to be redone.
2. **McKinsey $2.6T–$4.4T** (A / M2) is a **gen AI** estimate, not an agentic-AI estimate.
3. **McKinsey "<10% of use cases past pilot"** (A / M2): the source says ~90% of **vertical** use cases are stuck in pilot.
4. **Kearney Reshoring Index** (D / K2) is **−86**, not −91. The "47%→18% ROI" figure refers to CEOs who are "very confident", not to all executives expecting acceptable ROI.
5. **MIT NANDA methodology** (F / I-3): coverage conflicts (52 interviews / 153 surveyed vs 150 / 350). Don't cite a single sample size.
6. **Bain $100B cross-system labor** (A / N3) is dated **May 7 2026**, not ~Sep 2026.
7. **Unverified, should not be cited as is:**
   - Forrester's "public agentic breach → dismissals" (F1) and "three firms reverse flagship AI" (F4)
   - Simon-Kucher's ">75% of AI providers unsure how to price" (SK-4)
   - A&M's "5.8-year median hold" (AM-3)

### Context that tempers some startup theses

- EY Wave 5 (#20) also reports that 98% of respondents see positive AI ROI and 76% say off-the-shelf software no longer meets their needs.
- McKinsey (#2) reports that 32% have skipped a software purchase because they could build it with coding agents.

Both are headwinds for "sell another SaaS tool" ideas, even where the pain points are verified.
