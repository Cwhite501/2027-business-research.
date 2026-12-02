# MVP Implementation Plan #03 — ThirteenWeek: white-label 13-week cash-flow and lender-reporting pack

**Idea ID:** 17 | **Profile:** `research/deliverables/03-top-20-opportunity-reports/03-17-13-week-cash-flow-lender-pack.md` (red-teamed score 58.5/100) | **Plan date:** 2026-12-02 | **Budget cap:** $10,000 | **Decision date:** Day 30

> **How to read the labels.** [Fact] = from a named source. [Estimate] = our own reasoned estimate. [Assumption] = a working guess that the 30 days are designed to test. Jargon is defined in brackets the first time it appears.

---

## 1. Summary box

| | |
|---|---|
| **What we sell** | A web app that turns a distressed company's QuickBooks Online (QBO) or Xero books plus its bank transactions into a **13-week cash-flow forecast** (a week-by-week plan of cash coming in and going out for the next quarter), rolls it forward every week, compares last week's forecast with what actually happened (**variance**), drafts the explanations, and exports a **lender pack** (the weekly PDF + Excel report a bank or lender demands) in the advisor's own branding. |
| **To whom** | First: partners and analysts at US turnaround/restructuring advisory firms of 1–20 people, and fractional CFOs who do distress work. Second (month 6+): the lender side — workout/special-assets officers at regional banks, ABL (asset-based lending) lenders and private-credit funds. |
| **Price** | Solo $390/month (2 active engagements); Firm $990/month (8 active engagements); extra engagement $150/month; optional $750 model migration [Estimate — from profile §5; tested in this plan]. Founding-partner offer: first 3 months at 50% off, prepaid. |
| **Why now** | Distress is elevated: 13.5% of >4,500 European/Middle-East companies were classed as distressed in March 2026, up from 8.6% in 2024, and A&M expects distress to rise over the next 18–24 months [Fact/Consulting forecast — A&M via Consultancy.eu; A&M EMEA annual report, Jul 2026]. Forbearance agreements (a lender's agreement not to enforce a default for a period, in exchange for conditions) and DIP financing (debtor-in-possession loans to companies in Chapter 11) routinely require weekly budget-vs-actual reporting against a 13-week budget [Customer demand evidence — profile §Red-team point 5]. The work is still done in Excel [Fact — Wall Street Prep sells a course teaching it]. |
| **What would make us stop** | Fewer than **5 of 20** advisors say they would move a *live* engagement off Excel; **zero** paid pilots by Day 30; or advisors consistently say the billable-hours incentive or lender/court distrust of non-Excel models blocks adoption. Full kill rule in §13. |

**Where this plan disagrees with the profile.** None on substance. Two sharpenings: (1) the profile's "reliable product in 4–6 weeks" is right, so Day 30 is a **demand decision**, not a "polished product" decision — the MVP will be good enough for design partners to run alongside their Excel model, not to replace it unaccompanied; (2) the founder is not a restructuring insider, so a paid practitioner advisor is a Day 1 budget line, not optional.

---

## 2. 30-day execution plan

**Owners:** F = founder; CC = Claude Code (founder-supervised build time, counted as founder hours); K1 = restructuring practitioner advisor (paid, ~10 h); K2 = freelance FP&A modeller for calculation QA (~12 h); K3 = designer (~5 h); L = startup lawyer (flat fee).

**Honest timeline note.** An advisor will not send a lender a number from a tool they have used for a week. So within 30 days the goal is: (a) prove demand with money, (b) run **two live engagements in parallel** with the advisor's existing Excel model ("shadow mode") and show the numbers reconcile to the cent. Replacing Excel outright is a month-2/3 milestone.

### Days 1–3 — Market validation and customer discovery

| Day | Task | Owner | Hours |
|---|---|---|---|
| 1 | Recruit K1: a retired or semi-retired turnaround practitioner (TMA member, CTP — Certified Turnaround Professional — credential preferred) via LinkedIn/TMA directory; offer $150/h for ~10 h over 30 days (review spec, open 3–5 intros, review pack format). | F | 2 |
| 1 | Build target list of **150 named people**: 100 partners/directors at small US turnaround/restructuring firms (LinkedIn search: "turnaround", "restructuring", "interim CFO", "CTP"; TMA chapter leadership pages; Turnarounds & Workouts lists), 30 fractional-CFO firm owners advertising "13-week cash flow", 20 special-assets/workout officers at regional banks and ABL lenders. | F + CC (scrape/clean public pages into a CSV, no personal emails bought) | 4 |
| 1 | Join TMA (check current dues; [Assumption] a few hundred dollars) and register for the nearest December/January chapter event. | F | 1 |
| 2 | Send 60 personalised LinkedIn connection notes + 40 emails (script A). Post in the TMA member community if allowed. | F | 4 |
| 2 | Write interview guide (below); set up Calendly with 25-min slots; set up a simple CRM sheet (name, firm, # active engagements, tools used, pain score 1–5, objection, next step). | F | 2 |
| 3 | First 4–6 interviews. Collect **sanitised example lender packs** (any variance report they'd be willing to show with names removed) — these define the output spec. | F | 5 |
| 3 | Follow-ups to non-responders; second wave of 50 messages. | F | 2 |

**Outreach script A (LinkedIn/email, <80 words):**
> "Hi {name} — I'm building a tool that rolls a 13-week cash-flow forward from QuickBooks/Xero each week and drafts the lender variance report in *your* firm's branding. I'm not selling anything yet: I'd value 20 minutes on how you produce the weekly pack today and what lenders push back on. Happy to send you our lender-ready 13-week Excel template as thanks, or donate $50 to a charity of your choice."

**Discovery questions (advisor version, 20–25 min):**
1. How many engagements with a weekly 13-week/variance requirement did you run in the last 12 months? How many right now?
2. Walk me through last Wednesday's pack: who pulls the data, from which systems, how long does each step take?
3. Which accounting systems do your clients run? (Count QBO / Xero / NetSuite / Sage / other — this decides whether a QBO/Xero MVP covers enough.)
4. What do lenders or the court most often push back on in your reports?
5. Who bills that analyst time, and is it billed hourly, by retainer, or fixed fee? Would saving 4 hours a week per client help you or hurt you? (Tests the incentive problem.)
6. Have you tried Float, Agicap, Fathom, Cash Flow Frog or any tool for this? Why did you stop/keep?
7. Would you run one live engagement in our tool *alongside* your Excel model for 4 weeks? What would it need to show you first?
8. If it saved ~4 hours per engagement per week, what would a firm plan with 8 engagements be worth per month? (Then show $990 and watch the reaction.)
9. Who else should I speak to — and would a lender you work with talk to me?

**Lender questions (5 calls in the 30 days):** How many borrowers are on weekly reporting now? What formats arrive? What do you check first (liquidity floor, permitted variance)? Would you prefer every advisor sent the same format? Would you pay, or would you ask advisors to use it?

### Days 4–7 — Product spec, landing page, prototype

| Day | Task | Owner | Hours |
|---|---|---|---|
| 4 | Synthesise interviews: tally systems used, hours/week per pack, top lender objections, pricing reactions. Decide go/adjust on QBO/Xero-first (needs ≥60% of engagements on QBO/Xero or CSV-able data, else add "CSV ageing upload" as the primary path). | F | 3 |
| 4 | Write 2-page spec from §3 below, review with K1 (1 h call). | F + K1 | 4 |
| 5 | Build the **lender-ready 13-week Excel template** (free lead magnet): direct-method layout, receipts/disbursements by week, liquidity line, permitted-variance test, variance tab. K2 checks formulas. | F + CC + K2 | 5 |
| 5 | Landing page (Next.js, same repo as app) with copy from §10, founding-partner pre-sale via Stripe Payment Link, template download behind email. | CC | 4 |
| 6 | Clickable prototype: Figma-free — build static screens in the app with seeded fake data (engagement list, 13-week grid, variance + commentary, PDF preview). | CC | 6 |
| 6 | Register Intuit developer account (App Partner Program "Builder" tier — reported free with uncapped Core API calls [Fact — Intuit FAQ/Apideck summary; confirm on Intuit pricing page]) and Xero developer app (Starter tier: 5 connections free [Fact — Xero developer pricing]). | F | 2 |
| 7 | Show prototype to 5 interviewees (screen share); book design partners: target **2–3 firms** willing to shadow-run a live engagement. Ask for the founding-partner prepayment now. | F | 5 |
| 7 | Lawyer engaged: Terms of Service, Privacy Policy, Data Processing Addendum (DPA, the contract describing how we handle client data), "advisor is responsible for the forecast" disclaimer. | L | (flat fee) |

### Days 8–14 — Core MVP

| Day | Task | Owner | Hours |
|---|---|---|---|
| 8 | Scaffold: auth, firms/users/engagements, tenant isolation, audit log, encryption of OAuth tokens. | CC | 6 |
| 9 | Xero OAuth connector: pull bank transactions, invoices (AR), bills (AP), contacts; nightly + on-demand sync. | CC | 6 |
| 10 | QBO OAuth connector: same objects (Invoice, Bill, Purchase, Deposit, Payment, BillPayment); CSV fallback importer for bank statements and AR/AP ageing (for clients on other systems). | CC | 7 |
| 11 | Forecast engine: category mapping, seeding receipts from AR due dates with an editable "collection slippage" (days late) per customer, disbursements from AP due dates, recurring items (payroll, rent, debt service) from a schedule. Deterministic; unit-tested. | CC | 7 |
| 12 | Weekly lock-and-roll: lock week N, store snapshot as "budget", pull actuals, compute variance by line and cumulative, roll forecast one week. | CC | 6 |
| 13 | Variance commentary (LLM) with number-checker (see §6), covenant tests (minimum liquidity, permitted variance ±X% on receipts/disbursements/net cash, cumulative and rolling). | CC | 6 |
| 14 | Branded PDF + Excel export (advisor logo, colours, client name, sign-off line); **Day-14 checkpoint** (§13). K2 tests calculations against his own Excel version of the same sample data. | CC + K2 | 6 + 4 (K2) |

### Days 15–21 — Testing and onboarding early customers

| Day | Task | Owner | Hours |
|---|---|---|---|
| 15 | Fix K2's findings; add reconciliation check: opening cash + receipts − disbursements = closing cash, and closing cash = bank balance (flag differences). | CC | 5 |
| 16 | Onboard design partner 1: they connect (or upload) one live client; founder sits in on the call; import their existing 13-week Excel categories. | F | 4 |
| 17 | Onboard design partner 2 (and 3 if available). | F | 4 |
| 18 | Shadow-run week 1: partner produces their normal Excel pack; we produce ours; compare line by line. Log every difference and its cause. | F + design partners | 4 |
| 19 | Fix mapping/categorisation issues; add "manual adjustment with reason" field (lenders ask why numbers changed). | CC | 5 |
| 20 | Security pass: dependency audit, row-level tenant tests, token encryption check, backup restore test, MFA on. | CC + F | 5 |
| 21 | K1 reviews a full sample pack "as a lender would" and as a practitioner; 1 h call. Publish template; start Google/LinkedIn tests (§11). | F + K1 | 4 |

### Days 22–30 — Launch, acquisition, evaluation

| Day | Task | Owner | Hours |
|---|---|---|---|
| 22 | Shadow-run week 2 with each partner; aim for "zero unexplained differences". Ask each partner: "Would you send our pack instead of yours next week?" | F | 4 |
| 23 | Launch post on LinkedIn (founder + K1 if willing): "We rebuilt a lender variance pack from QBO in 12 minutes — here's the template." Email the template list. | F | 3 |
| 24 | Second outreach wave to the remaining list + everyone who downloaded the template: offer a 30-minute demo using *their* sanitised data. | F | 4 |
| 25 | 5 lender calls (from K1/partner intros): show a pack, ask the lender questions above. | F | 4 |
| 26 | Demos; convert design partners from free shadow-run to paid founding-partner plan. | F | 5 |
| 27 | Attend TMA chapter event (if dated in window) or host a 30-min "Lender-ready 13-week in an hour" webinar. | F | 4 |
| 28 | Fix top 3 friction issues from demos. | CC | 5 |
| 29 | Compile metrics vs §13 thresholds; write a 1-page decision memo. | F | 3 |
| 30 | **Go / extend / kill decision.** | F | 2 |

**Total founder hours ≈ 190** over 30 days (≈ 6.3 h/day) [Estimate].

---

## 3. Product requirements document (PRD)

### Problem
Each week, for each distressed client, an advisor's analyst exports bank and ledger data, re-keys it into an Excel 13-week model, rolls the model forward a week, calculates variances against the locked budget, writes commentary and formats a PDF for the lender. This takes several hours per client per week [Assumption — profile uses ~6 h; to be measured in interviews], is error-prone, and every firm's format differs, which irritates lenders.

### Users and personas
- **Pat, partner** at a 6-person turnaround firm, 4–6 live engagements; buys the tool; signs off packs; cares about credibility with lenders.
- **Alex, analyst/associate**: does the weekly roll-forward; daily user; cares about speed and not making mistakes.
- **Client CFO/controller** at the distressed company: approves the data connection; may view the pack.
- **Lena, lender workout officer** (later): receives packs; wants a consistent format and early warning when covenants are close to breach.

### Goals (MVP)
1. Cut weekly pack production time per engagement by ≥50% (measured in shadow runs).
2. Produce packs whose numbers reconcile exactly to the advisor's Excel model and to the bank balance.
3. Make the pack look like it came from the advisor's firm (white-label).

### Non-goals (MVP)
Three-statement models (linked income statement/balance sheet/cash flow), borrowing-base certificates (the ABL report of eligible receivables/inventory), court-filing formats, lender portal, NetSuite/Sage/Dynamics connectors (CSV upload instead), public-company engagements (to avoid handling material non-public information), non-US languages/DATEV, mobile app, AI-generated forecasts (the advisor sets assumptions; AI only drafts text and suggests categories).

### User stories
1. As an analyst, I connect a client's QBO or Xero (client approves OAuth) or upload CSVs, so I don't re-key data.
2. As an analyst, I map ledger accounts and bank transactions to the firm's standard receipt/disbursement lines once per engagement, and the mapping is remembered.
3. As an analyst, I see a seeded 13-week forecast from AR/AP due dates and recurring schedules and can override any cell with a reason.
4. As an analyst, I click "Close week" and the tool locks the budget, pulls actuals, calculates variances and rolls forward.
5. As an analyst, I get a draft commentary for every variance above a threshold, edit it, and approve it.
6. As a partner, I set covenant tests (minimum liquidity, permitted variance %) and see pass/fail/near-breach.
7. As a partner, I export a branded PDF + Excel pack and see who approved it and when.
8. As a partner, I see all my engagements on one dashboard with next pack due date and covenant status.
9. As a partner, I invite colleagues with roles (partner/analyst/viewer) and remove access when an engagement ends.

### Functional requirements

| # | Requirement | MVP | Later |
|---|---|---|---|
| F1 | Firm workspace, users, roles, MFA | ✔ | SSO |
| F2 | Engagement (client company) with status, lender name, reporting day | ✔ | |
| F3 | Xero + QBO OAuth connectors (bank transactions, invoices, bills, payments) | ✔ | NetSuite, Sage Intacct, Plaid bank feeds |
| F4 | CSV importers: bank statement, AR ageing, AP ageing | ✔ | BAI2 (bank file format) |
| F5 | Category mapping with rules + AI suggestions (human confirms) | ✔ | |
| F6 | Direct-method 13-week grid with editable assumptions and cell notes | ✔ | Scenarios (base/downside) |
| F7 | Weekly lock-and-roll with immutable snapshots | ✔ | |
| F8 | Variance table (week and cumulative, $ and %) | ✔ | |
| F9 | AI-drafted variance commentary with number validation and mandatory human approval | ✔ | |
| F10 | Covenant tests: minimum liquidity, permitted variance (weekly/cumulative/rolling 4-week) | ✔ | Custom formulas |
| F11 | White-label PDF + Excel export (logo, colours, disclaimer, sign-off) | ✔ | Lender-specific templates |
| F12 | Audit log of every edit, sync, approval, export | ✔ | |
| F13 | Engagement dashboard | ✔ | |
| F14 | Lender portal (read-only multi-borrower view) | ✗ | Month 4–6 |
| F15 | Email the pack to recipients from the app | ✗ (download only) | ✔ |

### Non-functional requirements
- **Accuracy:** all money arithmetic in integer cents (or decimal type), never floating point; every pack passes the cash reconciliation check (opening + receipts − disbursements = closing; closing vs bank balance difference shown explicitly). Zero tolerance for silent differences.
- **Security:** tenant isolation enforced in the database (row-level security) plus application checks; OAuth tokens encrypted at rest (AES-256-GCM, key in environment secret manager); TLS everywhere; MFA required for all users; least-privilege OAuth scopes (read-only accounting scopes).
- **Privacy:** client data used only to produce that client's pack; LLM calls send only the computed variance table and category names (no customer bank account numbers); use an LLM API whose terms exclude training on API data [check current Anthropic commercial terms]; data deleted 90 days after engagement archive on request.
- **Auditability:** snapshots immutable; every export stores a hash of the file and the snapshot ID.
- **Uptime:** 99.5% target; pack day (usually one weekday) must work — schedule deploys away from customers' reporting days.
- **Performance:** sync of 12 months of transactions for a $30M-revenue company in <5 minutes; grid recalculation <1 s.

### Acceptance criteria (MVP is "done" when)
1. A design partner connects a real client (or uploads CSVs) and gets a seeded forecast in <60 minutes including mapping.
2. For two consecutive weeks on two engagements, our variance pack equals the partner's Excel pack on every line to the dollar, or every difference is explained by a documented mapping choice.
3. Weekly roll-forward + review + export takes ≤50% of the analyst's previous time (self-reported, timed).
4. No commentary can be exported unless every number in it matches the variance table (automated check) and a user has approved it.
5. Automated tests prove that a user of Firm A cannot read any row of Firm B (test suite passes in CI).
6. K1 (practitioner) signs off that the PDF would be acceptable to a typical lender.

---

## 4. Website and dashboard description

### Public website
- **Home / landing** (§10): headline, 90-second screen recording of "close week → pack", three proof points, template download, "Book a demo", founding-partner CTA.
- **Pricing** (§9).
- **Free template page:** "Lender-ready 13-week cash flow (Excel)" — email gate; preview image of each tab.
- **Security & data page:** what we access (read-only), where data lives, encryption, deletion, who at our company can see data (nobody by default), disclaimer that the advisor owns the forecast.
- **For lenders** (placeholder): "Ask your advisors to send packs in a consistent format — join the lender pilot."
- **Blog/guides (3 at launch):** "What a forbearance agreement usually asks for in weekly reporting", "Permitted variance tests explained", "Rolling a 13-week forecast forward without breaking it".

### App screens
1. **Firm dashboard:** table of engagements — client, lender, next pack due (day), last pack date, liquidity headroom vs covenant, covenant status (green/amber/red), data sync status.
2. **Engagement setup wizard:** connect Xero/QBO or upload CSVs → choose bank accounts → choose template (firm's standard lines) → map accounts → set covenants → set reporting day.
3. **Mapping screen:** unmapped transactions/accounts list, AI-suggested category with confidence, bulk-accept, rule builder ("contains 'ADP' → Payroll").
4. **13-week grid:** rows = receipt and disbursement lines, net cash flow, opening/closing cash, minimum-liquidity line; columns = weeks 1–13 plus actuals for closed weeks; cell colour shows source (seeded from AR/AP, recurring, manual override); click a cell for underlying invoices/bills and override with reason.
5. **Close-week screen:** checklist (data synced? reconciliation passed? overrides reviewed?) → "Lock week".
6. **Variance screen:** per line week and cumulative variance $/%; threshold-flagged rows; AI draft commentary beside each, with Edit/Approve; covenant test results.
7. **Pack preview & export:** PDF preview in firm branding; Excel download; approval log; version list.
8. **Firm settings:** logo, colours, standard line template, default covenants, disclaimer text, users and roles, billing.
9. **Audit log:** filterable list of all actions.

---

## 5. Core user journey

1. **First touch:** Pat sees a LinkedIn post or Google result for "13 week cash flow template", downloads the free Excel template (email captured).
2. **Nurture:** a 3-email sequence: template walkthrough → "what lenders reject in variance packs" → 90-second demo video + "book 30 minutes with your sanitised data".
3. **Demo:** founder imports Pat's sanitised Excel categories and a sample client's CSVs live; shows the variance pack in Pat's logo.
4. **Pilot:** Pat starts a founding-partner plan (prepaid 3 months at 50% off, 30-day money-back guarantee); invites analyst Alex.
5. **Setup (≤60 min):** Alex sends the client CFO a connect link; CFO approves read-only access to Xero/QBO; Alex maps categories (AI suggestions speed this up) and sets covenants from the forbearance agreement.
6. **First value (same day):** seeded 13-week forecast; Alex adjusts collection slippage and payroll dates.
7. **Weekly value:** every reporting day Alex clicks "Close week", reviews variances and drafted commentary, approves, exports, sends to the lender. Time drops from hours to under an hour.
8. **Expansion:** Pat moves other engagements in; upgrades to Firm plan; the lender asks about the format → lender pilot.
9. **Engagement ends:** archive (stops counting toward plan); data retained or deleted per policy.

---

## 6. Architecture and database

### Recommended stack (simple and cheap)
- **App:** Next.js (TypeScript, App Router) on Vercel.
- **Database:** Postgres (Supabase or Neon), Drizzle ORM, row-level security on every tenant table.
- **Auth:** Auth.js or Clerk with MFA.
- **Background jobs:** Inngest (or a simple queue table + Vercel cron) for syncs and pack generation.
- **Grid:** AG Grid Community (free) or Glide Data Grid.
- **Exports:** ExcelJS for .xlsx; PDF via Playwright rendering an HTML template server-side (or React-PDF).
- **LLM:** Anthropic Claude API (commentary drafts and category suggestions).
- **Payments:** Stripe (subscriptions + payment links). **Email:** Resend/Postmark.
- **Monitoring:** Sentry; uptime check (Better Stack free tier).

### Component diagram

```mermaid
flowchart LR
  subgraph Client company systems
    XERO[Xero API]
    QBO[QuickBooks Online API]
    CSV[CSV uploads: bank stmt, AR/AP ageing]
  end
  subgraph ThirteenWeek
    WEB[Next.js app + landing] --> API[Server actions / API routes]
    API --> DB[(Postgres + RLS)]
    JOBS[Job worker: sync, roll, pack] --> DB
    XERO --> JOBS
    QBO --> JOBS
    CSV --> API
    JOBS --> ENGINE[Forecast & variance engine - deterministic]
    ENGINE --> DB
    API --> LLM[Claude API: commentary + category suggestions]
    LLM --> CHECK[Number validator + human approval]
    CHECK --> DB
    JOBS --> EXPORT[PDF + Excel renderer] --> STORE[(Object storage, encrypted)]
  end
  USER[Advisor / analyst] --> WEB
  STORE --> USER
  USER -->|emails pack| LENDER[Lender]
```

### Table-level schema

| Table | Key fields | Relationships |
|---|---|---|
| `firms` | id, name, logo_url, brand_colors, disclaimer_text, plan, stripe_customer_id | 1–n users, engagements |
| `users` | id, email, name, mfa_enabled | n–n firms via memberships |
| `memberships` | firm_id, user_id, role (partner/analyst/viewer) | |
| `engagements` | id, firm_id, client_name, lender_name, reporting_weekday, status (active/archived), start_date, currency | 1–n of most tables below |
| `connections` | id, engagement_id, provider (xero/qbo/csv), external_tenant_id, encrypted_access_token, encrypted_refresh_token, scopes, last_synced_at, status | |
| `bank_accounts` | id, engagement_id, external_id, name, opening_balance_cents, include_in_liquidity | |
| `transactions` | id, engagement_id, bank_account_id, external_id, date, amount_cents, counterparty, description, source, category_id (nullable), mapping_method (rule/ai/manual) | unique (engagement_id, source, external_id) |
| `ar_items` / `ap_items` | id, engagement_id, external_id, counterparty, due_date, open_amount_cents, as_of_date | snapshot per sync |
| `line_templates` | id, firm_id, name | 1–n `categories` |
| `categories` | id, template_id or engagement_id, name, type (receipt/disbursement/financing), sort_order | |
| `mapping_rules` | id, engagement_id, match_field, pattern, category_id, priority | |
| `recurring_items` | id, engagement_id, category_id, amount_cents, frequency, next_date, end_date | |
| `forecast_versions` | id, engagement_id, week1_start_date, status (draft/locked), locked_by, locked_at, parent_version_id | immutable once locked |
| `forecast_cells` | version_id, category_id, week_index (1–13), amount_cents, source (ar/ap/recurring/manual), note | PK (version_id, category_id, week_index) |
| `overrides` | id, version_id, category_id, week_index, old_cents, new_cents, reason, user_id, at | |
| `variances` | id, engagement_id, week_start, category_id, budget_cents, actual_cents, variance_cents, cumulative_variance_cents | computed at lock |
| `covenants` | id, engagement_id, type (min_liquidity/permitted_variance), scope (receipts/disbursements/net), period (weekly/cumulative/rolling4), threshold_value | |
| `covenant_results` | id, covenant_id, week_start, value, threshold, status (pass/near/fail) | |
| `commentaries` | id, engagement_id, week_start, category_id, draft_text, final_text, validation_status, approved_by, approved_at, llm_model, prompt_hash | |
| `packs` | id, engagement_id, week_start, version_id, pdf_path, xlsx_path, sha256, created_by, created_at | |
| `audit_log` | id, firm_id, user_id, engagement_id, action, entity, entity_id, before_json, after_json, at | append-only |

### Key data flows
1. **Sync:** job refreshes OAuth token → pulls changed bank transactions, invoices, bills, payments since `last_synced_at` → upserts → applies mapping rules → unmapped items get AI suggestions (status "suggested", not applied until confirmed or above a firm-set confidence with rule fallback).
2. **Seed forecast:** engine places open AR by due date + customer slippage; open AP by due date + firm's payment-stretch setting; recurring items by schedule → `forecast_cells`.
3. **Close week:** lock current version → compute actuals per category for that week → `variances` → covenant tests → create new draft version rolled forward one week (week 1 dropped, week 13 added, unchanged cells carried).
4. **Commentary:** for lines above threshold, send {line name, budget, actual, variance, top 5 contributing transactions by counterparty and amount} to the LLM → validator → analyst edits/approves.
5. **Export:** render HTML template with firm branding → PDF; build xlsx; hash and store; audit log.

### Where AI is used and how errors are caught
- **Variance commentary drafts.** The LLM never computes numbers. Validator extracts every number/percentage from the draft and checks it appears in (or rounds from) the input table; any unmatched number → draft flagged red and cannot be approved until edited. Prompt instructs "only use counterparties and amounts provided; if cause unknown, say 'cause not identified — analyst to confirm'". Export blocked until every flagged line has an approved human-final text.
- **Category suggestions.** Shown with confidence; never auto-applied in MVP unless a deterministic rule also matches. Mapping changes are logged and reversible.
- **Golden-file tests:** three anonymised sample engagements with hand-checked Excel outputs (built by K2) run in CI; any change in output fails the build.

---

## 7. Integrations

| Service | Use | Auth | Cost | Hurdles |
|---|---|---|---|---|
| **Xero Accounting API** | Bank transactions, invoices, bills, payments, contacts, account balances | OAuth 2.0, read-only scopes; client (Xero org admin) approves | Starter tier: 5 connections free; Core: 50 connections, AUD 35/month (~US$23); Plus: 1,000 connections, AUD 245/month; egress above allowance AUD 2.40/GB [Fact — Xero developer pricing, effective 2 Mar 2026; confirm current page] | Xero app certification needed to list in app store (not needed for direct links in MVP); raw unreconciled bank-feed statement lines may not be available via the standard API [Assumption — verify; fallback is CSV statement upload] |
| **QuickBooks Online API** | Invoice, Bill, Payment, BillPayment, Purchase, Deposit, Account, reports (AgedReceivables/AgedPayables) | OAuth 2.0; client admin approves | Intuit App Partner Program: Builder tier free with uncapped Core API calls; paid tiers add monthly fees and CorePlus credits (third-party summary: $0–$4,500/month) [Fact — Intuit FAQ; Apideck/Truto summaries; confirm on Intuit pricing page] | Production keys require Intuit's app assessment/security questionnaire (allow 1–3 weeks [Assumption]); use sandbox + development keys with design partners' consent meanwhile only if Intuit terms allow — check. Unreviewed "For Review" bank-feed items are not exposed via API [Assumption — verify]; CSV fallback |
| **Plaid (later, optional)** | Direct bank balances/transactions when books lag | OAuth/Link | Transactions is billed as a monthly subscription per connected item; third-party estimates conflict ($0.25–$1.50 per account per month) [Fact for model — Plaid billing docs; price unknown — get quote] | Production access review; not in 30-day MVP |
| **Anthropic Claude API** | Commentary drafts, category suggestions | API key (server-side) | Pay per token; estimated $2–5 per engagement-week at most, likely far less with a small model [Assumption — profile §5] | Confirm data-retention terms |
| **Stripe** | Subscriptions, payment links, invoices | API key | 2.9% + 30¢ per card charge (US standard) [Fact — Stripe pricing, verify] | — |
| **Resend / Postmark** | Transactional email | API key | Free tier to ~3k emails/month | Domain DNS setup |
| **Vercel / Supabase or Neon / Sentry** | Hosting, DB, errors | — | ~$20 + $25 + $0/month at MVP | — |
| **LinkedIn Sales Navigator** | Prospecting | — | ~$100/month [Assumption — check current price] | — |

---

## 8. Launch budget

| # | Item | Cost (US$) | Label |
|---|---|---|---|
| 1 | Restructuring practitioner advisor K1 (10 h × $150) | 1,500 | [Estimate] |
| 2 | FP&A modeller K2 — template + calculation QA, golden files (12 h × ~$85) | 1,000 | [Estimate] |
| 3 | Startup lawyer — ToS, Privacy, DPA, disclaimer (flat fee) | 1,200 | [Assumption — get 2 quotes] |
| 4 | Tech E&O + cyber insurance, first premium/deposit | 1,200 | [Assumption — get quote; lenders and advisors will ask] |
| 5 | TMA membership + 2 chapter event tickets | 700 | [Assumption — dues unknown, check turnaround.org] |
| 6 | Travel to one in-person chapter/regional event | 500 | [Estimate] |
| 7 | LinkedIn Sales Navigator (1 month) | 100 | [Assumption] |
| 8 | Google Ads test (template keywords) | 600 | [Estimate] |
| 9 | LinkedIn Ads test | 800 | [Estimate] |
| 10 | Software/infra: Vercel, Postgres, Anthropic API, email, domain, Workspace, Loom, Calendly | 300 | [Estimate] |
| 11 | Claude Code subscription (1 month, higher tier) | 200 | [Estimate] |
| 12 | Xero Core tier + QBO Builder (free) | 50 | [Fact-based estimate] |
| 13 | Designer K3 — logo, PDF pack template, landing visuals | 400 | [Estimate] |
| 14 | Interview thank-yous (charity donations/gift cards, ~10 × $50) | 500 | [Estimate] |
| 15 | Contingency | 750 | — |
| | **Total launch budget** | **$9,800** | |

**Monthly run-rate after launch (months 2–3):** hosting/DB/monitoring ~$75; LLM ~$50–200; Xero tier ~$25 (QBO $0 at Builder); email/tools ~$60; Sales Navigator ~$100; insurance (amortised) ~$100; ads $500–1,000; K1 retainer (optional) $300 → **≈ $1,200–1,900/month** [Estimate]. Founder time not included.

---

## 9. Pricing page

**Headline:** "Priced per live engagement — archive a client and stop paying for it."

| Tier | Price | Includes |
|---|---|---|
| **Solo** | **$390/month** | 2 active engagements; 2 users; Xero/QBO/CSV; weekly roll-forward; AI-drafted commentary; covenant tests; white-label PDF + Excel; audit log |
| **Firm** (most popular) | **$990/month** | 8 active engagements; unlimited users; firm line templates; default covenants; priority support; onboarding call |
| **Extra engagement** | **$150/month** each | On either plan |
| **Model migration** (optional) | **$750 one-off** | We rebuild your existing Excel layout as your firm template and map one live engagement |
| **Lender pilot** (by invitation) | Free for 3 months, then $1,500/month (up to 15 borrowers) | Read-only portfolio view of advisor packs in a standard format — later product |

**Founding-partner offer (first 10 firms):** 50% off for the first 3 months, prepaid (Solo $585 or Firm $1,485 for 3 months), price locked for 12 months, direct line to the founder.

**Guarantee:** "If your first pack doesn't reconcile to your own model, or doesn't save your analyst time in the first 30 days, we refund every cent."

**FAQ**
- *Do lenders accept it?* The pack is your firm's report with your logo and sign-off — the tool doesn't appear. Excel output is included so lenders can check formulas.
- *Who is responsible for the forecast?* You are. ThirteenWeek calculates and formats; your assumptions and approvals are logged.
- *Our clients use NetSuite/Sage.* Use CSV uploads now; native connectors are on the roadmap, prioritised by customer demand.
- *Does AI write my numbers?* No. Numbers are calculated by a deterministic engine. AI drafts the explanation text only; every number it uses is checked and you approve before export.
- *What access do you need?* Read-only access to the client's accounting system, approved by the client. We never move money.
- *What happens to data when an engagement ends?* Archive it (kept, not billed) or delete it on request.
- *Can I cancel?* Monthly plans, cancel anytime.

---

## 10. Landing page

- **Headline:** "Your weekly lender pack, done in an hour — in your firm's name."
- **Sub-headline:** "ThirteenWeek connects to your client's QuickBooks or Xero, rolls the 13-week cash-flow forward, calculates variances and covenant tests, and drafts the commentary. You review, approve and send."
- **Value proposition (3 bullets):**
  1. *Roll forward in minutes, not hours* — lock the week, actuals drop in, variances and covenant tests are calculated.
  2. *Numbers you can defend* — deterministic engine, cash reconciliation on every pack, full audit trail, Excel output for the lender.
  3. *Your brand, not ours* — white-label PDF and Excel in your firm's format.
- **Three proof points** (to be filled with real results only — placeholders until earned):
  1. "Reconciled to the dollar against [design partner]'s Excel model for [n] consecutive weeks." [to be earned in shadow runs]
  2. "Pack time cut from [x] hours to [y] minutes per client." [measured, not claimed until measured]
  3. Practitioner endorsement quote from K1/design partner (with written permission), plus "Built with [CTP-credentialed] practitioner input."
- **Primary CTA:** "Book a 30-minute demo with your own (sanitised) data." **Secondary CTA:** "Download the free lender-ready 13-week template."

---

## 11. Three advertising concepts

**Channel verdicts:** Google — **suitable for a small test** (people search for templates and how-tos; intent is partly informational). LinkedIn — **suitable** (job titles and the restructuring community are well defined; expensive per click). Meta (Facebook/Instagram) — **not suitable** (no reliable targeting for turnaround professionals; profile §6 verdict "No").

**Concept 1 — Google Search: "Template that rolls itself forward"**
- **Audience/targeting:** US; keywords "13 week cash flow template", "13 week cash flow model", "weekly variance report lender", "forbearance budget variance report"; negative keywords "jobs", "salary", "course", "certification".
- **Hook:** "Lender-ready 13-week cash flow template."
- **Copy:** Headline 1 "Lender-Ready 13-Week Cash Flow" / H2 "Variance & Covenant Tabs Included" / H3 "Free Excel Template". Description: "Built with turnaround practitioners. Direct-method, permitted-variance test, liquidity line. Or roll it forward automatically from QBO/Xero."
- **Creative:** text ad + sitelinks (Template, Demo, Security).
- **Expected cost:** CPC $3–8 [Fact anchor — LocaliQ 2026: Finance & Insurance avg CPC $3.39, Business Services $5.87; keyword-level unknown]; landing→download conversion 15–25% [Assumption] → cost per template lead ≈ $15–50; template lead → demo 3–5% [Assumption]. Budget $600 → ~100 clicks → ~15–25 leads.

**Concept 2 — LinkedIn Sponsored Content (document ad): "What lenders reject in a weekly variance pack"**
- **Audience:** US; job titles Managing Director/Partner/Director/Associate with skills or groups "Turnaround Management", "Restructuring", "Interim CFO", member of TMA groups; plus seniority Director+ at Banking with function Finance (special assets/workout). Audience size target 20–60k.
- **Hook:** "7 reasons lenders send back weekly 13-week packs (and how to stop it)."
- **Copy:** "Forbearance deadline is Wednesday. Your analyst is still re-keying QuickBooks into Excel. Here's the checklist practitioners use to get packs accepted first time — plus a template."
- **Creative:** 6-page PDF carousel (checklist written with K1), last page = demo CTA; lead-gen form pre-filled.
- **Expected cost:** CPC ~$9 and CPL ~$200 overall, financial services CPL ~$417 [Fact — Metadata.io 2026 B2B benchmark, 2025 data from 138 advertisers]; for this narrow audience assume CPL $100–300 with a free checklist offer [Assumption]. Budget $800 → ~3–8 leads. Treat as a test of message, not a scalable channel.

**Concept 3 — LinkedIn retargeting + founder posts: "12 minutes, not 6 hours"**
- **Audience:** website visitors and template downloaders (matched audience), plus 1st/2nd-degree connections of founder and K1.
- **Hook:** screen recording: Xero connected → "Close week" → branded pack in 12 minutes (only use the time once actually measured).
- **Copy:** "We timed it on a real (anonymised) engagement. Same numbers as the analyst's Excel model. Want to see it with your data?"
- **Creative:** 45-second silent video with captions; carousel of pack pages.
- **Expected cost:** retargeting CPCs typically lower than cold; assume $4–8 CPC, CPL $50–150 [Assumption]. Funded from Concept 2 budget remainder.

---

## 12. Low-cost demand validation experiment

**Design: "Founding-partner pre-sale + shadow-run" test.**
1. **Outreach** (Days 1–10): 150 personalised messages → target 20 discovery calls.
2. **Prototype demo** (Days 6–14) to everyone with ≥1 live weekly-reporting engagement.
3. **Ask for money:** founding-partner prepayment (Solo $585 / Firm $1,485 for 3 months) via Stripe link, refundable within 30 days if the first pack fails to reconcile or save time. A verbal "yes" without payment counts as a soft signal only.
4. **Shadow-run** (Days 15–28) with 2–3 design partners on live engagements: measure reconciliation differences and minutes saved.
5. **Template test:** $600 Google + $800 LinkedIn → measure template downloads and demo bookings per $.
6. **Lender probe:** 5 lender calls; ask: "Would you ask your advisors to use this format?" and "Would you join a free lender pilot?"

**Cost:** ≈ $2,500 of the budget (ads $1,400, interview thank-yous $500, K1 time attributable ~$600) [Estimate]. **Sample size:** 150 contacts → 20 calls → ~8 demos → target 3 paid. **Timeline:** Days 1–28, read-out Day 29.

**What we learn:** whether advisors will pay (not just praise), whether QBO/Xero coverage is enough, whether the billable-hours incentive kills adoption, and whether lenders care about format consistency.

---

## 13. Success and failure criteria

| Metric | Day 14 threshold | Day 30 threshold |
|---|---|---|
| Discovery calls held (advisors) | ≥ 12 | ≥ 20 |
| Advisors who say they'd move a live engagement off Excel (after hearing price) | ≥ 3 | ≥ 5 of 20 (25%) |
| Share of interviewees' engagements on QBO/Xero/CSV-able data | ≥ 50% | ≥ 60% |
| Design partners shadow-running a live engagement | ≥ 2 committed | ≥ 2 active, ≥ 2 weeks each |
| Paid pilots (prepaid founding-partner plans) | ≥ 1 | **≥ 3** (≥ $1,700 collected) |
| Reconciliation vs partner Excel | — | 0 unexplained differences in week 2 |
| Pack time saved (timed) | — | ≥ 50% |
| Lender conversations / pilot interest | ≥ 2 calls | ≥ 5 calls, ≥ 1 says "would ask advisors to use it" |
| Template lead cost (ads) | — | ≤ $60 per download; ≥ 2 demos from ads |

**Kill rule (explicit):** On Day 30, **stop** if *either* (a) fewer than 5 of 20 advisors would move a live engagement off Excel, *or* (b) zero paid pilots. **Extend by 30 days (max once, ≤$2,000 extra)** if 1–2 paid pilots *and* both design partners say they'd send our pack instead of theirs. **Go** (continue toward the profile's base case; next milestones: Intuit production approval, NetSuite CSV templates, lender pilot by month 6) if ≥3 paid pilots and shadow-run reconciliation passes. Also stop at any point if ≥3 interviewees independently cite the same blocker that the product cannot fix (e.g., "courts/lenders will only accept our own Excel model") — that is the incentive/trust problem from the profile's red-team.

---

## 14. Ready-to-use Claude Code implementation prompt

> Run this only after the founder has reviewed the Day-30 results and approved the opportunity (Go decision in §13).

```text
ONLY RUN THIS AFTER THE FOUNDER HAS APPROVED THE THIRTEENWEEK OPPORTUNITY (Day-30 "Go" decision).

You are building "ThirteenWeek": a multi-tenant web app for turnaround/restructuring advisors that
turns a client's Xero or QuickBooks Online data (or CSV uploads) into a 13-week direct-method
cash-flow forecast, rolls it forward weekly, computes budget-vs-actual variances and covenant tests,
drafts variance commentary with an LLM (human-approved, number-checked), and exports a white-label
PDF + Excel lender pack.

STACK
- Next.js 15 (App Router, TypeScript strict), deployed on Vercel.
- Postgres (Supabase or Neon) with Drizzle ORM and migrations; Row-Level Security on every tenant table.
- Auth.js (or Clerk) with mandatory TOTP MFA.
- Inngest (or a jobs table + Vercel cron) for background syncs, roll-forward and exports.
- AG Grid Community for the 13-week grid. ExcelJS for .xlsx. Playwright (server-side) to render PDF from HTML.
- Anthropic Claude API for commentary and category suggestions (server-side only).
- Stripe subscriptions; Resend for email; Sentry for errors.
- Money is ALWAYS integer cents (bigint). Never use JS floating point for money. Use a tested helper module.

FILE STRUCTURE
/app/(marketing)/ (landing, pricing, template, security)
/app/(app)/dashboard, /engagements/[id]/{setup,mapping,forecast,close,variance,pack,settings}, /settings, /audit
/lib/db/schema.ts, /lib/db/rls.sql, /lib/money.ts
/lib/connectors/{xero.ts,qbo.ts,csv.ts}   (each implements a common Connector interface)
/lib/engine/{seed.ts,roll.ts,variance.ts,covenants.ts,reconcile.ts}   (pure functions, no I/O)
/lib/ai/{commentary.ts,categorize.ts,validateNumbers.ts}
/lib/export/{pdf.tsx,xlsx.ts}
/lib/audit.ts, /lib/crypto.ts (AES-256-GCM for OAuth tokens, key from env)
/jobs/{sync.ts,closeWeek.ts,buildPack.ts}
/tests/{unit,integration,golden,rls}

DATA MODEL (create these tables with FKs and indexes)
firms, users, memberships(role: partner|analyst|viewer), engagements, connections (encrypted tokens),
bank_accounts, transactions (unique engagement_id+source+external_id), ar_items, ap_items,
line_templates, categories(type: receipt|disbursement|financing), mapping_rules, recurring_items,
forecast_versions (draft|locked, immutable once locked), forecast_cells (PK version_id+category_id+week_index),
overrides (old/new cents, reason, user), variances, covenants (min_liquidity|permitted_variance;
scope receipts|disbursements|net; period weekly|cumulative|rolling4), covenant_results (pass|near|fail),
commentaries (draft_text, final_text, validation_status, approved_by/at, llm_model, prompt_hash),
packs (pdf_path, xlsx_path, sha256, version_id), audit_log (append-only).

FEATURES IN PRIORITY ORDER
1. Firm/user/role management, MFA, tenant isolation (RLS + app-layer checks), audit log.
2. CSV importers (bank statement, AR ageing, AP ageing) with column-mapping UI and validation errors shown per row.
3. Xero connector (OAuth2 read-only: bank transactions, invoices, bills, payments, accounts) with incremental sync.
4. QuickBooks Online connector (OAuth2: Invoice, Bill, Payment, BillPayment, Purchase, Deposit, Account,
   AgedReceivables/AgedPayables reports) with incremental sync and token refresh.
5. Category mapping: deterministic rules first; AI suggestions shown with confidence, applied only on user confirm.
6. Forecast engine: seed AR by due date + per-customer slippage days, AP by due date + payment-stretch days,
   recurring items by schedule; manual overrides with mandatory reason.
7. Close week: lock version (immutable), compute actuals by category, variances (weekly + cumulative, $ and %),
   covenant tests, reconciliation (opening + receipts - disbursements = closing; closing vs bank balance),
   roll forward to a new draft version.
8. Commentary: for variance lines above a firm threshold, send ONLY {line, budget, actual, variance, top 5
   contributing transactions (counterparty, date, amount)} to Claude. Prompt: use only provided facts; if cause
   unknown write "Cause not identified — analyst to confirm". validateNumbers.ts extracts every number/percent
   from the draft and requires each to match an input value (allow rounding to nearest $1k / 0.1%). Unmatched ->
   validation_status=failed, cannot approve until edited. Export blocked until all flagged lines approved.
9. White-label pack: PDF (cover, summary, liquidity chart, 13-week table, variance table, covenant results,
   commentary, disclaimer, approval log) and Excel (same tabs, with live formulas for totals). Store sha256.
10. Dashboard: engagements with next due date, liquidity headroom, covenant status, sync status.
11. Stripe billing by active engagement count (Solo 2, Firm 8, extra $150); archive stops billing.
12. Marketing pages and template download with email capture.

TESTING REQUIREMENTS
- Unit tests for every engine function, including edge cases: weeks spanning month-end, negative balances,
  credit notes, partial payments, multi-bank accounts, foreign-currency rejection (USD only in MVP).
- Golden-file tests: 3 anonymised sample engagements in /tests/golden with expected outputs (provided as
  CSV/JSON by the FP&A reviewer); CI fails if any cell differs.
- RLS tests: user of Firm A cannot read/write any row of Firm B via API or direct SQL with their JWT.
- Number-validator tests with adversarial LLM outputs (invented numbers, wrong signs, wrong units).
- Playwright e2e: setup wizard -> close week -> approve commentary -> export pack.
- Connector tests against Xero demo company and QBO sandbox; mock HTTP in CI.

SECURITY REQUIREMENTS
- Read-only OAuth scopes; tokens encrypted at rest; secrets only in env; no tokens in logs.
- MFA required; session timeout 12h; role checks on every server action.
- No client PII or bank account numbers sent to the LLM; log prompt hashes, not contents.
- Dependency audit in CI; rate limiting on auth and upload endpoints; file uploads virus-size-type checked (CSV/XLSX only, <20MB).
- Daily DB backups; documented restore tested once.
- Data deletion endpoint per engagement (hard delete + export packs removed from storage).

WHAT NOT TO BUILD
- No lender portal, no borrowing-base certificates, no three-statement model, no scenario modelling,
  no NetSuite/Sage/Dynamics connectors, no Plaid, no email sending of packs, no mobile app,
  no AI-generated forecast numbers, no public-company features, no multi-currency, no SSO.

MILESTONES (stop and show the founder after each)
M1 (days 1-2): schema, RLS, auth+MFA, audit log, RLS tests passing.
M2 (days 3-4): CSV importers + mapping UI + rules.
M3 (days 5-7): engine (seed, close, variance, covenants, reconcile) + golden tests passing.
M4 (days 8-9): Xero connector; M5 (days 10-11): QBO connector.
M6 (days 12-13): commentary + validator + approval flow.
M7 (days 14-15): PDF/Excel export with branding; dashboard.
M8 (days 16-17): Stripe billing, marketing pages, security checklist, deploy to production.
At each milestone: run all tests, list known gaps, and do not proceed if golden or RLS tests fail.
```

---

### Sources used in this plan (in addition to the profile's 20 sources)
1. Intuit App Partner Program FAQ — https://developer.intuit.com/app/developer/qbo/docs/get-started/partner-faq
2. Apideck, "QuickBooks API Pricing and the Intuit App Partner Program" — https://www.apideck.com/blog/quickbooks-api-pricing-and-the-intuit-app-partner-program
3. Truto, "How much does the QuickBooks API cost (2026)" — https://truto.one/blog/how-much-does-the-quickbooks-api-cost-2026-pricing-rate-limits/
4. Xero Developer Partner Plans — https://developer.xero.com/pricing ; Pricing and policy updates FAQ — https://developer.xero.com/faq/pricing-and-policy-updates
5. Plaid billing docs — https://plaid.com/docs/account/billing/ ; Activepieces Plaid pricing 2026 — https://www.activepieces.com/blog/plaid-pricing-2026-cost-per-connection-and-request
6. Metadata.io, "What LinkedIn ads cost" (2026 B2B benchmark) — https://metadata.io/resources/blog/what-linkedin-ads-cost
7. LocaliQ 2026 Search Advertising Benchmarks — https://localiq.com/blog/search-advertising-benchmarks/
