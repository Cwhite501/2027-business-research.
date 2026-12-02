# MVP Implementation Plan #5: MarginLeak, a fixed-price margin-leakage audit from ERP exports that converts into a monthly margin monitor for distributors

**Idea ID:** 12 | **Source profile:** `research/deliverables/03-top-20-opportunity-reports/06-12-distributor-margin-leakage-tracker.md` | **Plan date:** 2 December 2026

> **Scope decision.** As the profile recommends, this starts as a **productised service with no integration**. The client exports invoice-line, cost and pricing data from their ERP as CSV or Excel. We run a standard set of leakage analyses and deliver a dollar-quantified report in about 2 weeks. Then we convert the client into a **monthly Margin Monitor**: the same analyses on a monthly re-export, with alerts.
>
> **Vertical:** industrial MRO and electrical distributors. This is the same vertical as Plans #1 (DistroSprint) and #2 (ExceptionDesk), so one prospect list, one set of association events and one set of case studies serve all three.
>
> **ERP:** any, through a column-mapping layer. Ready-made export templates cover Epicor Prophet 21 (P21) and Acumatica first, then Epicor Eclipse and NetSuite.
>
> **Where I differ from the profile:**
> - I make the founding-audit offer explicit: **$5k, with a refund if we find less than $50k of annualised leakage**. This follows the profile's "first 3 audits at $5k with money-back guarantee" idea.
> - I add a **free "Leakage Snapshot"** on a single month of data as a lead magnet. It lowers the data-sharing barrier, which the red team identified as the biggest obstacle.

---

## 1. Summary box

| | |
|---|---|
| **What we sell** | **Margin Leakage Audit:** a 2–3 week fixed-price analysis of 24 months of invoice lines. It finds and puts a dollar figure on five leaks: slow cost pass-through, rep price overrides below floor, unexplained price dispersion across similar customers, unclaimed supplier rebates and special-pricing agreements (SPAs), and freight/small-order leakage. It ends with a ranked fix list. Then the **Margin Monitor**: a monthly refresh, alerts, and a recovered-margin tracker. Gainshare pricing is optional. |
| **To whom** | CFOs, owners/presidents and VPs of sales or pricing at US industrial MRO and electrical distributors with $20–300M revenue, especially family-owned firms and PE-backed roll-ups. |
| **Price** | Founding audit $5,000 (3 places, with the guarantee above). Standard audit $12,000 ($7,500 under $50M revenue; $18,000 over $200M). Monitor $1,500–4,000/month by size, **or** 15% of verified recovered margin with a $1,000/month floor. [Our estimate, from profile] |
| **Why now** | Companies realise only **43%** of planned price increases on average (n=2,253) [Fact — Simon-Kucher Global Pricing Study 2025, verified]. Distributor EBITDA margins slipped from 8.7% to about 8.0% since 2022 [Fact — McKinsey, search summary]. Tariff-driven supplier cost increases are making pass-through urgent [Consulting — L.E.K. 2026]. 54% of non-AI users lack in-house expertise [Fact — Simon-Kucher]. |
| **What would make us stop** | Fewer than 3 of 20 CFO conversations agree to share invoice-level data. The first two audits find under 0.5% of revenue in credible, fixable leakage. Audits still take more than 60 people-hours after audit #5. Fewer than 1 in 3 audits converts to a monitor by month 9. |

---

## 2. 30-day execution plan

**Honest timeline note.** Getting clean data out of a distributor's ERP typically takes 1–2 weeks after a "yes". The profile expects 30–50% of audit effort to go on data cleaning, and I agree. So in 30 days we can realistically:
- validate demand;
- build the pipeline on synthetic and sample data;
- deliver 1–2 free Snapshots;
- sign 2 paid founding audits;
- deliver the first audit at about day 30–35.

The monitor conversion decision lands at day 60–90. Owners: **F** founder, **CC** Claude Code, **K** contractor.

### Days 1–3: Market validation and customer discovery

| Day | Task | Owner | Hours |
|---|---|---|---|
| 1 | Build a list of 300 MRO/electrical distributors at $20–300M (Sales Navigator; NAED and ISD/IDN member lists where public; Industrial Distribution and MDM rankings; PE roll-up portfolio pages). Contacts: CFO, owner/president, VP Sales, pricing manager. **Share this list with Plans #1/#2.** | F | 5 |
| 1 | Identify 15 P21/Acumatica consultants and fractional CFOs who serve distributors (referral partners; 20% referral fee offer). | F | 2 |
| 2 | Outreach: 100 emails + 100 LinkedIn notes; 15 partner messages. Post a LinkedIn piece: "If your supplier raised costs 6% in March, when did your customers' prices move? The 9-week question." | F | 6 |
| 3 | First 4–5 discovery calls. | F | 6 |

**Target:** 20 CFO/owner conversations by day 21 (the profile's test sample) and 25 by day 30; plus 5 partner conversations.

**Discovery questions:**
1. When a supplier raises costs, how and how fast do your sell prices change? Matrix update, manual, or contract-by-contract?
2. Who can override price at order entry? Is there a floor, and do you report on overrides?
3. What was your gross margin trend over the last 8 quarters? What do you think explains it?
4. How do you track SPA (special-pricing agreement) and rebate claims with suppliers? Have you found unclaimed money before?
5. Do you enforce freight and minimum-order charges? How often are they waived?
6. What do you use today: Excel, Power BI, Phocas, a pricing tool, a consultant? What did it cost, and what did it miss?
7. **Data test:** "Could someone export 24 months of invoice lines with cost from P21/Acumatica in the next two weeks? We'll send the exact report names and columns."
8. **Price test:** "If we found $300k of annual leakage, would $12k for the audit be an easy yes? What about 15% of what you actually recover?"

### Days 4–7: Product spec, landing page, prototype

| Day | Task | Owner | Hours |
|---|---|---|---|
| 4 | Write the **data request spec**: required and optional columns, plus ERP-specific export instructions (P21: sales history / invoice line reports via its reporting tools or a SQL view by the client's admin; Acumatica: generic inquiries on AR invoice lines with cost). *Exact report names must be confirmed with a P21 consultant [Assumption].* | F + K (P21 consultant, 2 h) | 5 |
| 4–5 | Landing page, pricing, an NDA and secure-upload page, and a **sample audit report** built on synthetic data (clearly labelled). | F + CC | 8 |
| 5–7 | Synthetic data generator: a fake $60M electrical distributor with 1,500 customers, 20k SKUs, 24 months, injected leaks of known size. This is the *test oracle* for the pipeline. | CC | 8 |
| 6–7 | Prototype pipeline in DuckDB: ingest → map columns → clean → 2 analyses (cost pass-through lag; overrides below floor). | CC | 12 |

### Days 8–14: Core MVP (audit engine and report)

| Day | Task | Owner | Hours |
|---|---|---|---|
| 8–9 | Column-mapping layer with saved templates per ERP; data-quality checks (missing cost, negative margins, duplicate invoices, UoM inconsistencies, credit memos), producing a Data Quality report the client sees first. | CC | 10 |
| 9–11 | Analyses 3–5: customer-SKU price dispersion (peer groups by customer segment and volume band), rebate/SPA leakage (needs the SPA list, often a PDF/Excel, so build a semi-manual input), freight/small-order leakage. | CC | 14 |
| 11–12 | Dollar-sizing logic with conservative assumptions shown explicitly. Each finding gets an annualised $ estimate, a confidence level (high/medium/low) and a recommended fix. | CC + F | 8 |
| 12–13 | Report generator: an HTML dashboard plus a PDF. AI-written narrative per finding (Claude), but **all numbers come from the analysis tables**, and the founder reviews every report. | CC | 8 |
| 13 | Validate against synthetic data: the engine must recover the injected leaks within ±10%. | CC + F | 4 |
| 14 | Day-14 checkpoint (§13). Offer the free **Leakage Snapshot** (1 month of data, 2 analyses) to warm prospects hesitant about the full audit. | F | 4 |

### Days 15–21: Testing and onboarding early customers

| Day | Task | Owner | Hours |
|---|---|---|---|
| 15–17 | Run 1–3 Snapshots on real exports. Debug real-world data issues and expand the mapping templates. | F + CC | 15 |
| 16–18 | Close founding audits: SOW, NDA/DPA, 50% upfront ($2,500), data request sent the same day. | F | 6 |
| 18–19 | Security and data handling: encrypted upload, per-client storage bucket/prefix, deletion certificate after the engagement (unless the client moves to the monitor), access logging. | CC | 6 |
| 19–21 | **Antitrust guardrail:** no cross-client benchmarks are shown to clients until counsel reviews the approach (profile risk #6). Book a fixed-fee 1-hour consult. | F + K (lawyer) | 2 |
| 20–21 | Process founding audit #1's data as soon as it arrives: data-quality report → client call to resolve gaps. | F + CC | 8 |

### Days 22–30: Launch, acquisition, evaluation

| Day | Task | Owner | Hours |
|---|---|---|---|
| 22–27 | Audit #1 analysis and findings review with the client's CFO (a mid-point call to check that findings "ring true"). | F + CC | 16 |
| 22 | Publish "The cost pass-through lag: what we see in distributor data" (synthetic and anonymised only). | F | 3 |
| 23–26 | LinkedIn tests (§11). Co-host a webinar with a P21/Acumatica consultant or fractional CFO: "Find 1% of margin in your own invoice data". | F | 6 |
| 26–29 | Audit #2 data intake and data-quality report. | F + CC | 8 |
| 28–30 | Draft the audit #1 report (final delivery around day 30–35); present the Margin Monitor offer in the readout. Evaluate against §13; go/no-go memo. | F | 8 |

Founder total ≈ 220 h.

---

## 3. Product requirements document (PRD)

### Problem
Distributors pass supplier cost increases through slowly and unevenly. Sales reps override matrix prices. Similar customers pay very different prices, SPAs and rebates go unclaimed, and freight rules are waived. Each leak is small per line but large in total. Simon-Kucher finds companies capture less than half of planned price increases [Fact]. Enterprise pricing tools (PROS, Vendavo, Zilliant, Pricefx) are expensive and slow to implement. Small distributors rely on Excel, Power BI or a BI tool (Phocas), where *someone must already know what to look for*.

### Users and personas
- **CFO "Kevin"** (buyer). Wants a credible dollar number and a short fix list he can take to the owner and the sales VP.
- **Owner/President** (approver). Wants margin without losing customers.
- **VP Sales / pricing manager "Priya"** (user of the monitor). Wants override and pass-through alerts by rep and branch.
- **Branch managers** (recipients of monthly alerts).
- **PE operating partner** (later channel). Wants the same audit across roll-up portcos.
- **Founder/analyst** (operator). Wants a repeatable pipeline that cuts audit hours each time.

### Goals
1. Deliver an audit in ≤15 business days from clean data, with ≤60 people-hours by audit #5 and ≤30 by audit #10.
2. Each finding is traceable to invoice lines (drill-down) and carries a conservative $ estimate.
3. ≥50% audit-to-monitor conversion [profile assumption]; ≥0.5% of revenue identified as credible, fixable leakage per audit.

### Non-goals (MVP)
- No live ERP connectors, no price optimisation or recommended price lists, no CPQ (configure-price-quote) integration, no self-serve onboarding.
- No cross-client benchmarks shown to clients until antitrust review.
- No automated price changes in the ERP.

### User stories
- As Kevin, I get one data-request document with exact column names and ERP-specific export steps, so my admin can export in under 2 hours.
- As Kevin, before analysis starts I see a Data Quality report showing what's missing and how it affects confidence.
- As Kevin, I receive a ranked list of leaks with annualised $, confidence, examples, and the fix and owner for each.
- As Priya, I can drill from "Overrides below floor: $180k" to rep → customer → invoice lines.
- As Priya (monitor), each month I get alerts: reps/branches with rising overrides, supplier cost changes not yet passed through after N days, and customers drifting below peer price.
- As Kevin (monitor), I see recovered margin vs the audit baseline, which also supports gainshare billing.
- As the founder, I can onboard a new ERP export by adding a mapping template, not code.

### Functional requirements

| # | Requirement | MVP | Later |
|---|---|---|---|
| F1 | Secure upload (CSV/XLSX, up to ~5 GB), per-client isolation | ✅ | SFTP drop, scheduled export |
| F2 | Column-mapping templates (P21, Acumatica; generic) | ✅ | Eclipse, NetSuite, Infor CSD |
| F3 | Data-quality checks and report | ✅ | |
| F4 | Analysis A: cost pass-through lag (by supplier cost change event → customer price change timing; margin lost meanwhile) | ✅ | |
| F5 | Analysis B: overrides below matrix/floor (by rep, branch, customer, product line) | ✅ (needs matrix/floor, or infers a floor from the price distribution) | |
| F6 | Analysis C: price dispersion within peer groups | ✅ | ML-based peer groups |
| F7 | Analysis D: rebate/SPA leakage (SPA list vs invoice lines; expired SPAs still honoured; claimable lines not claimed) | ✅ semi-manual | PDF SPA extraction via LLM |
| F8 | Analysis E: freight and small-order leakage | ✅ | |
| F9 | Findings register with $ sizing, confidence and fix recommendation | ✅ | |
| F10 | Report: interactive HTML dashboard + PDF, AI-drafted narrative reviewed by a human | ✅ | |
| F11 | Monitor: monthly re-run, delta vs baseline, alert emails | Month 2 | Weekly |
| F12 | Recovered-margin tracker (for gainshare) with an agreed method | Month 2 | |
| F13 | Benchmarks across clients (anonymised, aggregated) | ❌ until legal review | ✅ |

### Non-functional requirements
- **Security/confidentiality:** pricing data is commercially sensitive. Encryption at rest and in transit; per-client storage prefixes with separate keys; MFA; no data leaves the US region; access logged; deletion within 30 days of the engagement end (certificate provided) unless on the monitor.
- **Privacy:** customer names are business data. Individual rep names appear in override findings, so the client decides who sees rep-level views (an HR sensitivity).
- **Accuracy:** the engine must recover injected leaks on the synthetic test set within ±10%. Every $ figure must trace to a SQL query saved with the report (reproducibility). Sizing uses conservative assumptions, shown in an appendix.
- **Performance:** a 24-month dataset of ~5–20M lines processes in under 30 minutes on a single machine (DuckDB).
- **Uptime:** a batch product; the client dashboard needs 99% availability.

### Acceptance criteria (per audit)
1. The data-quality report is accepted by the client before analysis.
2. All 5 analyses run, or are documented as "not possible with this data" with a reason.
3. Every finding ≥$10k has a drill-down to at least 10 example invoice lines.
4. The CFO confirms in the readout that ≥3 findings are credible and actionable.
5. The client's identified total and a conservative "recoverable in 12 months" figure are both stated.

---

## 4. Website and dashboard description

**Website**
1. **Home:** headline (§10); a "five leaks" graphic; a sample report preview (synthetic); CTAs for the free Snapshot and booking an audit.
2. **The audit:** the process (export → data-quality check → analysis → readout), the timeline, the data request spec (downloadable), the five analyses explained in plain English.
3. **Margin Monitor:** monthly alerts, the recovered-margin tracker, gainshare explained with a worked example.
4. **Pricing:** §9.
5. **Security & confidentiality:** how data is stored and deleted, our policy of no data sharing between clients, and the antitrust-safe approach.
6. **For ERP consultants and fractional CFOs:** the referral program.

**Client dashboard (audit)**
- **Summary:** total annualised leakage identified (and the conservative recoverable figure), a waterfall chart by leak type, the top 10 findings table ($, confidence, owner, fix).
- **Pass-through lag:** supplier cost events timeline; a lag distribution (weeks until 50%/90% of customers repriced); margin lost per event; the slowest customers.
- **Overrides:** a heatmap of rep × product line showing $ below floor; trend by month; drill-down to invoice lines.
- **Dispersion:** for each SKU family, a box plot of price by customer within a peer group; list of "below peer P25" customers with $ gap.
- **Rebates/SPA:** claimable vs claimed; expired SPAs still applied.
- **Freight/small orders:** waived charges by branch and customer.
- **Data quality:** the issues and their effect on confidence.

**Monitor dashboard (monthly)**
- KPIs vs baseline: realised price change vs cost change, override $ below floor, dispersion index, unclaimed rebates, waived freight.
- Alerts list (new this month), each with a status (open / acknowledged / fixed).
- Recovered margin tracker (method shown) and gainshare invoice preview.

---

## 5. Core user journey

1. **First touch:** Kevin reads the "pass-through lag" LinkedIn piece or is introduced by his P21 consultant or a fractional CFO.
2. **Fit call (20 min):** confirm revenue, ERP, data availability and the decision process.
3. **Free Snapshot (optional):** one month of invoice lines → a 2-page snapshot (overrides and dispersion only) within 3 business days.
4. **Proposal:** founding audit $5k with guarantee, or standard $12k; 50% upfront; NDA/DPA; the data request spec sent the same day.
5. **Data export (client, ~2 h):** upload via a secure link.
6. **Data-quality call (day 3–5):** resolve gaps such as missing cost history or the SPA list.
7. **Analysis (days 5–12)** with a mid-point check-in.
8. **Readout (90 min):** CFO, owner and VP Sales; findings, fixes and owners. Balance invoiced.
9. **Monitor offer:** monthly subscription or gainshare. The first monthly refresh is 30 days after the readout, which measures early recovery.
10. **Ongoing value:** monthly alerts and a quarterly review. PE-backed clients are introduced to their operating partner for portfolio audits.

---

## 6. Architecture and database

### Stack
- **Analysis:** Python 3.12, DuckDB (fast columnar SQL on CSV/Parquet in a single process), Polars or pandas.
- **App:** FastAPI + Jinja2/HTMX; charts with Vega-Lite (embedded JSON specs); PDF via WeasyPrint.
- **Metadata DB:** Postgres (clients, engagements, findings, alerts, users). Large client data lives as encrypted Parquet files in object storage per client, not in Postgres.
- **LLM:** Anthropic Claude `claude-opus-5-5` for (a) suggesting column mappings from headers and sample rows, (b) drafting finding narratives from the findings JSON, and (c) later, extracting SPA terms from PDFs. Structured outputs and refusal fallback are enabled. $4/$20 per million tokens [Fact — Anthropic, Nov 2026]. LLM cost per audit is < $10 [Estimate], because the analysis is SQL, not LLM.
- **Hosting:** a single small VM or container service with an attached disk (~$40–80/month) plus S3-compatible storage [Estimate].

### Component diagram

```mermaid
flowchart TB
  UP[Secure upload: signed URLs] --> RAW[(Object storage: raw files, per-client prefix, encrypted)]
  RAW --> MAP[Mapping layer: ERP templates + LLM-suggested mapping, human-confirmed]
  MAP --> CLEAN[Cleaning + data-quality checks]
  CLEAN --> PQ[(Normalised Parquet: invoice_lines, cost_history, price_matrix, spa)]
  PQ --> ENG[DuckDB analysis engine: 5 leak modules]
  ENG --> FIND[(Postgres: findings, sizing, saved queries)]
  FIND --> NARR[LLM narrative drafts -> founder review]
  NARR --> REP[Report: HTML dashboard + PDF]
  FIND --> MON[Monthly monitor: delta vs baseline, alerts]
  MON --> MAIL[Alert emails]
  SYN[Synthetic data generator with injected leaks] --> ENG
```

### Table-level schema

**Postgres (metadata)**

| Table | Key fields | Notes |
|---|---|---|
| `clients` | id, name, revenue_band, vertical, erp_type, status (prospect/audit/monitor/churned) | |
| `users` | id, client_id, email, role (cfo/owner/sales_vp/viewer/operator), mfa | rep-level visibility flag |
| `engagements` | id, client_id, type (snapshot/audit/monitor_month), period_start/end, price, status, data_received_at, delivered_at | |
| `datasets` | id, engagement_id, kind (invoice_lines/cost_history/price_matrix/spa/customers/items), file_uri, row_count, mapping_template_id, checksum | |
| `mapping_templates` | id, erp_type, kind, column_map_json, version | reusable product asset |
| `dq_issues` | id, dataset_id, check, severity, rows_affected, note | |
| `findings` | id, engagement_id, leak_type (passthrough/override/dispersion/rebate/freight), title, annualised_usd, conservative_usd, confidence, sql_ref, example_rows_uri, fix, owner, status | |
| `baselines` | id, client_id, metric, value, period | from the audit |
| `monitor_metrics` | id, client_id, month, metric, value | |
| `alerts` | id, client_id, month, type, entity (rep/branch/customer/supplier), detail_json, usd_impact, status | |
| `recovery_ledger` | id, client_id, month, metric, baseline, actual, volume_adjusted_recovery_usd, method_version | gainshare basis |
| `llm_calls` | id, purpose, model, tokens, cost, stop_reason | |
| `audit_log` | append-only actor/action/object/at | |

**Normalised analysis files (Parquet per engagement)**
- `invoice_lines` (invoice_id, line_no, invoice_date, customer_id, ship_to, branch, rep_id, sku, product_line, supplier_id, qty, uom, unit_price, unit_cost, ext_price, ext_cost, matrix_price, override_flag, price_source, freight_charged, order_total, credit_flag)
- `cost_history` (supplier_id, sku, effective_date, old_cost, new_cost)
- `price_matrix` (customer_class, product_line/sku, price_basis, multiplier, effective_date), optional
- `spa` (supplier_id, customer_id, sku/product_line, spa_cost, start, end, claim_method), optional
- `customers` (customer_id, class, segment, annual_spend), `items` (sku, product_line, supplier_id)

### Data flows
Upload → mapping (template, or LLM suggestion confirmed by the operator) → cleaning and data-quality checks → normalised Parquet → leak modules (DuckDB SQL, parameterised) → findings with saved SQL → narrative (LLM) → founder review → report. Monitor: a monthly re-export uses the same template → the same modules → deltas vs baseline → alerts plus a recovery ledger update.

### Where AI is used and how errors are caught
| Use | Error control |
|---|---|
| Column mapping suggestions | Suggestions only; the operator confirms; validation checks types, ranges, and that the price×qty≈ext_price reconciliation holds to ≥98% of rows |
| Finding narratives | The LLM receives only the findings JSON; a post-check asserts that every number in the text matches a number in the JSON; the founder reviews 100% of reports |
| SPA PDF extraction (later) | Extracted terms shown side by side with the PDF for human confirmation |
| **Not used for** | Any $ calculation, detection logic or sizing. These are deterministic SQL, tested against the synthetic oracle |

**Sizing guardrails:** exclude credit memos and one-off project pricing (flagged by order size/quote ID where available); cap dispersion "gap to peer median" at a conservative percentile (gap to P25, not the median); annualise using the trailing 12 months only; show high/medium/low confidence.

---

## 7. Integrations

| Service | Purpose | Auth | Cost | Hurdles |
|---|---|---|---|---|
| **Client ERP exports (P21, Acumatica, Eclipse, NetSuite, others)** | Source data | None (client uploads files) | $0 | Client effort; P21 report names and cost fields vary by configuration, so a P21 consultant should confirm the export recipe (~2 h paid, in budget) [Assumption]. Acumatica generic inquiries can export AR invoice lines with cost [Assumption: verify in the developer instance used for Plan #2] |
| **Object storage (S3/R2)** | Encrypted file storage, signed upload URLs | IAM keys | <$10/month | Multipart upload for large files |
| **Postgres** (managed) | Metadata | — | $0–25/month | |
| **Anthropic Claude API** | Mapping suggestions, narratives | API key | <$10/audit [Estimate] | |
| **Email (Postmark/Resend)** | Monitor alerts | API key | ~$15/month [Estimate] | SPF/DKIM setup |
| **Stripe** | Audit invoices and monitor subscriptions | — | ACH/card fees | Prefer ACH for $12k invoices |
| **E-signature, booking, outreach tools** | Sales | — | See budget | |
| **Later: live connectors** | Monthly monitor without manual export | P21 API/OData (often customer-hosted middleware [third-party claim]); Acumatica REST/OData (see Plan #2) | — | Only after ≥5 monitor clients on one ERP |

---

## 8. Launch budget (≤ $10k)

| Item | Cost | Label |
|---|---|---|
| Lawyer: audit SOW, NDA/DPA, gainshare clause (recovery method), fixed fee | $1,800 | [Estimate] |
| Antitrust counsel consult on benchmarks and data handling (1–2 h) | $800 | [Estimate] |
| Professional liability (E&O) + cyber insurance, first quarter | $1,200 | [Assumption; get quotes] |
| P21 consultant: export recipe and validation (4 h × $150) | $600 | [Assumption] |
| LinkedIn Sales Navigator (2 months) + outreach tooling/domains | $450 | [Estimate] |
| Website, domain, booking, e-signature | $250 | [Estimate] |
| Hosting, storage, DB, email (2 months) | $250 | [Estimate] |
| Claude API (dev + Snapshots + audits) | $150 | [Estimate] |
| LinkedIn ads tests | $1,500 | [Assumption; §11] |
| Industry event or association meeting (one regional NAED/ISD chapter event + travel) | $1,200 | [Assumption] |
| Travel for 1–2 on-site readouts | $800 | [Estimate] |
| Referral-partner fee reserve (20% on first referred audit) | $500 | [Assumption] |
| Contingency | $500 | |
| **Total launch budget** | **$10,000** | |

**Monthly run-rate (pre-scale):** hosting/storage/email ~$100, tools ~$300, insurance ~$400, Claude API ~$20–50, ads $0–750 → **≈ $850–1,600/month** [Estimate]. An analyst hire (~$9k/month loaded [profile]) is triggered only at ≥4 audits/month or ≥6 monitor clients.

---

## 9. Pricing page

**Headline:** Find the margin hiding in your own invoices. Fixed price, or pay from what we recover.

| Product | Price | Includes |
|---|---|---|
| **Leakage Snapshot** | Free (qualified distributors) | 1 month of invoice lines → overrides and dispersion snapshot, 2 pages, in 3 business days |
| **Margin Leakage Audit** | $7,500 (<$50M revenue) · **$12,000** ($50–200M) · $18,000 (>$200M). Founding clients: **$5,000** (3 places) | 24 months of data; data-quality report; 5 leak analyses; findings register with $ and fixes; interactive dashboard + PDF; 90-min readout; 30-day follow-up call. 50% upfront |
| **Margin Monitor** | $1,500/month (<$50M) · $2,500/month ($50–200M) · $4,000/month (>$200M). 6-month minimum | Monthly refresh; alerts by rep/branch/customer/supplier; recovered-margin tracker; quarterly review |
| **Monitor – Gainshare** | 15% of verified recovered margin, $1,000/month floor, 24-month term | Same as Monitor; recovery measured by the written method (volume-adjusted, vs audit baseline) |
| Price-increase campaign support | $5,000 per campaign | Customer tiering, letters, pass-through tracking |

**Guarantee:** founding audits: if we identify less than $50,000 of annualised, credible leakage, we refund your fee. Standard audits: if the readout doesn't identify at least 5× the audit fee in annualised leakage, the second 50% is waived.

**FAQ**
- *Do we need to install anything?* No. Your team exports files; we do the rest.
- *Which ERPs?* Any that can export invoice lines with cost. We have ready-made recipes for P21 and Acumatica.
- *Will you share our prices with anyone?* Never. Your data is isolated, used only for your analysis, and deleted 30 days after the engagement unless you subscribe to the monitor. We don't show other distributors' prices.
- *Isn't this what our BI tool does?* BI tools show what you ask for; the audit tells you where to look and what it's worth.
- *How is "recovered margin" measured for gainshare?* By a written method in your contract: price realisation vs cost change on a like-for-like basket, volume-adjusted, against the audit baseline. You can audit our calculation.
- *Will reps see this?* You decide who sees rep-level views.

---

## 10. Landing page

- **Headline:** Your supplier raised costs in March. When did your customers' prices catch up?
- **Sub-headline:** MarginLeak audits 24 months of your invoice data and shows exactly where margin slips (slow cost pass-through, overrides, inconsistent pricing, unclaimed rebates, waived freight), with a dollar figure and a fix for each, in 3 weeks.
- **Value proposition:**
  1. *A number, not a dashboard:* a ranked list of leaks with annualised dollars and the invoice lines to prove it.
  2. *No software project:* export files, get answers. Nothing to install or integrate.
  3. *Pay for results if you prefer:* the monthly monitor is available as a gainshare.
- **Proof points:**
  1. Companies capture only 43% of the price increases they plan (Simon-Kucher Global Pricing Study 2025, 2,253 companies).
  2. McKinsey describes a building-materials distributor that cut manual overrides by 80% and gained 200+ basis points of margin.
  3. Founding-client guarantee: under $50k found, full refund.
- **CTA:** "Get a free Leakage Snapshot" (primary); "Book a 20-minute fit call" (secondary).

---

## 11. Three advertising concepts

**Verdicts.**
- **Google Search:** not suitable beyond brand/retargeting. Volume for "pricing software for distributors" is low; the average CPC for industrial and commercial is ~$5.87 [Fact — LocaliQ 2026 via profile]; and searchers are rarely CFOs.
- **Meta:** not suitable; you cannot target distributor CFOs by job title.
- **LinkedIn:** suitable for small, tightly targeted tests. B2B CPC benchmarks run ~$9.39 (Metadata 2026) to ~$11–14 (Search Engine Land), with ~$202 cost per lead in one dataset; Thought Leader Ads report a ~$2.29 median CPC [Fact — benchmark summaries; ranges].
- **Highest-leverage channel overall:** association events and referral partners (ERP consultants, fractional CFOs).

| # | Concept | Channel and targeting | Hook | Copy | Creative | Expected CPC / CPL |
|---|---|---|---|---|---|---|
| 1 | **"The 9-week question"** | LinkedIn Sponsored Content. US; industries Wholesale (electrical, industrial machinery, building materials); size 51–1,000; titles CFO, Controller, President, Owner, VP Sales, Pricing Manager | "When your supplier raised costs, how long until your customers paid it?" | "In distributor data, the answer is often 6–12 weeks, and every week is margin you don't get back. Send one month of invoice lines and get a free Leakage Snapshot in 3 days." | A line chart: supplier cost steps up; customer price lags with a shaded "lost margin" area | CPC $9–14; CPL $150–300 [Assumption]. $700 |
| 2 | **Founder Thought Leader Ad: anonymised teardown** | Boosted founder post to the same audience | "We found $585k in a $70M distributor's invoices. Here's where." (only after a real audit; before that, label it a synthetic example) | A 5-finding breakdown, the fix for each, and "comment SNAPSHOT" | Carousel: waterfall chart of leak types | CPC $2–5 [Assumption]. $400 |
| 3 | **Partner webinar: "Find 1% of margin in P21"** | LinkedIn Event ad + co-host's email list (P21 consultant or fractional-CFO firm) | "1% of revenue is often hiding in your own P21 data" | "45 minutes: the 5 margin leaks, how to export the data in P21, and a live walk-through of a (synthetic) audit." | Event banner with the co-host's logo | $40–100 per registrant [Assumption]. $400 |

---

## 12. Low-cost demand validation experiment

**"Free Snapshot" data-sharing test with price probe**
- **Design:** outreach to 250 target contacts (CFO/owner/VP Sales) offering the free Leakage Snapshot, which requires a one-month invoice-line export. Every Snapshot recipient gets the founding-audit offer. Half are quoted $5k with the refund guarantee, half $5k plus a 15% gainshare option on the monitor, to see which commercial model they prefer.
- **Cost:** ~$600 (tools + small LinkedIn boost) plus ~30 founder hours.
- **Sample:** 250 contacts → expected 12–20 conversations at 5–8% positive reply [Assumption].
- **Timeline:** days 2–21.
- **Thresholds:** ≥5 Snapshot requests; ≥3 real data files received; ≥2 paid founding audits. The profile's red line is **3 of 20 CFO conversations agreeing to share invoice-level data for a paid audit**.

---

## 13. Success and failure criteria

| Checkpoint | Metric | Go | Amber | Stop |
|---|---|---|---|---|
| **Day 14** | CFO/owner/VP Sales conversations | ≥12 | 6–11 | <6 |
| | Snapshot requests / data files received | ≥4 / ≥2 | 2–3 / 1 | ≤1 / 0 |
| | Engine recovers injected synthetic leaks within ±10% | Yes | ±10–20% | >±20% |
| **Day 30** | Conversations (cumulative) | ≥20 | 12–19 | <12 |
| | Prospects agreeing to share invoice-level data for a **paid** audit | ≥3 of 20 | 2 | <2 (profile kill line is 3 of 20) |
| | Paid audits signed / cash collected | ≥2 / ≥$5k | 1 / $2.5k | 0 |
| | Real-data Snapshots showing ≥0.5% of revenue (annualised) in leakage | ≥1 | borderline | none |
| **Day 45–60** | Audit #1 & #2 identified credible, fixable leakage | ≥0.5% of revenue each | one of two | both <0.5% → stop |
| | People-hours per audit | ≤80 (audits 1–2) | 80–100 | >100 with no path down |
| **Month 9** | Audit → monitor/gainshare conversion | ≥1 in 2 | 1 in 3 | <1 in 3 → stop the monitor; sell audits only or exit |

**Explicit kill rule.** Stop if, by day 30, fewer than 2 of 20+ conversations agree to share data for a paid audit **and** no audit is signed. Also stop if the first two audits each find less than 0.5% of revenue in credible, fixable leakage. If demand exists but monitor conversion is weak, the fall-back is to fold the audit into DistroSprint (Plan #1) as a one-off sprint deliverable.

---

## 14. Ready-to-use Claude Code implementation prompt

> **Reminder: run this only after the founder has approved this opportunity at the day-30 go/no-go review.**

```text
Build "MarginLeak": an internal-plus-client-facing tool that ingests distributor ERP exports (CSV/XLSX),
normalises them, runs five deterministic margin-leakage analyses, and produces a reviewed audit report
(HTML dashboard + PDF); then supports a monthly monitor with alerts and a recovered-margin ledger.
No live ERP integration. All dollar figures come from deterministic SQL, never from the LLM.

ONLY RUN THIS AFTER THE FOUNDER HAS APPROVED THE OPPORTUNITY.

## Stack
- Python 3.12, DuckDB, Polars, PyArrow (Parquet), FastAPI + Jinja2/HTMX, Vega-Lite charts (JSON specs),
  WeasyPrint for PDF, Postgres 16 (metadata) via SQLAlchemy 2 + Alembic, S3-compatible storage via boto3
  (SSE encryption, per-client prefix), Postmark/Resend for alert email.
- Anthropic Python SDK, model "claude-opus-5-5", structured outputs (output_config.format), effort "low"
  for mapping suggestions and "medium" for narratives; server-side refusal fallback
  (betas=["server-side-fallback-2026-07-01"], fallbacks="default"); check stop_reason.
- pytest, hypothesis (property tests for sizing), ruff, mypy; Docker Compose.

## File structure
marginleak/
  ingest/ upload.py (signed multipart URLs) mapping.py (templates + LLM suggestion + validation)
          templates/ p21_invoice_lines.yaml acumatica_invoice_lines.yaml generic.yaml ...
          clean.py dq_checks.py (missing cost, negative margin, dupes, UoM, credit memos,
          price*qty vs ext reconciliation)
  model/ normalise.py -> Parquet tables: invoice_lines, cost_history, price_matrix, spa, customers, items
  analyses/ base.py (Analysis interface: requires(), run(con, params) -> Findings, saved SQL)
            passthrough_lag.py overrides.py dispersion.py rebates_spa.py freight_small_order.py
  sizing/ annualise.py conservative.py (documented assumptions; confidence levels)
  report/ narrative.py (LLM from findings JSON; number-consistency check) dashboard.py pdf.py
  monitor/ monthly_run.py deltas.py alerts.py recovery_ledger.py (volume-adjusted, method versioned)
  synth/ generate.py (fake $60M electrical distributor, 24 months, injected leaks with known $)
  web/ routes/ (engagements, upload, dq report, findings drill-down, monitor) templates/
  db/ models.py migrations/
tests/ (unit per analysis against synth oracle; dq checks; mapping validation; narrative number check;
       RLS/client isolation)

## Data model (Postgres)
clients, users(role, can_view_rep_level), engagements(type snapshot/audit/monitor_month, status),
datasets(kind, file_uri, row_count, mapping_template_id, checksum), mapping_templates(erp_type, kind,
column_map_json, version), dq_issues, findings(leak_type, annualised_usd, conservative_usd, confidence,
sql_ref, example_rows_uri, fix, owner, status), baselines, monitor_metrics, alerts, recovery_ledger,
llm_calls, audit_log (append-only).

## Features in priority order
1. Synthetic data generator with injected leaks (the test oracle) + normalised schema.
2. Upload + mapping templates (P21, Acumatica, generic) + LLM mapping suggestion (operator confirms).
3. Data-quality checks + DQ report page/PDF.
4. Analyses: passthrough_lag, overrides, dispersion, freight_small_order, rebates_spa (SPA list via
   CSV/XLSX upload; PDFs out of scope for v1). Each saves its SQL and example rows.
5. Sizing (annualised + conservative) and findings register.
6. Report: dashboard (summary waterfall, per-leak pages with drill-down) + PDF; LLM narrative with a
   check that every number in the text exists in the findings JSON; "operator approved" gate before
   client can see it.
7. Client portal: magic link + TOTP MFA; per-client isolation; rep-level views hidden unless allowed.
8. Monitor: monthly re-run with same template, deltas vs baseline, alert emails, recovery ledger.

## Security requirements
- Per-client storage prefix and access policy; signed URLs <=15 min; encryption at rest; US region.
- Retention job: delete raw + Parquet 30 days after engagement close unless client is on monitor;
  generate a deletion certificate.
- No cross-client queries or benchmarks anywhere in the code (enforce: every DuckDB connection is
  opened on one client's files only).
- Treat uploaded file content as untrusted; never execute formulas; strip macros; limit file size.
- Audit log of every access to client data.

## Testing requirements
- Each analysis must recover injected synthetic leaks within +/-10% (pytest, deterministic seed).
- Property tests: sizing never negative; conservative <= annualised; totals reconcile.
- DQ checks catch seeded data defects.
- Narrative check rejects any text containing a number not in the findings JSON.
- Performance test: 10M invoice lines processed < 30 min on a 4-vCPU machine.

## What NOT to build
Live ERP connectors, price optimisation/recommendations engine, CPQ, automated price updates,
cross-client benchmarks, self-serve signup/billing, mobile app.

## Milestones (pause for review after each)
M1: synth generator + normalised schema + passthrough_lag + overrides with oracle tests (days 1-3)
M2: upload, mapping templates, DQ checks + DQ report (days 4-6)
M3: dispersion, freight, rebates_spa + sizing (days 7-9)
M4: report dashboard + PDF + narrative + approval gate (days 10-12)
M5: client portal, isolation, retention job (days 13-14)
M6: monitor run, alerts, recovery ledger (days 15-18)
```

---

### Sources used in this plan
- Profile #06 and all its sources (Simon-Kucher Global Pricing Study 2025; McKinsey pricing in distribution and B2B pricing 2026; L.E.K. US manufacturers 2026; Cavallo; Phocas; Valleforge; Revology; Distribution Strategy Group funding round-up; LocaliQ 2026). See `research/deliverables/03-top-20-opportunity-reports/06-12-distributor-margin-leakage-tracker.md`.
- Epicor P21 API notes: https://supergood.ai/api-report-card/prophet-21-epicor (third-party; treat cautiously)
- Acumatica developer platform (REST/OData/webhooks): https://www.acumatica.com/media/2026/03/Cloud_Platform_Developer-DS-XRP.pdf
- LinkedIn CPC benchmarks: https://searchengineland.com/linkedin-ads-cpc-benchmarks-how-costs-compare-with-google-ads-481010 ; https://www.factors.ai/blog/linkedin-ads-cost
- Anthropic API pricing for Claude Opus 5.5 (Anthropic model documentation, November 2026).
