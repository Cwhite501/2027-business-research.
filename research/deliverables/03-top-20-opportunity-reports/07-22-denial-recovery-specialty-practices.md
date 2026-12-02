# #07 (overall rank 7 of 65, weighted score 56.5/100) — "Second Look" Denial Recovery: done-for-you recovery of aged and written-off insurance denials for independent specialty practices

**Idea ID:** 22 | **Weighted score:** 56.5 / 100 after red-teaming (we'll finalise; the competitive pass gave 62.5) | **Verdict in one sentence:** Real, measurable pain with a proven way to charge (pay only on what we recover), but funded AI rivals and athenahealth are moving in, appeal deadlines shrink the "aged" pool, and percentage pricing needs a legal structure, so this works only as a narrow, tech-enabled *service* for one specialty and is unlikely to be more than a $1–5M ARR business.

---

## 1. Business concept

**What it does.** Small specialty practices (physical therapy, dermatology, pain, orthopedics, behavioral health) have insurance claims that the payer refused to pay (a *denial*). Busy billing staff, or an outsourced billing company, work the easy denials and let the hard or old ones go. Many are eventually *written off* (the practice gives up on the money). We take over that pile:

1. Pull the practice's remittance files (the *835/ERA*: the electronic "explanation of payment" the payer sends) and its accounts-receivable (A/R) ageing report from the practice-management (PM) system.
2. Use AI to sort every unpaid or denied claim by reason code, payer, age and whether the appeal deadline has passed.
3. For claims still inside the appeal window, draft the corrected claim or appeal letter, attach the right chart notes and payer policy citations, and have a human billing specialist check and submit it.
4. Track the outcome and invoice the practice a percentage of what is actually paid **into the practice's own bank account**.

We deliberately do **not** touch current claims that the incumbent biller is paid to work, so we are a complement to the biller, not a replacement.

**A worked example (illustrative, not a real customer).** *Dana, practice administrator at "Lakeside Physical Therapy", a 6-therapist private practice in Ohio.* Lakeside collects about $2.4M a year [Assumption]. Its outsourced biller charges 6% of collections [Assumption, within the 4–10% range in Fact below]. Dana's A/R report shows $310k older than 90 days [Assumption]. We run a free 7-day "aged A/R audit": $140k is still inside a payer appeal window and has a fixable reason (missing plan-of-care certification, wrong modifier, medical-necessity documentation not attached). We work it over 90 days and recover $49k (35% of the workable pool) [Assumption]. At a 20% service fee Lakeside pays us $9,800, keeps $39,200 it had given up on, and signs a $750/month "denial watch" retainer so that new denials over 60 days old come to us automatically.

## 2. Market opportunity

**Total industry size (not our market).**
- US healthcare administrative costs are projected at $2.2T in 2035 if trends continue [Consulting forecast, Oliver Wyman, Jan 2025].
- Revenue-cycle cost is 3–4% of health-system revenue, more than $140B a year [Fact as reported by McKinsey, Jan 2026, verified in our verification pass]; McKinsey estimates AI could cut cost-to-collect 30–60% [Consulting forecast].
- Practices pay outsourced billers 4–10% of collections, most commonly 5–8% [Fact, Carepatron pricing guide, via competitive research].

**Our realistic addressable market (bottom-up).**
- Target: independent specialty practices with 2–20 clinicians in 3–5 specialties where denials are dense. We estimate ~40,000–60,000 such practices in the US [Our estimate; must be checked against MGMA/AMA practice counts and APTA private-practice section numbers, which we could not read this session].
- Realistic annual revenue per practice: ~$10k first-year recovery fees plus ~$9k/yr retainer = ~$19k [Our estimate].
- Theoretical addressable revenue: 50,000 × $19k ≈ **$950M/yr** [Our estimate]. Realistically reachable by a small firm in 3 years: 100–250 practices = **$1.9–4.8M/yr** [Our estimate].

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| McKinsey | Agentic AI and the race to a touchless revenue cycle | 9 Jan 2026 (verified) | https://karriere.mckinsey.de/industries/healthcare/our-insights/agentic-ai-and-the-race-to-a-touchless-revenue-cycle | AI could cut cost-to-collect 30–60% [Consulting forecast]; >30% of providers prioritised AI for 7 RCM use cases in 2025 [Fact, survey] | Denial work is one of the named use cases; small practices can't build it themselves |
| L.E.K. | 2025 US Health System Executive Survey, Part 2: the financial divide | 17 Nov 2025 | https://ask.lek.com/sites/default/files/insights/pdf-attachments/us-hc-sys-exec-survey-pt-2-fin-divide-ei.pdf | Half of systems are financially constrained; >half hold <180 days cash [Fact, survey, verified] | Cash-tight providers prefer pay-on-results revenue recovery (hospitals, but the logic extends to practices) |
| L.E.K. | How AI Is Reshaping the HCIT Landscape | 29 Sep 2026 | https://www.lek.com/insights/tech-enabled-services-and-healthcare-it/how-ai-reshaping-hcit-landscape | Buyers favour established HCIT vendors over AI start-ups | **Contradicting**: hospitals buy from incumbents; startups should go to independent practices instead |
| Bain / KLAS | Healthcare IT investment: AI moves from pilot to production | Oct 2025 | https://www.bain.com/insights/healthcare-it-investment-ai-moves-from-pilot-to-production/ | Top provider AI use cases are RCM and documentation; <5% say AI misses expectations [Fact, survey] | Healthcare buyers see hard-dollar ROI from RCM AI |
| Deloitte | 2026 US Health Care Executive Outlook | Dec 2025 | https://www.deloitte.com/us/en/insights/industry/health-care/life-sciences-and-health-care-industry-outlooks/2026-us-health-care-executive-outlook.html | ~60% of healthcare CFOs target ≥2-point margin gain within two years [Fact, survey of 64] | Margin pressure favours tools that pay back inside a year |

**Independent cross-check.** Medical Economics reports that billing companies paid on collections "can quietly reward chasing the easy claims and letting the hard, aged ones sit" [Customer demand evidence, Medical Economics]. It also reports 67% of practices believe AI helps claims but only 14% have implemented it [Fact, survey quoted by Medical Economics]. The VC money flowing in (below) independently confirms the size of the problem.

**Contradicting evidence.**
- The *aged* pool is smaller than it looks. Medicare's first-level appeal (*redetermination*) must be filed within 120 days of the initial determination [Fact, 42 CFR 405.942]. Commercial payers' windows vary, often 60–180 days [Assumption; payer-specific]. Many "written-off" denials are simply dead. Our recoverable pool is therefore mostly 60–180-day-old denials plus corrected-claim opportunities, not years of history.
- Cheap software already exists at the bottom (DenialMD $49.99/user/mo; BillingBench from $49/mo) [Fact, Capterra listings via competitive research]. Price anchors for "software" are low.

## 3. Customer profile

- **Exact customer:** independent (not hospital-owned, not yet private-equity rolled-up) specialty practices with 2–20 clinicians, on mid-market PM/EHR systems (WebPT, ModMed, NextGen, eClinicalWorks, AdvancedMD, Tebra), in PT/OT, dermatology, pain, orthopedics, behavioral health.
- **Decision-maker:** practice administrator or owner-physician/owner-therapist; the outsourced billing company is an influencer (and a potential channel or blocker).
- **How often they feel it:** every month, when the A/R report shows the >90-day bucket growing. The pain peaks at year-end close and when a payer changes policy.
- **What they spend today:** 4–10% of collections to an outsourced biller [Fact], or 1–3 in-house billers at roughly $45–60k each [Assumption]. Nobody is specifically paid to work old denials. That gap is the product.
- **Where to reach them:** APTA Private Practice section, state dermatology and pain societies, MGMA state chapters and online communities, PM-vendor user groups (WebPT, ModMed), practice-management consultants, and Facebook/LinkedIn groups for practice owners. Reddit (r/medicalbilling) was not reachable this session.

## 4. Product and differentiation

**What we build:** an internal "denial workbench" (ingest 835s and A/R exports, classify, prioritise, draft appeals, track) plus a thin client portal showing recovered dollars. The service layer (certified billing specialists, part-time, US-based) is what the customer buys.

**Competitor table**

| Name | Price | Strengths | Weaknesses (for our segment) |
|---|---|---|---|
| Amperos Health | Not public | $16M Series A (Bessemer, Apr 2026) [Fact]; full denial lifecycle for outpatient clinics and physician groups in all 50 states | VC-funded, will move fast; likely software-plus-service, pricing unknown |
| Joyful Health | Not public | $22M raise (CRV, Apr 2026) [Fact, Built In]; "denial intelligence" platform | Reports demand mainly from *enterprise* organisations [Fact, Built In], less focus on small practices |
| Ember | Not public | $4.3M seed (Nexus, YC, Nov 2025) [Fact]; "AI Appeals Engine" | Seed-stage, denial *prevention* emphasis |
| Cofactor AI | Not public | ~$4M funding [Fact]; appeal generation | Hospital orientation |
| athenahealth (athenaOne) | Bundled in EHR/RCM fees | "Denial resolution automation… available now"; 80+ AI RCM roadmap items announced Jun 2026; reports 30% more recovered payments on coding-related denials [Fact, vendor-reported, TechTarget 4 Jun 2026] | Only for athena customers; works forward-looking queues, not a done-for-you clean-up |
| DenialMD / BillingBench / Clearly Claims | $49.99–$799/mo [Fact, Capterra] | Cheap self-serve software | Practice still has to do the work |
| Outsourced billing companies (thousands) | 4–10% of collections [Fact] | Already embedded | Incentive to skip hard, old claims [Customer demand evidence] |

**Why switch / why buy:** the practice risks nothing (no recovery, no fee), it doesn't have to fire its biller, and the money we find is money already written off.

**What incumbents could copy:** everything technical. athenahealth already ships denial automation; billing companies can buy Amperos-type tools. Our only durable edges are (a) a specialty-specific appeal playbook library and payer-by-payer win-rate data, (b) the trust of a specialty community, and (c) the willingness to do labour-heavy work VC-backed firms avoid in small accounts.

## 5. Business model

- **Clean-up project:** 20% of dollars actually paid on claims we work (range 15–25% [Our estimate]; competitive research suggested 15–25%), invoiced monthly after payment posts to the practice's account.
- **Denial Watch retainer:** $500 (1–5 clinicians) / $750 (6–12) / $1,200 (13–20) per month, covering new denials older than 45–60 days plus a monthly payer-trend report.
- **Optional:** white-label "appeals desk" for small billing companies at $25–$40 per appeal worked [Our estimate].

**Legal structure of the fee (critical).** Medicare's anti-reassignment rule (42 CFR 424.73(b)(3)) lets Medicare pay a *billing agent* only if the agent's compensation "is not related in any way to the dollar amounts billed or collected" and "is not dependent upon the actual collection of payment" [Fact, eCFR]. That condition applies when the agent *receives* the payment. Our design keeps all payer money flowing to the practice's account and bills a service fee. This is the common industry workaround [Assumption — must be confirmed by healthcare counsel]. Separately, some states' fee-splitting laws restrict percentage-based arrangements between licensed professionals and unlicensed firms [Fact as flagged by HBMA via competitive research; we could not re-open the HBMA article, which now returns 404]. The OIG's compliance guidance for third-party billing companies has long flagged percentage arrangements as raising upcoding risk [Assumption — recalled; verify]. **Plan:** pay ~$5–10k for a healthcare-regulatory opinion before launch; for Medicare/Medicaid claims, and in states counsel flags, use flat per-claim fees ($35–$60 per appeal worked) instead of a percentage.

**Unit economics (per $1,000 recovered at a 20% fee = $200 revenue)** [Our estimate]:
- Billing-specialist time: ~1.5 hrs per successful appeal × $35/hr loaded, spread across wins and losses → ~$70
- LLM/API, clearinghouse and hosting: ~$5
- QA/compliance overhead: ~$10
- **Gross margin ≈ 55–65%**
- At scale, operating margin 20–35% after sales, compliance (SOC 2, insurance) and management [Our estimate].

## 6. Customer acquisition

- **First 10:** founder-led outreach to 200 PT and dermatology practices in 2–3 states. Offer a free aged-A/R audit with a written dollar estimate in 7 days. Use personal networks, PM-consultant referrals and LinkedIn messages to practice administrators. Expect a 5–8% audit-acceptance rate and 40–50% audit-to-contract conversion [Assumption].
- **First 100:** (1) partner with 3–5 small billing companies that want an "aged A/R desk" without hiring; (2) sponsor or speak at state APTA / dermatology society meetings; (3) publish payer-specific appeal guides (SEO) and case studies; (4) a referral fee of 10% of year-one fees to practice consultants.
- **First 1,000:** probably *only* via channels: PM-vendor marketplaces (WebPT, ModMed, Tebra), group-purchasing for independent practices, and billing-company white-label. Direct sales alone will not get there for a solo founder.

**Google Ads verdict: limited.** We found no reliable CPC for "denial management" keywords this session. Overall Google Ads average CPC was about $5.26 in 2025 and $5.42 in the 2026 report, and business-services cost per lead was about $103.54 [Fact as summarised from WordStream/Search Engine Land search results; tables not read directly]. Medical-billing terms compete with thousands of outsourcers, so we assume a $15–40 CPC [Assumption]. Use small, high-intent campaigns ("aged A/R recovery", "insurance denial appeal service") only after the outbound offer is proven. **Meta Ads verdict: no** for acquisition; possibly retargeting.

**CAC and payback** [Our estimate]: blended CAC $1,500–3,000 per practice (consistent with the competitive pass's $1–3k estimate). Gross profit from the first clean-up project (~$10k fee × 60%) ≈ $6k, so **payback is 2–5 months**. This is the strongest feature of the idea.

## 7. MVP development

- **Smallest useful product:** a spreadsheet-grade pipeline plus a human. Parse 835 files and A/R CSVs; classify by CARC/RARC (*claim adjustment reason codes*, the standard denial codes); compute appeal deadlines; generate appeal letters from templates plus LLM drafting; produce a weekly recovered-dollars report.
- **Essential features:** 835 parser; denial-reason classifier; appeal-deadline calculator; letter generator with payer-policy citations; work queue; recovered-dollar ledger tied to payment posting; audit log.
- **Deliberately excluded:** payer-portal bots (fragile, terms-of-service risk), real-time claim scrubbing, EHR write-back, patient billing.
- **Tech stack:** Python/TypeScript, Postgres, a HIPAA-eligible cloud (AWS/GCP under a BAA), Claude or another LLM via a HIPAA-eligible endpoint (BAA required), a clearinghouse account (Availity, Office Ally or Claim.MD) through the practice's credentials.
- **Data access:** practice-granted read access to the PM system or exports, clearinghouse 835s, and chart notes for appeals. A **Business Associate Agreement (BAA)** is mandatory.
- **Build time with Claude Code:** demo in ~2 weeks; a reliable, auditable paid product in ~6–10 weeks, mostly spent on edge cases per payer and PM system [Our estimate].
- **Costs:** build $3–8k (founder time plus tools, a compliance-ready cloud, legal templates); legal opinion $5–10k; running cost $500–1,500/month at pilot scale; SOC 2 Type I (via Vanta/Drata plus an auditor) ~$15–25k in year 2 [Our estimate].
- **Security/legal:** HIPAA Privacy and Security Rules; HIPAA Security Rule amendments are now projected for July 2027 [Fact, Holland & Knight via batch F]; state fee-splitting and Medicare reassignment rules (Section 5); errors-and-omissions insurance; never submit anything without human sign-off.

## 8. Financial potential (scenario model, not a forecast)

ARPA = average monthly revenue per practice, blending clean-up fees (amortised) and retainers. Gross profit = MRR × delivery margin − infrastructure. Operating profit excludes founder salary.

**Conservative** (monthly figures at the month shown, US$)

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $1,000 | $2,000 | $1,000 | $300 | $0 | $900 | $-100 |
| 6 | 5 | $1,100 | $5,500 | $1,500 | $400 | $0 | $2,900 | $1,400 |
| 12 | 12 | $1,200 | $14,400 | $2,000 | $700 | $3,000 | $7,940 | $2,940 |
| 24 | 30 | $1,200 | $36,000 | $3,000 | $1,200 | $9,000 | $20,400 | $8,400 |
| 36 | 55 | $1,300 | $71,500 | $4,000 | $1,800 | $15,000 | $41,100 | $22,100 |

**Base**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $1,200 | $3,600 | $1,500 | $300 | $0 | $1,860 | $360 |
| 6 | 8 | $1,300 | $10,400 | $2,500 | $500 | $2,000 | $5,740 | $1,240 |
| 12 | 20 | $1,400 | $28,000 | $4,000 | $900 | $6,000 | $15,900 | $5,900 |
| 24 | 55 | $1,500 | $82,500 | $7,000 | $1,800 | $18,000 | $47,700 | $22,700 |
| 36 | 110 | $1,600 | $176,000 | $10,000 | $3,000 | $32,000 | $102,600 | $60,600 |

**Optimistic**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 4 | $1,400 | $5,600 | $2,000 | $400 | $0 | $3,072 | $1,072 |
| 6 | 12 | $1,500 | $18,000 | $4,000 | $700 | $4,000 | $10,460 | $2,460 |
| 12 | 35 | $1,700 | $59,500 | $8,000 | $1,500 | $12,000 | $35,390 | $15,390 |
| 24 | 100 | $1,800 | $180,000 | $15,000 | $3,000 | $32,000 | $108,600 | $61,600 |
| 36 | 220 | $2,000 | $440,000 | $25,000 | $5,500 | $60,000 | $267,300 | $182,300 |

**Assumptions** [all Assumption / Our estimate]: delivery margin 60% (62% optimistic); 8–12 audit offers accepted per 100 qualified outreach contacts; 40–50% audit-to-contract; monthly logo churn 2.5% (conservative), 2% (base), 1.5% (optimistic), already netted into customer counts; clean-up fee ~$10k per practice in year one, amortised; retainer $500–1,200/mo; CAC $1,500–3,000; payer recoveries arrive 30–90 days after appeal, so cash lags revenue by 1–3 months.

**Initial capital required:** ~$20–35k (build, legal opinion, insurance, 3–4 months of the pilot specialist's wages before recoveries are paid) [Our estimate]. **Break-even** (excluding founder pay): month ~4–6 in base. $1M ARR (~$83k MRR) is reached around month 24 in base, month 14–15 in optimistic, and not within 36 months in conservative.

## 9. Risks and failure scenarios

1. **Competition squeezes in from both sides.** Funded AI players (Amperos $16M, Joyful $22M) above, EHR-native automation (athenahealth "available now") inside the systems, and $49/mo software below. **Likelihood: high.**
2. **The aged pool is mostly dead.** Appeal deadlines (Medicare 120 days; commercial often 60–180 days) mean that written-off claims older than ~6 months are often unrecoverable, so the first project is smaller than the pitch implies.
3. **Legal structure.** Percentage fees can breach Medicare reassignment if mishandled, and state fee-splitting rules vary. Wrong structure means clawbacks or licensing complaints.
4. **Biller conflict.** Outsourced billers may block access or claim that finding missed money embarrasses them.
5. **Service-business ceiling.** Labour scales linearly. Gross margin stays at 55–65%, not 80%+, and valuation multiples will be service-like.
6. **Data access.** Every PM system exports differently, and payer portals ban bots.

**Abandon if:**
- fewer than 3 of the first 10 audited practices sign within 60 days;
- the overturn rate on worked denials is below 30%, or recovered dollars per practice are below $15k in the first 90 days;
- counsel says neither a percentage nor a per-claim structure is workable in the 2–3 launch states;
- athenahealth/ModMed/WebPT ship a "one-click aged A/R recovery" service for small practices at under 10% of recoveries.

## 10. Scores

| Criterion (weight) | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 8 | 8 | Unchanged; denials are an executive-level issue |
| Willingness to pay (15) | 7 | 6 | Contingency is proven, but appeal windows cap the recoverable pool and $49/mo software anchors expectations |
| Market size / growth (15) | 8 | 6 | Our realistic market is the small-practice *service* slice, not the RCM industry |
| Competitive opportunity (10) | 4 | 4 | Joyful Health ($22M) and athenahealth's live denial automation are new entries, offset by the still-open done-for-you small-practice niche |
| MVP speed / feasibility (10) | 5 | 5 | Demo fast; reliable PM/payer edge cases plus a BAA take 6–10 weeks |
| Acquisition feasibility (10) | 5 | 5 | Free-audit offer works; paid channels weak |
| Margins / recurring (10) | 6 | 5 | Human-heavy service at 55–65% gross margin; clean-up revenue is partly one-off |
| Timing (5) | 7 | 6 | Strong AI tailwind, but the window before EHR-native tools is closing |
| Defensibility (5) | 3 | 3 | Playbooks and community trust only |
| Capital efficiency (5) | 6 | 6 | Fast payback, low capital |
| **Weighted total (Σ score × weight / 10)** | **62.5** | **56.5** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 6 |
| Potential to reach $1M ARR | 6 |
| Potential for a $100M company | 3 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 5 |

## 11. Sources

1. Competitive research file: research/02-competitive-research/group-3-healthcare-insurance-legal.md (Idea 22 section)
2. McKinsey, "Agentic AI and the race to a touchless revenue cycle" (9 Jan 2026): https://karriere.mckinsey.de/industries/healthcare/our-insights/agentic-ai-and-the-race-to-a-touchless-revenue-cycle
3. L.E.K., 2025 US Health System Executive Survey Part 2: https://ask.lek.com/sites/default/files/insights/pdf-attachments/us-hc-sys-exec-survey-pt-2-fin-divide-ei.pdf
4. L.E.K., How AI Is Reshaping the HCIT Landscape (29 Sep 2026): https://www.lek.com/insights/tech-enabled-services-and-healthcare-it/how-ai-reshaping-hcit-landscape
5. Bain/KLAS, Healthcare IT investment: https://www.bain.com/insights/healthcare-it-investment-ai-moves-from-pilot-to-production/
6. Deloitte, 2026 US Health Care Executive Outlook: https://www.deloitte.com/us/en/insights/industry/health-care/life-sciences-and-health-care-industry-outlooks/2026-us-health-care-executive-outlook.html
7. Oliver Wyman, Administrative Costs Are Too High: https://www.oliverwyman.com/our-expertise/insights/2025/jan/how-to-reduce-administrative-costs-healthcare.html
8. Fierce Healthcare, Amperos $16M Series A: https://www.fiercehealthcare.com/ai-and-machine-learning/amperos-health-secures-16m-series-funding-announces-industrys-new-first-ai
9. HLTH, Amperos Series A: https://hlth.com/insights/news/amperos-health-secures-16m-series-a-led-by-bessemer-to-scale-ai-denial-management-platform
10. Built In, Joyful Health raises $22M (20 Apr 2026): https://builtin.com/articles/joyful-health-raises-22m-funding-20260420
11. HIT Consultant, Ember $4.3M: https://hitconsultant.net/2025/11/19/ember-raises-4-3m-to-cut-healthcare-denials/
12. MobiHealthNews, Cofactor AI $4M: https://www.mobihealthnews.com/news/cofactor-ai-secures-4m-funding-combating-claims-denials
13. TechTarget, Athenahealth unveils over 80 revenue cycle AI features (4 Jun 2026): https://www.techtarget.com/revcyclemanagement/news/366643899/Athenahealth-unveils-over-80-revenue-cycle-AI-features
14. Becker's, A third player enters the AI arms race: https://www.beckershospitalreview.com/finance/revenue-cycle-management/a-third-player-enters-the-ai-arms-race/
15. Medical Economics, What independent practices get wrong when they hire a billing company: https://www.medicaleconomics.com/view/what-independent-practices-get-wrong-when-they-hire-a-billing-company
16. Medical Economics, Where AI actually helps in medical billing: https://www.medicaleconomics.com/view/where-artificial-intelligence-actually-helps-in-medical-billing-and-revenue-cycle-management-and-where-it-doesn-t
17. Carepatron, medical billing service costs: https://www.carepatron.com/blog/how-much-do-medical-billing-services-cost/
18. Capterra listings: DenialMD https://www.capterra.com/p/10048089/DenialMD/ ; BillingBench https://www.capterra.com/p/10045801/BillingBench/ ; Clearly Claims https://www.capterra.com/p/10044636/Clearly-Claims/
19. HBMA, percentage-based medical billing (cited in competitive research; returned 404 on 2 Dec 2026): https://www.hbma.org/rcmadvisor/january-february-2026-volume-31-issue-2/percentage-based-medical-billing
20. eCFR, 42 CFR 424.73 (prohibition of assignment; billing-agent conditions): https://www.ecfr.gov/current/title-42/part-424/section-424.73
21. eCFR, 42 CFR 405.942 (time frame for filing a redetermination): https://www.ecfr.gov/current/title-42/section-405.942
22. Holland & Knight, HIPAA Security Rule amendments projected for July 2027: https://hklaw.com/en/insights/publications/2026/07/hipaa-security-rule-amendments-now-projected-for-july-2027
23. WordStream 2026 Google Ads benchmarks (summary via search; page blocked): https://www.wordstream.com/blog/2026-google-ads-benchmarks
24. Search Engine Land, Google Ads costs rising (2025 CPC/CPL summary via search): https://searchengineland.com/google-ads-costs-rising-but-conversion-rates-improved-in-2025-477927
