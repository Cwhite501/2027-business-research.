# #16 (overall rank 21 of 65, weighted score 53.0/100) — RePrice: a client-profitability and fixed-fee repricing engine for small accounting and bookkeeping firms, built from their timesheet and invoice history

**Idea ID:** 18 | **Weighted score:** 53.0 / 100 after red team (competitive-research pass: 60) | **Verdict in one sentence:** Firms clearly want to raise and restructure fees, and the product is quick to build and easy to market through accounting communities, but Ignition — the category's pricing/proposal leader — already ships automatic bulk repricing and AI price benchmarks and has just added practice-management tools, many fixed-fee firms no longer track time, and the feature is trivially copyable, so this is a small lifestyle SaaS at best unless it finds a sharper wedge.

---

## Red-team summary (read first)

1. **The main incumbent has moved straight into this space.** Ignition launched **AutoPricing** (automatic bulk price increases when client agreements renew or services are updated) and, on 1 Oct 2025, **AI Price Insights** — "price benchmarks", "AI suggested optimal prices" and "price reasoning" embedded in its proposal workflow, built on its proposal dataset and tailored by location, firm profile and industry [Fact — CPA Practice Advisor, 1 Oct 2025]. In Feb 2026 Ignition said firms that raised prices after using Price Insights earned about 40% more revenue on reviewed services [vendor claim — ignitionapp.com]. On 18 Nov 2026 CPA Practice Advisor reported "Ignition Adds New Practice Management Tools, Client Portal to Platform" [Fact — headline only; details not read]. With practice-management data (work and possibly time), Ignition can add "this client is unprofitable — reprice" quickly.
2. **The original wedge (price from *historical timesheets*) is weaker than it looks.** Firms that already moved to fixed fees often stopped tracking time — the group-2 kill criterion. Firms still on hourly billing are the ones with data but are least ready to change [Our estimate — test in interviews].
3. **Other incumbents hold the data:** Karbon, Xero Practice Manager, Financial Cents, Canopy and TaxDome already show time vs fee or client profitability in some form [prior knowledge — verify each]; GoProposal (Sage) and Uku price new clients. MSP-side: MSPCFO (from $175 per 3 users/month) does agreement and client profitability [Fact — SourceForge]; Acronis, ConnectWise/BrightGauge, Kaseya report profitability. Agency-side: Productive.io, Scoro, Accelo, Harvest.
4. **Demand survived.** Ignition's benchmark of **219 US firms** found **80% plan to raise fees in 2026** (37% planning ~5%, 30% ~10%), and about two-thirds of firms that raised prices saw no client loss or stable profitability [Fact — Accounting Today]. Simon-Kucher's Business Services AI Study (182 leaders) found most firms still sell AI-enabled work on hourly-style models and keep efficiency gains as margin; "pricing complexity" ranks above regulation and integration as a bottleneck [Consulting survey — Simon-Kucher, early 2026].

**Net effect:** competitive opportunity, willingness to pay, market and defensibility all down. Score 53.

---

## 1. Business concept

A web app that connects to a small accounting/bookkeeping firm's practice-management and billing data and answers three questions every quarter:

1. **Which clients lose us money?** Effective hourly rate per client (fees ÷ hours, or fees ÷ estimated effort where time isn't tracked — using task counts, transaction volumes and close complexity as proxies), compared with the firm's target rate.
2. **What should each client pay?** A recommended new fixed monthly fee per client with a margin "risk band", based on the firm's own effort distribution for similar clients and scope (transactions/month, bank accounts, payroll, sales-tax filings, cleanup frequency).
3. **How do we tell them?** AI-drafted repricing letters and updated engagement-letter scope, in the firm's tone, with an optional "service tier" menu (bronze/silver/gold).

**Worked example (illustrative):** *Priya owns a 12-person bookkeeping firm with 140 monthly clients on Xero Practice Manager, average fee $650/month.* RePrice ($249/month plan) shows that 31 clients run below $60/hour effective rate against a target of $110; the worst is a restaurant group paying $900/month for ~22 hours of work. It recommends new fees for the 31 (+$11,400/month in total), drafts letters offering either the new fee or a reduced scope, and flags 6 clients likely to churn. Priya sends 25 letters; 21 accept, 4 leave. Net gain ≈ $8,500/month — about 34× the subscription [Our estimate, illustrative].

## 2. Market opportunity

**Total industry context:** US accounting services (NAICS 5412) is a very large services market [Assumption — verify via Census Economic Census]; the number of US accounting/bookkeeping firms is in the tens of thousands [Assumption — ~40–50k CPA firms plus a larger number of small bookkeeping practices; verify via Census County Business Patterns].

**Realistic addressable market (bottom-up):**

| Input | Value | Label |
|---|---|---|
| US accounting/bookkeeping firms with 5–50 staff | ~20,000 | [Assumption] |
| Doing recurring monthly (bookkeeping/CAS/tax-plus) work suitable for fixed fees | 60% → 12,000 | [Assumption] |
| Not already served by Ignition/Karbon pricing features, and with usable data | 40% → 4,800 | [Assumption] |
| Price | ~$2,200/yr | [Our estimate] |
| → Serviceable market | **~$10.6M ARR** | [Our estimate] |
| Adding UK/AU/NZ Xero firms | +50% → ~$16M | [Assumption] |

Realistic 3-year capture of 2–5% → **$0.3–0.8M ARR** [Our estimate]. MSPs and agencies would be separate products with separate data integrations — do not combine early.

**Supporting consulting/independent reports:**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Simon-Kucher | Business Services AI Study 2026 ("Services as software") | Early 2026 (some page dates inconsistent) | https://alumni.simon-kucher.com/news/13300622 | 182 leaders; most still sell on hourly-style models; ~18% "Front Runners", 30% of whom use subscription models (vs 14% of market); pricing complexity a top bottleneck | AI shrinks hours → hourly billing erodes revenue → firms need fixed-fee pricing from effort data |
| Simon-Kucher | Global Pricing Study 2025 | Jun 2025 | https://www.simon-kucher.com/sites/default/files/media-document/2025-06/COR_GPS_2025_Brochure_Digital_Final.pdf | 43% average price realisation; 54% of non-AI-users lack pricing expertise | General pricing-capability gap |
| Ignition (vendor research, via Accounting Today) | 2025 Accounting & Tax Pricing Benchmark | Aug 2025 | https://www.accountingtoday.com/news/accounting-and-tax-firms-plan-to-raise-fees-in-2026 | 219 US firms; 80% plan fee rises in 2026; ~2/3 of those that raised saw no loss or stable profitability | Demand to reprice — but published by the leading competitor |

**Contradicting evidence:** the main demand data is from Ignition, which also sells the solution; Simon-Kucher's "Front Runners" are a minority, and the study is not accounting-specific. Note: the Simon-Kucher "75% of AI providers unsure how to price" figure is **not** used here — the verification pass could not find it.

## 3. Customer profile

- **Decision-maker:** owner/managing partner of a 5–50-person accounting or bookkeeping firm, usually also the person who sets prices.
- **User:** owner, operations manager, or client-service leads.
- **Frequency:** quarterly or annual repricing; acute at tax-season end and at engagement-letter renewal (often January).
- **Spend today:** Ignition (proposals/billing), practice management (Karbon, XPM, Financial Cents, Canopy, TaxDome), pricing coaches and courses; spreadsheets for profitability.
- **Where to reach:** Xero and QuickBooks partner communities and app stores; Karbon/XPM integration marketplaces; accounting podcasts and pricing coaches (e.g., practitioners who teach value pricing); Facebook/LinkedIn groups for firm owners; state CPA society events.

## 4. Product and differentiation

| Competitor | Price | Strengths | Weaknesses |
|---|---|---|---|
| Ignition (AutoPricing, AI Price Insights, new practice-management tools) | Subscription (tiers; not checked) | Proposal + billing + pricing data across many firms; strong brand | Benchmarks from proposals (what others charge), not necessarily *your* cost to serve |
| GoProposal (Sage) | Subscription | Pricing calculator for new clients | New-client focus |
| Karbon / XPM / Financial Cents / Canopy / TaxDome | Subscription | Hold workflow and time data | Profitability views are reports, not repricing recommendations [prior knowledge] |
| Uku | Subscription | Practice management with pricing | Europe-focused [prior knowledge] |
| MSPCFO (MSP segment) | From $175 per 3 users/month | Agreement/client profitability | MSP only |
| Pricing coaches / Excel | Course fees + time | Trusted | Manual, one-off |

**Why buy us:** cost-to-serve-based (not market-benchmark-based) repricing for *existing* clients, working across whichever practice-management tool the firm uses, including firms that don't track time (effort proxies). **What incumbents could copy:** all of it — Ignition is best placed. This is a feature, not a platform.

## 5. Business model

| Plan | Price | Includes | Label |
|---|---|---|---|
| One-off Repricing Audit | $750 | Data import, client profitability report, 20 letters | [Our estimate] |
| Starter | $149/month | Up to 100 clients; quarterly refresh; letters | [Our estimate] |
| Pro | $299/month | Unlimited clients; tiered service menus; engagement-letter scope drafting; monthly refresh | [Our estimate] |
| Partner (pricing coaches) | 30% revenue share | Resell to their cohorts | [Our estimate] |

**Gross margin:** hosting + LLM ~$5–15 per firm per month [Assumption] → **~90%**. **Operating margin** at $0.5M ARR with 2–3 people: 30–45% [Our estimate]. Churn risk: firms may reprice once and cancel — the audit SKU monetises that honestly.

## 6. Customer acquisition

- **First 10:** 30 interviews in Xero/QBO partner communities; free repricing audit for 10 firms in exchange for case studies with dollar outcomes.
- **First 100:** partnerships with 3–5 pricing coaches/communities (revenue share); webinars ("find your 20 unprofitable clients in 20 minutes"); Xero App Store and Karbon/XPM integrations; content around January engagement-letter season.
- **First 1,000:** app-marketplace SEO and partner channel; expansion to UK/AU/NZ Xero firms.
- **Google Ads verdict: Marginal test only.** Business Services average CPC **$5.87** and cost per lead **$93.69**, Finance & Insurance **$3.39** / **$74.44** in 2026 benchmarks [Fact — LocaliQ]. At ~$190/month ARPA, a $75–95 lead with ~10–15% lead-to-paid conversion gives ~$500–950 CAC — payback 3–5 months, workable but inferior to community/partner channels; keyword volume for "accounting firm pricing software" is unknown.
- **Meta Ads verdict: Test lightly** (accountant-owner audiences on Facebook groups are large; retargeting webinar visitors). No CPC evidence specific to this audience found.
- **CAC estimate (blended):** ~$300–600 [Assumption: 40% partner/community, 30% marketplace, 30% paid]; payback **2–4 months** at 90% gross margin.

## 7. MVP development

- **Smallest useful product:** CSV import (time entries, invoices, client list) + Xero Practice Manager/Karbon API (one first) → client profitability table → recommended fee per client with risk band → AI letter drafts → export.
- **Excluded:** proposal/e-signature and billing (Ignition's territory), payments, MSP/agency versions, benchmarks across firms.
- **Stack:** Next.js + Postgres; XPM/Karbon/QBO/Xero APIs; Claude for letters; simple statistical model (median effort per scope driver; quantile bands).
- **Data access:** firm's own practice-management and billing data via OAuth/API keys; for firms without time tracking, a short questionnaire per client plus Xero transaction counts as effort proxies.
- **Build time with Claude Code:** demo in **5–7 days**; reliable paid product with two integrations in **3–4 weeks** [Our estimate].
- **Costs:** < $2k initial; $150–400/month running.
- **Legal/privacy:** client financial metadata (not client tax returns) — standard SaaS privacy, DPA for UK/EU firms (GDPR); AICPA/IESBA fee-related ethics (no contingent fees for attest clients — our tool only recommends fixed fees, fine).

## 8. Financial potential (scenario model, not a forecast)

**Conservative** (ARPA $160; churn 4%/month)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 5 | $150 | $0.8k | $0.5k | $0.2k | $0 | $0.6k | $0.1k |
| 6 | 18 | $155 | $2.8k | $1k | $0.3k | $0 | $2.5k | $1.5k |
| 12 | 50 | $160 | $8.0k | $1.5k | $0.6k | $0 | $7.4k | $5.9k |
| 24 | 100 | $160 | $16k | $2.5k | $1.2k | $4k | $14.8k | $8.3k |
| 36 | 140 | $160 | $22.4k | $3k | $1.8k | $6k | $20.6k | $11.6k |

**Base** (ARPA $180–190; churn 3%/month)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 10 | $170 | $1.7k | $1k | $0.2k | $0 | $1.5k | $0.5k |
| 6 | 35 | $175 | $6.1k | $2k | $0.5k | $0 | $5.6k | $3.6k |
| 12 | 100 | $180 | $18k | $3k | $1.5k | $5k | $16.5k | $8.5k |
| 24 | 230 | $185 | $42.6k | $5k | $3.5k | $15k | $39.1k | $19.1k |
| 36 | 350 | $190 | $66.5k | $7k | $5.5k | $25k | $61k | $29k |

**Optimistic** (pricing-coach channel + Xero marketplace traction, UK/AU expansion)

| Month | Paying customers | ARPA | MRR | Marketing | Infra | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 20 | $180 | $3.6k | $1.5k | $0.3k | $0 | $3.3k | $1.8k |
| 6 | 70 | $185 | $13k | $3k | $1k | $0 | $12k | $9k |
| 12 | 220 | $190 | $41.8k | $6k | $3k | $10k | $38.8k | $22.8k |
| 24 | 500 | $195 | $97.5k | $12k | $7k | $35k | $90.5k | $43.5k |
| 36 | 800 | $200 | $160k | $18k | $11k | $60k | $149k | $71k |

**Assumptions:** trial-to-paid 15% (group-2 kill threshold is 10%); churn as stated (one-and-done repricing is the main churn driver); 70% Starter / 30% Pro mix; one-off audits excluded from MRR; founder unpaid until month 12; blended CAC $300–600. **Initial capital:** ~$3–5k. **Break-even (excluding founder pay):** month 2–4. **$1M ARR:** not reached by month 36 in Conservative or Base (~$0.8M ARR); ~month 26 in Optimistic.

## 9. Risks and failure scenarios

1. **Ignition (or Karbon/XPM) ships cost-to-serve repricing** — likely within 12–18 months given Ignition's November 2026 move into practice management.
2. **Data too thin** — fixed-fee firms don't track time; effort proxies are not trusted by owners.
3. **One-and-done usage** — high churn after the first repricing round.
4. **Owner reluctance** — fear of losing clients; the tool can recommend but not make owners act.
5. **Small ceiling** — even success is a sub-$1M ARR product in the accounting vertical alone.

**Abandon if:**
- Fewer than **50%** of 20 interviewed firms can export usable time *or* effort-proxy data in under 30 minutes.
- Trial-to-paid **below 10%** after the first 100 trials.
- Monthly churn above **5%** for three consecutive months after month 6.
- Ignition (or the firm's practice-management tool) announces existing-client cost-to-serve repricing before we reach 50 paying firms.

## 10. Scores

| Criterion | Weight | Competitive-pass | Red-teamed | Reason |
|---|---|---|---|---|
| Problem severity | 15 | 6 | 5 | Firms raise prices anyway (80%) — the pain is "how much", not "whether" |
| Willingness to pay | 15 | 5 | 4 | Ignition bundles pricing intelligence in an existing subscription |
| Market size/growth | 15 | 6 | 5 | Reachable segment after incumbents is ~$10–16M ARR |
| Competitive opportunity | 10 | 5 | 3 | AutoPricing + AI Price Insights + new practice-management tools |
| MVP speed/feasibility | 10 | 7 | 7 | — |
| Acquisition feasibility | 10 | 6 | 6 | Good communities and marketplaces |
| Margins/recurring | 10 | 8 | 8 | — |
| Timing | 5 | 6 | 6 | AI-driven shift from hourly is real |
| Defensibility | 5 | 3 | 2 | Pure feature |
| Capital efficiency | 5 | 8 | 8 | — |
| **Weighted total** | | **60.0** | **53.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for $100M company | 1 |
| Potential for $1B company | 1 |
| Confidence in evidence | 6 |

## 11. Sources

1. CPA Practice Advisor, "Ignition Launches AI Price Insights…", 1 Oct 2025 — https://www.cpapracticeadvisor.com/2025/10/01/ignition-launches-ai-price-insights-to-use-ai-for-accounting-firm-pricing-strategies/169837/
2. Ignition, Accounting Today Top New Product (Feb 2026) — https://www.ignitionapp.com/news/accounting-today-top-new-product-ai
3. Ignition, 2025 Accounting & Tax Pricing Benchmark — https://www.ignitionapp.com/us/2025-accounting-tax-pricing-benchmark
4. Accounting Today, "Firms plan to raise fees in 2026" — https://www.accountingtoday.com/news/accounting-and-tax-firms-plan-to-raise-fees-in-2026
5. CPA Practice Advisor, Ignition report shows shift in pricing (21 Aug 2025) — https://www.cpapracticeadvisor.com/2025/08/21/ignition-report-shows-shift-in-pricing-for-accounting-firms/167694/
6. NYSSCPA, Firms plan fee increases in 2026 as value pricing accelerates — https://www.nysscpa.org/article-content/firms-plan-fee-increases-in-2026-as-value-pricing-accelerates-082225
7. CPA Practice Advisor, "Ignition Adds New Practice Management Tools, Client Portal to Platform", 18 Nov 2026 (headline seen as a related article on source 1; not read)
8. Simon-Kucher, Business Services AI Study 2026 — https://alumni.simon-kucher.com/news/13300622 ; https://alumni.simon-kucher.com/news/13188661
9. Simon-Kucher, Global Pricing Study 2025 — https://www.simon-kucher.com/sites/default/files/media-document/2025-06/COR_GPS_2025_Brochure_Digital_Final.pdf
10. SourceForge, MSPCFO — https://sourceforge.net/software/product/MSPCFO/
11. Bright, value-based pricing for accounting practices 2026 — https://brightsg.com/resources/value-based-pricing-accounting-practices-2026
12. Debits, how to price bookkeeping services 2026 — https://www.debits.com/how-to-price-bookkeeping-services-2026/
13. LocaliQ, 2026 Search Advertising Benchmarks — https://localiq.com/blog/search-advertising-benchmarks/
14. Internal: research/02-competitive-research/group-2-pricing-trade-payments-pe.md (Idea 18); research/01-source-notes/batch-E (SK-5, SK-4, idea 2); verification-pass.md (#38, #39)
