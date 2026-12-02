# #03 (overall rank 3 of 65, weighted score 58.5/100) — ThirteenWeek: a white-labelled 13-week cash-flow and lender-reporting pack for turnaround advisors (and, second, for lenders)

**Idea ID:** 17 | **Weighted score:** 58.5 / 100 after red team (competitive-research pass: 64 stated; 63.5 by formula) | **Verdict in one sentence:** A genuine gap with a fast MVP and a tight, reachable community, but the buyer pool is small (the main US/global association has ~10,000 members, many of them lawyers), advisors partly bill for the very spreadsheet work we automate, and accounting firms and cash-forecasting tools are moving in — so it is a credible $0.5–1M ARR niche business that needs a lender-side second product to go further.

---

## Red-team summary (read first)

1. **Is there really no software?** Partly true. I found no dedicated *white-label restructuring/lender-pack* platform. But: Armanino (a top-25 US accounting firm) markets an "AI-enabled 13-week cash flow tool" bundled with its advisory services (search result; the page blocked direct reading); Zone & Co publishes NetSuite 13-week templates naming "lender reporting" as a use; Agicap sells a "dynamic 13-week direct cash flow forecast"; Float, Cash Flow Frog, Fathom, use13weeks.com and finlens target small businesses and accountants [Fact — vendor pages/search results]. Big restructuring firms (A&M, Huron, Ankura) run their own models and publish their methodology [Fact — A&M PEPI UK "CFO Service – 13 week cash flow" PDF; Huron; Ankura]. So the gap is narrower: *advisor-branded, lender-ready weekly variance packs*, not 13-week forecasting itself.
2. **Market ceiling.** The Turnaround Management Association (TMA) reports **~10,000 members in 54 chapters (34 in North America)**, and its membership includes attorneys, accountants, lenders, liquidators and academics, not only practitioners [Fact — turnaround.org]. If ~2,500 are practitioners who build cash forecasts, spread across perhaps ~1,000 firms [Assumption], and 10% buy at ~$7–9k/year, that is under $1M ARR. The ceiling is real.
3. **Incentive problem.** Turnaround advisors typically bill by the hour or by monthly retainer; the 13-week model and the weekly variance update are part of what they bill for. Some will not want to automate their own billable work, or will insist on custom Excel because lenders and courts trust a model the advisor can defend line by line [Our estimate — test this in interviews; it is the #1 kill criterion].
4. **Data quality.** Distressed companies usually have late, messy books and run on many ERPs (NetSuite, Sage, Dynamics, industry systems), not just QuickBooks/Xero. A QBO/Xero-only MVP will miss many engagements [Our estimate].
5. **Demand does exist.** Forbearance agreements and DIP (debtor-in-possession) financing orders routinely require weekly budget-vs-actual reporting against a 13-week budget [Customer demand evidence — Decipher, Kay One Consulting, Centime pages; group-2]. Distress is elevated: 13.5% of European companies classified as distressed in March 2026, up from 8.6% in 2024 [Fact — A&M Distress Alert via Consultancy.eu, verified]; A&M's EMEA annual report shows 9.2% (different scope) and expects distress to "further increase in the next 18 to 24 months" [Consulting forecast — A&M, Jul 2026].
6. **EU/DACH first?** The longlist suggested EU/DACH first. I recommend against starting there: it needs German-language product, DATEV integration and StaRUG/IDW S6 document formats, and the Roland Berger DACH restructuring study (only 6% of 130 experts expect growth) has an **unverified URL** [Source note R4]. Start in the US/UK (English, QBO/Xero/NetSuite), add DACH later with a local partner.

**Net effect:** willingness to pay, competitive opportunity, MVP feasibility and acquisition all trimmed. Score 58.5.

---

## 1. Business concept

A web app that a turnaround advisor (or fractional CFO doing distress work) uses to run the weekly cash discipline for each client company:

1. **Connect actuals:** bank feeds plus the accounting system (QBO, Xero, NetSuite first) or a CSV upload of AR/AP ageing.
2. **Build the 13-week forecast:** a direct-method model (receipts and disbursements by week) seeded from AR ageing, AP ageing, payroll calendar and debt schedule, which the advisor adjusts.
3. **Roll forward every week automatically:** last week's forecast becomes "budget", actuals drop in, the model rolls one week.
4. **Variance commentary:** AI drafts explanations of the biggest variances ("receipts $84k below forecast: customer X paid late, $60k"), which the advisor edits.
5. **Lender/court pack:** one-click PDF and Excel in the **advisor's branding**, with covenant tests (e.g., minimum liquidity, permitted variance of ±15%), borrowing-base summary and sign-off log.
6. **Lender portal (second product):** a lender sees all its distressed borrowers' weekly packs in one standard format.

**Worked example (illustrative):** *Tom is a two-partner turnaround firm in Ohio with five active engagements.* One client, a $28M-revenue metal fabricator, is under a forbearance agreement requiring a weekly variance report every Wednesday. Today his analyst spends ~6 hours a week per client rolling the Excel model and writing commentary [Assumption]. With ThirteenWeek on the **$990/month firm plan** (8 active engagements), roll-forward takes ~1.5 hours. Across five clients that frees ~22 hours a week of analyst time, which Tom uses to take on a sixth engagement. The bank's workout officer likes the consistent pack and asks Tom whether other advisors can use the same format — the opening for the lender product.

## 2. Market opportunity

**Total industry context:**
- US restructuring/turnaround advisory is a multi-billion-dollar services market [Assumption — no verified figure found; check IBISWorld or Turnarounds & Workouts rankings].
- Corporate treasury and cash-forecasting software is a larger adjacent market (Kyriba, Agicap and others) but is aimed at healthy finance teams.

**Realistic addressable market (bottom-up):**

| Segment | Count | Price/yr | Adoption | ARR | Label |
|---|---|---|---|---|---|
| Turnaround/restructuring advisory firms (US + UK) that build 13-week models | ~1,000 firms | $8k | 10% | $0.8M | [Assumption]; anchored on TMA ~10k members incl. non-practitioners [Fact] |
| Fractional-CFO firms doing cash/distress work | ~3,000 | $4k | 5% | $0.6M | [Assumption] |
| Lenders: ABL lenders, regional-bank special-assets teams, private-credit funds | ~600 | $18k | 8% | $0.9M | [Assumption] |
| **Total realistic** | | | | **~$2.3M ARR** | [Our estimate] |

This is a niche. It can support a profitable 3–5 person company; it is not a venture-scale market unless the lender product grows into private-credit portfolio monitoring, which is crowded (Chronograph, 73 Strings, iLEVEL — group-2 notes).

**Supporting consulting reports:**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Alvarez & Marsal | The A&M Distress Alert – March 2026 | Mar 2026 | https://www.consultancy.eu/news/13376/alvarez-marsal-1-in-8-european-corporates-face-financial-distress (PDF blocked) | 13.5% of >4,500 European/ME companies distressed, up from 8.6% in 2024 | Elevated distress → more 13-week engagements |
| Alvarez & Marsal | A&M Distressed Alert 2026 – Annual Report (EMEA) | Jul 2026 | https://www.alvarezandmarsal.com/sites/default/files/2026-07/A%26M%20Distressed%20Alert%202026%20Annual%20Report.pdf | 9.2% EMEA distress (four-year high); expects further increase over 18–24 months | Demand persists into 2027–28 |
| Alvarez & Marsal | PEPI UK CFO Service – 13 week cash flow | Mar 2026 | https://www.alvarezandmarsal.com/sites/default/files/2026-03/483475_PEPI-UK_CFO%20Service%20-%2013%20week%20cash%20flow.pdf | A&M sells 13-week cash flow as a productised CFO service to PE portcos | Validates the deliverable; also shows big firms compete |
| L.E.K. Consulting | 2025 US Health System Executive Survey Pt 2 | 2025 | https://ask.lek.com/sites/default/files/insights/pdf-attachments/us-hc-sys-exec-survey-pt-2-fin-divide-ei.pdf | More than half of health systems hold <180 days cash | A liquidity-stressed vertical (secondary segment) |
| Roland Berger | Restructuring Study 2026 (DACH) | 24 Sep 2026 | URL unverified | 130 DACH experts; only 6% expect growth | DACH distress — cite only as directional |

**Independent cross-check:** Wall Street Prep sells a 13-week cash flow modelling course aimed at turnaround consultants and restructuring bankers — evidence that the work is standardised enough to teach, and still done in Excel [Fact — wallstreetprep.com]. Custom 13-week model builds are offered at $3k–15k+ per engagement [Customer demand evidence — CFO-fractional, group-2].

**Contradicting evidence:** no evidence found of advisors *asking* for software (Reddit/G2 unreachable). Big firms keep models in-house. Distress cycles end; demand is cyclical.

## 3. Customer profile

- **Primary:** partner at a 1–20-person turnaround/restructuring or interim-management firm; user is the analyst or associate who updates the model weekly.
- **Secondary:** fractional CFO firms with clients in cash crunch; **lender**: workout/special-assets officer at a regional bank or ABL lender, or a portfolio manager at a private-credit fund.
- **Frequency:** weekly, for the life of each engagement (typically 3–12 months [Assumption]).
- **Spend today:** analyst time (the cost they bill on), Excel, occasionally Float/Agicap; $3–15k per custom model build.
- **Where to reach them:** TMA chapters (34 in North America) and its Distressed Investing Conference; ABFA/SFNet (secured finance) events; Turnarounds & Workouts newsletter; LinkedIn restructuring community; referrals from bankruptcy attorneys.

## 4. Product and differentiation

| Competitor | Price | Strengths | Weaknesses for this use |
|---|---|---|---|
| Excel templates / in-house models | "Free" + analyst time | Flexible, trusted by lenders and courts | Manual weekly roll-forward; inconsistent formats |
| Float | Reported $25–215/month | Xero/QBO, scenario forecasting | Built for healthy SMBs; no lender pack/white-label |
| Cash Flow Frog | Accountant multi-client plan | Cheap, multi-client | Same |
| Agicap | Quote | 13-week direct forecast, mid-market | Not advisor-branded; not variance-pack oriented |
| Fathom | Subscription | Reporting suite for accountants | Not 13-week direct method |
| Armanino AI 13-week tool | Bundled with advisory | Brand, AI categorisation | Sold with Armanino services; competitor to the advisor |
| use13weeks.com, finlens, Decipher | Low | 13-week specific | Small; SMB self-serve |
| Cync Software and other ABL collateral-monitoring tools [prior knowledge — verify] | Quote | Lender-side borrowing base | Not weekly cash variance |

**Why switch:** time saved per engagement each week, consistent lender-ready output, advisor's own branding (not a third-party logo in front of the client's bank). **What incumbents could copy:** Float/Fathom could add a "lender pack" template within a quarter; the court/lender formatting nuances and covenant tests are the only moat, plus lender adoption of a standard format.

## 5. Business model

| Plan | Price | Includes | Label |
|---|---|---|---|
| Solo advisor | $390/month | 2 active engagements; white-label PDF | [Our estimate] |
| Firm | $990/month | 8 active engagements; team seats; covenant tests | [Our estimate] |
| Extra engagement | $150/month | — | [Our estimate] |
| Lender portfolio | $1,500/month | Up to 15 borrowers in standard format; portal | [Our estimate] |
| Setup/migration of an existing Excel model | $750 one-off | Optional | [Our estimate] |

**Gross margin:** hosting ~$300–800/month, LLM commentary ~$2–5 per engagement-week [Assumption], bank-feed/accounting connectors via an aggregator (e.g., Codat/Railz/Plaid-type) at unknown per-connection cost [Unknown — get quotes]; estimated **gross margin 80–88%**. **Operating margin** at $1M ARR: 30–40% with 4 people [Our estimate].

## 6. Customer acquisition

- **First 10:** 30 interviews with TMA members via LinkedIn and local chapter events; offer to rebuild one live engagement's Excel model in the product for free; recruit one respected advisor as design partner and paid advisor (equity or fee).
- **First 100:** speak at TMA chapter meetings (34 North American chapters); publish a free, well-built "lender-ready 13-week template" (Excel) that funnels to the product; partner with 2–3 bankruptcy law firms and ABL lenders who can *ask* their advisors to use the standard pack; content on forbearance reporting requirements.
- **First 1,000:** unlikely within the advisor segment alone; requires fractional-CFO firms and lender-portfolio adoption, or UK/DACH expansion.
- **Google Ads verdict: Small test only.** "13 week cash flow template" is an informational query with likely modest volume; Finance & Insurance average CPC $3.39 and Business Services $5.87 in 2026 benchmarks [Fact — LocaliQ]; keyword-level CPC unknown. A $500–1,000 test to capture template downloads is fine.
- **Meta Ads verdict: No.**
- **CAC estimate:** mostly founder time and events: ~$1,500–3,000 per firm [Assumption: 20 hours of founder selling per firm at $75/h + $300 event share]. At ~$650/month ARPA and 85% gross margin, **payback ≈ 3–5 months**.

## 7. MVP development

- **Smallest useful product:** CSV/QBO/Xero import of AR/AP ageing and bank transactions; 13-week direct-method grid with categories; weekly lock-and-roll; variance table with AI-drafted commentary; branded PDF/Excel export; covenant check for minimum liquidity and permitted variance.
- **Excluded at first:** NetSuite/Sage connectors (CSV instead), three-statement integrated models, borrowing-base calculations, court-filing formats, lender portal, German/DATEV.
- **Stack:** Next.js + Postgres; spreadsheet-style grid (e.g., an open-source grid component); Xero/QBO APIs; bank data via Plaid or an accounting-data aggregator; Claude/OpenAI for commentary; PDF generation server-side.
- **Data access:** client company's accounting system via OAuth (advisor-initiated, client-approved), bank feed or statement uploads.
- **Build time with Claude Code:** demo in **7–10 days**; reliable product that an advisor would put in front of a bank in **4–6 weeks** (number accuracy, audit trail of edits, Excel export fidelity are the hard parts) [Our estimate].
- **Costs:** dev < $3k; monthly $300–1,000 before connector fees.
- **Legal/security:** confidential distressed-company data (possibly material non-public information for public companies — avoid public-company engagements at first); NDA-grade access controls; disclaimers that the advisor, not the software, is responsible for the forecast; SOC 2 likely requested by lenders within 12–18 months.

## 8. Financial potential (scenario model, not a forecast)

**Conservative** (advisors only; ARPA $600; churn 3%/month)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $500 | $1.0k | $0.5k | $0.3k | $0 | $0.7k | $0.2k |
| 6 | 6 | $550 | $3.3k | $1k | $0.4k | $0 | $2.9k | $1.9k |
| 12 | 15 | $600 | $9.0k | $1.5k | $0.8k | $0 | $8.2k | $6.7k |
| 24 | 28 | $600 | $16.8k | $2k | $1.5k | $5k | $15.3k | $8.3k |
| 36 | 40 | $600 | $24k | $2.5k | $2k | $8k | $22k | $11.5k |

**Base** (lender plans from month 12; ARPA $650 → $800)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $550 | $1.7k | $1k | $0.3k | $0 | $1.4k | $0.4k |
| 6 | 10 | $650 | $6.5k | $1.5k | $0.6k | $0 | $5.9k | $4.4k |
| 12 | 30 | $700 | $21k | $2.5k | $2k | $6k | $19k | $10.5k |
| 24 | 65 | $750 | $48.8k | $4k | $5k | $20k | $43.8k | $19.8k |
| 36 | 100 | $800 | $80k | $6k | $8k | $35k | $72k | $31k |

**Optimistic** (a lender mandates the format for its workout book in year 2)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 5 | $600 | $3k | $1.5k | $0.4k | $0 | $2.6k | $1.1k |
| 6 | 16 | $700 | $11.2k | $2k | $1k | $0 | $10.2k | $8.2k |
| 12 | 50 | $800 | $40k | $4k | $3.5k | $12k | $36.5k | $20.5k |
| 24 | 130 | $850 | $110.5k | $8k | $10k | $40k | $100.5k | $52.5k |
| 36 | 220 | $900 | $198k | $12k | $18k | $75k | $180k | $93k |

**Assumptions:** 25% of demoed advisor firms convert; 3 active engagements per firm on average; churn 3%/month in Conservative (engagements end, firms lapse between deals), 2.5% Base, 2% Optimistic; founder unpaid until month 12; CAC $1.5–3k. **Initial capital:** ~$5k. **Break-even (excluding founder pay):** month 3–4. **$1M ARR:** not reached in Conservative; ~month 36+ in Base ($80k MRR ≈ $0.96M ARR); ~month 20 in Optimistic.

## 9. Risks and failure scenarios

1. **Advisors won't change from Excel** (control, defensibility in court, billing incentives).
2. **Small ceiling** — the advisor segment alone tops out below $1M ARR.
3. **Cyclicality** — if credit conditions ease in 2027–28, engagements fall.
4. **Copying** — Float, Fathom, Agicap or an accounting-firm tool (Armanino) adds a lender pack.
5. **Accuracy liability** — a wrong number in a lender pack damages the advisor's credibility; they will blame the tool.
6. **Founder fit** — the founder is not a restructuring professional; credibility requires a practitioner co-founder or advisor.

**Abandon if:**
- Fewer than **5 of 20** advisor interviews say they would move a live engagement off Excel.
- Fewer than **3 paying firms** within 60 days of a working MVP.
- No lender or ABL team agrees to pilot the lender view by **month 6**.
- Average active engagements per paying firm < 1.5 (then ARPA can't support the business).

## 10. Scores

| Criterion | Weight | Competitive-pass | Red-teamed | Reason |
|---|---|---|---|---|
| Problem severity | 15 | 7 | 7 | Contractually required weekly reporting |
| Willingness to pay | 15 | 6 | 5 | Advisors bill for the manual work; incentive conflict |
| Market size/growth | 15 | 4 | 4 | TMA ~10k members incl. non-practitioners |
| Competitive opportunity | 10 | 7 | 6 | Armanino, Agicap, Zone & Co edging in; still no white-label lender pack found |
| MVP speed/feasibility | 10 | 8 | 7 | Messy ERP data beyond QBO/Xero; accuracy bar is high |
| Acquisition feasibility | 10 | 6 | 5 | Tight community but trust-led; founder not an insider |
| Margins/recurring | 10 | 8 | 8 | — |
| Timing | 5 | 6 | 6 | Elevated distress (A&M) |
| Defensibility | 5 | 4 | 3 | Templates copyable unless lenders standardise on our format |
| Capital efficiency | 5 | 8 | 8 | — |
| **Weighted total** | | **63.5** (stated 64) | **58.5** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 5 |
| Potential to reach $1M ARR | 4 |
| Potential for $100M company | 2 |
| Potential for $1B company | 1 |
| Confidence in evidence | 5 |

## 11. Sources

1. Turnaround Management Association, home and membership pages — https://turnaround.org/ ; https://my.turnaround.org/ ; https://www.turnaround.org/membership/
2. Consultancy.eu, "Alvarez & Marsal: 1 in 8 European corporates face financial distress", 23 Mar 2026 — https://www.consultancy.eu/news/13376/alvarez-marsal-1-in-8-european-corporates-face-financial-distress
3. A&M Distressed Alert 2026 Annual Report (EMEA) — https://www.alvarezandmarsal.com/sites/default/files/2026-07/A%26M%20Distressed%20Alert%202026%20Annual%20Report.pdf
4. A&M PEPI UK, CFO Service – 13 week cash flow (Mar 2026) — https://www.alvarezandmarsal.com/sites/default/files/2026-03/483475_PEPI-UK_CFO%20Service%20-%2013%20week%20cash%20flow.pdf
5. L.E.K., 2025 US Health System Executive Survey Pt 2 — https://ask.lek.com/sites/default/files/insights/pdf-attachments/us-hc-sys-exec-survey-pt-2-fin-divide-ei.pdf
6. Armanino, AI-enabled 13-week cash flow tool (search result; page blocked) — https://www.armanino.com/software/integrations-toolkits/ai-enabled-13-week-cash-flow-tool/
7. Zone & Co, 13-week cash flow forecasting in NetSuite — https://www.zoneandco.com/articles/13-week-cash-flow-forecasting-netsuite
8. Agicap, FinQuery client page — https://agicap.com/en-us/clients/finquery/
9. Huron, 4 factors that can make or break your 13-week cash flow — https://huronconsultinggroup.com/insights/factors-make-break-cash-flow
10. Ankura, The only covenant that counts — https://ankura.com/de/insights/the-only-covenant-that-counts
11. Kaufman Rossin, liquidity management case study — https://group.kaufmanrossin.com/case-study-liquidity-management.html
12. Wall Street Prep, 13-week cash flow model course — https://www.wallstreetprep.com/self-study-programs/13-week-cash-flow-model/
13. Float, compare cash flow forecasting tools — https://floatapp.com/blog/compare-cash-flow-forecasting-tools ; Capterra Float pricing — https://www.capterra.com/p/226486/Float-Cash-Flow/pricing/
14. Cash Flow Frog compare — https://cashflowfrog.com/compare/
15. 13WEEKS — https://www.use13weeks.com/ ; finlens guide — https://www.finlens.app/guides/13-week-cash-flow-forecast
16. Decipher, 13-week cash flow forecast — https://decipherhq.com/blog/13-week-cash-flow-forecast ; Kay One Consulting — https://kayoneconsulting.com/13-week-cash-flow/
17. CFO-fractional, 13-week template pricing — https://www.cfo-fractional.com/13-week-cash-flow-template
18. Centime, 13-week cash flow forecast — https://www.centime.com/articles/13-week-cash-flow-forecast
19. LocaliQ, 2026 Search Advertising Benchmarks — https://localiq.com/blog/search-advertising-benchmarks/
20. Internal: research/02-competitive-research/group-2-pricing-trade-payments-pe.md (Idea 17); research/01-source-notes/batch-E (AM-1, AM-2, LEK-1, idea 10), batch-D (R4, idea 15); verification-pass.md (#34, #40)
