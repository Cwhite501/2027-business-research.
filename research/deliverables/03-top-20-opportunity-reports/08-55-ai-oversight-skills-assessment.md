# #08 (overall rank 8 of 65, weighted score 55.5/100) — CatchCheck: "catch the AI's mistakes" oversight-skills assessment for staffing agencies and HR teams

**Idea ID:** 55 | **Weighted score:** 55.5 / 100 after red-team (competitive pass: 62.0 weighted) | **Verdict in one sentence:** The seeded-error test format is a real gap and cheap to test, but large assessment vendors (Workera at under $5 per participant, CodeSignal, TestGorilla) launched "AI fluency" products in 2026 and can add an error-spotting module easily, so this is a fast validation bet, not a durable company.

> **Red-team summary.** The earlier pass found no vendor selling a seeded-error test as its core product. That still appears true. But during 2026:
> - **Workera** launched an AI Readiness Index Bundle, "less than $5 per participant".
> - **CodeSignal** released role-specific AI literacy assessments (July 2026).
> - **TestGorilla** launched AI fluency tests (March 2026).
> - **Udemy** offers an AI fluency assessment.
> - **Larridin** ($47M raised) lists "AI Fluency" in its platform.
>
> TestGorilla's own survey shows the gap: only **26%** of organisations require candidates to demonstrate independent AI use *and verify results*, and 59% report a "bad AI hire". TestGorilla is positioned to fill that gap itself.
>
> Separately, the EU AI Act's Article 4 AI-literacy duty was **softened** by the Digital Omnibus (Reg. (EU) 2026/1744): deployers must now take measures to "support" literacy rather than "ensure" it. That weakens the compliance hook. Price anchors (<$5 per participant) also cut expected ARPA.

## 1. Business concept

**What it does.** Workers increasingly receive AI-drafted work (a reconciliation, a contract summary, a customer reply, a code snippet) and must decide whether it is right. CatchCheck tests exactly that.

Each assessment presents 6–10 realistic AI outputs for a given role. Each contains 0–3 planted errors: a hallucinated legal citation, a sum that doesn't foot, a policy the AI invented, a date off by a year. The candidate must:
- flag each error;
- explain it;
- choose an action (fix, escalate, accept).

Scoring separates detection rate, false alarms (flagging correct content), and explanation quality. The output is a score report plus an agency-branded "AI-Verified" badge.

**Example customer.**
- **The agency:** Priya runs a 40-recruiter staffing agency placing temporary accounts-payable clerks, paralegals and customer-support reps (about 900 placements a year).
- **The problem:** clients now ask whether temps can be trusted with Copilot.
- **The plan:** CatchCheck Growth at $599/mo for 150 assessments. Priya tests her top 150 candidates a month and markets "AI-Verified" temps at a 5–8% higher bill rate [Assumption].
- **The economics:** if 60 verified placements a month carry an extra $1.50/hour for 400 hours each, that is about $36k/month of extra gross margin [Our estimate; the bill-rate premium is the key hypothesis to validate]. The tool would then pay for itself many times over. If clients won't pay the premium, Priya churns.

## 2. Market opportunity

**Total industry context.**
- [Consulting finding] IBM CHRO Study (21 Sep 2026; 1,500 CHROs, 8,800 employees): about 60% of employees worry AI is eroding their skills. CHROs rank critical thinking first (57%). Secondary coverage says 71% of CHROs call supervising and validating AI the most essential skill, though figures conflict.
- [Consulting finding] KPMG/University of Melbourne Trust in AI 2025: 66% rely on AI output without evaluating accuracy; 56% made mistakes due to AI.
- [Verified] KPMG Q1 2026 Pulse: human validation of agent outputs rose from 22% to 63%.
- [Consulting finding] PwC 2026 AI Jobs Barometer: AI-skill wage premium 62%; jobs requiring AI skills growing about 69% vs 9% overall.
- [Customer demand evidence] TestGorilla 2026 survey of about 2,000 US/UK hiring leaders:
  - 95% list AI competency as a requirement;
  - 59% made a bad AI hire;
  - only 26% require candidates to demonstrate AI use and verify results.

**Realistic addressable market (bottom-up).**
- **Staffing agencies:** [Assumption; ASA has historically cited ~25,000 US staffing firms, not verified this pass] Perhaps 3,000–5,000 place admin, finance, legal or support roles at scale [Our estimate]. At $350/mo ARPA, 4,000 × $4,200 ≈ **$17M ARR pool**.
- **Mid-size employers (200–2,000 staff) using it for internal certification:** much larger in theory, but they buy from LMS and assessment incumbents.
- **Realistic 3-year capture:** 150–380 accounts ≈ **$0.7–2M ARR**. That depends on agencies proving that a bill-rate premium exists.

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| IBM IBV | CHRO Study: "Designing the Thinking Organization" | 21 Sep 2026 | https://newsroom.ibm.com/2026-09-21-new-ibm-chro-study-ai-puts-critical-thinking-at-the-center-of-workforce-priorities | ~60% of employees fear skill erosion; critical thinking is #1 CHRO priority (57%) | Names oversight/validation as the key skill |
| KPMG & Univ. of Melbourne | Trust, Attitudes and Use of AI: Global Study 2025 | 2025 | https://kpmg.com/au/en/insights/artificial-intelligence-ai/trust-in-ai-global-insights-2025.html | 66% don't check AI output; 56% made AI-caused mistakes; 39% have AI training | Quantifies the failure mode the test measures |
| KPMG | Q1 2026 AI Quarterly Pulse | 2026 | https://kpmg.com/us/en/media/news/q1-ai-pulse2026.html | [Verified] Human validation of agent outputs 22% → 63% | More jobs now include "validate the AI" |
| PwC | 2026 Global AI Jobs Barometer | 15 Jun 2026 | https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html | 62% AI-skills wage premium | Employers will pay to verify a skill that commands a premium |
| Gartner | AI-literacy assessment vendor selection note | Jul 2026 | https://www.gartner.com/en/documents/8099397 | Gartner covers AI-literacy assessment as a buying category (paywalled; title-level only) | Category is forming, which also means incumbents are entering |

**Independent cross-check.**
- SHRM Labs frames a "human oversight imperative".
- PeopleManagingPeople explicitly proposes seeded-error tests.
- A Korea Times opinion piece (Nov 2026) and Kore1 (engineering hiring) propose planted-error AI outputs as interview exercises.

The format is being independently converged on. That is good for demand, but bad for exclusivity.

**Contradicting evidence.**
1. Workera prices role-based AI readiness bundles at under $5 per participant.
2. TestGorilla has a free plan.
3. TopResume data cited in search results says 40.8% of hiring managers consider AI use during assessments unacceptable, which shows mixed employer attitudes.
4. EU Art. 4 has been softened.
5. No evidence yet that agency clients pay a premium for "AI-verified" temps.

## 3. Customer profile

- **Exact customer:** owners and operations directors at staffing agencies (10–500 recruiters) placing office, finance, legal-support and customer-service temps; secondarily, L&D (learning and development) leads at 200–2,000-employee firms in finance, insurance and legal.
- **Decision-maker:** agency owner or VP Operations; HR/L&D director at employers.
- **Frequency:** every candidate screen, which means daily for agencies.
- **Current spend:**
  - existing skills tests (Indeed Assessments, TestGorilla, eSkill, Criteria), typically $1–$50 per candidate;
  - Codility from $4,800/yr;
  - HackerRank $165–$375/mo (G2).
- **Where to reach them:**
  - American Staffing Association and Staffing Industry Analysts events and newsletters;
  - Bullhorn Marketplace (ATS, the applicant tracking system; partner terms not verified);
  - LinkedIn groups for staffing owners;
  - SHRM chapters for employers.

## 4. Product and differentiation

**What we build.**
- An item bank of role-specific scenarios (AP clerk, paralegal, support agent, bookkeeper, recruiter, marketing coordinator), with LLM-generated variants and human-validated "answer keys".
- A proctoring-lite candidate player (timed; detects copying and pasting into other tools).
- Scoring with a detection rate and false-alarm rate (signal-detection scoring).
- Benchmarks by role, and a branded certificate.

| Competitor | Price | Strengths | Weaknesses |
|---|---|---|---|
| Workera AI Readiness Index | < $5/participant (bundle) | Adaptive testing, enterprise L&D sales | Knowledge/readiness focus; not seeded-error work samples |
| CodeSignal AI Literacy Assessments | Not public for this module | Simulations, strong brand, role-specific rollout | Enterprise-priced; tech-hiring heritage |
| TestGorilla AI fluency tests | Free plan; paid tiers | SMB self-serve, huge test library, 5-pillar AI-fluency framework | Breadth over depth; could add seeded-error items quickly |
| Codility | From $4,800/yr | AI tasks for business roles | Developer-centric buyers |
| Udemy AI Fluency Assessment | Bundled with Udemy Business | Distribution into L&D | Self-report and knowledge-style |
| Indeed / LinkedIn | Free content | Reach | No dedicated test |
| SHL, Pearson TalentLens (critical thinking) | Enterprise | Psychometric credibility | Not AI-specific (not verified this pass) |

**Why switch.**
- Work-sample realism: catching errors in actual role documents, not answering quiz questions.
- Staffing-agency packaging: candidate badge, client-facing report, Bullhorn integration.
- Two minutes to set up.

**What incumbents could copy.** All of the format. TestGorilla or CodeSignal could ship seeded-error items within a quarter. The only lasting edge would be outcome data showing that scores predict on-the-job error rates, which takes 12+ months to accumulate.

## 5. Business model

| Tier | Price | Includes |
|---|---|---|
| Pay-as-you-go | $12/assessment | Any role, standard report |
| Agency Starter | $299/mo | 50 assessments, branded badge |
| Agency Growth | $599/mo | 150 assessments, Bullhorn integration, client reports |
| Employer (L&D) | $3–$6/employee/yr (min $3,000/yr) | Internal certification, team dashboards |
| Custom role bank | $2,500 one-off | Client-specific scenarios |

- **Gross margin:** about 85% (LLM generation is mostly offline; serving costs are low; item review by a contractor is about 15% of revenue early) [Our estimate].
- **Operating margin:** 20–35% at scale.
- **Cost lines:**
  - psychometrician contractor for validity studies ($5–15k up front [Assumption]);
  - item writers per role;
  - hosting;
  - fair-hiring legal review.

## 6. Customer acquisition

- **First 10:** pilot free with 15 agencies found through LinkedIn and ASA chapters. Offer 30 free assessments plus a client-facing "AI-Verified" one-pager, then measure whether any client pays more.
- **First 100:**
  - a free consumer "Can you catch the AI?" challenge (viral lead magnet with a shareable score);
  - SEO on "AI skills test for [role]";
  - Bullhorn Marketplace listing;
  - staffing podcasts and newsletters;
  - partnerships with 2–3 staffing-industry consultants.
- **First 1,000:** an ATS integration ecosystem (Bullhorn, JobAdder, Greenhouse), an employer L&D channel through LMS partners, and international expansion (UK/EU agencies).

**Channel evaluation.**
- **Google Ads: weak-to-moderate.** [Fact] Median Career & Employment CPC is $5.81, up 12.6% year on year (WordStream/LocaliQ 2026 via Focus Digital). The phrase "AI skills test" mixes job-seeker and employer intent, so many clicks are wasted. Test only exact-match employer phrases.
- **Meta Ads: no for B2B buyers.** Possibly yes for the consumer challenge as a top-of-funnel email list, but that would not reliably convert to agencies.
- **LinkedIn outbound to agency owners: yes.**

**CAC estimate [Assumption].**
- Outbound plus pilots: about 1 close per 6 pilots, about $150 cost per pilot (time and assessments) → about $900 plus $300 tools = **CAC ≈ $1,200**.
- At ARPA $375 and 85% gross margin, payback is about 4 months.

## 7. MVP development

- **Smallest useful product:** 3 roles (AP clerk, paralegal, support agent), 40 scenarios each, a timed candidate player, an auto-scored report, and a PDF badge.
- **Essential features:** randomised item selection; detection and false-alarm scoring; agency branding; a candidate link sent by email or SMS; and a dashboard.
- **Deliberately excluded:** live proctoring and webcam, an adaptive algorithm, an API, multilingual support, and a full ATS integration (use CSV first).
- **Tech stack:** Next.js, Postgres, and an LLM for generating item variants offline, with a human answer-key review. Store no candidate data beyond name, email and score.
- **Build time with Claude Code:** demo in 5–7 days. A reliable paid product needs 3–5 weeks, mainly for item-bank quality and a first validity check (score spread, test-retest reliability on about 100 volunteers).
- **Costs:** about $3–8k including a psychometrician review; monthly operations about $200–$600.
- **Legal and regulatory:**
  - Pre-employment tests must not cause disparate impact (US Title VII / EEOC Uniform Guidelines). Track adverse impact by group where lawful.
  - NYC Local Law 144 may apply if the test is used as an automated decision tool (it is scored automatically). Get counsel review.
  - Illinois HB 3773 (AI in employment, effective 1 Jan 2026).
  - EU candidate data is covered by GDPR.
  - Under the EU AI Act, employment AI is Annex III high-risk from 2 Dec 2027 if AI is used to evaluate candidates. Keep scoring rule-based to reduce that exposure.

## 8. Financial potential (scenario model, not a forecast)

Gross profit = MRR − infrastructure (incl. item-review contractor). Operating profit = gross profit − marketing − staffing (founder salary excluded).

| Scenario | Month | Paying accounts | ARPA ($/mo) | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| Conservative | 3 | 2 | 300 | 600 | 800 | 150 | 1,000 | 450 | −1,350 |
| | 6 | 6 | 300 | 1,800 | 1,200 | 250 | 1,000 | 1,550 | −650 |
| | 12 | 15 | 300 | 4,500 | 1,500 | 500 | 1,500 | 4,000 | 1,000 |
| | 24 | 35 | 300 | 10,500 | 2,500 | 1,000 | 3,000 | 9,500 | 4,000 |
| | 36 | 55 | 300 | 16,500 | 3,000 | 1,500 | 5,000 | 15,000 | 7,000 |
| Base | 3 | 4 | 375 | 1,500 | 1,500 | 250 | 1,500 | 1,250 | −1,750 |
| | 6 | 12 | 375 | 4,500 | 2,500 | 500 | 1,500 | 4,000 | 0 |
| | 12 | 35 | 375 | 13,125 | 4,000 | 1,300 | 3,000 | 11,825 | 4,825 |
| | 24 | 85 | 375 | 31,875 | 8,000 | 3,000 | 10,000 | 28,875 | 10,875 |
| | 36 | 150 | 375 | 56,250 | 12,000 | 5,000 | 18,000 | 51,250 | 21,250 |
| Optimistic | 3 | 8 | 450 | 3,600 | 2,500 | 400 | 1,500 | 3,200 | −800 |
| | 6 | 25 | 450 | 11,250 | 5,000 | 1,100 | 3,000 | 10,150 | 2,150 |
| | 12 | 70 | 450 | 31,500 | 8,000 | 3,000 | 8,000 | 28,500 | 12,500 |
| | 24 | 200 | 450 | 90,000 | 20,000 | 8,000 | 28,000 | 82,000 | 34,000 |
| | 36 | 380 | 450 | 171,000 | 30,000 | 15,000 | 55,000 | 156,000 | 71,000 |

**Assumptions:**
- [Assumption] 1 in 6 pilots converts.
- [Assumption] 3% monthly churn (agencies are cyclical).
- [Assumption] CAC $1,200.
- [Assumption] ARPA mixes Starter and Growth tiers.

**Results:**
- Base case reaches about **$675k ARR at month 36**; optimistic about $2.05M.
- Initial capital: about $8k.
- Break-even: about month 6 in the base case.

## 9. Risks and failure scenarios

1. **Incumbent feature-add.** TestGorilla, CodeSignal or Workera adds seeded-error items. This is the most likely failure.
2. **No budget line.** Agencies like the idea but clients won't pay more for "AI-verified" temps, so the badge has no economic value.
3. **Validity.** Without evidence that scores predict job performance, enterprise HR won't adopt, and adverse-impact risk rises.
4. **Price anchoring** at under $5 per participant (Workera) and free plans (TestGorilla).
5. **Regulatory drag.** NYC LL144, Illinois and the EU Annex III rules (Dec 2027) add compliance cost for automated hiring tools.
6. **Model drift.** As AI gets better, planted errors must become subtler. The item bank needs constant refresh.

**Abandon if:**
- Fewer than 5 of 15 pilot agencies pay at least $299/mo after the pilot.
- Or no pilot agency secures a bill-rate premium or a client win attributable to the badge within 90 days.
- Or score distributions show no spread (most candidates score near 0 or near 100%).
- Or TestGorilla or CodeSignal launches a seeded-error module within 6 months.

## 10. Scores

| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Severity (15) | 6 | 5 | Discourse is strong, but the pain is diffuse; no buyer has a named budget line |
| Willingness to pay (15) | 4 | 4 | Unchanged; <$5/participant anchors confirmed |
| Market size/growth (15) | 7 | 6 | Agency pool is modest; employer segment is owned by L&D incumbents |
| Competitive opportunity (10) | 6 | 4 | Workera, CodeSignal, TestGorilla, Udemy and Larridin all launched AI-fluency products in 2026 |
| MVP speed (10) | 9 | 8 | Item-bank validity work adds time |
| Acquisition (10) | 5 | 5 | Unchanged |
| Margins/recurring (10) | 7 | 7 | Unchanged |
| Timing (5) | 8 | 7 | EU Art. 4 softened to "support" by the Digital Omnibus |
| Defensibility (5) | 3 | 3 | Unchanged |
| Capital efficiency (5) | 8 | 8 | Unchanged |
| **Weighted total** | **62.0** | **55.5** | |

**Ratings (/10):**
- Overall attractiveness: **5**
- Potential to reach $1M ARR: **4**
- Potential for a $100M company: **3** (only if it becomes the standard credential with outcome data)
- Potential for a $1B company: **1**
- Confidence in evidence: **5**

## 11. Sources

1. TestGorilla, "The state of hiring for AI fluency 2026" — https://www.testgorilla.com/blog/state-of-hiring-for-ai-fluency-2026/
2. Workera AI Readiness Assessments press release (via StreetInsider/PRNewswire) — https://www.streetinsider.com/PRNewswire/Workera+Releases+AI+Readiness+Assessments+Aligned+to+Evolving+Industry+Standards/26554496.html (bot-blocked; price from search summary)
3. TrendHunter, Workera AI fluency framework — https://www.trendhunter.com/trends/ai-fluency-framework
4. CodeSignal AI Literacy Assessments press release — https://codesignal.com/newsroom/press-releases/codesignals-ai-literacy-assessments-measure-effectiveness-of-ai-skills-across-the-workforce/
5. IT Brief, TestGorilla unveils AI fluency tests — https://itbrief.com.au/story/testgorilla-unveils-ai-fluency-tests-to-reshape-hiring
6. Udemy Business AI Fluency Assessment — https://business.udemy.com/spotlight/ai-fluency-assessment/
7. Larridin Series A — https://larridin.com/blog/larridin-raises-30-million-series-a-to-prove-the-impact-of-ai
8. Codility pricing — https://www.codility.com/pricing/
9. HackerRank pricing on G2 — https://www.g2.com/products/hackerrank/pricing
10. Korea Times, "How AI should change job interviews", Nov 2026 — https://www.koreatimes.co.kr/opinion/20261117/how-ai-should-change-job-interviews
11. Kore1, hiring engineers who use AI — https://www.kore1.com/hire-engineers-who-use-ai/
12. PeopleManagingPeople, AI deskilling risk — https://peoplemanagingpeople.com/hr-operations/ai-deskilling-risk/
13. SHRM Labs, The human oversight imperative — https://www.shrm.org/labs/resources/the-human-oversight-imperative
14. IBM CHRO Study press release — https://newsroom.ibm.com/2026-09-21-new-ibm-chro-study-ai-puts-critical-thinking-at-the-center-of-workforce-priorities
15. KPMG/University of Melbourne Trust in AI 2025 — https://kpmg.com/au/en/insights/artificial-intelligence-ai/trust-in-ai-global-insights-2025.html
16. KPMG Q1 2026 AI Pulse — https://kpmg.com/us/en/media/news/q1-ai-pulse2026.html
17. PwC 2026 Global AI Jobs Barometer — https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html
18. Gartner AI-literacy assessment note — https://www.gartner.com/en/documents/8099397
19. Cuatrecasas, "Digital Omnibus on AI has been published" — https://www.cuatrecasas.com/en/portugal/intellectual-property/art/digital-omnibus-ai-has-been-published
20. CMS, Guide on AI Omnibus (Jul 2026) — https://cms.law/en/content/download/886967/file/Guide%20on%20AI%20Omnibus_July%202026.pdf
21. Focus Digital / WordStream-LocaliQ 2026 CPC benchmarks — https://focus-digital.co/average-google-ads-cost-per-click-by-industry/
22. Deel, AI literacy hiring assessment gap — https://www.deel.com/deel-works/ai-literacy-hiring-assessment-gap/
23. HCAMag (Resume.org survey) — https://www.hcamag.com/ca/specialization/transformation/workers-ai-errors-proving-costly-to-employers-report/564717
24. Group-6 competitive research file (internal): research/02-competitive-research/group-6-industrial-cyber-workforce.md
