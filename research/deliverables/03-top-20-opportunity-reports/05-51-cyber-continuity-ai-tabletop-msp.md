# #05 (overall rank 5 of 65, weighted score 58.0/100) — DrillKit: cyber continuity plan + AI-run tabletop exercises, white-labelled for MSPs and sold at cyber-insurance renewal

**Idea ID:** 51 | **Weighted score:** 58.0 / 100 after red-team (competitive pass: 63.0 weighted) | **Verdict in one sentence:** Insurer and compliance pressure is real, and the MSP channel suits the founder, but at least six white-label tabletop platforms already exist, so this works only as a cheaper, faster, small-MSP product, not as a category creator.

> **Red-team summary.** The earlier pass knew of Aegix ($749/mo), Exigence (MSP multi-tenant), TryHackMe, Reflex, and N-able's free kit. This pass found at least three more MSP-targeted products with published prices:
> - **Breachday**: white-label, $2,500 per client slot per year, minimum 10 slots, so $25k/yr; direct plans $100–$500/mo.
> - **CyFireAI**: $2,000–$12,000/yr direct, plus wholesale white-label MSP tiers.
> - **Tabletop.ai**: AI-run tabletops scored against NIST CSF.
>
> Two findings pull in opposite directions:
> - **Good news:** published price points are *higher* than the $15–40/client/mo the earlier pass assumed, so willingness to pay is not the bottleneck at the compliance-driven end.
> - **Bad news:** the category is crowded, and the founder would enter fourth or fifth.
>
> The claim that "~85% of major carriers require a tabletop" comes from one secondary blog and is **not verified**. Treat insurer pull as "increasingly asked", not "mandatory".

## 1. Business concept

**What it does.** A "tabletop exercise" is a 60–90 minute rehearsal in which a company's leaders talk through a simulated cyber incident, such as ransomware encrypting the file server on a Friday night. They discover who calls the insurer, who calls breach counsel, where backups live, and who can approve paying an outside responder.

DrillKit lets a managed service provider (MSP, an outsourced IT company that runs IT for small businesses) do three things for each client:
1. Generate a tailored incident response and continuity plan from a 15-minute questionnaire plus data pulled from the MSP's RMM/PSA tools. RMM is remote monitoring and management software; PSA is professional services automation, the MSP's ticketing and billing system.
2. Run an AI-facilitated tabletop. The AI plays the attacker, the insurer's hotline and the press, and releases "injects" (new pieces of information) on a timeline.
3. Export an insurer- and auditor-ready evidence pack, branded with the MSP's logo: attendance, decisions made, gaps found, and a remediation list.

**Example customer.**
- **The MSP:** Marco owns a 9-person MSP in Ohio with 38 small-business clients (dental, accounting, manufacturing; 10–120 staff each).
- **The trigger:** three clients' cyber-insurance renewal forms asked "Do you have a tested incident response plan?" Marco has no vCISO (virtual chief information security officer) staff to run workshops.
- **The plan:** DrillKit Partner at $149/mo plus $25 per active client per month. He enables 12 clients ($449/mo total) and resells a "Cyber Readiness" add-on at $150/client/mo bundled into his security tier.
- **The economics:** Marco's margin is about $1,350/mo, and each annual drill takes one of his technicians about 2 hours instead of the 2 days a consultant-led workshop would take [Our estimate].

## 2. Market opportunity

**Total industry context.**
- [Consulting forecast/survey] Only **39%** of organisations have a fully operational continuity plan covering cyber (PwC 2027 Global Digital Trust Insights, 1 Oct 2026, n=3,934). 84% expect cyber budgets to rise.
- [Fact] PCI DSS 4.0 requirement 12.10 requires annual incident-response plan testing (cited by Breachday; the requirement itself is well known).
- [Customer demand evidence] Insurers and brokers increasingly ask for tested plans:
  - Aon recommends tabletops.
  - MSSP Alert reports insurers increasingly require documented, tested plans.
  - Secondary blogs (Rewired MSP, Flamingo, Ciphers Security) say carriers ask for a tabletop within 12 months. **Carrier underwriting documents were not read**, so this is unverified.

**Realistic addressable market (bottom-up).**
- [Assumption; industry estimates commonly cite 30–40k US MSPs, not verified this pass] Of those, perhaps 15,000 are small MSPs (1–20 staff) with a security tier [Our estimate].
- At $350/mo average (base fee plus about 8 clients), the theoretical US pool is 15,000 × $4,200/yr ≈ **$63M ARR** [Our estimate].
- Realistic 3-year capture of 0.5–1.5%: **75–225 MSPs ≈ $0.3–0.9M ARR**.
- Adding UK/AU MSPs and direct SMB sales roughly doubles the pool, not the capture.

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| PwC | 2027 Global Digital Trust Insights | 1 Oct 2026 | https://www.pwc.com/gx/en/news-room/press-releases/2026/senior-leaders-cyber-budget-rise.html | Only 39% have a fully operational cyber continuity plan; 84% expect budgets to rise; frontier AI speeds up exploit discovery (search-summary level) | Direct statement of the gap |
| PwC | 2026 Global Digital Trust Insights | Fall 2025 | https://pwc.com/gx/en/news-room/press-releases/2025/pwc-digital-trust-insights.html | 60% rank cyber-risk investment top-3 | Budget priority |
| Accenture | State of Cybersecurity Resilience 2025 | 26 Jun 2025 | https://newsroom.accenture.com/news/2025/only-one-in-10-organizations-globally-are-ready-to-protect-against-ai-augmented-cyber-threats | Only ~10% are ready for AI-augmented threats; 63% in the "Exposed Zone" | Readiness gap |
| IBM | 2026 Tech Leader Study | 8 Jun 2026 | https://newsroom.ibm.com/2026-06-08-new-ibm-study-finds-cios-and-ctos-face-growing-ai-control-gap-as-enterprise-deployment-scales | [Fact, verified] Average 54 agent-related incidents a year, 17% high-severity | Incident frequency rising |

**Independent cross-check.** N-able, ConnectWise and Atera all publish MSP tabletop enablement content. Vendors spend marketing on this, which signals that MSPs see it as sellable. Breachday's published MSP price ($2,500/client/yr) shows somebody believes MSPs will pay well above our planned price.

**Contradicting evidence.**
- N-able gives a tabletop kit away free.
- CISA publishes free tabletop exercise packages (CTEPs).
- SMB willingness to pay separately is unproven; MSPs bundle.
- The insurance "mandate" claim is single-sourced.

## 3. Customer profile

- **Exact customer:** owners and vCISOs of MSPs with 3–50 staff and 20–200 SMB clients, mostly in the US, UK and Australia.
- **Decision-maker:** the MSP owner. They buy tools to create new recurring revenue lines.
- **Frequency of pain:** at every client's insurance renewal (annual) and every compliance audit (PCI, SOC 2, HIPAA), plus after any incident in the news.
- **What they spend today:**
  - security stack per endpoint (unknown);
  - consultant-led tabletops: Cyber Management Alliance lists £2,495–£4,995/day on G-Cloud [Fact]; Ciphers Security cites vendor-led tabletops at $10k–$50k [secondary, unverified].
- **Where to reach them:** r/msp, MSPGeek, MSP Facebook groups, IT Nation, ASCII events, Pax8 marketplace, peer groups (HTG, Tech Tribe), MSP podcasts.

## 4. Product and differentiation

**What we build.**
- Multi-tenant app with a plan generator (NIST SP 800-61 / CISA-aligned templates), AI facilitator with voice or chat injects, an insurer-questionnaire mapper (renewal forms from the top 10 SMB carriers mapped to evidence), and an evidence pack PDF.
- PSA integrations (ConnectWise, HaloPSA, Autotask) to turn gaps into tickets.

| Competitor | Price | Strengths | Weaknesses |
|---|---|---|---|
| Breachday | $100–$500/mo direct; MSP $2,500/client/yr, min 10 slots | White-label, isolated client orgs, CTEP templates, BIA (business impact analysis) | Expensive for small MSPs ($25k/yr minimum) |
| CyFireAI | $2,000–$12,000/yr direct; MSP wholesale | Executive simulations, readiness score, white-label | Executive focus; pricing aimed at mid-market |
| Exigence | Not public | Multi-tenant for MSPs, live incident management | Broader platform, demo-led |
| Aegix (AWS Marketplace) | $749/mo | AI tabletops in your own AWS account | Enterprise/MSSP orientation |
| TryHackMe Tabletop | Not public | Huge training brand | Not MSP white-label first |
| Tabletop.ai | Not retrieved (bot-blocked) | AI-run drills scored vs NIST CSF | Unknown channel |
| N-able tabletop kit / CISA CTEPs | Free | Free, credible | Manual facilitation, no evidence pack |
| Consultants | £2,495+/day | Trust, depth | Price, scale |

**Why switch.**
- Price: no 10-slot minimum, from $149/mo.
- Insurer-questionnaire mapping.
- A tabletop a technician can run in 90 minutes with no security expertise.
- PSA ticket integration.

**What incumbents could copy.** Breachday could cut its minimum. N-able, Kaseya or ConnectWise could bundle an AI tabletop free into their security suites, which is the biggest risk.

## 5. Business model

| Tier | Price | Includes |
|---|---|---|
| Starter (MSP) | $149/mo + $25/active client/mo | White-label, plan generator, 1 AI tabletop per client per year, evidence pack |
| Pro (MSP) | $299/mo + $20/client/mo | Unlimited drills, PSA integration, insurer mapping, custom scenarios |
| Facilitated drill | $500 per exercise | Our facilitator runs it live (services bridge) |
| Direct SMB (later) | $99/mo | For firms without an MSP |

- **Gross margin:** about 85–90%. LLM cost per drill is about $2–8 [Our estimate], plus hosting and support.
- **Operating margin:** 25–40% at scale [Our estimate].
- **Cost lines:** LLM inference, hosting, PSA integration maintenance, partner support, SOC 2 Type I (about $10–20k with a compliance platform [Assumption]; MSPs will ask for it within about 12 months).

## 6. Customer acquisition

- **First 10:** post free drill scenarios and an "insurer renewal question to evidence" cheat-sheet in r/msp and MSPGeek. Run a live 30-minute demo drill webinar. Offer 60-day free founding-partner accounts and convert at $149/mo.
- **First 100:**
  - partner with 2–3 MSP peer groups and podcasts;
  - list on the Pax8 marketplace (terms not verified);
  - SEO on "ransomware tabletop scenario", "tabletop exercise template";
  - a co-branded "renewal readiness" kit for a regional cyber-insurance broker.
- **First 1,000:** RMM/PSA marketplace integrations (ConnectWise Marketplace, HaloPSA), a paid affiliate programme for MSP coaches, and international MSPs (UK, AU).

**Channel evaluation.**
- **Google Ads: limited.** [Fact] Median Business Services CPC is $5.87 (WordStream/LocaliQ 2026). "Tabletop exercise" searchers are mostly end-organisations, not MSPs. Use it only for a small branded and "tabletop exercise template" lead-magnet campaign.
- **Meta Ads: yes, small budget.** MSP owners are active in Facebook groups, and retargeting webinar visitors is cheap. No CPC data was found for this audience, so test with $1–2k.
- **LinkedIn: moderate** (MSP owner titles are well defined).

**CAC estimate [Assumption].**
- Community- and content-led: about $600 per paying MSP. Paid-assisted: about $1,200.
- At ARPA $350 and 88% gross margin, payback is about 2–4 months.
- Churn is assumed at 2.5%/month (MSP tools churn when the MSP's client churns).

## 7. MVP development

- **Smallest useful product:** a white-label web app with 10 scenarios (ransomware, BEC wire fraud (business email compromise), lost laptop, insider, cloud outage, vendor breach), an AI facilitator in chat, a plan generator, and an evidence PDF.
- **Essential features:** multi-tenant orgs, branding, participant join by room code, an inject timeline, and decision capture.
- **Deliberately excluded:** live voice deepfake injects, a full BC/DR (business continuity and disaster recovery) asset register, SIEM integration, and direct SMB self-serve.
- **Tech stack:** Next.js, Postgres (row-level security per tenant), Claude/OpenAI API for the facilitator, WebSockets for live rooms, and PDF rendering.
- **Integrations later:** ConnectWise/HaloPSA APIs, and M365 Graph to pull basic tenant facts.
- **Build time with Claude Code:** demo in 5–7 days; a reliable paid product (tenant isolation, audit logs, tested scenarios) in 3–4 weeks.
- **Costs:** dev about $2–4k; monthly operations $300–$1,000 early.
- **Security, privacy and legal:**
  - Clients' IR plans are sensitive: encrypt them, keep a strict tenant separation, and use a DPA (data processing agreement).
  - Do not market as an "insurance requirement satisfier" unless verified against carriers' forms.
  - Avoid giving legal advice on breach notification.

## 8. Financial potential (scenario model, not a forecast)

Customers = paying MSPs. Gross profit = MRR − infrastructure. Operating profit = gross profit − marketing − staffing (founder salary excluded).

| Scenario | Month | Paying MSPs | ARPA ($/mo) | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| Conservative | 3 | 3 | 300 | 900 | 1,000 | 200 | 0 | 700 | −300 |
| | 6 | 8 | 300 | 2,400 | 1,500 | 300 | 0 | 2,100 | 600 |
| | 12 | 20 | 300 | 6,000 | 2,000 | 600 | 1,500 | 5,400 | 1,900 |
| | 24 | 45 | 300 | 13,500 | 3,000 | 1,200 | 4,000 | 12,300 | 5,300 |
| | 36 | 70 | 300 | 21,000 | 3,000 | 1,800 | 6,000 | 19,200 | 10,200 |
| Base | 3 | 5 | 350 | 1,750 | 1,500 | 300 | 0 | 1,450 | −50 |
| | 6 | 15 | 350 | 5,250 | 2,500 | 500 | 1,000 | 4,750 | 1,250 |
| | 12 | 40 | 350 | 14,000 | 4,000 | 1,200 | 4,000 | 12,800 | 4,800 |
| | 24 | 100 | 350 | 35,000 | 8,000 | 3,000 | 12,000 | 32,000 | 12,000 |
| | 36 | 170 | 350 | 59,500 | 12,000 | 5,000 | 20,000 | 54,500 | 22,500 |
| Optimistic | 3 | 10 | 400 | 4,000 | 2,500 | 400 | 0 | 3,600 | 1,100 |
| | 6 | 30 | 400 | 12,000 | 5,000 | 1,000 | 3,000 | 11,000 | 3,000 |
| | 12 | 80 | 400 | 32,000 | 8,000 | 2,800 | 10,000 | 29,200 | 11,200 |
| | 24 | 220 | 400 | 88,000 | 20,000 | 7,500 | 30,000 | 80,500 | 30,500 |
| | 36 | 400 | 400 | 160,000 | 30,000 | 13,000 | 55,000 | 147,000 | 62,000 |

**Assumptions:**
- [Assumption] Average of 8 enabled clients per MSP.
- [Assumption] 2.5% monthly logo churn.
- [Assumption] 25% trial-to-paid conversion.
- [Assumption] CAC $600–$1,200.
- [Assumption] Price held flat.

**Results:**
- Base case reaches about **$714k ARR at month 36**; optimistic reaches about $1.9M.
- Initial capital: about $5–8k.
- Break-even: about month 4–6 in the base case.

## 9. Risks and failure scenarios

1. **Crowding and bundling.** Six or more direct competitors exist. If N-able, Kaseya or ConnectWise bundles an AI tabletop free, the price collapses.
2. **Insurer pull is weaker than claimed.** If carriers accept a checkbox ("we have an IR plan") without evidence, urgency drops.
3. **MSP execution.** MSPs buy tools but often fail to sell them on, which leads to churn after 3–6 months.
4. **Low moat.** An LLM-facilitated tabletop is easy to copy. A moat would need insurer or broker partnerships, or PSA integration depth.
5. **Liability optics.** If a client suffers a breach after a "passed" drill, the MSP may blame the tool.

**Abandon if:**
- Fewer than 10 paying MSPs within 90 days of launch.
- Or month-3 logo churn is above 5%/month.
- Or a major RMM/PSA vendor ships a free AI tabletop.
- Or 3 cyber-insurance brokers interviewed say a tabletop does not affect SMB terms or pricing.

## 10. Scores

| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Severity (15) | 6 | 6 | Unchanged; 39% have operational plans (PwC) |
| Willingness to pay (15) | 5 | 5 | Higher published price points (Breachday, CyFireAI) offset by free kits; net neutral |
| Market size/growth (15) | 7 | 6 | Bottom-up pool is modest; SMB pay-through unproven |
| Competitive opportunity (10) | 5 | 3 | Breachday, CyFireAI and Tabletop.ai added to an already busy field |
| MVP speed (10) | 8 | 8 | Unchanged |
| Acquisition (10) | 6 | 5 | Channel is known but noisy; competitors are already marketing to MSPs |
| Margins/recurring (10) | 8 | 8 | Unchanged |
| Timing (5) | 7 | 7 | Unchanged |
| Defensibility (5) | 3 | 2 | More entrants confirm it is easy to copy |
| Capital efficiency (5) | 8 | 8 | Unchanged |
| **Weighted total** | **63.0** | **58.0** | |

**Ratings (/10):**
- Overall attractiveness: **5**
- Potential to reach $1M ARR: **5**
- Potential for a $100M company: **2**
- Potential for a $1B company: **1**
- Confidence in evidence: **6** (pricing read directly from vendor pages; insurer mandate not verified)

## 11. Sources

1. Breachday MSP & Partner Program — https://breachday.io/msp
2. Breachday pricing — https://breachday.io/pricing
3. CyFireAI MSP use case — https://cyfire.ai/use-case-msps
4. CyFireAI pricing — https://cyfire.ai/pricing
5. Exigence IR plans & tabletops — https://www.exigence.io/platform-based-incident-response-plan
6. Tabletop.ai guide — https://tabletop.ai/blog/cybersecurity-tabletop-exercise-guide
7. Aegix on AWS Marketplace — https://aws.amazon.com/marketplace/pp/prodview-7enqibo5o4rng
8. TryHackMe Tabletop — https://tryhackme.com/business/solutions/tabletop-exercises
9. N-able tabletop kit — https://www.n-able.com/resources/cyber-incident-tabletop-exercise
10. Cyber Management Alliance on G-Cloud — https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/359571115721446
11. Ciphers Security, "Cyber Tabletop Exercise Cost 2026" (secondary; carrier claims unverified) — https://cipherssecurity.com/cyber-tabletop-exercise-cost-2026/
12. Flamingo, Cyber insurance requirements 2026 — https://www.flamingo.run/blog/cyber-insurance-requirements
13. Rewired MSP, Cyber Insurance 2026 — https://rewiredmsp.com/blog/cyber-insurance-requirements-2026/
14. MSSP Alert, "Moving beyond tabletop exercises" — https://www.msspalert.com/perspective/moving-beyond-tabletop-exercises-how-mssps-can-strengthen-client-readiness
15. Aon, "Table stakes: planning a tabletop simulation" — https://www.aon.com/risk-services/professional-services/table-stakes-planning-a-tabletop-simulation
16. PwC 2027 Global Digital Trust Insights press release — https://www.pwc.com/gx/en/news-room/press-releases/2026/senior-leaders-cyber-budget-rise.html
17. PwC 2026 Global Digital Trust Insights — https://pwc.com/gx/en/news-room/press-releases/2025/pwc-digital-trust-insights.html
18. Accenture State of Cybersecurity Resilience 2025 — https://newsroom.accenture.com/news/2025/only-one-in-10-organizations-globally-are-ready-to-protect-against-ai-augmented-cyber-threats
19. IBM 2026 Tech Leader Study — https://newsroom.ibm.com/2026-06-08-new-ibm-study-finds-cios-and-ctos-face-growing-ai-control-gap-as-enterprise-deployment-scales
20. Focus Digital / WordStream-LocaliQ 2026 CPC benchmarks — https://focus-digital.co/average-google-ads-cost-per-click-by-industry/
21. CompTIA, building effective tabletop exercises — https://connect.comptia.org/blog/building-effective-tabletop-exercises
22. Group-6 competitive research file (internal): research/02-competitive-research/group-6-industrial-cyber-workforce.md
