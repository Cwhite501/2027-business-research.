# Batch B: Deloitte, PwC, Strategy&, EY (source notes)

Compiled: 2026-12-02. Analyst: research agent (batch B).

## Read this first: methodology and access limits

- **I could not read any primary document directly.** WebFetch failed with DNS/allowlist errors for `www.deloitte.com`, `www.pwc.com` and `www.ey.com` (the session's network settings do not allow those hosts). Every entry below therefore comes from **WebSearch result summaries**: extracts from the firm's own pages, PDFs, press releases and, where flagged, trade-press coverage. None of it is a full read of the report.
- The session's shared WebSearch budget ran out partway through, so Strategy& coverage is thinner than planned (see the Strategy& section).
- Numbers are quoted as they appeared in the search extracts. Where sources conflicted I say so. Forecasts are labelled **[FORECAST]**. "Date unverified" means no reliable publication date appeared.
- **Before using any number in an external deliverable, re-verify it against the primary URL.** To finish the job, allow `www.deloitte.com`, `www.pwc.com`, `www.ey.com` and `www.strategyand.pwc.com` in the session's network settings and re-run with WebFetch.
- None of the sources appeared paywalled. Most are free PDFs or web pages. Some PwC/Deloitte "download" pages are gated behind a form (marked below).

Entries logged: Deloitte 11 | PwC 11 | Strategy& 6 (thin) | EY 8 = **36**

---

## DELOITTE

### D1. Tech Trends 2026 (17th edition)
- **Firm:** Deloitte Insights
- **Date:** Late 2025 (exact day unverified; the PDF path is `/articles/2025/us188546_tt-26/`)
- **URL:** https://www.deloitte.com/content/dam/insights/articles/2025/us188546_tt-26/pdf/DI_Tech-trends-2026.pdf ; chapter: https://www.deloitte.com/global/en/insights/topics/technology-management/tech-trends/2026/agentic-ai-strategy.html
- **Key findings:**
  - Six chapters: "Innovation compounds", "AI goes physical", "The agentic reality check", "The AI infrastructure reckoning", "The great rebuild", "The AI dilemma". The framing is a shift from AI experimentation to measurable impact.
  - Deloitte's 2025 Emerging Technology Trends study (cited in regional Tech Trends pages): only **14%** of organizations have deployable agentic solutions and **11%** are using them in production. Another Deloitte page says **30%** are exploring and **38%** are piloting.
  - Expects the future tech organization to have "blended human-agent workforces" and "adaptive governance".
- **Section:** "The agentic reality check" chapter
- **Access:** Free PDF. Read via regional-page snippets only.
- **Opportunity signal:** There is a large pilot-to-production gap (38% piloting, 11% in production). Spend is moving toward whatever gets agents into production safely: agent evaluation and testing, permissioning, and monitoring for specific workflows. Vertical "production-hardening" services are a better fit than horizontal platforms.

### D2. The State of AI in the Enterprise, 2026
- **Firm:** Deloitte (AI Institute)
- **Date:** Early 2026. Fieldwork was Aug–Sep 2025. Secondary sources disagree on the release date (Jan 2026 vs. later), so treat it as **date unverified**.
- **URL:** https://www.deloitte.com/content/dam/assets-shared/docs/about/2025/state-of-ai-2026-global.pdf
- **Key findings:**
  - Survey of **3,235** business and IT leaders, 24 countries, six industries.
  - **23%** of companies use agentic AI at least moderately today. **[FORECAST]** **74%** expect to within two years.
  - Only **21%** have a mature governance model for autonomous agents.
  - **42%** say their strategy is highly prepared for AI adoption, but only **30%** say the same of risk and governance.
- **Access:** Free PDF. Sector cuts are also published (TMT, consumer, energy-resources-industrials). Read via summaries.
- **Opportunity signal:** Agentic adoption is forecast to roughly triple in two years while only about 1 in 5 firms has mature governance. That creates demand for agent inventories, audit trails, policy enforcement and "agent HR" (onboarding, permissions, offboarding), especially for mid-market firms that can't afford Big-4 governance programs.

### D3. 2026 Banking and Capital Markets Outlook
- **Firm:** Deloitte Center for Financial Services
- **Date:** Late 2025 (PDF path `/articles/2025/us188386_cfs_bcm-outlook-2026/`). Exact day unverified.
- **URL:** https://www.deloitte.com/content/dam/insights/articles/2025/us188386_cfs_bcm-outlook-2026/pdf/DI_2026-banking-captial-markets-outlook.pdf
- **Key findings (qualitative only; the snippets contained no numbers):**
  - Banks must balance "macro headwinds, AI ambition, and the potential disruptive entrance of stablecoins."
  - The outlook asks whether "weak, fragmented data architectures" could hinder banks' AI vision, and whether bank risk controls can keep pace with rising financial crime.
  - The Australian edition describes a low-growth, lower-rate environment.
- **Access:** Free PDF. No numbers captured.
- **Opportunity signal:** Fragmented data is blocking AI. Community and regional banks need data-unification and financial-crime tooling sized for them, plus stablecoin and payment-rail readiness tooling.

### D4. 2026 Global Insurance Outlook
- **Firm:** Deloitte Center for Financial Services
- **Date:** Late 2025 (PDF path `/articles/2025/us188426_cfs_insurance-outlook-2026/`). Exact day unverified.
- **URL:** https://www.deloitte.com/content/dam/insights/articles/2025/us188426_cfs_insurance-outlook-2026/pdf/DI_2026-global-insurance-outlook.pdf
- **Key findings** (from Deloitte regional press releases):
  - **[FORECAST]** Global life premium growth falls from **6.1%** (2024) to **2.4%** (2026). In Europe it falls from **4.9%** to **1.7%**.
  - **[FORECAST]** Non-life premium growth falls from **4%** (2024) to **2.3%** (2026).
  - **[FORECAST]** The combined ratio worsens from **97.2%** (2024) to **98.5%** (2025) and **99%** (2026).
  - Global protection gap: **$183 billion**. Leaders are prioritizing "practical AI use cases with clear return on investment and manageable risk."
- **Access:** Free. Read via press-release extracts.
- **Opportunity signal:** With combined ratios near 99%, insurers have almost no underwriting margin and need cost cuts in claims and underwriting operations. ROI-provable point solutions fit, such as claims-leakage detection, subrogation recovery, and submission intake for MGAs and small carriers.

### D5. Deepfake banking fraud risk on the rise / Authorized push payment fraud
- **Firm:** Deloitte Center for Financial Services
- **Date:** Deepfake piece 2024 (Financial Services Predictions 2024). APP fraud piece **date unverified** (later than 2024).
- **URLs:** https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-predictions/2024/deepfake-banking-fraud-risk-on-the-rise.html ; https://www.deloitte.com/global/en/insights/industry/financial-services/authorized-push-payment-fraud.html
- **Key findings:**
  - **[FORECAST]** GenAI-enabled fraud losses in the US could reach **US$40 billion by 2027**, up from **US$12.3 billion in 2023**.
  - **[FORECAST]** US APP fraud losses rise from about **$8.3B (2024)** to **$14.9B by 2028** (baseline), or up to **$18.2B** (aggressive). Deloitte links the growth to GenAI and agentic deepfakes and impersonation.
  - A separate Deloitte paper (Dec 2025, title unverified) estimates **$17.5 trillion** of GMV "unlocked by agentic AI by 2030". This is transaction value, not fraud. **[FORECAST]**
- **Access:** Free. Note the deepfake piece is from 2024, older than the target window.
- **Opportunity signal:** APP fraud is growing at about 15% a year. Liability is shifting (UK reimbursement rules) and US pressure is rising. Small banks, credit unions, title/escrow firms and B2B AP teams need payee-verification, deepfake call detection and "confirmation of payee" tooling.

### D6. 2026 Engineering and Construction Industry Outlook
- **Firm:** Deloitte Research Center for Energy & Industrials
- **Date:** Late 2025 (exact date unverified)
- **URL:** https://www.deloitte.com/us/en/insights/industry/engineering-and-construction/engineering-and-construction-industry-outlook.html
- **Key findings:**
  - The industry enters 2026 with "rising material costs, persistent labor shortages, and shifting project demand". Data centers and energy infrastructure provide momentum.
  - **[FORECAST]** US data center power demand could reach **176 GW by 2035**, up from **33 GW in 2024**. AI data centers alone could reach about **123 GW**. This figure may come from a companion Deloitte data-center analysis rather than the outlook itself.
  - Secondary coverage attributes to Deloitte **$124 billion** of lost output and a shortfall of **2+ million** skilled trade workers by 2028 **[FORECAST]**. This was not verified on a Deloitte page.
- **Access:** Free. Labor numbers come via trade press (Construction Executive, IBTimes).
- **Opportunity signal:** The trades shortage meets a data-center build boom. Specialty subcontractors (electrical, mechanical) need labor-productivity software: crew scheduling, prefab coordination, submittal/RFI automation, and estimating for data-center scopes.

### D7. 2026 Commercial Real Estate Outlook
- **Firm:** Deloitte Center for Financial Services
- **Date:** Late 2025 (exact date unverified)
- **URL:** https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-outlooks/commercial-real-estate-outlook/2026.html
- **Key findings:**
  - Survey of **850+** CRE C-suite executives across 13 countries. "The recovery has paused but is not canceled" (Sally Ann Flood).
  - **83%** expect revenue growth (the Romanian release says "eight out of ten").
  - Top investment targets: India **13%**, Germany **10%**, UK **9%**, Singapore **9%**. Secondary coverage cites **$585B** CRE dry powder (as of August).
  - Advises leaders to "stress-test portfolios, implement consistent standards".
- **Access:** Free. Some figures come from trade press.
- **Opportunity signal:** Owners are stress-testing portfolios under rate uncertainty. Mid-size owners and operators need lease-abstraction, covenant-monitoring and portfolio stress-test tools that cost less than enterprise systems like Yardi or Argus add-ons.

### D8. 2026 US Health Care Executive Outlook (plus 2026 Global Health Care Outlook)
- **Firm:** Deloitte Center for Health Solutions
- **Date:** Dec 2025 (coverage dated 12–19 Dec 2025)
- **URLs:** https://www.deloitte.com/us/en/insights/industry/health-care/life-sciences-and-health-care-industry-outlooks/2026-us-health-care-executive-outlook.html ; https://www.deloitte.com/global/en/insights/industry/health-care/life-sciences-and-health-care-industry-outlooks/2026-global-health-care-outlook.html
- **Key findings:**
  - US survey of **120** C-suite executives (health systems and plans). **43%** feel uncertain or neutral about 2026 industry performance, up from **28%**.
  - **80%** say regulatory and policy factors will shape 2026 strategy. Only **7%** of US health-system executives expect preventive care to be a major trend.
  - Cyber is a top concern for **48%** of non-US executives vs. **35%** in the US (global edition).
  - A separate Deloitte 2026 Healthcare CFO survey (**64** finance leaders) found nearly **60%** target operating-margin improvement of at least 2 percentage points within two years.
- **Access:** Free. Read via summaries.
- **Opportunity signal:** Margin pressure plus policy churn favours revenue-cycle and cost tools that pay back within a year. Examples: denial prevention and payer-policy change tracking for mid-size systems and physician groups.

### D9. CFO Signals (Q4 2025, Q2 2026, Q3 2026) and Finance Trends 2027
- **Firm:** Deloitte CFO Program
- **Dates:** Q4 2025 survey (Dec 2025 / Jan 2026). Q2 2026 (fielded May 22–Jun 7, 2026). Q3 2026 (coverage Oct 23, 2026). Finance Trends 2027 (spring 2026 fieldwork; release date unverified).
- **URLs:** https://www.deloitte.com/us/en/insights/topics/business-strategy-growth/2q-2026-cfo-signals-survey.html ; https://www.deloitte.com/us/en/about/press-room/deloitte-finance-trends-2027-finance-leaders-balance-ambition-with-accountability.html ; https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/programs/2026/us-cfo-insights-ai-cost-risk-roi.pdf
- **Key findings:**
  - Q4 2025: **87%** of CFOs say AI will be extremely or very important to finance operations in 2026. **54%** name integrating AI agents into finance as a top transformation priority. **48%** of strategy-leading CFOs have already deployed AI agents in finance.
  - Q2 2026: **200** North American CFOs ($1B+ revenue). Cybersecurity is the second-most-cited external concern about AI use (**41%**).
  - Q3 2026 (via CPA Practice Advisor): nearly **80%** say finance has a formal role in AI decisions. **38%** define or administer the evaluation framework and **41%** are required approvers. Coverage frames this as an "AI cost-governance gap".
  - Finance Trends 2027: **1,434** finance leaders across 26 countries. Theme: "ambition alone won't deliver AI value at scale."
- **Access:** Free. Q2 detail beyond the 41% figure was not captured.
- **Opportunity signal:** CFOs are becoming the gatekeepers of AI spend. They need AI spend and ROI attribution tooling (by use case, team and vendor) and agent-ready close, reconciliation and AP workflows.

### D10. 2026 Power and Utilities Industry Outlook
- **Firm:** Deloitte Research Center for Energy & Industrials
- **Date:** Late 2025 (exact date unverified)
- **URL:** https://www.deloitte.com/us/en/insights/industry/power-and-utilities/power-and-utilities-industry-outlook.html
- **Key findings:**
  - **[FORECAST]** Peak demand grows about **26% by 2035**, driven by AI training workloads and electrification. The Deloitte Poland release says the same. The exact report attribution should be verified.
  - The 2026 agenda is "firm, reliable capacity amid record load growth and rising affordability challenges". Large-load interconnection requests are rising and reserve margins are tightening.
- **Access:** Free. Fragmentary extracts only.
- **Opportunity signal:** Large-load interconnection queues are a bottleneck. Developers and utilities need interconnection-application, queue-tracking and load-forecast tools. There is also a C&I energy-cost and demand-charge management market for SMB and mid-market sites facing rate hikes.

### D11. 2026 Manufacturing Industry Outlook, plus Deloitte & The Manufacturing Institute technician study (2026)
- **Firm:** Deloitte Research Center for Energy & Industrials / The Manufacturing Institute
- **Date:** Outlook Dec 2025. Technician study 2026 (exact date unverified). The 2027 outlook was covered by Design News in Nov 2026.
- **URLs:** https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/manufacturing-industry-outlook.html ; https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/ai-skilled-manufacturing-technician-workforce-challenges.html
- **Key findings:**
  - "Nearly half-million open manufacturing technician roles" are creating a critical skills gap.
  - **[FORECAST]** Technician employment 2025–2030 could grow **6x faster** than production occupations.
  - Nearly **25%** of US manufacturing production workers in 2024 were immigrants (via trade coverage).
  - In a 2025 survey of **600** manufacturing executives, more than a third named equipping workers with smart-manufacturing skills as their top concern.
- **Access:** Free. Read via summaries and trade press.
- **Opportunity signal:** Technician shortages, reshoring and immigration-policy risk together create demand for AI-assisted training, SOPs and troubleshooting copilots for maintenance technicians at small and mid-size plants. Funding sources include workforce grants and community-college partners.

---

## PwC

### P1. 29th Annual Global CEO Survey: "Leading through uncertainty in the age of AI"
- **Date:** 19 Jan 2026. Mid-year snapshot Aug 2026.
- **URLs:** https://www.pwc.com/gx/en/ceo-survey/2026/pwc-ceo-survey-2026.pdf ; https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-global-ceo-survey.html ; snapshot: https://www.pwc.com/gx/en/news-room/press-releases/2026/ceo-survey-mid-year-snapshot.html
- **Key findings:**
  - **4,454** CEOs in 95 countries and territories, fielded 30 Sep–10 Nov 2025.
  - Only **30%** are confident in 12-month revenue growth, down from **38%** (2025) and **56%** (2022). This is a five-year low.
  - "Most CEOs say their companies aren't yet seeing a financial return from investments in AI." Companies applying AI widely to products, services and customer experience have nearly **4 percentage points** higher profit margins.
  - **44%** of CEOs planning major acquisitions expect deals outside their sector. **66%** report stakeholder-trust concerns in at least one area.
  - August snapshot (**351** CEOs): about **70%** say energy and non-energy costs rose due to 2026 global shocks.
- **Access:** Free.
- **Opportunity signal:** CEOs are not seeing AI ROI but want growth. Products that tie AI to revenue (pricing, sales and customer experience) should sell better than generic efficiency tools. Cost shocks also create demand for energy and procurement cost-recovery services.

### P2. 2026 Global AI Jobs Barometer
- **Date:** 15 Jun 2026
- **URLs:** https://www.pwc.com/gx/en/issues/artificial-intelligence/job-barometer/2026/2026-global-ai-jobs-barometer-global-findings.pdf ; press release https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html
- **Key findings:**
  - The average wage premium for AI skills is **62%**, up from **57%**.
  - Jobs requiring AI skills are growing about **69%**, vs. about **9%** for the overall market.
  - Sector range: about **118%** (consumer markets) to **16%** (government). The US report shows about 150% for consumer markets, so scopes differ.
  - UK premium **34.2%** (2025), up from **11%** (2024). Method: Lightcast job-ad data across 27 countries.
- **Access:** Free.
- **Opportunity signal:** The AI-skills wage premium is large and growing. Employers need cheaper ways to certify and verify AI skills (skills assessments and proof-of-work), and AI upskilling for specific roles (ops, finance, consumer goods). An AI-skills credential that recruiters trust has pricing power.

### P3. 2026 AI Business Predictions
- **Date:** Late 2025 (exact date unverified). Regional editions followed in 2026.
- **URL:** https://www.pwc.com/us/en/tech-effect/ai-analytics/ai-predictions.html (sector pages: insurance, health, consumer markets, asset and wealth management)
- **Key findings (qualitative):**
  - "Only a few companies are realising extraordinary value from AI."
  - Crowdsourced adoption "seldom produces meaningful business outcomes". Expect top-down, enterprise-wide programs.
  - Fewer, higher-impact bets backed by "benchmarks that track value that matters".
  - Rising demand for "AI generalists" who can oversee agents.
- **Access:** Free.
- **Opportunity signal:** Buyers want value benchmarks. There is room for AI-value measurement and benchmarking products, such as industry-specific KPI baselines before and after agent deployment.

### P4. PwC 2026 AI Performance Study: "Want AI ROI? Go for growth"
- **Date:** April 2026 (press releases dated 15–24 Apr 2026)
- **URLs:** https://pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-performance-study.html ; https://www.pwc.com/gx/en/issues/technology/ai-performance/want-ai-roi-go-for-growth.html
- **Key findings:**
  - **1,217** senior executives across 25 sectors.
  - **20%** of companies capture **74%** of AI-driven returns.
  - The most AI-fit firms show **7.2x** the AI-driven financial performance of others, and invest **2.5x** as much of revenue in AI.
  - Capturing growth from "industry convergence" is the strongest driver of AI-driven performance, ahead of efficiency.
- **Access:** Free.
- **Opportunity signal:** Returns are winner-take-most, so the other 80% are under pressure to catch up. Packaged, vertical "growth plays" for laggard mid-market firms are a plausible market. Examples: AI-driven new-service launches (a distributor adding a financing or maintenance service) using convergence templates.

### P5. Global Workforce Hopes and Fears Survey 2025
- **Date:** Nov 2025 (press release in the 2025 newsroom). Fieldwork 7 Jul–18 Aug 2025.
- **URLs:** https://www.pwc.com/gx/en/issues/workforce/hopes-and-fears/hopes-and-fears-2025.html ; https://pwc.com/gx/en/news-room/press-releases/2025/pwc-2025-global-workforce-survey.html
- **Key findings:**
  - **49,843** workers in 48 countries.
  - **55%** report financial strain, up from 52%. **35%** feel overwhelmed (**42%** of Gen Z).
  - Only **14%** use GenAI daily, and **54%** have used AI for their role in the past 12 months. Daily users report higher productivity, pay and job security.
  - **51%** of non-managers have the L&D they need, vs. **72%** of senior executives. Strong role optimism: non-managers **43%** vs. executives **72%**.
- **Access:** Free.
- **Opportunity signal:** There is a large gap between AI access and daily use (54% have used AI, 14% use it daily) and an L&D gap for frontline staff. That suggests habit-forming AI coaching delivered in the flow of frontline work. Financial strain also suggests a market for employer-paid financial-wellness benefits.

### P6. Value in Motion (and "The leader's guide to value in motion")
- **Date:** 2025 (exact date unverified)
- **URLs:** https://www.pwc.com/gx/en/issues/value-in-motion/leader-guide-value-in-motion.html ; https://www.pwc.com/gx/en/news-room/press-releases/2025/ai-adoption-could-boost-global-gdp-by-an-additional-15-percentage.html
- **Key findings:**
  - **[FORECAST]** AI could make the 2035 global economy up to **15%** larger, or as little as **1%**, than baseline expectations.
  - **[FORECAST]** Physical climate risk could leave the 2035 economy nearly **7%** smaller.
  - Reinvention pressure is at some of the highest levels in 25 years in **17 of 22** sectors. **US$7.1 trillion** of revenue is set to shift between companies in 2025.
  - Domain values (these do not reconcile cleanly across pages): "Make" +$34T, "Build" +$13.76T, "Fuel and Power" +$6.19T to 2035 GDP.
- **Access:** Free. The domain numbers are inconsistent across pages.
- **Opportunity signal:** Revenue is moving across sector boundaries. Firms entering adjacent sectors need regulatory and licensing compliance tooling for unfamiliar sectors. Physical climate risk suggests asset-level climate-risk tools for SMB lenders and insurers.

### P7. 2026 Global Digital Trust Insights
- **Date:** Fall 2025. Fieldwork May–Jul 2025.
- **URLs:** https://www.pwc.com/us/en/services/consulting/cybersecurity-risk-regulatory/library/global-digital-trust-insights.html ; https://pwc.com/gx/en/news-room/press-releases/2025/pwc-digital-trust-insights.html
- **Key findings:**
  - **3,887** executives, 72 countries.
  - **60%** rank cyber-risk investment in their top three priorities given geopolitics.
  - **76%** of financial institutions plan to raise cyber budgets in 2026.
  - AI security gets the largest budget share over the next 12 months (**36%**), ahead of cloud security **34%** and network **28%** (Hungarian release).
- **Access:** The download is behind a form.
- **Opportunity signal:** AI security is the top cyber budget line, so security for internal AI use (prompt and data-leak controls, agent identity) is a budget-backed category.

### P8. 2027 Global Digital Trust Insights
- **Date:** 1 Oct 2026. Fieldwork May–Jul 2026.
- **URLs:** https://www.pwc.com/gx/en/news-room/press-releases/2026/senior-leaders-cyber-budget-rise.html ; https://www.pwc.com/us/en/services/consulting/cybersecurity-data-tech-risk/library/global-digital-trust-insights-2027.pdf
- **Key findings:**
  - **3,934** leaders, 71 countries.
  - **84%** expect cyber budgets to rise in the next 12 months, up from **78%**.
  - **52%** name adversarial AI attacks as the biggest preparedness gap (a PwC Ireland summary says 50%).
  - Only **39%** have a fully operational continuity plan covering cyber.
  - Frontier models are "now very good at finding unknown software flaws and exploiting them".
- **Access:** Free.
- **Opportunity signal:** Vulnerability discovery by frontier AI will speed up the exploit cycle. SMBs and mid-market firms need continuous patch prioritization and exposure management, plus cyber continuity plans and tabletop exercises as a service (61% lack an operational plan).

### P9. Medical Cost Trend: Behind the Numbers 2027
- **Firm:** PwC Health Research Institute
- **Date:** 11 Jun 2026
- **URLs:** https://pwc.com/us/en/industries/health-industries/library/behind-the-numbers.html ; https://www.pwc.com/us/en/industries/health-industries/library/assets/pwc-behind-the-numbers-2027.pdf
- **Key findings:**
  - **[FORECAST]** 2027 medical cost trend of **9%** (group), the highest in about 17 years, and **8.5%** (individual, excluding the effect of expiring enhanced ACA subsidies).
  - 2026 estimates restated up to **9.0%** group and **8.5%** individual (from 8.5% and 7.5%).
  - The top inflator is "AI-enabled revenue optimization" by providers, which raises documentation and coding intensity.
  - **85%+** of actuaries expect pharmacy trend to outpace overall medical trend.
  - Survey covers actuaries at **27** health plans (about 103M employer members).
- **Access:** Free.
- **Opportunity signal:** This is an AI arms race between providers and payers. Self-funded employers, TPAs and small health plans need AI-coding-intensity audit and payment-integrity tools. There is also room for GLP-1 and specialty-drug cost-management services for mid-size self-insured employers.

### P10. Global Compliance Survey 2025
- **Date:** 2025 (exact date unverified)
- **URL:** https://www.pwc.com/gx/en/issues/risk-regulation/global-compliance-survey.html
- **Key findings:** **85%** say compliance requirements have become more complex in the last three years. Only this headline was captured.
- **Access:** Free. Single data point.
- **Opportunity signal:** Compliance complexity is rising everywhere, which supports regulatory-change monitoring for specific mid-market verticals.

### P11. 2025 Global Investor Survey
- **Date:** Dec 2025
- **URL:** https://www.pwc.com/gx/en/news-room/press-releases/2025/pwc-2025-global-investor-survey.html
- **Key findings:**
  - **1,074** investment professionals, 26 countries.
  - **61%** expect technology to attract the most investment over three years.
  - Only **37%** say companies disclose enough about AI strategies and policies.
- **Access:** Free.
- **Opportunity signal:** Investors want better AI disclosure. Pre-IPO and mid-cap companies need AI-use inventory and disclosure tooling (AI risk factors, governance reporting).

---

## STRATEGY& (PwC)

Coverage is limited. These come from strategyand.pwc.com listing snippets gathered just before the search budget ran out. I could not open any full report. Treat each as a pointer that needs primary verification.

### S1. Physical AI: Intelligence in motion
- **Date:** 3 Mar 2026 (per listing)
- **URLs:** https://www.strategyand.pwc.com/de/en/industries/telecommunication-media-and-technology/physical-ai.html ; PDF https://www.strategyand.pwc.com/de/en/industries/telco-tech/physical-ai/strategyand-physical-ai.pdf
- **Key findings (qualitative):** Defines Physical AI as sensing, decision-making and actuation in vehicles, robots, drones and smart infrastructure. It maps "where Physical AI is commercially viable today, where it remains premature". Authors: Tanjeff Schadt and Jens Niebuhr. No market-size numbers were captured.
- **Related (Deloitte, not Strategy&):** Deloitte's "AI goes physical" Tech Trends chapter and its Robotics/Physical AI report say humanoid manufacturing cost fell **40%** between 2023 and 2024.
- **Opportunity signal:** Physical AI is early. Software around robot fleets is more accessible to a small team than hardware: simulation data, teleoperation and exception handling, and safety documentation for deployments in warehouses and light industry.

### S2. Asset Management Study (2025/2026 edition; dating unclear)
- **Date:** Conflicting. One listing showed a page dated 23 Nov 2026, but its metadata implied about a year older. Another extract cited a 2025 edition. **Date unverified.**
- **URL:** https://www.strategyand.pwc.com/de/en/industries/financial-services/asset-management.html
- **Key findings:**
  - Analyzed **48** European and North American asset managers, 2020–2025. AuM grew **33%**, but profit growth lagged. Opex grew faster than revenue in 2025 and the cost-income ratio rose to **70%**.
  - **Conflict:** another extract (2025 edition) gave **66%** for 2024 (68% for 2023).
  - PwC separately cites an industry CIR of about 68% and says AI-driven cost models remain early.
- **Opportunity signal:** Asset managers face cost-income ratios around 70% while fees compress. Small and boutique managers need outsourced, AI-assisted middle and back office (reconciliations, client reporting, RFP and DDQ responses).

### S3. Crypto Survey 2026
- **Date:** 2026 (exact date unverified)
- **URL:** https://www.strategyand.pwc.com/de/en/industries/financial-services/crypto-survey.html
- **Key findings:** **2,500** retail investors in five markets. **75%+** say they are likely to invest in tokenized assets if accessible through their bank or trading platform.
- **Opportunity signal:** Demand for tokenized assets distributed through banks suggests compliance-ready tokenization and custody middleware for regional banks and brokers. This is regulated, so it is hard for a solo founder.

### S4. Retail Banking Monitor 2026
- **Date:** 6 Jul 2026 (per listing)
- **URL:** https://www.strategyand.pwc.com/de/en/industries/financial-services/retail-banking-monitor.html
- **Key findings:** European retail banks posted strong 2025 results, but "much of this strength remains cyclical, with net interest income still the dominant income driver."
- **Opportunity signal:** As rates fall, NII-dependent banks need fee-income products. That suggests white-label advisory, SME services and embedded-finance modules sold to banks.

### S5. Electric Vehicle Sales Review Q1-2026 (with PwC Autofacts)
- **Date:** Q2 2026 (exact date unverified)
- **URL:** https://www.strategyand.pwc.com/de/en/industries/automotive/electric-vehicle-sales-review-q1-2026.html
- **Key findings:** European BEV sales rose **36%** to a record **19%** share across the top five markets in Q1 2026. Global EV sales fell **10%**, driven by China.
- **Opportunity signal:** EV adoption in Europe is diverging from China. There is room for fleet-electrification TCO and charging-operations software for European SME fleets.

### S6. eReadiness 2026 (Strategy& Italy)
- **Date:** 2026 (exact date unverified)
- **URL:** https://www.strategyand.pwc.com/it/ereadiness-study
- **Key findings:** **31** countries and **19,000+** consumers. **62%** of consumers intend to purchase an EV within five years.
- **Opportunity signal:** This supports S5: consumer intent is high, so the remaining friction points (home charging install, used-EV battery health certification) are product openings.

Also listed but not read: Grocery Retail Outlook 2026, Future of Food 2.0 (10 Feb 2026), and "Look ahead: Logistics". Candidates for the next pass.

---

## EY

### E1. EY-Parthenon CEO Outlook Survey, January 2026
- **Date:** Jan 2026
- **URLs:** https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/campaigns/ceo/documents/ey-gl-ceo-outlook-survey-01-2026.pdf ; https://ey.com/en_gl/newsroom/2026/01/ceos-double-down-on-ai-transformation-and-m-and-a-to-drive-growth-amid-uncertainty-in-the-global-economy
- **Key findings:**
  - About **1,200** CEOs, 21 countries.
  - The Confidence Index fell from **83.0** (Q3 2025) to **78.5** (Q4 2025).
  - Nine in 10 expect revenue and productivity to support profitability, while **61%** expect higher operating costs.
  - CEOs expecting AI to reduce headcount fell from **46%** (Jan 2025) to **24%** (Dec 2025).
- **Access:** Free.
- **Opportunity signal:** CEOs now expect AI to redeploy staff rather than cut them, so spend shifts toward productivity and growth tooling plus reskilling, not layoff-driven automation.

### E2. EY-Parthenon CEO Outlook Survey, May 2026
- **Date:** May 2026
- **URLs:** https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/campaigns/ceo/documents/ey-gl-ceo-outlook-survey-05-2026.pdf ; https://ey.com/en_gl/newsroom/2026/05/geopolitics-tops-the-ceo-agenda-as-leaders-tighten-focus-on-profitability-ai-and-strategic-deals
- **Key findings:**
  - Geopolitics tops the agenda.
  - **80%** plan to increase AI investment in 2026, and only **1%** plan to cut.
  - Deal intentions: M&A **62%**, alliances **57%**, joint ventures **45%**, divestments **42%**.
  - An October 2026 edition exists (…-10-2026.pdf). Its theme is converting productivity into growth, but no numbers were captured.
- **Access:** Free.
- **Opportunity signal:** High deal volume, including divestments (42%), drives demand for carve-out and integration tooling. Examples: TSA tracking, data-room-to-integration automation, and synergy tracking for mid-market PE and corporates.

### E3. EY AI Pulse Survey, Wave 3 (US)
- **Date:** Jul 2025
- **URL:** https://www.ey.com/en_us/newsroom/2025/07/ai-investments-surge-but-agentic-ai-understanding-and-adoption-lag-behind
- **Key findings:**
  - **97%** of senior leaders at AI-investing firms report positive ROI.
  - Only **14%** have fully implemented agentic AI.
  - **73%** believe entire business units will one day be managed by agentic AI.
  - **64%** say fear of replacement will stifle agentic adoption.
- **Access:** Free. This is self-reported ROI, which is notably more positive than PwC's CEO findings. See the skeptical evidence section.
- **Opportunity signal:** Fear of replacement is a named barrier. Change-management and "agent + human" workflow design products for ops teams could address it.

### E4. EY AI Pulse Survey, Wave 5 (US): "C-suites pivot from AI adoption to unlocking value as escalating token costs trigger fiscal scrutiny"
- **Date:** 28 Jul 2026
- **URLs:** https://www.ey.com/en_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny ; https://ey.com/en_us/insights/emerging-technologies/pulse-ai-survey
- **Key findings:**
  - **82%** of leaders at AI-investing organizations are concerned about token usage and cost.
  - **98%** say token costs prompted reconsideration of some part of their approach. **37%** are expanding rollout and **15%** are considering cuts.
  - Only **64%** actively monitor usage and have clear budget guardrails.
  - Spending fell short of plans: **35%** expected at least $10M a year of AI spend (Apr 2025), but only **23%** reported it in 2026.
  - "Many are developing custom in-house software."
  - Sample about **500–534** US SVP+ (reports differ).
- **Access:** Free press release. The full wave-5 data was not captured.
- **Opportunity signal:** **This is a strong signal.** Token cost is now a CFO-level concern and over a third of firms lack guardrails, so there is demand for LLM and agent FinOps: per-team and per-agent token budgets, model routing and downgrade, chargeback, and ROI tagging. This is buildable in weeks and closely aligned with D9 (CFOs as AI gatekeepers).

### E5. EY AI Risk and Governance Survey: "Autonomous AI implementation outpaces oversight, yielding an AI governance gap"
- **Date:** 15 Sep 2026. Fieldwork 28 May–15 Jun 2026.
- **URL:** https://www.ey.com/en_us/newsroom/2026/09/ey-survey-finds-that-autonomous-ai-implementation-outpaces-oversight-yielding-an-ai-governance-gap
- **Key findings:**
  - **202** senior AI decision-makers at public companies with $1B+ revenue.
  - **91%** use agentic AI (pilot or full deployment) and **98%** have formal AI governance policies.
  - However, **47%** have bypassed governance for urgent deployments, and **49%** have not updated their framework for agentic AI.
  - **26%** cannot detect unauthorized AI agents operating internally. **69%** worry about lacking governance expertise.
  - Common assurance-review findings: data quality **57%**, model drift **48%**, shadow AI **39%**.
- **Access:** Free.
- **Opportunity signal:** Shadow agents (26% can't detect them) and model drift (48%) point to an **agent discovery and inventory** product (scan SaaS/OAuth grants, API keys and cloud logs for agents) plus drift monitoring. It complements D2's 21% mature-governance figure.

### E6. EY Reimagining Industry Futures Study 2026 (7th wave)
- **Date:** Feb–Mar 2026 (press releases Feb and Mar 2026). Fieldwork Nov 2025.
- **URLs:** https://www.ey.com/en_gl/newsroom/2026/02/security-is-the-top-attribute-that-businesses-look-for-in-telco-and-tech-providers-according-to-an-ey-study ; report: https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/noindex/documents/ey-gl-how-ict-providers-can-transform-their-b2b-outlook-02-2026.pdf
- **Key findings:**
  - **1,590** enterprises, 25 countries, 8 sectors.
  - Security is the top attribute businesses look for in telco and tech providers.
  - Sovereign-cloud drivers: data control **61%**, customer trust **40%**, compliance with national policy **39%**.
  - Nearly two-thirds are investing or plan to invest in agentic AI. AI remains the hardest technology to scale.
  - Enterprises favor providers that embed AI and act as "one-stop shops".
- **Access:** Free. Read via fragments only.
- **Opportunity signal:** Data sovereignty is a buying criterion (61%). EU and regulated mid-market firms need data-residency-compliant AI deployments, a "sovereign AI in a box" offer from managed service providers. MSPs also need tooling to resell AI as part of one-stop bundles.

### E7. EY Megatrends 2026: "Futures Reimagined"
- **Date:** Apr 2026 (PDF filename `…-04-2026.pdf`)
- **URL:** https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/campaigns/megatrends/documents/ey-gl-megatrends-2026-report-04-2026.pdf
- **Key findings (qualitative):**
  - Eight megatrends under two throughlines: "superfluid enterprise" and "capitalism rebalanced".
  - Talent as a "portfolio of human and machine capabilities".
  - Migration as economic infrastructure ("proprietary pipelines, investment in housing capacity").
  - Trust as an asset that can be "measured, invested in… monetized".
  - No numbers were captured.
- **Access:** Free. Table of contents and summary only.
- **Opportunity signal:** Migration as infrastructure points to employer-sponsored international hiring pipelines (visa, relocation and housing orchestration) for trades and healthcare employers facing shortages. This links to D6 and D11.

### E8. EY 2025 Tax Risk and Controversy Survey
- **Date:** 2025 (exact date unverified)
- **URL:** https://www.ey.com/en_gl/insights/tax/tax-risk-and-controversy-survey
- **Key findings:**
  - **1,934** senior tax executives.
  - **87%** expect GenAI to improve controversy management.
  - **39%** have built at least one tax risk or controversy GenAI pilot or tool, and **30%** more are integrating GenAI into other processes.
  - The top barrier is talent (**44%**).
  - Nearly all expect more audits, but fewer than half feel well prepared.
  - Digital services taxes, Pillar Two and transfer pricing are rising dispute drivers.
- **Access:** Free. Regional pages only.
- **Opportunity signal:** More audits plus low preparedness suggests audit-readiness and tax-controversy document assembly (IDR response packs, transfer-pricing documentation) for mid-market multinationals that are newly in scope of Pillar Two and DSTs.

### (Located, not read) EY "Five shifts reshaping the agentic AI economy" (Jul 2026)
- URL: https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/insights/tech-sector/documents/ey-gl-five-shifts-reshaping-the-agentic-ai-economy-v2-07-2026.pdf. The fetch was blocked and no content was captured. Not counted.

---

## Cross-report patterns

1. **Adoption is high, but value and governance lag.**
   - Agentic use: Deloitte 23% now, 74% forecast in two years. EY: 91% of $1B+ firms use agents in some form.
   - Governance: only 21% have mature governance (Deloitte). 47% bypass governance and 26% can't detect rogue agents (EY).
   - The governance and oversight layer is the clearest budget-backed gap. Every firm in this batch names it.
2. **AI cost discipline has arrived (2026).**
   - EY wave 5: 82% are concerned about token costs, and 36% lack guardrails.
   - Deloitte: CFOs are formal AI approvers (about 80%) and coverage names an "AI cost-governance gap".
   - AI spend came in below plan (23% vs. 35% at $10M+).
   - The buyer for AI tooling is shifting from CTO and innovation teams to the CFO. Products must show ROI attribution.
3. **Returns are winner-take-most.**
   - PwC: 20% of firms capture 74% of AI returns, and most CEOs see no AI financial return yet.
   - Leaders invest 2.5x as much and pursue growth and convergence, not just efficiency.
   - The other 80% are the addressable market for packaged, vertical, ROI-proven plays.
4. **The AI arms race creates second-order costs, which are themselves markets.**
   - AI-driven provider upcoding is now the #1 medical cost inflator (PwC BTN 2027).
   - GenAI/agentic fraud: US APP fraud grows from $8.3B to $14.9–18.2B by 2028 (Deloitte).
   - Frontier models find zero-days, and 84% of firms are raising cyber budgets (PwC DTI 2027).
   - Counter-AI products (payment integrity, fraud and deepfake detection, exposure management) have urgent, quantifiable ROI.
5. **Physical-world constraints: labor, power and buildings.**
   - About 0.5M open manufacturing technician roles. A projected shortfall of 2M+ trades workers by 2028 (secondary source).
   - Data-center demand of 33 GW rising to 176 GW by 2035, and peak demand +26% by 2035.
   - Cost shocks for about 70% of CEOs.
   - Software that raises the productivity of scarce skilled labor, or speeds up interconnection and permitting, has strong pull.
6. **Margin compression in regulated financial services.**
   - Insurance combined ratio about 99%. Asset managers' cost-income ratio about 66–70%. European banks rely on NII.
   - Buyers want low-risk, ROI-provable back-office automation.
7. **Regulatory and tax complexity keeps rising.** 85% say compliance is more complex (PwC). Pillar Two, DSTs and more audits are coming (EY). 80% of health executives say policy will shape strategy (Deloitte).

## Skeptical and contradictory evidence

- **The ROI picture conflicts.** EY wave 3 reports 97% "positive ROI" (self-reported, investing firms only). PwC's 29th CEO Survey says most CEOs see no financial return yet. PwC says 74% of returns go to 20% of firms. Secondary blogs claim a Deloitte "74% ROI" figure that I could not verify, so it is excluded. Treat self-reported ROI surveys with caution.
- **AI spend is below plan** (EY: 23% vs. an expected 35% at $10M+). 15% of firms are considering cuts because of token costs.
- **Pilot purgatory.** Deloitte: 14% have deployable agents and 11% are in production. EY: 14% have fully implemented agents (2025). Capgemini (outside this batch) puts a seven-year timeline on scaling humanoids.
- **Workforce friction.** 64% say fear of replacement will stifle adoption (EY). Only 14% of workers use GenAI daily (PwC). The talent barrier is 44% in tax (EY) and 69% for governance expertise (EY).
- **CEO confidence is weak** (PwC 30%, a five-year low; the EY index fell 83.0 to 78.5). However, the PwC August snapshot rose from 39% to 42% among the same respondents, so the trend is mixed.
- **Implications for founders.**
  - Sell measurable cost and revenue outcomes, ideally priced on outcomes.
  - Avoid "transformation" pitches.
  - Expect CFO scrutiny and longer sales cycles at enterprise level. Target the mid-market and SMB, where Big-4 firms don't serve.
  - Large Big-4 and vendor platforms (Deloitte: incumbent software vendors building "full-stack agentic platforms") will squeeze horizontal tools. Vertical depth is the defensible position.

---

## Candidate startup ideas (raw)

1. **Token/LLM FinOps for mid-market (about 200–5,000 employees)**
   - **Customer:** CFO, FP&A and IT finance.
   - **Problem:** Token costs are rising, 36% have no guardrails, and spend is hard to attribute to outcomes.
   - **Product:** A proxy and gateway plus a dashboard. Per-team and per-agent budgets, automatic model routing and downgrade, chargeback, and ROI tags per use case.
   - **Revenue:** SaaS at $500–$5k/month, or a percentage of savings.
   - **Sources:** E4, D9, P1.
2. **Shadow-agent discovery and inventory**
   - **Customer:** CISO and GRC at $100M–$2B firms.
   - **Problem:** 26% can't detect unauthorized agents. Shadow AI shows up in 39% of reviews. Only 21% have mature governance.
   - **Product:** Read-only connectors to Google Workspace/M365 OAuth grants, SaaS admin APIs and cloud logs, producing an agent register with owner, permissions and risk score. Exports an audit evidence pack.
   - **Revenue:** Per-seat or per-connector SaaS.
   - **Sources:** E5, D2, P7.
3. **Provider coding-intensity audit for self-funded employers and TPAs**
   - **Problem:** AI-enabled provider upcoding is the #1 driver of the 9% cost trend.
   - **Product:** Claims-file analysis that flags E/M level drift and DRG intensity shifts by provider against benchmarks, and generates audit and recovery letters.
   - **Revenue:** Contingency fee of 15–30% of recoveries.
   - **Source:** P9.
4. **Payee verification and deepfake-call defense for credit unions, title/escrow firms and B2B AP teams**
   - **Problem:** APP fraud grows from $8.3B to $14.9–18.2B by 2028.
   - **Product:** A bank-account ownership and change-of-details verification API plus a callback workflow with voice-deepfake scoring.
   - **Revenue:** Per-verification fee plus a platform fee.
   - **Source:** D5.
5. **AI ROI attribution and value benchmarking for CFOs**
   - **Problem:** CFOs approve AI spend (about 80%), most CEOs see no return, and PwC says firms need "benchmarks that track value".
   - **Product:** Connects to AI-vendor invoices and usage, ties them to KPI baselines (tickets closed, DSO, close days), and produces a board-ready ROI report.
   - **Revenue:** SaaS. Partner with fractional CFOs.
   - **Sources:** D9, P1, P3, P4.
6. **Technician troubleshooting copilot for small and mid-size plants**
   - **Problem:** About 0.5M open technician roles. Technician employment is forecast to grow 6x faster than production roles.
   - **Product:** Ingests equipment manuals and maintenance history (CMMS). Gives guided fault diagnosis and auto-generates SOPs and training modules.
   - **Revenue:** Per-site SaaS. Can be funded by workforce grants.
   - **Source:** D11.
7. **Data-center scope estimating and submittal automation for electrical and mechanical subcontractors**
   - **Problem:** Trades are short of workers while data-center build is booming. Submittals and RFIs eat scarce project-manager time.
   - **Product:** Parses specs and drawings into submittal logs, drafts RFIs, and supports estimating for data-center MEP scopes.
   - **Revenue:** Per-project or per-seat.
   - **Source:** D6.
8. **Large-load interconnection and utility-application tracker**
   - **Customer:** Data-center developers, industrial sites and EV-fleet depots.
   - **Problem:** Queues are growing and reserve margins are tight, with peak demand +26% by 2035.
   - **Product:** Utility-by-utility requirement library, application auto-fill, queue monitoring and alerts.
   - **Revenue:** Per-project subscription.
   - **Sources:** D10, D6.
9. **Tax audit-readiness packs for mid-market multinationals newly in Pillar Two/DST scope**
   - **Problem:** Nearly all expect more audits, but fewer than half feel prepared, and talent is the top barrier (44%).
   - **Product:** Assembles IDR responses, transfer-pricing documentation and an evidence index from ERP and data-room files.
   - **Revenue:** Per-entity annual subscription, sold via mid-tier accounting firms.
   - **Source:** E8.
10. **Carve-out and TSA tracker for mid-market PE and corporate divestitures**
    - **Problem:** 42% of CEOs plan divestments and 62% plan M&A. TSAs are run in spreadsheets.
    - **Product:** TSA service catalog, SLA and cost tracking, exit milestones and cost-recharge invoicing.
    - **Revenue:** Per-deal license.
    - **Source:** E2.
11. **Cyber continuity plan and tabletop-as-a-service for SMBs and the mid-market**
    - **Problem:** 61% lack an operational cyber continuity plan, and frontier AI is speeding up exploits.
    - **Product:** Generates a tailored IR/BCP from the client's stack, runs quarterly AI-facilitated tabletop exercises, and produces evidence for cyber insurers.
    - **Revenue:** Subscription, distributed through MSPs and insurance brokers.
    - **Sources:** P8, P7.
12. **Outsourced, AI-assisted DDQ/RFP and client-reporting desk for boutique asset managers**
    - **Problem:** Cost-income ratios around 66–70% and rising opex.
    - **Product:** An answer library plus a drafting engine for DDQs and RFPs, and automated quarterly client letters.
    - **Revenue:** Per-manager subscription.
    - **Source:** S2.
13. **Claims-leakage and subrogation-recovery service for MGAs and small P&C carriers**
    - **Problem:** Combined ratio about 99%.
    - **Product:** Reviews closed claims for missed subrogation and overpayment, and recovers on contingency.
    - **Revenue:** Share of recoveries.
    - **Source:** D4.
14. **Employer-sponsored international hiring pipeline for trades and healthcare employers**
    - **Problem:** Technician and trades shortages, immigrant-dependent workforces, and EY's "migration as infrastructure" theme.
    - **Product:** Orchestrates sourcing partners, visa paperwork, relocation and housing per hire.
    - **Revenue:** Per-placement fee. This is services-heavy and policy-sensitive.
    - **Sources:** E7, D11, D6.
15. **Frontline AI habit coach**
    - **Problem:** 54% have used AI but only 14% use it daily, and non-managers lack L&D (51%).
    - **Product:** Role-specific micro-prompts and playbooks pushed into Slack, Teams or SMS, with usage analytics for HR.
    - **Revenue:** Per-employee per-month.
    - **Sources:** P5, P2.
    - **Caveat:** This is the weakest idea on defensibility.

**Strongest on evidence plus buildability:** #1, #2, #3, #4, #5, #9. Each solves a cost or risk problem quantified in multiple 2026 reports, can be prototyped in under 30 days, and sells to a budget owner (CFO, CISO or benefits leader) with outcome-based pricing.

## Gaps and next steps

- Re-run with `www.deloitte.com`, `www.pwc.com`, `www.ey.com` and `www.strategyand.pwc.com` allowed, to verify numbers against the primary documents and capture page and section references.
- Fill in Strategy& (Grocery Retail Outlook 2026, Future of Food 2.0, Middle East reports), Deloitte TMT Predictions 2026, Deloitte Retail and Life Sciences 2026 outlooks, the Deloitte Global Tax survey, the EY October 2026 CEO Outlook numbers, and EY "Five shifts reshaping the agentic AI economy".
