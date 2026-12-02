# #12 (overall rank 13 of 65, weighted score 54.5/100) — "SubSure": done-for-you certificate-of-insurance and lien-waiver chasing for small general contractors, sold through insurance brokers

**Idea ID:** 63 | **Weighted score:** 54.5 / 100 after red-teaming (we'll finalise; the competitive pass gave 62) | **Verdict in one sentence:** A boring, recurring, founder-friendly SaaS-plus-service with fast MVP and low capital. But the planned differentiators (AI endorsement checks, a managed service, lien waivers, broker partnerships) are **already shipped by Billy**, and an AI COI agent launched on Procore's marketplace in October 2026. So this is a crowded category where we would compete on price and service for the smallest GCs, a credible route to ~$0.5–1.5M ARR but not beyond.

---

## 1. Business concept

**What it does.** When a general contractor (GC) hires subcontractors ("subs"), each sub must carry insurance that meets the contract. The proof is a **certificate of insurance (COI)**, usually the one-page ACORD 25 form, plus **endorsements**: policy add-ons that, for example, name the GC as an *additional insured*, waive the insurer's right to sue the GC (*waiver of subrogation*), or make the sub's policy pay first (*primary and non-contributory*). If a sub's policy has lapsed or lacks an endorsement and someone is hurt, the GC's own insurer pays, premiums rise, and the GC may fail its annual insurance audit (it can be charged premium for "uninsured subs").

Separately, every time a GC pays a sub, it should collect a **lien waiver**: a signed release saying the sub (or its suppliers) won't put a lien on the property for that payment. *Conditional* waivers apply before payment clears, *unconditional* ones after. Several states mandate statutory forms [Assumption: roughly a dozen states; verify per state].

SubSure does the chasing: we collect COIs and endorsements from every sub, check them against each subcontract's requirements with AI plus human review, email and text subs (and their insurance agents) until they're fixed, warn the GC before expiry, and block "pay" status in the GC's accounting until the right lien waiver is in. The GC gets a one-page compliance dashboard and an audit-ready file.

**A worked example (illustrative).** *Rick, owner of "Ridgeline Builders", a $14M-revenue commercial GC in Colorado with 4 office staff.* Ridgeline works with ~45 active subs a year [Assumption]. Its office manager spends ~6 hours a week chasing COIs in a spreadsheet [Assumption; Lumber says GCs may spend 10–15+ hours a week at larger volumes — Fact, vendor claim]. Last year Ridgeline's general-liability audit charged ~$9,000 extra premium for two subs with lapsed coverage [Assumption]. Ridgeline's insurance broker introduces SubSure. Rick pays $299/month. We collect and verify all 45 subs within 3 weeks, chase 11 missing endorsements, and set up monthly lien-waiver collection tied to pay applications. Rick's office manager gets ~5 hours a week back, and the next audit has no uninsured-sub charge.

## 2. Market opportunity

**Total industry size.** US construction spending is in the trillions of dollars a year [Assumption: Census construction-spending series, not checked this session]. The software market for construction compliance is a small fraction of that. No consulting report sizes COI tracking specifically. Deloitte's 2026 Engineering & Construction Outlook describes "rising material costs, persistent labor shortages" and data-centre-driven demand [Fact, Deloitte, via batch B] but does not address subcontractor compliance.

**Our realistic addressable market (bottom-up).**
- Target: commercial and larger residential GCs with ~$3–50M revenue and 10–80 subs a year that do not use Procore-level tooling: ~30,000–60,000 firms [Our estimate; verify with Census County Business Patterns NAICS 2362/2361 by employee size. The Census API needs a key, so this was not checked].
- × ~$3,600/yr ARPA ≈ **$110–215M/yr** theoretical [Our estimate].
- Realistic for us in 3 years: 160–650 customers ≈ **$0.5–2.6M ARR** (base ≈ $1.3M) [Our estimate].
- Competitive pass: 300–500 GCs at ~$200/mo gets to $1M ARR [Our estimate, competitive research].

**Supporting consulting reports**

| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Deloitte | 2026 Engineering and Construction Industry Outlook | late 2025 | https://www.deloitte.com/us/en/insights/industry/engineering-and-construction/engineering-and-construction-industry-outlook.html | Labour shortages, rising costs; data-centre and energy build boom [Fact/Consulting forecast] | Thin office staff at small GCs means back-office tasks get outsourced |
| Bain | The $100 Billion SaaS Opportunity Hiding in Cross-System Labor | 7 May 2026 (verified date) | (batch A, N3) | Customers pay more for a "finished job" than for a tool [Consulting forecast] | Supports done-for-you pricing over self-serve |
| Batch F contrarian synthesis | SMB willingness to pay is capped | 2026 | (batch F notes) | $1–10M ARR needs ~1,000–10,000 SMB customers at $100–1,000/mo | **Contradicting/limiting**: small ticket implies a modest ceiling |

*Note: idea 63 was added by the lead analyst ([G]); consulting coverage is weak, so the case rests on competitor evidence and buyer pain.*

**Independent cross-check.** Many paid tools exist (Billy, myCOI, TrustLayer, Jones, CertFocus, BCS, SmartCompliance, Constrafor), and funding keeps flowing: Jones reportedly raised a $15M Series B; on the agency side, Outmarket AI raised $34.5M and Certificate Hero $4.5M (Jun 2026) [Fact, press reports via search; agency-side, not direct competitors]. This proves willingness to pay at the mid/large end.

**Contradicting evidence.** The small end is commoditised: SubDoc from $14/mo, CertCove free, Billy free for subs and from $500/year [Fact, GetApp/Capterra/Billy]. The AI features we planned to differentiate on are shipped: Billy's "AI Review Assistant checks limits and endorsements" [Fact, Billy pricing page], and Lumber's COI Agent "reads subcontract agreements and Certificates of Insurance, compares the two" and is on the Procore Agent Marketplace since 21 Oct 2026 [Fact, press release].

## 3. Customer profile

- **Exact customer:** owner-run GCs (commercial tenant improvement, light commercial, multifamily, larger custom residential) with $3–50M revenue, 2–10 office staff and 10–80 subs/year, using QuickBooks/Sage 100/Foundation rather than Procore.
- **Decision-maker:** owner or CFO/controller; the office manager is the user. The **insurance broker** is a strong influencer: brokers want clean audits and fewer claims for their GC clients.
- **How often they feel it:** weekly (new subs, renewals, pay applications) and acutely at the annual premium audit or after a claim.
- **What they spend today:** office staff time; occasionally free broker-provided tracking or a $14–$100/mo tool [Fact for tool prices]; audit premium charges for uninsured subs (amount unknown; ask brokers).
- **Where to reach them:** commercial insurance brokers with construction books; AGC and ABC local chapters (national member counts not verified this session); state builders' associations; surety agents; construction-accounting CPAs; Facebook and LinkedIn groups for contractors.

## 4. Product and differentiation

**What we build:** a contract-requirements extractor (reads the subcontract insurance exhibit), a COI/endorsement reader (ACORD 25 plus endorsement forms such as CG 20 10 / CG 20 37), a chaser (email and SMS to the sub and the sub's agent, with a no-login upload link), a lien-waiver collector tied to each payment (conditional/unconditional, statutory forms by state), and a GC dashboard plus monthly report. Behind it sits a human compliance specialist for exceptions.

**Competitor table**

| Name | Price | Strengths | Weaknesses (vs. our segment) |
|---|---|---|---|
| Billy | From $500/yr, priced per vendor contract per year; free for subs; self-service *and* managed services; AI review of limits and endorsements; lien waivers; Procore/Sage/Vista integrations; insurance and surety partner programmes [Fact, Billy pricing page] | The closest substitute for our whole concept | Managed tier is custom-quoted; integrations aim at mid/large GCs |
| Lumber COI Agent | Not public | AI contract-vs-COI comparison; on the Procore marketplace (Oct 2026) [Fact] | Procore users only; part of a broader workforce platform |
| Constrafor | Not public | AI ACORD/endorsement engine, OCIP/CCIP tracking, construction workflows [Fact, vendor blog] | Aimed at larger GCs |
| myCOI | ~$400–800/mo (one unverified blog) [Fact, low confidence] | Established, full service | Pricey for small GCs |
| TrustLayer, Jones, CertFocus, BCS | Not public; Jones reportedly $15M Series B | Funded, broker integrations (TrustLayer) | Mid/large market |
| SmartCompliance | From $1,000/yr [Fact] | Broker/PM focus | Generic |
| SubDoc, CertCove, TachyonTracker, VendorShield | Free to $14/mo [Fact for SubDoc/CertCove] | Cheap | DIY; small vendors |
| Procore Qualifications + Levelset (lien waivers) | Bundled with Procore | Platform | Small GCs often don't use Procore |
| Brokers' free tracking | Free to the client | Relationship | Usually basic |

**Why switch / buy:** a flat, predictable price (not per vendor), true done-for-you (we chase; the GC does nothing), and broker endorsement.

**What incumbents could copy:** Billy already offers nearly all of it. Our honest edge is only (a) a flat price that is cheaper than Billy's managed tier for 20–60 subs, (b) speed of service, and (c) local broker relationships. That is not a moat.

## 5. Business model

- **Plans** [Our estimate]:
  - "Starter" $149/mo: up to 20 active subs, self-serve plus automated chasing.
  - "Done-for-You" $299/mo: up to 60 subs, human review of every COI and endorsement, lien-waiver collection.
  - "Pro" $499/mo: up to 150 subs, multiple entities, monthly audit pack.
  - Annual prepay discount of 2 months.
- **Broker channel:** a 15–20% revenue share or a white-labelled "compliance programme" brokers give to their GC clients.
- **Costs per customer per month (Done-for-You)** [Our estimate]: specialist time ~1.5–2 hrs at $25–30 = $40–60; SMS/email/LLM/OCR ~$8; hosting ~$5. **Gross margin ≈ 70–78%** (lower in the first months of onboarding). Operating margin at scale is 25–40%.

## 6. Customer acquisition

- **First 10:** recruit 3 commercial insurance brokers with construction books in one metro. Offer their GC clients a free "sub insurance health check" (we review the current COI file and report gaps). Run founder outreach to 100 GCs from local AGC/ABC chapter directories. Expect a 10–15% health-check uptake and 35–50% conversion [Assumption].
- **First 100:** a broker partner programme in 3–5 metros; content and SEO (state-by-state lien-waiver guides and free templates, which Billy and Levelset already use as a tactic); webinars with surety agents; a referral credit from GC to GC.
- **First 1,000:** national broker networks and agency clusters (e.g., partnerships with agency-management or COI-issuing platforms); accounting-software marketplaces (QuickBooks, Sage); state builders' associations as endorsed vendor.

**Google Ads verdict: moderate test.** No CPC was measured for "COI tracking software". The general average is ~$5.26–$5.42 and business-services cost per lead ~$103.54 [Fact, WordStream/Search Engine Land summaries via search]. B2B software terms are often $10–30 per click [Assumption]. Competitors bid on these terms, so expect a $300–600 cost per demo [Assumption]. Run a $1,500/month test on high-intent terms ("subcontractor insurance tracking", "lien waiver tracking"). **Meta Ads: possible for retargeting and lookalikes of contractor owners; low expectation.**

**CAC and payback** [Our estimate]: broker channel ~$600–1,200; paid search ~$1,500–2,500; blended ~$1,200. At ~$200/mo gross profit, **payback is ~6 months**. Monthly churn of 1.5–2.5% (small GCs go out of business or switch) caps lifetime value at ~$8–13k gross profit.

## 7. MVP development

- **Smallest useful product:** sub roster upload → automated request emails with upload links → LLM extraction of COI fields and endorsement presence → requirement comparison (from a per-GC template, contract parsing later) → exceptions queue → reminder schedule → dashboard.
- **Essential:** ACORD 25 parsing; endorsement form detection; expiry tracking; email/SMS chasing; human-review queue; lien-waiver templates by state with e-signature; CSV/QuickBooks vendor sync.
- **Excluded:** full prequalification, certified payroll, Procore/Vista integrations (later), insurance placement (licensing issue).
- **Stack:** Next.js/TypeScript, Postgres, an LLM for document reading, OCR, Twilio/SendGrid, DocuSign or Dropbox Sign API for waivers, QuickBooks API.
- **Data access:** documents the subs upload; the GC's sub list and contract insurance requirements; no regulated personal data beyond business contact details.
- **Build time with Claude Code:** demo in ~1 week; reliable paid product in 3–5 weeks [Our estimate].
- **Costs:** build $2–5k; running $200–600/mo at pilot scale.
- **Legal:** we must not give insurance advice or "certify" coverage. We provide a document-review opinion, not an insurance guarantee, which needs careful terms. In some states, advising on coverage could require an insurance licence [Assumption, check with counsel]. Statutory lien-waiver forms must match exact state text. E&O insurance is advisable.

## 8. Financial potential (scenario model, not a forecast)

**Conservative** (monthly figures at the month shown, US$)

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 4 | $220 | $880 | $800 | $200 | $0 | $416 | $-384 |
| 6 | 12 | $230 | $2,760 | $1,200 | $300 | $0 | $1,632 | $432 |
| 12 | 32 | $240 | $7,680 | $1,800 | $500 | $1,500 | $4,876 | $1,576 |
| 24 | 90 | $250 | $22,500 | $3,000 | $900 | $6,000 | $14,850 | $5,850 |
| 36 | 160 | $260 | $41,600 | $4,000 | $1,300 | $10,000 | $27,820 | $13,820 |

**Base**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 7 | $240 | $1,680 | $1,200 | $200 | $0 | $1,043 | $-157 |
| 6 | 22 | $250 | $5,500 | $2,000 | $350 | $1,000 | $3,720 | $720 |
| 12 | 65 | $270 | $17,550 | $3,500 | $700 | $4,000 | $12,287 | $4,787 |
| 24 | 190 | $290 | $55,100 | $7,000 | $1,500 | $15,000 | $39,274 | $17,274 |
| 36 | 360 | $300 | $108,000 | $11,000 | $2,600 | $28,000 | $77,320 | $38,320 |

**Optimistic**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 12 | $260 | $3,120 | $2,000 | $300 | $0 | $2,102 | $102 |
| 6 | 38 | $280 | $10,640 | $4,000 | $500 | $2,000 | $7,693 | $1,693 |
| 12 | 120 | $300 | $36,000 | $8,000 | $1,200 | $8,000 | $26,520 | $10,520 |
| 24 | 340 | $320 | $108,800 | $15,000 | $2,800 | $28,000 | $80,976 | $37,976 |
| 36 | 650 | $340 | $221,000 | $24,000 | $5,000 | $55,000 | $165,170 | $86,170 |

**Assumptions** [all Assumption / Our estimate]:
- Delivery margin 70–77%.
- Plan mix 30% Starter / 55% Done-for-You / 15% Pro.
- Monthly churn 2.5% (conservative), 2% (base), 1.5% (optimistic), netted into customer counts.
- Broker channel delivers 40–60% of new customers from month 6.
- CAC ~$1,200 blended; broker revenue share 15% (inside the delivery margin).

**Initial capital required:** ~$8–15k [Our estimate]. **Break-even** (excluding founder pay): month ~4–6 in base. $1M ARR (~$83k MRR) is reached around month 30–32 in base, ~month 20 in optimistic, and not reached in conservative.

## 9. Risks and failure scenarios

1. **Billy (and others) already do this.** AI endorsement review, a managed service, lien waivers and broker/surety partner programmes are all live. If Billy's managed tier is priced near ours, we have no reason to exist.
2. **Platform bundling:** Procore (Levelset plus marketplace agents like Lumber), and construction ERPs, can bundle it. Brokers can give basic tracking away free.
3. **Low ARPA × high churn** among small GCs keeps the ceiling near $1–3M ARR.
4. **Accuracy liability:** a missed endorsement that leads to an uncovered claim could generate a lawsuit. Terms and E&O insurance are needed.
5. **Brokers may prefer existing partners** (Billy and TrustLayer run partner programmes).

**Abandon if:**
- fewer than 5 of 30 small GCs pay $150+/mo after a free health check;
- fewer than 2 of 10 brokers agree to co-market within 60 days;
- AI plus human endorsement-check accuracy is below 98% on a 500-certificate test set;
- a Billy quote for a 40-sub GC (managed) comes in at or below $300/month. Obtain one in week 1.

## 10. Scores

| Criterion (weight) | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 6 | Real but intermittent; many small GCs tolerate spreadsheets |
| Willingness to pay (15) | 6 | 5 | Free and $14/mo tools anchor low; Billy's per-contract entry price |
| Market size / growth (15) | 6 | 5 | Large firm count, small ticket, slow growth |
| Competitive opportunity (10) | 4 | 3 | Billy ships the full planned concept; Lumber COI Agent on Procore (Oct 2026); Constrafor |
| MVP speed / feasibility (10) | 8 | 8 | Unchanged |
| Acquisition feasibility (10) | 5 | 5 | Broker channel plausible but contested |
| Margins / recurring (10) | 8 | 7 | Human review lowers margin to ~70–77% |
| Timing (5) | 5 | 4 | No forcing event |
| Defensibility (5) | 4 | 3 | Feature parity is easy |
| Capital efficiency (5) | 8 | 8 | Very low capital |
| **Weighted total (Σ score × weight / 10)** | **62.0** | **54.5** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 5 |
| Potential to reach $1M ARR | 5 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 6 |

## 11. Sources

1. Competitive research file: research/02-competitive-research/group-4-commerce-realestate-verticals.md (Idea 63 and addendum)
2. Billy pricing page (fetched 2 Dec 2026): https://www.billyforinsurance.com/pricing
3. Lumber COI Agent on the Procore Agent Marketplace (21 Oct 2026): https://www.constructionowners.com/ca/press-release/lumber-brings-ai-powered-coi-compliance-to-the-procore-agent-marketplace
4. Constrafor, How AI is transforming insurance compliance in construction: https://www.constrafor.com/the-build-up/how-ai-is-transforming-insurance-compliance-in-construction-and-why-constrafor-is-leading-the-way
5. ENR, AI-powered COI management: https://www.enr.com/articles/60453-strengthen-subcontractor-relationships-through-ai-powered-coi-management
6. Jones software (Series B report): https://yespress.io/jones-software
7. Outmarket AI $34.5M Series B: https://iireporter.com/outmarket-ai-raises-34-5-million-series-b-funding-round/
8. Certificate Hero raises $4.5M: https://ffnews.com/newsarticle/certificate-hero-raises-4-5-million-and-prepares-to-launch-its-best-in-class-certificate-of-insurance-processing-platform/
9. TachyonTracker (Product Hunt): https://www.producthunt.com/p/tachyontracker-contractor-compliance
10. VendorShield (Product Hunt): https://www.producthunt.com/p/vendorshield-2
11. TrustLayer seed (TechCrunch, 2021): https://techcrunch.com/2021/02/02/trustlayer-raises-6m-seed-to-become-the-carta-for-insurance
12. dev.to, COI tracking software in 2026: https://dev.to/crawde/coi-tracking-software-in-2026-what-actually-works-and-whats-a-waste-of-money-3dg1
13. Deloitte, 2026 Engineering and Construction Industry Outlook: https://www.deloitte.com/us/en/insights/industry/engineering-and-construction/engineering-and-construction-industry-outlook.html
14. WordStream 2026 Google Ads benchmarks (via search summary): https://www.wordstream.com/blog/2026-google-ads-benchmarks
15. Search Engine Land, 2025 Google Ads costs (via search summary): https://searchengineland.com/google-ads-costs-rising-but-conversion-rates-improved-in-2025-477927
16. Capterra/GetApp listings for SubDoc, CertCove, SmartCompliance, COI Pro (as cited in competitive research)
