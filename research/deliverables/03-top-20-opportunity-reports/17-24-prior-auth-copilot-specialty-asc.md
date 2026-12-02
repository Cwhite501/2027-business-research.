# #17 (overall rank 22 of 65, weighted score 53.0/100) — "AuthDesk": prior-authorization packet and appeal service for independent specialty practices and surgery centers

**Idea ID:** 24 | **Weighted score:** 53 / 100 after red-teaming (we'll finalise; the competitive pass gave 60.5) | **Verdict in one sentence:** The pain is extreme and well documented, but this is one of 2026's most heavily funded corners of healthcare AI. athenahealth already runs AI prior-auth voice agents and a nationwide electronic prior-auth link with Humana, and the January 2027 payer APIs will commoditise the "submit" step. A solo founder should enter only as a narrow, done-for-you documentation-and-appeal service in one specialty, ideally as an add-on to idea #22 rather than a standalone company.

---

## 1. Business concept

**What it does.** *Prior authorization (PA)* means the insurer must approve a test, drug or procedure before it is done, or it won't pay. Specialty practices (orthopedics, spine, pain, imaging, ambulatory surgery centers, known as *ASCs*) submit hundreds of these a month. Staff look up whether PA is needed, collect chart notes, fill in payer forms or portals, chase status, and appeal denials.

AuthDesk takes the scheduled-procedure list each morning and does the following:
1. Checks each payer's PA rule for the procedure code.
2. Assembles a "packet": the right clinical notes, imaging reports, failed-conservative-therapy evidence and payer criteria citations.
3. Has a trained PA specialist submit it (portal, fax or, from 2027, the payer's FHIR API where available).
4. Tracks status and drafts peer-to-peer prep notes and appeal letters when the payer says no.

In the six WISeR states (see below), we also prepare documentation for traditional Medicare's new PA requirements on 17 services.

**A worked example (illustrative).** *Tom, administrator of "Summit Spine & Pain", 7 physicians plus an ASC in Texas (a WISeR state).* Summit handles ~900 PAs a month [Assumption] with 4 PA coordinators (~$48k each loaded [Assumption]). Denials and delays push ~3% of cases to be rescheduled [Assumption]. Tom buys AuthDesk for the ASC's procedures and the clinic's WISeR-covered services (skin substitutes, nerve stimulators, epidural steroid injections, as applicable [Assumption: check the current WISeR service list]). We handle ~250 packets a month at $40 each ($10,000/mo), and Tom redeploys one coordinator. He is buying turnaround speed and fewer reschedules, not software.

## 2. Market opportunity

**Regulatory drivers (re-verified).**
- **CMS-0057-F** (the CMS Interoperability and Prior Authorization Final Rule): impacted payers (Medicare Advantage, Medicaid/CHIP managed care, ACA exchange plans on the federal marketplace) had to meet decision timeframes of 72 hours (urgent) and 7 days (standard), give specific denial reasons, and publish PA metrics from 2026. They must stand up FHIR-based PA APIs by **1 Jan 2027** [Fact, Insurance Business, Oct 2026; CMS fact sheet]. The rule does **not** cover commercial fully insured or self-insured employer plans [Fact, same]. CMS estimates **$15B savings over 10 years**, and ~365 parent organisations are subject to it [Fact, Insurance Business citing CMS].
- **Payer readiness is poor:** TechTarget reports "few payers are ready for looming electronic prior authorization deadline" [Fact, headline, TechTarget, Nov 2026].
- **WISeR:** Medicare PA or pre-payment review for 17 services in NJ, OH, OK, TX, AZ and WA from 1 Jan 2026, run by vendors paid on savings; a 6-year model [Fact, CMS FAQ / KFF]. CMS delayed one service (PILD) [Fact, ACR]. Bloomberg Government reports internal plans to expand the model nationwide [Fact, headline, BGov]. A bill to ban the model was introduced 2 Dec 2025 [Fact]; its status is unknown.
- **Burden is still rising:** MGMA's 2026 Regulatory Burden Report found 90% of practices said PA burden increased in the prior 12 months, and a September 2026 MGMA poll found 44% said PA turnaround got *slower* in 2026 [Customer demand evidence, MGMA via Insurance Business].
- **Unit cost:** CAQH Index 2023 puts a manual PA at $10.97 vs $5.79 fully electronic [Fact, via Insurance Business]. The transaction-cost savings per PA are small. The real value is staff time, reschedules and denials.

**Total vs. our addressable market (bottom-up).**
- Industry: US healthcare admin cost of $2.2T by 2035 [Consulting forecast, Oliver Wyman]; PA is a top-3 provider AI use case [Fact, Bain/KLAS survey].
- Our segment: independent orthopedic, spine, pain, imaging, GI and cardiology practices plus independent ASCs not on Epic or athena: ~8,000–15,000 organisations [Our estimate; verify via ASCA and specialty-society counts].
- × ~$18k/yr average ≈ **$145–270M/yr** theoretical [Our estimate]. Realistic for us in 3 years: 30–140 customers ≈ **$0.5–3.5M ARR** [Our estimate].

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| L.E.K. | How AI Is Reshaping the HCIT Landscape (2026 US Healthcare IT Investment Survey) | 29 Sep 2026 | https://www.lek.com/insights/tech-enabled-services-and-healthcare-it/how-ai-reshaping-hcit-landscape | "Eligibility verification and prior authorization automation… lead expansion intent"; buyers favour established vendors [Fact, survey n=136] | Demand confirmed; **contradicting**: incumbents preferred, so avoid hospitals |
| McKinsey | Agentic AI and the race to a touchless revenue cycle | 9 Jan 2026 | https://karriere.mckinsey.de/industries/healthcare/our-insights/agentic-ai-and-the-race-to-a-touchless-revenue-cycle | 30–60% lower cost-to-collect possible [Consulting forecast] | PA packet assembly named as an RCM AI use case |
| Bain / KLAS | Healthcare IT investment: AI moves from pilot to production | Oct 2025 | https://www.bain.com/insights/healthcare-it-investment-ai-moves-from-pilot-to-production/ | PA among the top provider AI use cases [Fact, survey] | Buyers are actively purchasing |
| Oliver Wyman | Administrative Costs Are Too High — Healthcare Can Fix That | Jan 2025 | https://www.oliverwyman.com/our-expertise/insights/2025/jan/how-to-reduce-administrative-costs-healthcare.html | $2.2T admin costs by 2035 [Consulting forecast] | Long-run demand for admin automation |
| A&M / L.E.K. (batch E synthesis) | — | 2026 | (batch E notes) | White space is independent and PE-backed specialty groups, not health systems | Matches our segment |

**Independent cross-check.** MGMA data (above) and the rush of venture funding both confirm severe pain. CMS's own savings estimate confirms the scale.

**Contradicting evidence.** The pain is real, but the *solution* is being built into the infrastructure: payer FHIR APIs (2027), EHR-native features (athenahealth: AI voice agents placing more than 23,000 PA calls a month; a nationwide electronic PA expansion with Humana across 180,000+ clinicians announced 3 Nov 2026 [Fact, vendor-reported, via search summary]), and payer-side AI (Cohere, Anterior). Each wave removes some of the manual work we would sell.

## 3. Customer profile

- **Exact customer:** independent orthopedic/spine/pain/imaging groups of 3–25 physicians and independent ASCs, ideally in WISeR states, on ModMed, NextGen, eClinicalWorks, AdvancedMD or similar (not Epic or athena, where native tools exist).
- **Decision-maker:** practice administrator or ASC administrator; the CFO in larger groups; physician owners sign off.
- **How often they feel it:** daily. Every scheduled procedure needs a PA check; delays cancel surgeries.
- **What they spend today:** PA coordinators (often 1 per 2–3 physicians [Assumption]) and outsourced PA vendors (prices not public). Possibly an RCM vendor.
- **Where to reach them:** ASCA (Ambulatory Surgery Center Association) and state ASC societies, AAOE (orthopedic executives), spine and pain societies, MGMA, ModMed/NextGen user communities, and the payer-relations consultants who advise ASCs.

## 4. Product and differentiation

**What we build:** a PA rules library per payer and procedure (starting with one specialty in 2–3 states), a packet builder that pulls notes from EHR exports, a work queue for human specialists, status tracking, and appeal-letter drafting. Later: FHIR CRD/DTR/PAS connectors (the HL7 *Da Vinci* standards behind the 2027 APIs) where payers are live.

**Competitor table**

| Name | Price | Strengths | Weaknesses (for our segment) |
|---|---|---|---|
| athenahealth Authorization Management + athenaPayer | Bundled | AI voice agents for PA calls; Humana ePA nationwide; "available now" [Fact, vendor-reported] | Only for athena clients |
| Silna Health | Not public | $27M total; specialty practices; predicts PA denials [Fact, competitive research] | Funded and moving down-market |
| TriFetch | Not public | $1.9M pre-seed (Apr 2026); explicitly independent specialty clinics [Fact] | Early-stage; same target as us |
| ClarityCare ("Electra") | Not public | $16.5M (Oct 2026) [Fact] | Funded |
| Humata Health | Not public | $25M (2024); also a WISeR vendor on the payer/Medicare side [Fact/[S]] | Plays both sides |
| Develop Health, Forus ($150M at $3B), CoverMyMeds, Surescripts | Not public | Medication PA dominance | Drugs, not procedures |
| Waystar Auth Accelerate, Availity, Experian | Not public | Clearinghouse distribution | Enterprise focus |
| Outsourced PA services (offshore BPOs) | Often per-auth or per-FTE (not public) | Cheap labour | Quality and turnaround vary |

**Why switch:** practices off the big EHRs get speed and fewer reschedules without hiring. We are paid per packet, so the cost scales with volume.

**What incumbents could copy:** everything. ModMed/NextGen will add Da Vinci PAS and AI documentation over 2027–28. Defensibility would come only from payer-by-procedure approval data and specialty workflow depth.

## 5. Business model

- **Per-packet:** $35–$45 per PA submitted and tracked; $75 per appeal or peer-to-peer prep packet [Our estimate; the competitive pass suggested $25–75].
- **Or per provider:** $350–$500 per physician per month for unlimited routine PAs in the chosen specialty [Our estimate].
- **ASC add-on:** $1,000/mo for the surgery-schedule "no auth, no case" check.
- **Unit cost per packet:** specialist time 12–20 min at $25–30/hr ≈ $6–10; LLM and infrastructure ≈ $0.50; QA ≈ $2. That is roughly $9–13, so **gross margin ≈ 60–70%** at $40. A blended 55–63% after idle capacity [Our estimate]. Operating margin 15–25% at scale (compliance, SOC 2, security reviews).

## 6. Customer acquisition

- **First 10:** pick orthopedics/spine/pain in 2 WISeR states (e.g., TX and OH). Founder-led outreach to ~150 practice/ASC administrators with an offer: "we'll handle your next 50 PAs free and show turnaround time". Use ASC society events. Expect long sales cycles (1–3 months [Fact-ish: competitive research estimate]) and security questionnaires.
- **First 100:** partnerships with ASC management companies and billing firms (one contract covers many centres); ModMed/NextGen marketplace listings; content on WISeR documentation requirements per service (SEO); referral programme with practice consultants.
- **First 1,000:** only via channel (EHR marketplaces, RCM companies white-labelling our desk). Unlikely for a solo founder before EHR-native features erode the need.

**Google Ads verdict: weak.** No CPC data for "prior authorization services". The overall average is ~$5.26–$5.42 [Fact, WordStream summary]; healthcare RCM terms are likely higher [Assumption $15–40]. The buyer is an administrator who buys through referrals and peers. **Meta Ads: no.**

**CAC and payback** [Our estimate]: CAC $3,000–6,000 (sales cycle, security review, pilot labour). At ~$900/mo gross profit per customer, **payback is 4–7 months**.

## 7. MVP development

- **Smallest useful product:** a human-run service with an internal tool: payer-rule lookup for ~50 procedure codes × top 8 payers in one state; packet generator from uploaded notes; tracking board; appeal templates.
- **Essential:** rules library with sources and dates; document extraction from PDFs and EHR exports; criteria-to-evidence matching (LLM); queue and SLA tracking; audit trail; BAA-compliant hosting.
- **Excluded:** payer-portal bots (terms-of-service risk), drug PA, full EHR integration, FHIR PAS until payers prove readiness.
- **Stack:** TypeScript/Python, Postgres, HIPAA-eligible cloud, LLM under a BAA, OCR (e.g., AWS Textract under a BAA), fax API (e.g., HIPAA-compliant e-fax) for payers still on fax.
- **Data access:** read access to schedule and chart notes (exports or EHR user accounts granted by the practice), payer portal credentials held by the practice's staff (we act as their workforce under a BAA).
- **Build time with Claude Code:** demo 2–3 weeks; reliable paid service 8–12 weeks, because the rules library and documentation accuracy need validation [Our estimate].
- **Costs:** build $5–10k; legal/BAA/compliance templates $3–5k; running costs $600–1,500/mo; SOC 2 within 12–18 months ~$15–25k.
- **Regulatory:** HIPAA; WISeR vendor rules are on the Medicare side, so the provider stays responsible for submissions. We never make clinical judgements; physicians attest to medical necessity.

## 8. Financial potential (scenario model, not a forecast)

**Conservative** (monthly figures at the month shown, US$)

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 1 | $1,200 | $1,200 | $1,500 | $400 | $0 | $260 | $-1,240 |
| 6 | 3 | $1,200 | $3,600 | $2,000 | $500 | $0 | $1,480 | $-520 |
| 12 | 7 | $1,300 | $9,100 | $2,500 | $800 | $3,000 | $4,205 | $-1,295 |
| 24 | 18 | $1,400 | $25,200 | $3,500 | $1,300 | $8,000 | $12,560 | $1,060 |
| 36 | 30 | $1,400 | $42,000 | $4,000 | $1,800 | $12,000 | $21,300 | $5,300 |

**Base**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $1,300 | $2,600 | $2,000 | $400 | $0 | $1,160 | $-840 |
| 6 | 5 | $1,400 | $7,000 | $3,000 | $600 | $2,000 | $3,600 | $-1,400 |
| 12 | 13 | $1,500 | $19,500 | $4,500 | $1,000 | $7,000 | $10,700 | $-800 |
| 24 | 38 | $1,600 | $60,800 | $8,000 | $2,000 | $20,000 | $34,480 | $6,480 |
| 36 | 70 | $1,700 | $119,000 | $11,000 | $3,200 | $35,000 | $68,200 | $22,200 |

**Optimistic**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $1,500 | $4,500 | $2,500 | $500 | $0 | $2,335 | $-165 |
| 6 | 8 | $1,600 | $12,800 | $5,000 | $900 | $4,000 | $7,164 | $-1,836 |
| 12 | 24 | $1,800 | $43,200 | $9,000 | $1,800 | $14,000 | $25,416 | $2,416 |
| 24 | 70 | $2,000 | $140,000 | $18,000 | $3,800 | $40,000 | $84,400 | $26,400 |
| 36 | 140 | $2,100 | $294,000 | $28,000 | $6,500 | $75,000 | $178,720 | $75,720 |

**Assumptions** [all Assumption / Our estimate]:
- ARPA reflects a partial-scope start (one service line), e.g. ~35–45 packets/mo at $40.
- Delivery margin 55–63%.
- Monthly logo churn 2–3%. This is higher than typical because EHR-native features will pull customers away from 2027–28.
- Pilot-to-paid 30–40%; CAC $3–6k.

**Initial capital required:** ~$30–45k (build, compliance, specialist wages during pilots, security reviews) [Our estimate]. **Break-even** (excluding founder pay): around month 14–18 in base. $1M ARR is reached around month 30 in base, ~month 20 in optimistic, and not reached in conservative.

## 9. Risks and failure scenarios

1. **Crowding and funding gap:** at least six funded start-ups (Silna, TriFetch, ClarityCare, Humata, Develop, Forus) plus athenahealth's live agents. VC-backed rivals can price below cost.
2. **Infrastructure commoditisation:** FHIR PA APIs from 2027 and Da Vinci in EHRs shrink the manual steps. Payer unreadiness delays this, but probably only by 12–24 months.
3. **Political binary on WISeR:** the model could be expanded (upside) or banned (downside).
4. **Clinical-documentation liability:** a wrong packet could deny a patient care. Human and physician sign-off are needed.
5. **Long sales cycles and security reviews** eat a solo founder's time.

**Abandon if:**
- fewer than 5 design partners in one specialty sign within 45 days;
- the target practices' EHR vendor (ModMed/NextGen/eCW) announces native AI PA plus PAS for 2027;
- WISeR is cancelled *and* MA payers' APIs are live and working for our specialty;
- packet approval rate is no better than the practice's own baseline after 60 days.

## 10. Scores

| Criterion (weight) | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 9 | 9 | MGMA: 90% say burden rose; 44% say turnaround slower |
| Willingness to pay (15) | 7 | 6 | Pain is clear, but small-practice software WTP is unproven; the per-transaction saving is only ~$5 |
| Market size / growth (15) | 8 | 7 | Our slice (non-Epic/non-athena specialty, independent) is smaller |
| Competitive opportunity (10) | 3 | 2 | athenahealth's live AI PA agents and Humana ePA (Nov 2026) on top of six funded start-ups |
| MVP speed / feasibility (10) | 4 | 3 | Rules library plus clinical documentation accuracy plus BAAs is slow to make reliable |
| Acquisition feasibility (10) | 4 | 4 | Long cycles and security reviews |
| Margins / recurring (10) | 6 | 5 | Service-heavy |
| Timing (5) | 7 | 6 | 2027 API deadline helps briefly, then commoditises |
| Defensibility (5) | 3 | 2 | EHR-native features erode it |
| Capital efficiency (5) | 5 | 4 | Longer path to break-even |
| **Weighted total (Σ score × weight / 10)** | **60.5** | **53.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 3 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 6 |

## 11. Sources

1. Competitive research file: research/02-competitive-research/group-3-healthcare-insurance-legal.md (Idea 24)
2. Batch F regulatory notes (CMS-0057-F, WISeR): research/01-source-notes/batch-F-regulatory-and-independent.md
3. CMS fact sheet, CMS-0057-F: https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f
4. Insurance Business, Health plans have 10 weeks to meet the prior-auth API deadline (MGMA, CAQH, CMS figures): https://www.insurancebusinessmag.com/us/news/benefits/health-plans-have-10-weeks-to-meet-the-prior-auth-api-deadline-and-the-burden-hasnt-eased-yet-594390.aspx
5. CMS WISeR FAQ: https://www.cms.gov/priorities/innovation/files/document/wiser-model-frequently-asked-questions
6. KFF, Examining the Potential Impact of Medicare's New WISeR Model: https://www.kff.org/medicare/examining-the-potential-impact-of-medicares-new-wiser-model/
7. ACR, CMS issues updated guidance on WISeR model: https://www.acr.org/News-and-Publications/2026/cms-issues-updated-guidance-on-wiser-model
8. Bloomberg Government, Medicare's plan to expand AI program criticized as overreach: https://news.bgov.com/health-law-and-business/medicares-plan-to-expand-ai-program-criticized-as-overreach
9. Georgetown CHIR on WISeR: https://medicare.chir.georgetown.edu/new-cms-wiser-model-revives-concerns-of-prior-authorization-and-artificial-intelligence/
10. TechTarget, Athenahealth unveils over 80 revenue cycle AI features (4 Jun 2026): https://www.techtarget.com/revcyclemanagement/news/366643899/Athenahealth-unveils-over-80-revenue-cycle-AI-features
11. Business Wire, athenahealth 80 AI-native RCM features: https://businesswire.com/news/home/20260603429867/en/athenahealth-Raises-the-Bar-on-Revenue-Cycle-Management-Performance-with-80-AI-native-Features-Designed-to-Eliminate-Manual-Revenue-Cycle-Work
12. athenahealth, athenaPayer and prior authorization: https://athenahealth.com/resources/blog/athenapayer-modernizing-prior-authorization
13. Sovereign Magazine, TriFetch $1.9M: https://www.sovereignmagazine.com/article/trifetch-1-9m-ai-specialty-clinics
14. MedCity News, ClarityCare raises $16.5M: https://medcitynews.com/2026/10/claritycare-raises-16-5m-to-speed-up-prior-authorizations/
15. L.E.K., How AI Is Reshaping the HCIT Landscape: https://www.lek.com/insights/tech-enabled-services-and-healthcare-it/how-ai-reshaping-hcit-landscape
16. McKinsey, Agentic AI and the race to a touchless revenue cycle: https://karriere.mckinsey.de/industries/healthcare/our-insights/agentic-ai-and-the-race-to-a-touchless-revenue-cycle
17. Bain/KLAS: https://www.bain.com/insights/healthcare-it-investment-ai-moves-from-pilot-to-production/
18. Oliver Wyman: https://www.oliverwyman.com/our-expertise/insights/2025/jan/how-to-reduce-administrative-costs-healthcare.html
19. WordStream 2026 Google Ads benchmarks (via search summary): https://www.wordstream.com/blog/2026-google-ads-benchmarks
