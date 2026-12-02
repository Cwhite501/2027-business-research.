# #13 (overall rank 14 of 65, weighted score 54.0/100) — PayeeGuard: "verify before you pay" bank-detail-change checks for small-business accounts-payable, sold through bookkeeping firms

**Idea ID:** 16 | **Weighted score:** 54.0 / 100 after red team (competitive-research pass: 63 as stated; 65.5 by formula) | **Verdict in one sentence:** The pain is real and expensive, but the red team found that the two AP platforms SMBs are moving to (Ramp and Bill) already bundle vendor bank-ownership verification and are marketing it against the 2026 Nacha rule, the reliable ownership data sits behind quote-only bank networks, and the compliance "deadline" has already passed — so this survives only as a narrow workflow-and-evidence tool for bookkeeping firms whose clients pay from QuickBooks/Xero/bank portals, not as a standalone fraud-data business.

---

## Red-team summary (read first)

1. **Incumbents shipped the feature.** Ramp's help centre describes "ACH ownership verification" that "checks account-holder information for a vendor's bank account" using "bank or verification-provider data, or supporting bank documents", and its marketing page promises "Vendor banking verified before payment. Changes to vendor details caught before payment goes out" plus 60-signal fraud screening [Fact — support.ramp.com; ramp.com/ap-fraud-prevention]. Bill's developer changelog (21 May 2026) added an API status field showing "whether BILL has completed vendor bank account verification" [Fact — developer.bill.com]. Both are included in the platforms, not sold separately. Any SMB that already pays bills through Ramp or Bill has much less reason to buy us.
2. **The Nacha "compliance hook" is weaker than it looked.** Nacha's rule page says Phase 2 took effect **19 June 2026** and requires all other non-consumer originators to "establish and implement risk-based processes and procedures reasonably intended to identify ACH Entries initiated due to fraud" [Fact — nacha.org]. It does not, on that page, mandate a specific third-party account-validation check for every vendor payment. Ramp's page says "June 22" and states "your bank will require… vendor verification" — that is vendor marketing, and the date differs from Nacha's own. Also: the rule covers ACH only, while most business email compromise (BEC) losses move by **wire** [Fact — FBI IC3 2025 via SecurityWeek]. The deadline has passed; the rush to buy something is over.
3. **Data access is the real moat, and a startup doesn't have it.** The ways to confirm "this account really belongs to this vendor" are:
   - *Plaid Auth + Identity Match*: the vendor must log into their bank through Plaid; Identity Match is billed as a "per-request flat fee" and Plaid does not publish the price — it is sold via sales [Fact — plaid.com docs]. Vendors often refuse to log in for a customer's request.
   - *Account-validation networks*: Nacha's Phixius links "account validation requesters with data responders"; responders now include Validifi, Kinexys by J.P. Morgan (live early 2026) and Advanced Fraud Solutions (30 Mar 2026) [Fact — nacha.org]. Pricing is not published. Early Warning (bank-owned) account-owner authentication: no public pricing found. These require commercial contracts, security reviews and usually minimums [Assumption — verify with each].
   - *Micro-deposits*: cheap but prove only that someone controls the account, not that it belongs to the vendor.
   - *Out-of-band callback*: free in data terms, but labour-heavy; this is where an SMB tool can add value.
   **Per-check data cost is unknown.** Our working assumption is $0.50–$2.00 per ownership check at low volume [Assumption]; if it is higher, or minimums exceed a few thousand dollars a month, a bootstrapped startup cannot offer it.
4. **Funding and competition.** Trustmi raised $17M (2023); IPID raised $16M Series A (Sep 2026, for financial institutions); Baselayer raised $20M (2026) for business fraud checks [Fact — TechCrunch, Axios Pro, Under30CEO]. Eftsure and Trustpair don't publish prices; Eftsure prices by annual spend and vendors onboarded [Fact — eftsure.com/pricing]. CertifID dominates title/escrow (1.48M wires verified, up to $2M insurance per wire) [Fact — certifid.com]. Credit unions buy through core-banking vendors — too slow.

**Net effect:** severity stays high, but willingness to pay, competitive opportunity, feasibility and timing all fall. Score 54.

---

## 1. Business concept

A web app plus email add-in that a bookkeeping or outsourced-accounting firm uses across all its small-business clients:

1. **Catch:** when a vendor emails "we've changed banks, please update", the request is forwarded (or auto-detected in a shared AP inbox) into PayeeGuard.
2. **Verify:** PayeeGuard (a) compares the request against the vendor's known history (domain look-alikes, reply-to mismatches, changed phone numbers); (b) runs an **out-of-band callback** to the phone number on file *before* the request — never the one in the email — with a scripted, recorded confirmation; (c) where available, sends the vendor a secure link to prove ownership via a bank-data provider; (d) optionally checks a bank-letter upload.
3. **Hold:** the bank change is marked "unverified" and the next payment run to that vendor is flagged until verification passes.
4. **Evidence:** every step is logged into an audit pack ("who verified, how, when") that the firm can show its client, its cyber insurer or the client's bank.

**Worked example (illustrative):** *Maria runs a 9-person outsourced bookkeeping firm with 60 SMB clients on QuickBooks Online.* Her clients pay about 1,800 vendor bills a month, mostly by bank portal ACH and some wires. Over a year, she sees roughly 40 bank-change requests [Assumption]. She pays **$249/month** for the firm console covering 15 clients and adds 45 clients at **$10/month each** ($699/month total). In month 4, a "supplier" of a landscaping client asks to redirect a $38,000 payment; the reply-to domain is one character off and the callback to the old number reaches the real supplier, who never sent the email. Loss avoided: $38,000. Maria now uses PayeeGuard in her sales pitch as a "payment protection" feature and passes the cost through as $15/month per client.

## 2. Market opportunity

**Total industry size (losses, not spend):**

- FBI IC3 2025: **business email compromise (BEC) losses about $3.05B across 24,768 complaints**, average about **$123k per case**, mostly by wire [Fact — IC3 2025 via SecurityWeek and ABA Banking Journal]. Real-estate fraud $275M [Fact — HousingWire].
- Deloitte forecasts US authorised-push-payment (APP) fraud — where the victim is tricked into sending the money — growing from **$8.3B (2024) to $14.9B baseline / $18.2B aggressive by 2028** [Consulting forecast — Deloitte, 9 Oct 2025, verified].
- Deloitte forecasts gen-AI-enabled fraud losses reaching $40B by 2027 from $12.3B in 2023 [Consulting forecast — Deloitte, May 2024; older than the target window].

**Realistic addressable market (bottom-up):**

| Input | Value | Label |
|---|---|---|
| US bookkeeping/outsourced-accounting firms that run AP or bill pay for clients | ~15,000–25,000 | [Assumption] — verify via Census County Business Patterns NAICS 541219/541211 and QuickBooks ProAdvisor/Xero partner directories |
| Share that do *not* run clients on Ramp/Bill with built-in verification | 50% | [Assumption] |
| Willing to pay for a dedicated tool | 10% | [Assumption] |
| ARPA | ~$3,600/yr | [Our estimate] |
| → Serviceable market | 20,000 × 50% × 10% × $3.6k ≈ **$3.6M ARR** | [Our estimate] |
| Plus direct SMB AP teams ($5–100M revenue) not on Ramp/Bill | ~50,000 reachable × 3% × $1.5k ≈ **$2.3M ARR** | [Assumption] |

So the realistic, reachable market for this specific product is single-digit millions of ARR. It only becomes large if it turns into a data network (verified vendor-account registry) — which is what funded players are building.

**Supporting consulting/independent reports:**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Deloitte Center for Financial Services | Authorized push payment fraud | 9 Oct 2025 | https://www.deloitte.com/global/en/insights/industry/financial-services/authorized-push-payment-fraud.html | US APP fraud $8.3B (2024) → $14.9B–$18.2B by 2028 | Growing loss pool; impersonation is the mechanism we block |
| Deloitte | Deepfake banking fraud risk on the rise | 29 May 2024 | https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-predictions/2024/deepfake-banking-fraud-risk-on-the-rise.html | Gen-AI fraud losses $12.3B (2023) → $40B by 2027 | Voice/email impersonation gets cheaper — callbacks must be to known numbers |
| Nacha (rule-maker, not a consultancy) | Risk Management Topics – Fraud Monitoring Phase 1 & 2 | Phase 2 effective 19 Jun 2026 | https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-1 | All non-consumer ACH originators need risk-based fraud-detection processes | A documentation hook — but not a specific mandate for our product |
| FBI IC3 (via SecurityWeek) | 2025 Internet Crime Report | Apr 2026 | https://securityweek.com/fbi-cybercrime-losses-neared-21-billion-in-2025 | BEC ~$3.05B, ~24.8k incidents, ~$123k average | Each prevented incident pays for decades of subscription |

**Contradicting evidence:** IC3 reports ~24.8k BEC complaints a year across all US businesses — per SMB, an incident is rare, so many owners will treat this as insurance they don't buy until after a loss. Ramp/Bill include the feature. Banks offer Positive Pay (cheque/ACH-debit controls) and their own fraud monitoring.

## 3. Customer profile

- **Primary buyer:** owner or operations lead of a 3–30-person bookkeeping, fractional-CFO or client-accounting-services (CAS) firm that touches clients' bill payments.
- **Secondary:** controller/AP lead at a $5–100M-revenue company paying from bank portals or QuickBooks/Xero (not on Ramp/Bill).
- **How often they feel it:** bank-change requests are occasional (a few per client per year [Assumption]); fear spikes after a near-miss or a peer's loss.
- **What they spend today:** usually nothing — a written callback policy and a spreadsheet. Some have cyber insurance whose social-engineering cover is often sub-limited [Assumption — check broker policy wordings].
- **Where to reach them:** QuickBooks ProAdvisor and Xero partner communities; CAS-focused conferences and podcasts; state CPA societies; cyber-insurance brokers serving small firms; MSPs serving accounting firms.

## 4. Product and differentiation

| Competitor | Price | Strengths | Weaknesses for our segment |
|---|---|---|---|
| Ramp Bill Pay | Included in Ramp (paid tiers exist) | Ownership verification, 60-signal screening, approvals, audit trail | Only for payments made through Ramp |
| Bill (BILL) | Included; verification status in API | Huge SMB/accountant base | Only for payments through Bill |
| Trustpair | Quote only | Enterprise vendor-data monitoring | Priced for large AP teams |
| Eftsure | Quote only; scales with spend and vendor onboarding | Ownership verification, OFAC screening | Mid-market/enterprise focus |
| Trustmi ($17M raised 2023) | Quote | Behavioural AI across payment flows | Enterprise |
| CertifID | "Custom"; up to $2M insurance per wire | Title/escrow standard | Different segment |
| Plaid Identity Match / Auth | Per-request, sales-priced | Data source | Component, not workflow; vendor must log in |
| Nacha Phixius / Early Warning / Kinexys | Not published | Bank-grade ownership data | Contracts and minimums; built for banks and platforms |
| Email security (Abnormal, Mimecast) | Per mailbox | Catches some BEC emails | Doesn't verify the account or hold the payment |

**Why switch/buy:** multi-client console for the firm (the AP platforms are per company), works regardless of where the payment is sent (bank portal, QBO, Xero, wire), and produces an evidence pack. **What incumbents could copy:** Bill could make its verification available to accountants across all clients tomorrow; QuickBooks/Intuit could add it to bill pay. This is the central risk.

## 5. Business model

| Tier | Price | Includes | Label |
|---|---|---|---|
| Firm Starter | $249/month | Up to 15 client entities, 100 verification workflows/month, callback scripts, audit pack | [Our estimate] |
| Additional client entity | $10/month | — | [Our estimate] |
| Bank-data ownership check (when used) | $3 each | Pass-through + margin | [Our estimate] |
| Direct SMB | $99/month per entity | 30 workflows | [Our estimate] |

**Gross margin:** hosting ~$0.5k/month at 100 firms; bank-data checks at an assumed $1 cost vs $3 price; telephony for recorded callbacks ~$0.05/min (Twilio-class pricing — [Assumption, verify]). Estimated **gross margin 75–85%** [Our estimate]. **Operating margin** at ~$1M ARR with 3–4 staff: 20–35% [Our estimate]. Add **errors-and-omissions/cyber insurance** ($3–10k/year — [Assumption]) because a missed fraud invites a claim; contracts must cap liability.

## 6. Customer acquisition

- **First 10:** founder-led outreach to 100 bookkeeping firms in ProAdvisor/Xero directories with a free "bank-change fraud drill" (we send a simulated request to staff, with consent, and show what happens). Offer 3 months free for a testimonial.
- **First 100:** content and SEO around fear queries ("vendor changed bank details email", "BEC callback policy template"), a free policy template and Nacha Phase 2 checklist for small originators; webinars with CAS communities; partnerships with 2–3 cyber-insurance brokers who can cite the tool for underwriting; listing in Xero/QuickBooks app stores.
- **First 1,000:** app-marketplace distribution and MSPs that serve accounting firms; possibly white-label to a mid-size bank-portal or AP vendor without built-in verification.
- **Google Ads verdict: Limited test only.** 2026 benchmarks put Finance & Insurance average CPC at **$3.39** (cost per lead $74.44) and Business Services at **$5.87** (cost per lead $93.69) [Fact — LocaliQ 2026 benchmarks]. Fear-intent keyword volume is low; I found no keyword-level CPC data. A $1–2k test on long-tail terms is reasonable; scaling is not.
- **Meta Ads verdict: No**, except retargeting webinar sign-ups.
- **CAC estimate:** content/partner-led with founder time: ~$400–900 per firm [Assumption: 3% webinar-to-paid conversion, ~$25 per webinar registrant]. At ~$450/month ARPA and 80% gross margin, **payback ≈ 1.5–2.5 months**. If paid search is required, CAC could be $1,500+ [Our estimate from $74–94 cost per lead and ~10% lead-to-customer].

## 7. MVP development

- **Smallest useful product:** shared-inbox forwarding address + vendor master import (CSV from QBO/Xero) + risk checks on the request (domain look-alike, reply-to mismatch, new phone) + guided callback with call recording and checklist + "hold" flag + PDF audit pack.
- **Excluded:** bank-network ownership data (until a provider contract is signed), payment execution, deepfake voice scoring, title/escrow and credit-union features.
- **Stack:** Next.js + Postgres; Gmail/Microsoft Graph APIs; QuickBooks Online and Xero APIs (vendor lists, bills); Twilio for recorded callbacks; Plaid (Auth + Identity Match) as phase-2 data source.
- **Data access requirements:** read-only accounting-system access per client (OAuth); inbox access for the AP mailbox; for ownership checks, either vendor-initiated Plaid Link or a commercial contract with an account-validation network (Phixius requester status, Early Warning, Kinexys or an aggregator such as Validifi). Costs and minimums **unknown** — the first task is to get written quotes from three providers.
- **Build time with Claude Code:** demo in **7–10 days**; reliable paid product with audit logging, role permissions and QBO/Xero sync in **5–7 weeks** [Our estimate].
- **Costs:** dev < $3k (tools, legal templates); monthly $300–800 (hosting, telephony, email) before data fees.
- **Legal/regulatory:** call-recording consent laws vary by state (two-party consent states) — script must announce recording; this is fraud-prevention software, not a bank, so no money-transmitter licence if we never move funds; GLBA-style safeguards for financial data; liability cap and "decision support, not guarantee" wording; SOC 2 likely asked for by larger firms within a year.

## 8. Financial potential (scenario model, not a forecast)

**Conservative** (ARPA $250; churn 3%/month)

| Month | Paying customers | ARPA | MRR | Marketing | Infra + data | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $250 | $0.5k | $0.5k | $0.4k | $0 | $0.1k | –$0.4k |
| 6 | 8 | $250 | $2.0k | $1k | $0.6k | $0 | $1.4k | $0.4k |
| 12 | 25 | $250 | $6.3k | $1.5k | $1.2k | $0 | $5.1k | $3.6k |
| 24 | 55 | $250 | $13.8k | $2k | $2.5k | $5k | $11.3k | $4.3k |
| 36 | 90 | $250 | $22.5k | $3k | $4k | $10k | $18.5k | $5.5k |

**Base** (ARPA $280 rising to $300; churn 2.5%/month)

| Month | Paying customers | ARPA | MRR | Marketing | Infra + data | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 4 | $280 | $1.1k | $1k | $0.4k | $0 | $0.7k | –$0.3k |
| 6 | 15 | $280 | $4.2k | $2k | $0.8k | $0 | $3.4k | $1.4k |
| 12 | 45 | $280 | $12.6k | $3k | $2k | $4k | $10.6k | $3.6k |
| 24 | 140 | $290 | $40.6k | $6k | $6k | $18k | $34.6k | $10.6k |
| 36 | 260 | $300 | $78k | $10k | $11k | $35k | $67k | $22k |

**Optimistic** (a cyber-insurer or AP-vendor channel deal in year 2; ARPA $320)

| Month | Paying customers | ARPA | MRR | Marketing | Infra + data | Staffing | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 6 | $300 | $1.8k | $1.5k | $0.5k | $0 | $1.3k | –$0.2k |
| 6 | 25 | $300 | $7.5k | $3k | $1.2k | $0 | $6.3k | $3.3k |
| 12 | 90 | $310 | $27.9k | $6k | $4k | $10k | $23.9k | $7.9k |
| 24 | 320 | $320 | $102k | $12k | $14k | $40k | $88k | $36k |
| 36 | 600 | $320 | $192k | $20k | $26k | $80k | $166k | $66k |

**Assumptions:** trial-to-paid 15%; ~50 verification workflows per firm per month, ~20% using a paid bank-data check at $1 cost; churn as stated; founder unpaid until month 12 (staffing then covers contractors/hires, not founder); CAC $400–900. **Initial capital:** ~$5–10k plus any data-provider minimum (unknown). **Break-even (excluding founder pay):** month ~5 Base. **$1M ARR:** not reached by month 36 in Base (~$0.94M ARR); reached ~month 22 in Optimistic.

## 9. Risks and failure scenarios

1. **Platform absorption:** Intuit/QuickBooks or Bill extends built-in verification to all accountant-managed clients — the product becomes redundant.
2. **Data access:** account-ownership data costs more than ~$2/check or needs minimums/bank sponsorship we can't meet → the product is "just a callback checklist", which firms can do in a spreadsheet.
3. **Low perceived frequency:** SMBs don't buy insurance-like software until after a loss; churn after a quiet year.
4. **Liability:** a fraud passes our workflow and the client sues the bookkeeping firm and us.
5. **Wire vs ACH mismatch:** the compliance message (Nacha) covers ACH; the biggest losses are wires — messaging must be about loss prevention, not compliance.

**Abandon if:**
- No account-ownership data provider quotes ≤ $2 per check with ≤ $1k/month minimum within 30 days (then ship callback-only, and cut price expectations).
- Fewer than **5 bookkeeping firms** pay (not pilot free) within **60 days** of launch.
- Fewer than 30% of firms contacted say clients pay mostly *outside* Ramp/Bill.
- Intuit or Bill announces cross-client verification for accountants.

## 10. Scores

| Criterion | Weight | Competitive-pass | Red-teamed | Reason |
|---|---|---|---|---|
| Problem severity | 15 | 9 | 8 | Severe per incident but rare per SMB, so felt urgency is lower |
| Willingness to pay | 15 | 7 | 5 | Ramp/Bill include verification free; enterprise tools are quote-only |
| Market size/growth | 15 | 7 | 6 | Loss pool large; reachable software spend small |
| Competitive opportunity | 10 | 5 | 3 | Incumbents shipped; funded fraud startups; CertifID owns title |
| MVP speed/feasibility | 10 | 5 | 4 | Real ownership data needs contracts of unknown cost |
| Acquisition feasibility | 10 | 4 | 4 | Bookkeeper channel plausible; no CPC data for fear keywords |
| Margins/recurring | 10 | 8 | 7 | Per-check data cost + insurance |
| Timing | 5 | 7 | 6 | Nacha Phase 2 already effective (19 Jun 2026); urgency spent |
| Defensibility | 5 | 5 | 4 | Workflow is copyable; no proprietary data |
| Capital efficiency | 5 | 6 | 5 | Data minimums and insurance |
| **Weighted total** | | **65.5** (stated 63) | **54.0** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for $100M company | 3 (only as a data network) |
| Potential for $1B company | 1 |
| Confidence in evidence | 6 |

## 11. Sources

1. Nacha, Risk Management Topics – Fraud Monitoring Phase 1 (incl. Phase 2 dates) — https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-1
2. Nacha, Phixius — https://www.nacha.org/content/phixius
3. Nacha, Phixius adds Advanced Fraud Solutions as fourth data responder, 30 Mar 2026 — https://www.nacha.org/news/phixius-nacha-adds-advanced-fraud-solutions-fourth-data-responder
4. Nacha, Phixius expands coverage with Validifi, 27 Apr 2025 — https://www.nacha.org/news/phixius-nacha-expands-bank-account-validation-coverage-validifi
5. Nacha, Phixius and Kinexys by J.P. Morgan collaboration, Jul 2026 — https://www.nacha.org/news/account-validation-coverage-expanded-phixius-nacha-and-kinexys-jp-morgan-collaboration
6. Ramp Help Center, Vendor verification — https://support.ramp.com/vendor-verification
7. Ramp, AP fraud prevention / new ACH rules page — https://ramp.com/ap-fraud-prevention
8. BILL developer changelog, vendor bank accounts API improvements, 21 May 2026 — https://developer.bill.com/changelog/2026-05-21-vendor-bank-accounts-api-improvements
9. Plaid, pricing and billing docs — https://plaid.com/docs/account/billing/ ; Identity — https://plaid.com/docs/identity
10. Eftsure pricing — https://eftsure.com/pricing
11. Trustpair, best bank account verification software — https://trustpair.com/blog/best-bank-account-verification-software/
12. CertifID, title agents — https://www.certifid.com/roles/title-agent
13. TechCrunch, Trustmi lands $17M (Jul 2023) — https://techcrunch.com/2023/07/26/trustmi-lands-17m-to-scale-its-payments-fraud-prevention-tech
14. Axios Pro, IPID $16M (Sep 2026) — https://www.axios.com/pro/fintech-deals/2026/09/24/ipid-16-million-foundation
15. Under30CEO, Baselayer raises $20M — https://www.under30ceo.com/business-fraud-prevention-baselayer-20m/
16. Corpay, Vendor verification and banking validation — https://www.corpay.com/en-NZ/resources/blog/vendor-verification-banking-validation
17. SecurityWeek, FBI cybercrime losses neared $21B in 2025 — https://securityweek.com/fbi-cybercrime-losses-neared-21-billion-in-2025
18. ABA Banking Journal, FBI cybercrime losses increased 26% in 2025 — https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/
19. HousingWire, real-estate fraud $275M — https://www.housingwire.com/articles/fbi-cybercrime-losses-real-estate-fraud-hits-275m/
20. Deloitte, Authorized push payment fraud (9 Oct 2025) — https://www.deloitte.com/global/en/insights/industry/financial-services/authorized-push-payment-fraud.html
21. Deloitte, Deepfake banking fraud risk on the rise (29 May 2024) — https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-predictions/2024/deepfake-banking-fraud-risk-on-the-rise.html
22. LocaliQ, 2026 Search Advertising Benchmarks — https://localiq.com/blog/search-advertising-benchmarks/
23. Relish, supplier bank account verification tools — https://relishiq.com/blog/supplier-bank-account-verification-tools/
24. Internal: research/02-competitive-research/group-2-pricing-trade-payments-pe.md (Idea 16); research/01-source-notes/batch-B (D5); verification-pass.md (#45, #46)
