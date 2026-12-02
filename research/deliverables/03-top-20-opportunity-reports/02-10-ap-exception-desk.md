# #02 (overall rank 2 of 65, weighted score 60.5/100) — ExceptionDesk: an AI clerk that clears invoice mismatches from the AP inbox of mid-market distributors and manufacturers

**Idea ID:** 10 | **Weighted score:** 60.5 / 100 (red-teamed; competitive-research pass was 62.5 on the same weights) | **Verdict in one sentence:** Real, frequent, budgeted pain with a credible ERP-reseller channel. The window is narrowing, though: ERPs are adding AI matching themselves and well-funded AP suites are shipping supplier agents. Pursue it only as a narrow "exception resolution" overlay for one ERP and one vertical, sold through that ERP's resellers, and kill it quickly if resellers won't co-sell.

---

## 1. Business concept

**Plain-English summary.** When a company buys goods, accounts payable (AP, the team that pays suppliers) checks three documents before paying: the purchase order (what was ordered, at what price), the receiving record (what actually arrived in the warehouse), and the supplier's invoice (what the supplier is billing). This is called **three-way match**. When the three disagree (wrong price, short shipment, freight added, a duplicate invoice, a missing PO number), the invoice becomes an **exception** and sits in a queue until a human sorts it out. Sorting it out usually means emailing the buyer, the warehouse and the supplier, waiting, and chasing.

ExceptionDesk is an AI agent that sits on the shared AP inbox (e.g., ap@company.com) and has read access to the ERP (enterprise resource planning system, the company's core accounting and operations software). For each exception it:
1. classifies the cause (price variance, quantity variance, freight or surcharge, missing receipt, duplicate, missing or wrong PO);
2. gathers the evidence (PO line, receiving record, contract price, prior invoices);
3. proposes a resolution: approve within tolerance, ask the receiver to confirm the count, request a credit memo from the supplier, or route to the buyer;
4. drafts and (after human approval) sends the emails, then chases until the loop closes;
5. writes a note back to the ERP and logs the outcome for audit.

It is an **overlay**. It does not replace the AP software or ERP. That matters because the target customers often run older or mid-tier ERPs (Epicor, Infor, Sage 100/Intacct, Acumatica, NetSuite, Dynamics) and have not bought a full AP-automation suite.

**Worked example (illustrative persona; numbers are [Assumption]).** *Dana, controller at "Midwest Fastener Supply"*, an industrial distributor with $80M revenue, 2 AP clerks and Epicor Kinetic. They process ~3,000 supplier invoices a month. About 12% (~360) fail three-way match [Assumption; vendor-reported mismatch rates vary widely, see §2]. Each exception takes a clerk ~15–25 minutes of touch time spread over several days. That is ~100–150 clerk-hours a month, plus late-payment penalties and lost early-payment discounts.
- Week 1: Dana connects the AP mailbox (Microsoft 365) and grants a read-only Epicor API user. ExceptionDesk back-tests on the last 90 days of exceptions and shows that 55% would have been auto-resolved within tolerance or by a single templated email.
- Month 1: the agent drafts resolutions for all 360 exceptions. Clerks approve with one click for about 60% of them, edit 25%, and handle 15% manually. Median days-in-exception falls from 9 to 3 [Assumption, to be proven in a pilot].
- Price: $1,500/month platform fee covering 300 exceptions, then $4 per additional resolved exception, so about $1,740/month. Dana justifies it as roughly 0.7 of a clerk's capacity redirected, plus about $2–4k a month of recovered supplier credits and captured discounts [Assumption].

---

## 2. Market opportunity

**Total industry size vs. our addressable market.**
- [Consulting forecast] Bain estimates about **$100B of US spend** on "cross-system labor" that agents could take on, of which vendors capture only **$4–6B** today. Finance is one of several **$6–12B** slices. Bain's named examples include "triaging ambiguous vendor emails" and "chasing approvals" (Bain, May 7 2026; date and figures verified in the verification pass #44). This is a **top-down ceiling, not our market**.
- [Fact] The AP-automation category is already large and funded. Xelix raised $160M for agentic AP (PYMNTS), Freehand raised a $75M Series B for supplier-spend agents (BCR), and Causa Prima raised a **$20M seed (Sept 2026; $30M total)** for agent-to-agent billing-dispute resolution between buyers and suppliers (Fortune, Oct 13 2026).

**Bottom-up realistic addressable market ([Our estimate]):**
| Step | Number | Label |
|---|---|---|
| US wholesale-distribution and discrete-manufacturing firms with ~$20M–$500M revenue | ~25,000–40,000 | [Assumption], derived from Census business-size patterns; not verified in this pass. Verify with Census SUSB (NAICS 42, 31–33) |
| Share on a mid-tier ERP without a modern AP suite and with ≥150 exceptions/month | ~30% | [Assumption] |
| Reachable target firms | ~7,500–12,000 | [Our estimate] |
| Annual price | ~$24k ($2,000/month) | [Our estimate] |
| **Serviceable market** | **~$180M–$290M ARR** | [Our estimate] |
| Realistic 5-year capture for a small team (1–2%) | **$2M–$6M ARR** | [Our estimate] |

**Supporting consulting reports**
| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Bain & Company | The $100 Billion SaaS Opportunity Hiding in Cross-System Labor | 2026-05-07 | https://www.bain.com/insights/100-billion-saas-opportunity-hiding-in-cross-system-labor/ | ~$100B US cross-system labor TAM, $4–6B captured, >90% untapped; best opportunities sit "where no single system of record owns the outcome" (verified, #44) | AP exceptions are the textbook case: the PO is in the ERP, the dispute is in email, and the receipt is in the warehouse system |
| Bain & Company | Your AI budget is growing. Your returns aren't. Here's why | 2026-06-01 | https://www.bain.com/insights/your-ai-budget-is-growing-your-returns-arent-heres-why/ | Data access is the top barrier at 41%; 38% run AI with "human approval required" (verified, #13) | Supports a human-approval-queue design and warns that ERP data access is the main execution risk |
| Bain & Company | Realization Rate: The Metric Reshaping Enterprise AI | 2026-10-08 | https://www.bain.com/insights/realization-rate-the-metric-reshaping-enterprise-ai/ | Gen-AI realization ~38% vs ~52% for traditional automation (verified, #12) | Buyers want measurable, narrow outcomes, so pricing per resolved exception fits |
| L.E.K. Consulting | 2025 Office of the CFO Survey: A Study of AI in the OCFO | 2025-12-03 | https://www.lek.com/insights/technology/lek-consultings-2025-office-cfo-survey-study-ai-ocfo | ~60% of CFOs see AI as one of the most impactful OCFO technologies; CFOs prefer AI embedded in existing software (batch-E, V1 snippet) | Supports the overlay/ERP-embedded positioning. It also warns that CFOs may wait for their ERP vendor |

**Independent cross-check.**
- [Fact] Sage Intacct's 2026 releases added AI **three-way matching** (2026 R3) and AP anomaly detection (Sage Intacct release notes; ERP Today).
- [Fact] Acumatica embedded AvidXchange's AP-as-a-service payment automation (search result, trade press).
- [Fact] Tipalti, Medius, Basware, Vroozi, Kognitos and Tungsten all market agentic exception handling (vendor pages).

Demand is clearly real, because incumbents are spending to chase it.

**Contradicting evidence.**
- [Fact] McKinsey's State of AI 2026 finds **32% of firms decided against buying software they could build in-house with coding agents** (verification #2). A capable controller with an ERP partner could script some of this.
- [Fact] Sage Intacct and other ERPs are absorbing the *matching* step natively. What remains open is the *resolution* step (the email chase with suppliers and receivers), and that is narrower.
- Vendor statistics such as "40% of invoices mismatch" and "touchless rates plateau at 60–70%" are vendor-authored and unverified. True exception volumes at our target size are **unknown**. We would find out from 15 controller interviews plus back-tests on real exception logs.

---

## 3. Customer profile

- **Company:** US (later UK/Canada) wholesale distributors (industrial MRO, electrical, plumbing/HVAC, fasteners, food-service, building products) and discrete manufacturers. Revenue $20M–$500M; 1–6 AP staff; 1,000–15,000 invoices a month; ERP is Epicor, Infor CSI/SX.e, Sage 100/X3/Intacct, Acumatica, NetSuite or Dynamics BC/GP.
- **Decision-maker:** Controller or VP Finance (economic buyer). The AP manager is the daily user and champion. IT or the ERP partner approves data access. At PE-backed firms, the operating partner pushing back-office cost-out is an influencer.
- **Frequency of pain:** daily. Exceptions arrive continuously, peak at month-end close, and create supplier escalations ("why haven't we been paid?").
- **What they spend today:** clerk salaries. [Assumption] An AP clerk costs roughly $45–60k fully loaded; we have not verified this against BLS in this pass. Some firms also pay for an AP-capture tool (OCR) or an outsourced AP service; others pay for nothing beyond the ERP.
- **Where to reach them:**
  - ERP partner (VAR, value-added reseller) ecosystems: Epicor, Acumatica and Sage partner networks and their user conferences.
  - Distribution trade associations (e.g., NAW, and vertical groups such as electrical and industrial distribution associations; membership counts not verified here).
  - Controller and AP communities (IOFM, LinkedIn groups).
  - PE operating partners.

---

## 4. Product and differentiation

**What we build (v1):**
- Mailbox connector (Microsoft Graph / Gmail).
- Read-only connector for one ERP (Epicor Kinetic REST *or* Acumatica REST; pick one).
- Exception classifier, evidence pack and resolution recommender.
- Email draft/send/chase engine with approval.
- Supplier-credit tracker.
- Weekly "cash recovered and hours saved" report.

**Competitor table**
| Name | Price (public?) | Strengths | Weaknesses for our segment |
|---|---|---|---|
| Sage Intacct native AI (3-way match, anomaly detection) | Bundled/unknown | Native, free-ish, trusted | Matching and flagging, not cross-company email resolution; Sage-only |
| Basware Supplier Agent | Not public | Contacts suppliers, handles disputes; large installed base | Enterprise suite; requires Basware |
| Medius Supplier Conversations | Not public | Auto-answers supplier email | Suite purchase; reported 8–12-week go-live (unverified) |
| Xelix | Not public ($160M raised) | Statement reconciliation, duplicates, helpdesk | Mid/large-enterprise focus |
| Tipalti / Stampli / Vic.ai | Vic.ai example ~$25k/yr (snippet); others not public | Full AP suites with agents | Rip-and-replace; priced for higher invoice volumes |
| Causa Prima | Take-rate on early-payment deals | $30M raised; agent-to-agent AP↔AR network | Network play focused on payment terms; early (founded 2026) |
| Kognitos, Vroozi, Tungsten, HighRadius, Peakflo | Mostly custom | Agentic exception handling | Mostly enterprise or horizontal |
| ERP VAR custom scripts / BPO AP outsourcing | Hourly / per invoice | Trusted relationship | Labor-based, not productized |

**Why switch?**
- No rip-and-replace: it overlays the ERP the firm already has.
- Live in about 2 weeks on one ERP.
- Priced per *resolved* exception, with a visible dollar-recovery report.
- A vertical-specific exception playbook, e.g., distributor freight and surcharge rules and vendor price-list updates.

**What incumbents could copy:**
- ERP vendors could add supplier-email resolution within 12–24 months. Sage already does matching.
- AP suites already have supplier agents.

Our only durable edges are:
1. a **channel** (VARs who earn margin reselling us);
2. **vertical exception libraries** and supplier-response templates;
3. **switching costs** from tuned tolerances and supplier histories.

These are moderate, not strong, moats.

---

## 5. Business model

**Pricing tiers ([Our estimate]):**
| Tier | Price | Includes |
|---|---|---|
| Starter | $900/month | 1 entity, 150 resolved exceptions, 1 mailbox |
| Growth | $1,800/month | 400 resolved exceptions, supplier-credit tracker, Teams/Slack approvals |
| Scale | $3,500/month | 1,200 exceptions, multi-entity, SSO, audit export |
| Overage | $3–5 per resolved exception | |
| Onboarding | $2,500 one-off | ERP connector setup and back-test |
| VAR margin | 20–30% recurring revenue share | Partner discount |

**Unit economics per $2,000/month customer ([Our estimate]):**
- LLM inference ~$80–150. Assumes ~400 exceptions × ~20 calls × modest token counts; to be measured.
- Hosting, logging and security tooling ~$60.
- Human QA, i.e. founder or contractor spot-checks, ~$100–200 early on.
- **Gross margin ~80–85%**, falling to ~75% after a 25% VAR revenue share.
- **Operating margin:** negative in year 1. 25–40% at scale is plausible if the VAR channel carries sales cost.

---

## 6. Customer acquisition

**First 10:**
- Founder-led outreach to controllers in one vertical on one ERP. Use LinkedIn Sales Navigator, filtered by title, industry and "Epicor" in company tech-stack data. Data from providers such as BuiltWith or HG Insights would be needed, and its cost is unknown.
- Offer a free 90-day exception back-test in exchange for anonymised exception logs, and convert 3–5 of those into paid design partners.
- In parallel, pitch 10 Epicor or Acumatica VARs on a co-sell pilot.

**First 100:**
- Sign 3–5 VARs, each with hundreds of mid-market clients, to a reseller agreement. Run joint webinars for their customer base and get a listing in the ERP marketplace (e.g., Acumatica Marketplace).
- Publish case studies with dollar recovery figures.
- Sponsor or present at a vertical distribution association event.

**First 1,000:**
- Expand to a second and third ERP.
- Build PE portfolio-wide deals, where one operating partner rolls out to 5–15 portfolio companies.
- Add an outsourced-AP/BPO partner channel.

**Channel verdicts:**
- **Google Ads:** weak to moderate.
  - [Fact] LocaliQ's 2025 benchmark puts the average Google Ads CPC (cost per click) across industries at **$5.26** (MediaPost) and the business-services cost per lead at **$103.54** (Search Engine Land).
  - Keyword-level CPCs for "AP automation" or "3-way match software" were **not obtained**. Expect them to be well above average, because funded suites bid on them. The next step is Google Keyword Planner.
  - Search intent for "three-way match exception" is low volume. Use ads only for retargeting and branded terms.
- **Meta Ads:** **no.** Controllers at $80M distributors are not reachable efficiently on Meta for a $24k/year B2B purchase.
- **LinkedIn Ads:** possibly, for webinar sign-ups only.
- **Best channels:** VAR co-sell, founder outbound, PE operating partners, trade associations.

**CAC estimate ([Our estimate]):**
- Direct, founder-led: ~40 hours of founder time plus ~$1,500 of tools and travel per closed customer, so **~$4,000–6,000** fully costed at $75/h.
- VAR-sourced: a 25% revenue share instead of up-front CAC, roughly $500–1,000 of enablement per customer.

**Payback:** at $2,000/month ARPA (average revenue per account) and ~82% gross margin, direct CAC pays back in **~3–4 months**. This assumes the sales cycle is 60–120 days; finance purchases with data-access reviews are often slower [Assumption].

---

## 7. MVP development

**Smallest useful product:** a "read and recommend" agent for one ERP:
- ingests the AP mailbox and ERP exception list;
- classifies exceptions and assembles evidence;
- drafts the email or resolution;
- a human clicks send;
- tracks open loops and produces a weekly report.

**Essential features:**
- Mailbox OAuth connection.
- ERP read-only connector, plus a CSV fallback.
- Exception taxonomy.
- Tolerance rules.
- Draft-and-approve UI.
- Chase scheduler.
- Audit log.
- Recovery report.

**Deliberately excluded (v1):**
- Writing back to the ERP (posting, approving or paying invoices).
- Payment execution.
- OCR capture (assume invoices already exist in the ERP or capture tool).
- Multi-ERP support.
- Supplier portal.
- Autonomous sending without approval.

**Tech stack:**
- TypeScript/Next.js or Python/FastAPI.
- Postgres.
- A queue (e.g., a managed Redis/Temporal-style workflow engine).
- LLM API with structured outputs.
- Microsoft Graph and Gmail APIs.
- ERP REST APIs (Epicor Kinetic, Acumatica contract-based REST, NetSuite SuiteTalk).

**Data access requirements:**
- Read-only ERP user (POs, receipts, AP invoices, vendor master).
- Delegated mailbox access.
- Data stays per-tenant.

**Build time with Claude Code:**
- **Demo:** 7–10 days on synthetic data plus one sandbox ERP.
- **Reliable paid product:** **8–12 weeks**, including a hardened connector, an evaluation set built from real exception logs, permissions, logging, and a SOC 2-ready posture. ERP sandbox access via a VAR partnership is a dependency.

**Costs ([Our estimate]):**
- Development: <$10k cash (sandbox/partner fees, tools, ~$1–2k LLM credits), plus founder time.
- Monthly operating at 10 customers: ~$800–1,500.
- SOC 2 Type I via a compliance platform plus auditor: ~$10–20k in year 1–2. Many finance buyers will ask for it [Assumption].

**Security, privacy, legal:**
- The product touches vendor bank details and payment data, which brings **business-email-compromise risk**: an agent must never change remit-to bank details. Hard-block that action and flag it instead.
- Least-privilege, read-only by default.
- Data processing agreements.
- SOC 2 roadmap.
- Clear human-approval logs for auditors.

---

## 8. Financial potential (scenario model, not a forecast)

Staffing excludes the founder's own pay. Gross profit = MRR − 15% variable cost (LLM + QA) − infrastructure, tools and overhead (including amortised SOC 2 cost). Operating profit = gross profit − marketing − staffing.

**Conservative** (ARPA $1,500/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | $1,500 | $0 | $500 | $1,500 | $0 | −$1,500 | −$2,000 |
| 6 | 2 | $1,500 | $3,000 | $1,000 | $1,800 | $0 | $750 | −$250 |
| 12 | 5 | $1,500 | $7,500 | $1,500 | $2,500 | $0 | $3,875 | $2,375 |
| 24 | 15 | $1,500 | $22,500 | $3,000 | $3,500 | $8,000 | $15,625 | $4,625 |
| 36 | 30 | $1,500 | $45,000 | $4,000 | $5,000 | $12,000 | $33,250 | $17,250 |

ARR at month 36: $540,000

**Base** (ARPA $2,000/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 1 | $2,000 | $2,000 | $1,000 | $1,500 | $0 | $200 | −$800 |
| 6 | 4 | $2,000 | $8,000 | $2,000 | $1,800 | $0 | $5,000 | $3,000 |
| 12 | 10 | $2,000 | $20,000 | $3,000 | $2,500 | $5,000 | $14,500 | $6,500 |
| 24 | 30 | $2,000 | $60,000 | $6,000 | $3,500 | $15,000 | $47,500 | $26,500 |
| 36 | 60 | $2,000 | $120,000 | $10,000 | $5,000 | $30,000 | $97,000 | $57,000 |

ARR at month 36: $1,440,000

**Optimistic** (ARPA $2,500/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $2,500 | $5,000 | $1,500 | $1,500 | $0 | $2,750 | $1,250 |
| 6 | 6 | $2,500 | $15,000 | $3,000 | $1,800 | $3,000 | $10,950 | $4,950 |
| 12 | 16 | $2,500 | $40,000 | $5,000 | $2,500 | $10,000 | $31,500 | $16,500 |
| 24 | 50 | $2,500 | $125,000 | $12,000 | $3,500 | $30,000 | $102,750 | $60,750 |
| 36 | 110 | $2,500 | $275,000 | $20,000 | $5,000 | $60,000 | $228,750 | $148,750 |

ARR at month 36: $3,300,000


**Assumptions:**
- ARPA $1,500 / $2,000 / $2,500 (conservative / base / optimistic).
- Pilot-to-paid conversion 30% / 40% / 50%.
- Logo churn 1.5% / 1% / 0.75% per month (sticky once integrated).
- VAR share of new logos rising to 50% by month 24 in the base case.
- Direct CAC ~$5k.
- Sales cycle 60–120 days.
- No outside funding.

**Initial capital required:** ~$10k for the MVP, plus ~$25–40k of runway for SOC 2 and the first 12 months (founder unpaid).

**Break-even (excluding founder salary):**
- Base: ~month 5–6.
- Conservative: ~month 7–9, but on tiny revenue.
- Optimistic: ~month 3.
- Including a $10k/month founder salary, base-case break-even is ~month 14–16.

---

## 9. Risks and failure scenarios

1. **ERP absorption.** Sage Intacct already ships AI three-way matching, and Epicor, Acumatica and NetSuite are likely to follow. If ERPs add supplier-email resolution, our wedge shrinks to a feature.
2. **Funded AP suites move down-market.** Xelix ($160M), Tipalti and Medius could launch lighter SKUs. Causa Prima's agent-to-agent network could make one-sided inbox agents look dated.
3. **Integration and data-access friction.** Bain finds data access is the top AI barrier (41%). If IT or VARs block read access, pilots stall.
4. **Low exception volume.** At $20–50M firms, volume may be below about 150 exceptions a month, which makes the value too small.
5. **Trust and fraud.** One wrong email that changes a supplier's bank details would be fatal. Mitigate with hard rules.
6. **Long sales cycles** burn a solo founder's runway.

**Abandon if:**
- fewer than 5 of 15 interviewed controllers report ≥150 exceptions a month; **or**
- no VAR agrees to a co-sell pilot within 60 days; **or**
- back-tests on real logs show <40% of exceptions resolvable with ≤1 human edit; **or**
- fewer than 2 of 5 design partners convert at ≥$900/month by day 120; **or**
- the chosen ERP vendor announces native supplier-dispute resolution before we reach 10 customers.

---

## 10. Scores

| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 8 | 8 | — |
| Willingness to pay (15) | 7 | 7 | — |
| Market size/growth (15) | 7 | 7 | — |
| Competitive opportunity (10) | 5 | **4** | Sage Intacct shipped native AI three-way match in 2026; Causa Prima ($30M) and Freehand ($75M) are new funded entrants the earlier pass missed |
| MVP speed/feasibility (10) | 5 | **4** | A demo is fast, but a reliable product needs a hardened ERP connector, an evaluation set from real logs and SOC 2 posture |
| Acquisition feasibility (10) | 4 | 4 | — (VAR channel promising but unproven) |
| Margins/recurring (10) | 7 | 7 | — |
| Timing (5) | 7 | 7 | — |
| Defensibility (5) | 5 | 5 | — |
| Capital efficiency (5) | 5 | 5 | — |
| **Weighted total (Σ score×weight/10)** | **62.5** | **60.5** | |

**Ratings (/10):**
| Rating | Score |
|---|---|
| Overall attractiveness | 6 |
| Potential to reach $1M ARR | 6 |
| Potential for a $100M company | 4 |
| Potential for a $1B company | 2 |
| Confidence in evidence | 5 |

---

## 11. Sources

1. Bain & Company, "The $100 Billion SaaS Opportunity Hiding in Cross-System Labor" (2026-05-07): https://www.bain.com/insights/100-billion-saas-opportunity-hiding-in-cross-system-labor/
2. Bain & Company, "Your AI budget is growing. Your returns aren't. Here's why" (2026-06-01): https://www.bain.com/insights/your-ai-budget-is-growing-your-returns-arent-heres-why/
3. Bain & Company, "Realization Rate: The Metric Reshaping Enterprise AI" (2026-10-08): https://www.bain.com/insights/realization-rate-the-metric-reshaping-enterprise-ai/
4. L.E.K. Consulting, "2025 Office of the CFO Survey" (2025-12-03): https://www.lek.com/insights/technology/lek-consultings-2025-office-cfo-survey-study-ai-ocfo
5. McKinsey, "The state of AI in 2026" (mirror): https://karriere.mckinsey.de/capabilities/quantumblack/our-insights/the-state-of-ai
6. Fortune, "Startup Causa Prima raises $20 million to tackle billing disputes with AI agents" (2026-10-13): https://fortune.com/2026/10/13/startup-causa-prima-20-million-billing-disputes-ai-agents/
7. PYMNTS, Xelix $160M: https://www.pymnts.com/?p=2844900
8. BCR, Freehand $75M: https://bcrpub.com/news/freehand-raises-us75m-as-ai-takes-control-of-supplier-spending/
9. Sage Intacct 2026 R3 release notes (PO automation, anomaly detection): https://www.intacct.com/ia/docs/en_US/releasenotes/2026/2026_Release_3/Purchasing/2026-R3-po-automation-anomaly-detection.htm
10. ERP Today, "Sage Intacct Adds AI Anomaly Detection…": https://erp.today/sage-intacct-ai-anomaly-detection-lending-management/
11. Basware supplier agent (CFO Dive): https://www.cfodive.com/press-release/20260224-basware-launches-new-agentic-ai-capabilities-to-transform-intelligent-finan-1/
12. Medius (PYMNTS): https://www.pymnts.com/?p=1968426
13. Tipalti, agentic AI for AP: https://tipalti.com/blog/agentic-ai-for-accounts-payable/
14. Vroozi, invoice exceptions: https://www.vroozi.com/blog/how-agentic-ai-could-reduce-invoice-exceptions-in-accounts-payable/
15. Kognitos, 3-way match: https://www.kognitos.com/blog/best-procurement-automation-3-way-match-2026/
16. Peakflo, 3-way matching exceptions: https://peakflo.co/blog/three-way-matching-exceptions-ai-solutions
17. MediaPost, "Cost of Google Ads rises as conversions improve" (LocaliQ 2025): https://www.mediapost.com/publications/article/406007/cost-of-google-ads-rises-as-conversions-improve.html
18. Search Engine Land, Google Ads benchmarks (business services CPL): https://searchengineland.com/google-ads-costs-rise-again-but-conversions-improve-report-455663
19. Internal: research/02-competitive-research/group-1-ai-governance-finance-ops.md; research/01-source-notes/verification-pass.md
