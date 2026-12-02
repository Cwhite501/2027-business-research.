# #01 (overall rank 1 of 65, weighted score 61.0/100) — PortfolioSprint: a fixed-price 30-day AI deployment sprint sold to lower-mid-market PE funds and repeated across their portfolio companies

**Idea ID:** 21 | **Weighted score:** 61.0 / 100 after red team (competitive-research pass: 66) | **Verdict in one sentence:** The fastest credible route to $1M of *revenue* in this whole study, but it is a consulting business with a crowded, well-funded top end (the Anthropic/Blackstone/H&F services company is explicitly aimed at mid-sized firms) and near-identical boutique offers already on the market, so it should be run as a cash-generating services wedge that funds one or two reusable software agents, not as a SaaS company.

---

## Red-team summary (read first)

What I tried to disprove, and what I found:

1. **"The lower-mid-market is under-served by the big players."** Weaker than the earlier pass assumed. Anthropic's own announcement (4 May 2026) says the new services company it formed with Blackstone, Hellman & Friedman and Goldman Sachs "will work with **mid-sized companies** across sectors", and names "community banks to mid-sized manufacturers and regional health systems" as targets. Its backing consortium also includes General Atlantic, Leonard Green, Apollo, GIC and Sequoia [Fact — anthropic.com]. Several of those sponsors own mid-market portfolio companies. The top end is not just "mega-fund portfolios" any more.
2. **"A productized sprint is a differentiated offer."** It is not. AE Studio publicly sells almost exactly this: "Week 0 select portcos… Week 1 map workflows and rank opportunities… Weeks 2–3 ship 2–4 practical automations and quantify ROI" [Fact — ae.studio PE page]. Contextual.io sells "working solutions in weeks" across PE portfolios in distribution, HVAC, logistics and manufacturing [Fact — contextual.io]. HatchWorks, West Monroe, Ciridae, BaseForge, Fixed Labs and Ideas2it also target PE portfolios (search results; prices not published).
3. **"Demand is real."** This survived. L.E.K.'s PE Pulse 2026 (100 US buyout professionals) reports an average perceived 28% productivity gain from AI, but only 21% rate their own AI expertise as advanced, and AI "has not yet scaled across firms and their portfolios" [Consulting forecast/survey — L.E.K.]. Bain's realization-rate work shows gen-AI programs realise about 38% of projected savings vs about 52% for traditional automation [Fact — Bain, verified]. Buyers have budget and a gap; they just have many sellers to choose from.
4. **Founder fit.** The founder's background is e-commerce, digital marketing and AI-assisted software, not private equity. PE operating partners buy on trust and references. This is the biggest practical obstacle and is why I cut the acquisition score.

**Net effect:** score falls from 66 to 61. The idea still ranks high because it makes money fast with almost no capital, but the "boutique white space" story is mostly gone.

---

## 1. Business concept

A small team sells a fixed-scope, fixed-price program to a private-equity fund's **operating partner** (the person at the fund responsible for improving portfolio companies' performance). The program runs in each portfolio company ("portco") for 30 days:

- **Week 1 — diagnostic.** Interview staff, pull data from the accounting system, help desk and CRM, and rank 10–20 automation opportunities by EBITDA impact (earnings before interest, tax, depreciation and amortisation — the profit number PE funds are valued on) and effort.
- **Weeks 2–4 — ship 2–3 automations into production.** Examples: customer-service email triage and draft replies, quote generation from emailed RFQs (requests for quote), accounts-receivable chasing, product-catalog clean-up for an e-commerce portco.
- **Day 30 — "EBITDA case" readout.** Measured hours saved, cost avoided or revenue gained, with a before/after baseline the fund can put in its board pack.
- **After day 30 — optional "run and improve" retainer** to monitor, fix and extend the agents.

**Software leverage (how it becomes more than consulting):** every sprint reuses a growing library of pre-built agents ("playbooks") for the same 4–5 workflows. Over time those playbooks become a licensable product: a hosted agent plus a monitoring dashboard, billed monthly per portco, which the fund's other portcos — or other funds — can buy without a full sprint.

**Worked example (illustrative persona):** *Dana, operating partner at a $600M-AUM lower-mid-market fund with 11 portcos.* She buys a **$15k fund-level diagnostic** (one week reviewing all 11 portcos remotely, ranking which have the best automation candidates). She then commissions sprints at three portcos at **$40k each**. At a $45M-revenue industrial distributor, the sprint ships (a) an RFQ-to-quote drafting agent and (b) an AR-chasing agent. Measured result after 60 days: inside-sales staff save ~25 hours/week, and days sales outstanding (DSO, average days to collect an invoice) drops 4 days. Two of three portcos sign a **$6k/month retainer**. First-year revenue from Dana's fund: $15k + $120k + (2 × $6k × ~8 months) ≈ **$231k** [Our estimate, illustrative].

## 2. Market opportunity

**Total industry context**

- 2025 buyout deal value rose 44% to $904B; about **32,000 unsold companies worth $3.8T** sit in PE portfolios, held about 7 years; Bain says deals now need roughly **10–12% annual EBITDA growth** ("12 is the new 5") [Fact — Bain Global Private Equity Report 2026, verified].
- A&M's European PE survey says "a majority of value creation programmes developed over the last two years remain far from fully realised" [Fact — A&M PEPI Europe, Dec 2025].
- McKinsey's 2026 survey: agent scaling at smaller organisations is flat at 22%, versus 40% at >$1B firms [Fact — McKinsey, State of AI 2026, verified].

**Realistic addressable market (bottom-up)**

| Input | Value | Label |
|---|---|---|
| US lower-mid-market PE funds (roughly $200M–$2B AUM) | ~1,000 | [Assumption] — a figure used in the batch-E notes without a source; verify via PitchBook/ACG membership |
| Portcos per fund | 8–15, say 10 | [Assumption] |
| Portcos suited to a 30-day AI sprint (enough process volume, usable data) | 40% | [Assumption] |
| Price per sprint | $40k | [Our estimate] |
| → Sprint market if every suited portco bought one | 1,000 × 10 × 40% × $40k ≈ **$160M one-off** | [Our estimate] |
| Retainer pool (half convert at $6k/mo) | 2,000 × $72k ≈ **$144M/yr** | [Our estimate] |

A realistic share for a 2–6 person firm is 15–40 funds over three years, i.e. **$2–6M of annual revenue at best** [Our estimate]. This is a big enough market for a profitable boutique; it is not a venture-scale market for a services firm.

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| L.E.K. Consulting | PE Pulse 2026: AI and Value Creation Lead in Weak Market | Jul 2026 | https://www.lek.com/insights/private-equity/pe-pulse-2026 | 100 US PE buyout professionals; average 28% perceived productivity gain from AI; only 21% rate their AI expertise as advanced; portcos use AI mostly for customer support and engineering | Sponsors want AI value but lack in-house skill — the core sale |
| Bain & Company | Global Private Equity Report 2026 | 23 Feb 2026 | https://www.bain.com/insights/topics/global-private-equity-report/ | 32,000 unsold companies; ~7-year holds; deals need 10–12% annual EBITDA growth | Funds must find EBITDA inside existing portcos |
| Bain & Company | Realization Rate: The Metric Reshaping Enterprise AI | 8 Oct 2026 | https://www.bain.com/insights/realization-rate-the-metric-reshaping-enterprise-ai/ | Gen AI realises ~38% of projected value vs ~52% for traditional automation (n=951) | Buyers want delivered, measured outcomes — supports a fixed-scope "EBITDA case" deliverable |
| Alvarez & Marsal | PEPI Europe — End of Year Review 2025 | Dec 2025 | https://www.alvarezandmarsal.com/sites/default/files/2025-12/PEPI-EU_End%20of%20Year%20Review%202025.pdf | Most value-creation programmes of the last two years are far from realised (200 PE executives) | Execution gap, not strategy gap |
| Alvarez & Marsal | Transformation at Scale (PEPI) | Oct 2025 | https://www.alvarezandmarsal.com/sites/default/files/2025-10/474049_PEPI_Transformation%20at%20scale%20-%20what%20it%20takes%20to%20unlock%20portfolio%20company%20performance%20today.pdf | Business-wide transformation now drives returns more than isolated cost programs | Supports a services-plus-tracking model |
| McKinsey | The state of AI in 2026: On the road to ROI | 25 Aug 2026 | https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai | Smaller firms flat at 22% agent scaling vs 40% at large firms | Mid-market lags, needs outside help |

**Independent cross-check:** Anthropic itself formed a services company because "enterprise demand for Claude is significantly outpacing any single delivery model" and mid-sized companies "lack the in-house resources to build and run frontier deployments" [Fact — anthropic.com, 4 May 2026]. Multiple PE-focused AI boutiques (AE Studio, Contextual, HatchWorks, West Monroe) advertise this exact service — a sign of demand, and of competition.

**Contradicting evidence:** McKinsey also finds 32% of firms decided against buying software they could build themselves with coding agents [Fact, verified] — portcos may increasingly do this in-house. Gartner forecasts more than 40% of agentic AI projects will be cancelled by end-2027 [Consulting forecast — Gartner via SD Times, verified]. Some funds are hiring in-house AI leads instead of buying outside help (PYMNTS, 2026).

## 3. Customer profile

- **Economic buyer:** operating partner or head of value creation at a US fund with $200M–$2B AUM. Lower-mid-market funds often have only 1–3 operating partners (group-2 research).
- **User/champion inside the portco:** CEO, CFO or COO of a $10–150M-revenue company in distribution, e-commerce, business services or light manufacturing.
- **How often they feel the problem:** constantly in 2026 — LPs (the fund's investors) and boards ask "what is your AI plan?" at every quarterly review [Our estimate]; Bain's longer holds mean funds must show EBITDA progress before exit.
- **What they spend today:** unknown in aggregate. Large-firm AI programs run six figures; boutiques don't publish prices. The group-2 entry-price estimate of $25–75k per portco sprint is [Our estimate], unverified by any published price. *How to find out:* ask 15 operating partners what they paid for their last AI or digital engagement.
- **Where to reach them:** ACG (Association for Corporate Growth) chapter events; PE operating-partner forums; LinkedIn; referrals from portco CFOs, transaction lawyers and quality-of-earnings accountants.

## 4. Product and differentiation

**What we build:** (1) a standard 30-day sprint method and contract; (2) a library of 4–5 reusable agents for distribution/e-commerce/services workflows; (3) a simple "AI value tracker" showing baseline vs current KPI per automation per portco (folds in idea 20); (4) later, a hosted agent product licensed per portco.

| Competitor | Price | Strengths | Weaknesses (for this segment) |
|---|---|---|---|
| Anthropic / Blackstone / H&F / Goldman services company (reported by Axios as "Ode"; $1.5B reported value, single secondary source) | Not published | Anthropic Applied AI engineers embedded; huge sponsor network incl. Leonard Green, Apollo, General Atlantic | Will prioritise its sponsors' portfolios and larger tickets; capacity-limited at first [Our estimate] |
| OpenAI PE deployment venture (~$4B reported, Bain Capital, TPG among investors) | Not published | Brand, capital | Same as above |
| AE Studio | Not published | Publishes an almost identical week-0-to-3 sprint for 1–2 portcos; established team | Generalist; not tied to one vertical |
| Contextual.io | Not published | Vertical pages for distribution, HVAC, logistics, manufacturing | Not public on price |
| HatchWorks AI, West Monroe, Ciridae, BaseForge, Fixed Labs, Ideas2it | Not published | Existing PE relationships (West Monroe in particular) | Larger cost base; longer engagements |
| McKinsey/Bain/BCG/Accenture | Six to seven figures [Our estimate] | Brand | Too expensive for $20M-revenue portcos |
| Fund's own AI hire | Salary | Owns knowledge | One person can't build across 10 portcos |

**Why a fund would pick us:** fixed price, a 30-day result, and hands-on e-commerce/marketing operations expertise for consumer-facing and distribution portcos. Honestly, that is a thin edge; most of the differentiation must come from published case studies with numbers.

**What incumbents could copy:** everything. Services methods are not defensible. The only durable assets are (a) case studies and fund references, and (b) the reusable agents, if they become a product.

## 5. Business model

| Line | Price | Label |
|---|---|---|
| Fund-level portfolio AI scan (1 week, up to 12 portcos, remote) | $15,000 | [Our estimate] |
| 30-day portco sprint | $40,000 (range $25–60k by size) | [Our estimate] |
| Run-and-improve retainer | $6,000 / month per portco | [Our estimate] |
| Later: hosted playbook agent licence (no sprint) | $1,500–3,000 / month per portco | [Our estimate] |
| Optional success fee | 10% of first-year measured savings above a floor | [Assumption]; hard to attribute — use sparingly |

**Unit economics per sprint (base):** ~120 people-hours of delivery (founder 50h + contract engineer 70h at $90/h ≈ $6.3k) + LLM/API and tooling ~$800 + travel ~$1,500 → direct cost ≈ $8.6k; gross margin ≈ **78% while the founder delivers unpaid**, falling to **45–55%** once delivery is fully staffed with salaried engineers [Our estimate]. Retainers: ~25 hours/month per portco → ~55–65% gross margin [Our estimate].

**Operating margin:** 20–30% at steady state for a well-run boutique [Our estimate, consistent with typical small consultancies; not sourced].

## 6. Customer acquisition

- **First 10 customers (funds or portcos):**
  - Start where the founder has credibility: e-commerce and consumer brands owned by small PE/independent sponsors. Offer the first sprint at $20–25k in exchange for a named case study.
  - Warm intros via portco CFOs, e-commerce agencies, Shopify Plus partners and accountants who do quality-of-earnings work.
  - Publish one teardown per week on LinkedIn: "how we cut quote turnaround from 2 days to 2 hours at a $40M distributor".
- **First 100:** ACG chapter talks; a free "portfolio AI readiness scan" for funds; partnerships with transaction-services accounting firms who see portcos at acquisition; apply to the Claude Partner Network (Anthropic says the new services company will join the same network, so a boutique there is a sub-contracting route, not just a competitor) [Fact on network; partnership outcome is an Assumption].
- **First 1,000:** not reachable as a services firm. Only the licensed agent product could reach 1,000 customers, sold through funds and ERP/e-commerce marketplaces.
- **Google Ads verdict: No.** Buyers don't search for this; Business Services average CPC is about **$5.87** and cost per lead about **$93.69** in 2026 benchmarks [Fact — LocaliQ 2026 Search Advertising Benchmarks], but the lead would be the wrong person (small businesses, not operating partners). Use only for retargeting case-study readers.
- **Meta Ads verdict: No.** Wrong audience and context.
- **LinkedIn Ads:** test small ($1–2k) targeting "Operating Partner" titles; CPCs unknown — measure.
- **CAC estimate:** ~60 founder-hours of networking/pitching per signed fund + $2k events/travel → at a $100/h opportunity cost, **~$8k per fund** [Assumption]. First-year revenue per fund ~$100–230k → **payback within the first sprint**.

## 7. MVP development

- **Smallest useful "product":** a one-page offer, a sprint contract (SOW — statement of work), a diagnostic questionnaire and data checklist, two reusable agents (email triage/draft reply; RFQ/quote drafting), and a KPI baseline spreadsheet.
- **Essential features of the agents:** connectors to Gmail/Outlook, HubSpot/Salesforce, QuickBooks/NetSuite; human-approval queue; logging; weekly KPI report.
- **Deliberately excluded:** fund-wide portfolio dashboards, custom model training, any fully autonomous action without a human approval.
- **Tech stack:** Python/TypeScript; Claude/OpenAI APIs; a workflow layer (n8n or Temporal); Postgres; hosted on the portco's cloud tenancy where required.
- **Data access:** read access to the portco's inbox, CRM and ERP via OAuth or service accounts; data-processing agreement (DPA) per portco.
- **Build time with Claude Code:** demo agents in **5–10 days**; a reliable, monitored, security-reviewed agent you can hand to a portco in **4–6 weeks** [Our estimate].
- **Costs:** initial < $5k (legal templates ~$2k, insurance deposit, tooling). Monthly ~$1–2k tools/APIs plus professional indemnity and cyber insurance (~$300–600/month — [Assumption]; get quotes).
- **Security/legal:** portco data must stay in approved systems; SOC 2 will be asked for by some funds (12+ months away — use a vendor-security questionnaire and the LLM providers' enterprise terms meanwhile); employment-law sensitivity — labor groups (PESP) are criticising PE AI deployments that cut jobs, so frame outcomes as capacity and service level, not headcount.

## 8. Financial potential (scenario model, not a forecast)

Monthly figures at each milestone. "Revenue" = sprints delivered that month × $40k + scans + retainers. Founder pay excluded until month 12, then $12k/month included in staffing.

**Conservative** (1 fund by month 6; sprint every ~6 weeks)

| Month | Paying customers (active retainers / funds) | Sprints this month | Monthly revenue | Recurring (MRR) | Marketing | Infra | Staffing (delivery + founder) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 / 1 | 0.5 | $20k | $0 | $1k | $0.5k | $3k | $16.5k | $14.5k |
| 6 | 1 / 1 | 0.7 | $34k | $6k | $1.5k | $1k | $6k | $27k | $24k |
| 12 | 3 / 2 | 0.7 | $46k | $18k | $2k | $1.5k | $25k | $20k | $16k |
| 24 | 6 / 4 | 1 | $76k | $36k | $3k | $2.5k | $45k | $29k | $23k |
| 36 | 8 / 6 | 1.2 | $96k | $48k | $4k | $3k | $60k | $33k | $25k |

**Base** (2 funds by month 6; 3 by month 12; one contract engineer from month 4, two salaried engineers by month 12)

| Month | Retainers / funds | Sprints / mo | Monthly revenue | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 / 1 | 1 | $55k | $0 | $2k | $1k | $8k | $46k | $42k |
| 6 | 2 / 2 | 1.3 | $64k | $12k | $3k | $1.5k | $18k | $45k | $40k |
| 12 | 6 / 3 | 1.5 | $96k | $36k | $4k | $2.5k | $45k | $49k | $42k |
| 24 | 14 / 6 | 2 | $164k | $84k | $6k | $5k | $95k | $64k | $52k |
| 36 | 22 / 9 | 2.5 | $232k (incl. $10k agent licences) | $142k | $8k | $8k | $140k | $84k | $68k |

**Optimistic** (a fund-wide framework deal in month 4; agent licences start month 12)

| Month | Retainers / funds | Sprints / mo | Monthly revenue | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 / 1 | 1.5 | $75k | $0 | $2k | $1k | $15k | $59k | $55k |
| 6 | 4 / 3 | 2 | $104k | $24k | $4k | $2k | $35k | $67k | $61k |
| 12 | 10 / 5 | 3 | $195k (incl. $15k licences) | $75k | $6k | $5k | $90k | $100k | $90k |
| 24 | 25 / 10 | 4 | $350k (incl. $40k licences) | $190k | $10k | $10k | $190k | $150k | $135k |
| 36 | 40 / 15 | 5 | $520k (incl. $80k licences) | $320k | $15k | $18k | $300k | $202k | $180k |

**Assumptions:** sprint price $40k; scan $15k; 50% of sprints convert to a $6k/month retainer; retainer churn 4%/month (portcos are sold, budgets cut); a fund buys 3–4 sprints in year one; delivery engineer salary $12k/month fully loaded; contract rate $90/h; agent licence $2k/month; CAC ~$8k per fund; other overhead (insurance, legal, travel, accounting) $1–15k/month rising with scale, deducted in operating profit. **Initial capital:** ~$5–10k. **Break-even:** month 2–3 in all scenarios, because each sprint is paid 50% upfront [Assumption — insist on it]. **$1M ARR (recurring only):** reached around month 24–30 in Base (~$84–140k MRR); $1M *revenue* in year one is plausible in Base.

## 9. Risks and failure scenarios

1. **Crowding by better-connected sellers.** The Anthropic-backed company, the OpenAI venture and established firms (West Monroe, AE Studio) are already in the room with funds. A solo founder without a PE network may simply not get meetings.
2. **Founder capacity ceiling.** Realistically 1–2 concurrent sprints solo. Growth needs hiring senior engineers who can face clients — hard and expensive.
3. **Delivery risk.** Gartner's >40% cancellation forecast and Bain's 38% realization rate apply to us too. Two failed sprints at one fund kill the reference.
4. **Measured value disputes.** "Hours saved" are soft; CFOs discount them. Insist on hard KPIs (DSO, quote turnaround, tickets per agent).
5. **Commoditisation.** As models improve, portcos can do more themselves (McKinsey's 32% "build instead of buy").
6. **Reputational/labor risk** around job cuts in PE-owned companies.

**Abandon if:**
- No fund or PE-backed portco signs a paid sprint (≥$20k) within **60 days** of starting outreach.
- The first two sprints can't show a hard KPI improvement agreed by the portco CFO.
- Delivery can't be brought under ~80 people-hours per sprint by sprint 5 (no reuse = no software leverage).
- Fewer than 1 in 3 sprints converts to a retainer or second sprint by month 9.

## 10. Scores

| Criterion | Weight | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|---|
| Problem severity | 15 | 7 | 7 | — |
| Willingness to pay | 15 | 8 | 7 | Many sellers → price pressure; no published price evidence |
| Market size/growth | 15 | 7 | 7 | — |
| Competitive opportunity | 10 | 4 | 3 | Anthropic JV explicitly targets mid-sized firms; AE Studio sells the same sprint |
| MVP speed/feasibility | 10 | 9 | 8 | Offer is instant, but reliable production agents take 4–6 weeks |
| Acquisition feasibility | 10 | 5 | 4 | Founder has no PE network; trust-led sale |
| Margins/recurring | 10 | 5 | 5 | — |
| Timing | 5 | 9 | 8 | Still peak demand, but the boutique window narrowed in 2026 |
| Defensibility | 5 | 3 | 2 | Services; method copied already |
| Capital efficiency | 5 | 9 | 9 | Paid upfront |
| **Weighted total (Σ score×weight/10)** | | **66.5** | **61.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 6 |
| Potential to reach $1M ARR | 6 (revenue: 8) |
| Potential for $100M company | 2 |
| Potential for $1B company | 1 |
| Confidence in evidence | 6 |

## 11. Sources

1. Anthropic, "Building a new enterprise AI services company with Blackstone, Hellman & Friedman, and Goldman Sachs", 4 May 2026 — https://www.anthropic.com/news/enterprise-ai-services-company
2. Axios, OpenAI/Anthropic private-equity ventures, 5 May 2026 (blocked to curl; via group-2 notes) — https://www.axios.com/2026/05/05/openai-anthropic-private-equity
3. Fortune, Anthropic consulting JV, 4 May 2026 — https://fortune.com/2026/05/04/anthropic-claude-consulting-industry-joint-venture-blackstone-goldman-sachs/
4. AE Studio, PE & portfolios page — https://ae.studio/who-we-work-with/pe-portfolios
5. Contextual, AI value creation in private equity — https://contextual.io/private-equity
6. HatchWorks AI, Private Equity — https://hatchworks.com/private-equity/
7. West Monroe, Private Equity — https://www.westmonroe.com/industries/private-equity
8. BaseForge, AI implementation partners for PE (2026) — https://www.baseforge.co/blog/ai-implementation-partners-for-private-equity-portfolios-9-firms-compared-(2026)
9. Fixed Labs list — https://www.fixedlabs.ai/blog/best-ai-consultants-private-equity
10. Ideas2it — https://www.ideas2it.com/blogs/ai-transformation-partners-private-equity
11. PYMNTS, PE groups placing AI experts in portfolio companies (2026) — https://www.pymnts.com/news/artificial-intelligence/2026/private-equity-groups-begin-placing-ai-experts-in-portfolio-companies/
12. PESP, PE + AI companies criticism — https://pestakeholder.org/news/private-equity-industry-teams-up-with-ai-companies-to-fast-forward-deployment-of-ai-at-portfolio-companies-putting-millions-of-jobs-at-risk/
13. L.E.K., PE Pulse 2026 — https://www.lek.com/insights/private-equity/pe-pulse-2026
14. Bain, Global Private Equity Report 2026 — https://www.bain.com/insights/topics/global-private-equity-report/ (PDF: https://www.bain.com/globalassets/noindex/2026/bain-report_global-private-equity-report-2026.pdf)
15. Bain, Realization Rate — https://www.bain.com/insights/realization-rate-the-metric-reshaping-enterprise-ai/
16. A&M, PEPI Europe End of Year Review 2025 — https://www.alvarezandmarsal.com/sites/default/files/2025-12/PEPI-EU_End%20of%20Year%20Review%202025.pdf
17. A&M, Transformation at Scale (PEPI), Oct 2025 — https://www.alvarezandmarsal.com/sites/default/files/2025-10/474049_PEPI_Transformation%20at%20scale%20-%20what%20it%20takes%20to%20unlock%20portfolio%20company%20performance%20today.pdf
18. McKinsey, The state of AI in 2026 (mirror read) — https://karriere.mckinsey.de/capabilities/quantumblack/our-insights/the-state-of-ai
19. SD Times, Gartner: >40% of agentic AI projects will be cancelled — https://sdtimes.com/agentic-ai/gartner-more-than-40-of-agentic-ai-projects-will-be-canceled-in-next-few-years/
20. LocaliQ, 2026 Search Advertising Benchmarks (updated 1 Jun 2026) — https://localiq.com/blog/search-advertising-benchmarks/
21. Internal: research/02-competitive-research/group-2-pricing-trade-payments-pe.md (Idea 21, Idea 20); research/01-source-notes/verification-pass.md
