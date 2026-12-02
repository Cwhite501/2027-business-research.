# Group 2 — Pricing, Trade, Payments, PE: Competitive & Demand Research

Analyst date: 2026-12-02. Founder profile: solo, e-commerce/digital marketing/AI-assisted dev; MVP in 7–30 days for under $10k; target path to $1M+ ARR.

## Method and limitations (read first)
- I ran 25 web searches (the full quota). WebFetch was blocked in this session, so I used `curl` instead to verify key pages: the Nacha rule page, the Corporate INTL IEEPA status article (17 Sep 2026), and the A2X site.
- Reddit, G2 and Capterra were not reachable, so **customer complaints come from vendor and community pages, not first-hand reviews.** Most other prices come from search-result summaries of vendor-written or affiliate "best of" pages. Treat every price as "reported, verify".
- Items marked **[prior knowledge]** come from my training data (cutoff mid-2026), not from this session's searches. Verify them before relying on them.
- Customer-complaint evidence is thin for most ideas because Reddit and G2 were not reachable. I say so wherever that applies, rather than inventing quotes.

---

## IEEPA tariff refund status (as of early Dec 2026) — the key time-sensitive fact

- **Supreme Court:** *Learning Resources, Inc. v. Trump* (consolidated with V.O.S. Selections), decided **20 Feb 2026**, held that IEEPA does not authorize tariffs. CBP stopped collecting IEEPA duties on entries on or after **24 Feb 2026**. ([Skadden](https://www.skadden.com/insights/publications/2026/03/tariff-refund-mechanism-takes-shape), [Conference Board](https://www.conference-board.org/research/policy-backgrounders/the-tariff-refund-process), [White & Case](https://www.whitecase.com/insight-alert/united-states-terminates-ieepa-based-tariffs-following-supreme-court-decision))
- **Refund mechanism exists:** The CIT ordered refunds of roughly **$165B**. CBP built **CAPE** inside ACE, which processes refunds in bulk. Importers must enroll for ACH refunds, and refunds go to the **importer of record (IOR)**.
  - **Phase 1** started **20 Apr 2026** and covers unliquidated entries plus entries within 80 days of liquidation.
  - **Phase 3** started **6 Oct 2026** and covers *finally liquidated* entries, but only for **CIT plaintiffs** holding an importer-specific order (the 17 Jul 2026 Eaton order). One source reports the Phase 3 cut-off as an IOR number submitted by 30 Jul 2026.
  - About **$11.4B** sits in finally liquidated entries that CBP says it will not refund without a court order. The government's appeal on non-plaintiff finally liquidated entries is still unresolved. I found no November 2026 appellate ruling.
  - Sources: [Buchanan Ingersoll](https://www.bipc.com/update-on-cape-phase-3-duty-refunds-from-u.s.-customs-and-border-protection), [ALS](https://www.als-int.com/insights/posts/cape-phase-3-ieepa-refunds-litigation-requirement-2026/), [Troutman](https://www.troutman.com/insights/a-capeable-solution-how-we-can-help-with-cbps-cape-phase-3-rollout-for-cit-plaintiffs-seeking-ieepa-tariff-refunds/), [Coppersmith](https://www.coppersmith.com/cape-phase-3-ieepa-refunds-october-2026/), [Great Lakes Customs Law](https://greatlakescustomslaw.com/ieepa-tariff-refunds/), [attorneywu](https://attorneywu.com/ieepa-phase-3-finally-liquidated-entries/)
- **Amounts paid so far (verified via curl, [Corporate INTL, 17 Sep 2026](https://corp-intl.com/news/what-is-the-status-of-ieepa-refunds), citing CBP's 15 Sep CIT declaration):**
  - Universe: about $166B in duties, about 53M entries, about 330k importers.
  - CAPE declarations: 286k+ submitted, 201k+ accepted (27.2M entries).
  - About $134.7B accepted; about $122B including interest sent to Treasury.
  - 20,184 refunds ($1.3B) are held for missing bank details.
  - Monthly refunds are slowing: $49.1B in June, $33.4B in July, $10.5B in August.
  - The tail is about $11.4B (6.9%) needing Phase 3 / litigation.
  - The government appealed Eaton's universal-relief order to the Federal Circuit on 29 May 2026, still pending in mid-September with no argument date.
  - Class certification in *V.O.S. Selections* was argued 6 Aug 2026 and was undecided at that date.
  - More than 3,700 refund cases have been consolidated under *Freestyle World v. US*.
  - More than 200 new suits were filed after 20 Jul 2026, once being a plaintiff became an advantage.
- **Refund-claim trading market:** Claims sold at 30–40¢ on the dollar before the ruling and about 60¢ after.
  - American Eagle sold $68.9M of claims for $18.6M.
  - The Children's Place sold $38.2M to Alnus Investors for $25.7M.
  - BJ's was sued over a reported Oaktree sale.
  - Distressed-debt funds, not startups, are the sophisticated buyers here.
- **Deadlines:**
  - CIT refund suits run under 28 USC §1581(i), with a **2-year limit under §2636(i)**. When that period starts is uncertain, and commentators warn it **could expire as early as February 2027** for some entries ([Corporate INTL](https://corp-intl.com/news/what-is-the-status-of-ieepa-refunds), [CGL LLP](https://cgl-llp.com/insights/ieepa-tariff-refunds-who-keeps-the-money/)).
  - Other windows: CBP's voluntary reliquidation within 90 days of liquidation (§1501), where CAPE uses an 80-day cut-off; and protests within 180 days (§1514), though their use for IEEPA claims is contested. CAPE won't process entries under open protests.
  - Entries liquidate about 10–11 months after entry, so many 2025 entries are now finally liquidated and need court action.
- **Downstream fight:** More than 100 putative class actions have been filed in more than 30 districts, by buyers seeking a share of refunds that importers received. Named defendants include Costco, Nintendo and Lululemon (about $134.5M refunded). FedEx says it will pass refunds through. Customs law does not require pass-through, so outcomes will turn on contract language and on whether tariffs were invoiced as a separate surcharge. ([CLM](https://www.clm.com/tariff-refunds-and-pass-through-litigation-where-we-are-now-and-what-comes-next/), [Thompson Coburn](https://www.thompsoncoburn.com/insights/consumer-class-actions-targeting-post-tariff-pricing-an-emerging-risk-for-importers-and-retailers/), [Baker Donelson](https://www.bakerdonelson.com/ieepa-tariff-refunds-can-retailers-keep-the-money-without-triggering-downstream-claims), [Foley](https://www.foley.com/insights/publications/2026/06/what-every-multinational-should-know-about-the-emerging-battle-over-who-ultimately-keeps-ieepa-tariffs/))
- **Tariffs did not go away:**
  - A Section 122 surcharge (10%, 150-day statutory cap) ran from 24 Feb to **24 Jul 2026** and expired.
  - The ABA reports it was "largely replaced" by **Section 301 duties of 10–12.5% on 60 economies**.
  - Section 232 sector tariffs are untouched.
  - The **de minimis suspension survives** on a non-IEEPA basis: a CBP rule of 24 Jun 2026, upheld by the CIT in Aug 2026. Statutory repeal under the OBBBA takes effect **1 Jul 2027**.
  - Sources: [ABA](https://www.americanbar.org/groups/public_contract_law/resources/procurement-lawyer/2026-fall/ieepa-tariffs-struck-down-replacement-tariffs-expired/), [Federal Register](https://www.govinfo.gov/content/pkg/FR-2026-06-24/html/2026-12670.htm), [Troutman de minimis](https://www.troutman.com/insights/the-800-free-pass-is-gone-cit-confirms-president-can-eliminate-de-minimis-tariff-exemption/), [Axios](https://www.axios.com/2026/08/13/trump-de-minimis-tariff-court?stream=top)

---

## Idea 12 — Price-realization & margin-leakage tracker for $20–500M B2B distributors (gainshare)

**Direct competitors**

| Name | Target | Price | Funding / notes |
|---|---|---|---|
| Vendavo (vendavo.com) | Large B2B manufacturers/distributors; pricing + CPQ + rebates | Not public (quote per deal) | PE-backed [prior knowledge] |
| Pricefx (pricefx.com/solutions/distribution-industry) | Mid-market to enterprise; pitches cost pass-through, branch consistency and rebate leakage | One guide lists "from $100,000/yr" (unverified) | VC-backed [prior knowledge] |
| Zilliant | Distributors/manufacturers with huge SKU counts; ERP-connected optimization | Not public | — |
| PROS [prior knowledge] | Enterprise | Not public | Public company |
| Valleforge (valleforge.com) | Distributor pricing & margin growth; **gainshare after setup fee is paid back** | Setup fee + gainshare | Closest model analogue |
| Revology Analytics | Channel & margin optimization consulting | Not public; claims 4–6% gross-margin recovery | Consultancy |
| Intuilize, Centerprism, SparxIQ, Distro (distro.app) | Mid-size distributors; leakage/pricing tools and content | Not public | Small vendors |

Source for the table: [Pricefx](https://www.pricefx.com/solutions/distribution-industry), [Vendavo](https://www.vendavo.com/), [Guideflow](https://www.guideflow.com/blog/price-optimization-software), [costloop](https://costloop.app/blog/pricing-management-software/), [Valleforge](https://www.valleforge.com/), [Revology](https://revologyanalytics.com/capabilities/channel-margin-optimization/).

- **Adjacent and well-funded:** AI startups for distributors raised heavily in 2025–26.
  - Canals: $35M Series A, 100+ distributors.
  - Plato: $14.5M seed.
  - WizCommerce: $8M Series A.
  - Modern Industrials: $6M seed (quote matching that applies pricing rules).
  - Splink: $3.5M (purchasing, pricing, orders).
  - Sources: [Distribution Strategy Group, Dec 2026](http://distributionstrategy.com/2026/12/three-ai-startups-raise-44-5-million-for-distributor-quoting-orders-and-payables/), [TNW](https://thenextweb.com/news/plato-closes-14-5m-to-bring-ai-automation-to-wholesale-trade), [Ventureburn](https://ventureburn.com/canals-secures-35m-to-expand-ai-automation/).
- **Indirect competitors / incumbents who could add this:**
  - ERP vendors: Epicor Prophet 21, Infor CSD, NetSuite, Acumatica [prior knowledge].
  - BI consultancies; "Excel + Power BI" is the default.
  - Any of the AI quoting startups above could add leakage reporting.
- **Complaints:** No first-hand review data was reachable. Vendor sources say mid-size distributors "still assemble theirs in BI tools and spreadsheets" because enterprise tools are expensive and heavy to implement ([costloop](https://costloop.app/blog/pricing-management-software/)).
- **Demand signals:**
  - Leakage is commonly put at **2–5% of revenue** for mid-size distributors (vendor sources). Bain is cited for about 6%.
  - NAW-attributed research says overrides cover 20–50% of revenue, at 500–1,000 bps below system price ([Centerprism](https://centerprism.com/feeds/blog/distributor-price-management), [yggra](https://www.yggra.eu/en/insights/margin-leakage)).
  - Gainshare consultancies exist and are paid, so the model is proven.
  - Tariff and supplier cost pass-through lag adds urgency.
- **Underserved segment:** $20–150M distributors on P21/Eclipse/NetSuite who are too small for Pricefx/Zilliant (roughly $100k+/yr). The gap is a fast "leakage audit" product: invoice-level override, rebate and cost-pass-through-lag analysis.
- **Crowding verdict:** **Competitive-but-open** at the low end of the market. The enterprise end is crowded.
- **Replicability:** Analytics on invoice data is easy to copy. The moat comes from ERP connectors, a distributor benchmark dataset, and the trust built through gainshare.
- **Solo-founder differentiation:**
  - Start with a two-week fixed-price "margin leakage audit" ($5–15k) from an ERP export, then convert into a monthly monitor plus gainshare.
  - Specialize in one ERP (e.g. P21) and one vertical (e.g. electrical, industrial MRO).
- **CAC reality:**
  - Outbound to CFOs and VPs of Pricing, plus trade associations (NAW, vertical associations) and ERP VARs/consultants as partners.
  - Google Ads volume for "pricing software for distributors" is low; I found no CPC data.
  - Expect a 2–6 month sales cycle and an audit-led motion.
- **Entry pricing:** $7.5–15k fixed audit, then $1.5–4k/mo monitoring, or 10–20% of verified recovered margin.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 7 | 7 | 6 | 5 | 4 | 7 | 7 | 5 | 7 | **62** | 6 |

- **Kill criteria:**
  - Fewer than 3 of 20 distributor CFO conversations agree to share invoice-level data for a paid audit.
  - The audit finds less than 1% of revenue in recoverable leakage in the first 2 pilots.
  - Gainshare attribution disputes in the pilots.
- **Verdict:** Real, paid problem with a proven gainshare model, but sales-heavy. Viable as a productized audit that converts into SaaS, not as self-serve.

---

## Idea 13 — Tariff surcharge & landed-cost repricing engine for SMB importing distributors

- **Direct competitors:**
  - Distro (distro.app), AI repricing for distributors facing tariff volatility; price not public ([Distro](https://distro.app/blog/margins-don-t-have-to-suffer-how-ai-helps-distributors-beat-tariff-volatility)).
  - Rerivo, a US tariff and landed-cost Excel repricer (250-SKU pack), **$24 one-time**, plus an open-source CLI on GitHub ([rerivo](https://rerivo.com/products/tariff-landed-cost-repricer/), [GitHub](https://github.com/hello532/us-tariff-landed-cost-calculator)).
  - Luminous and other landed-cost allocation tools; price not public ([Parabola guide](https://parabola.io/processes/landed-cost-calculation-software)).
  - Zonos landed cost: $2 plus 10% of duties, taxes and fees per order. This is cross-border checkout, not distributor repricing.
  - ADS Solutions landed-cost tracking for distributors ([ADS](https://www.adssolutions.com/blog/why-distributors-need-landed-cost-tracking-software/)).
  - GingerControl and Gaia Dynamics (tariff audit/compliance).
- **Indirect competitors / incumbents:**
  - ERPs with landed-cost modules: NetSuite, Acumatica, Business Central, Odoo, SAP B1 at $15–75k/yr ([erpresearch](https://www.erpresearch.com/en-us/accounting-software-for-distribution)).
  - Freight forwarders such as Flexport (tariff simulators) [prior knowledge].
  - The pricing vendors in idea 12.
- **Complaints:** Not reachable. The structural gap is that ERP landed cost allocates cost but does not push repriced lists or customer surcharge notices.
- **Demand signals:**
  - Tariffs remain volatile: Section 122 came and went, followed by Section 301 at 10–12.5% on 60 economies, plus Section 232.
  - **A new demand vector:** downstream buyers are suing for refund pass-through, and outcomes hinge on whether tariffs were *separately invoiced* as surcharges ([CLM](https://www.clm.com/tariff-refunds-and-pass-through-litigation-where-we-are-now-and-what-comes-next/), [Braumiller](https://www.braumillerconsulting.com/after-the-mess-ieepa-refunds-and-the-contractual-lessons-for-businesses/)).
  - Distributors now need an auditable **surcharge ledger**: what was charged, on which entries, under which authority, and what was refunded. That is a sharper wedge than generic repricing.
- **Underserved segment:** $5–100M importing distributors on QuickBooks, NetSuite or Acumatica who need (a) SKU-level stacked-duty cost updates, (b) surcharge line-items with authority tags, and (c) a refund/pass-through reconciliation for customers and auditors.
- **Crowding verdict:** **Competitive-but-open**. Many calculators exist, but few systems sit between customs and the price list.
- **Replicability:** High. ERPs and pricing vendors can add this. Value decays if tariffs stabilize.
- **Solo-founder differentiation:** "Tariff surcharge ledger + repricer" built on broker entry data (ACE ES-003 / 7501 exports), linked to SKUs, producing customer notices and an audit trail.
- **CAC reality:**
  - Google Ads and SEO on news-driven queries spike with each tariff action (cheap, episodic).
  - Partner with customs brokers and fractional CFOs.
  - LinkedIn content to distributor owners.
- **Entry pricing:** $199–799/mo by SKU count; $1–3k onboarding for the ERP mapping.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 6 | 6 | 8 | 5 | 7 | 5 | 3 | 8 | **59** | 5 |

- **Kill criteria:**
  - Tariff regime stabilizes, so SMBs reprice once a year in Excel.
  - Fewer than 5 paying pilots after 60 days.
  - Brokers won't share entry data.
- **Verdict:** Fast to build but a feature, not a company. Pivot toward the surcharge/refund pass-through ledger angle, which has fresh legal urgency.

---

## Idea 14 — Duty drawback / tariff-refund recovery finder for SMB importers (contingency, licensed broker partner)

- **Direct competitors, IEEPA refund recovery:** This category is **exploding with contingency shops**. All of the following were found in a single search ([search results](https://tariffreliefpartners.com/)):
  - Tariff Relief Partners
  - Tariff Recovery Group (tariffrecoverygroup.com)
  - Tariff Bureau ("no recovery, no fee")
  - Tariff Recovery Team
  - United Tariff Recovery
  - TariffApprove
  - Trump Tariff Relief
  - Sagemont (healthcare vertical)
  - Capital Gurus IEEPA
  - Credible Law
  - Leyton, the contingency tax-credit firm, which has a Phase 3 offer ([Leyton](https://leyton.com/us/ieepa-customs-tariff-refund/ieepa-tariff-refunds-phase-3/))
  - Trade law firms: Troutman, Great Lakes Customs Law, Coppersmith, ALS, Melchionna, Stinson.
  - Fees reportedly run **15–35%** (third-party estimate; most firms don't publish).
- **Direct competitors, drawback:**
  - Descartes (used by brokers).
  - MIC-CUST, e2open, eCustoms, Oracle GTM.
  - Flexport (tech-driven drawback) ([FreightWaves](https://www.freightwaves.com/news/flexport-unveils-tech-driven-duty-drawback-strategy-for-bigger-refunds)).
  - GingerControl (algorithmic matching plus a licensed-broker hybrid — almost exactly this idea).
  - Gaia Dynamics.
  - Enterprise drawback software reportedly costs $25–150k+/yr ([wisp](https://wisp.blog/blog/best-duty-drawback-software-maximize-claims), [GingerControl](https://gingercontrol.com/blog/tariff-audit-software-vs-duty-drawback)).
- **Indirect competitors / incumbents:** Every customs broker (CAPE filing is a natural broker add-on), Big 4, freight forwarders, and R&D-credit contingency firms (Leyton-style).
- **Complaints:** Not reachable. Structural issues:
  - Refunds go only to the IOR. Non-IOR buyers (DDP purchases) can't claim directly ([Sagemont](https://sagemontservices.com/healthcare-tariff-recovery)).
  - Phase 3 needs litigation.
  - CBP rejects refunds until ACH enrollment is done.
- **Demand signals:**
  - Huge but **front-loaded**. Phases 1–2 are largely self-serve through ACE/CAPE or the importer's broker, which reduces the need for a finder.
  - What remains is about $11.4B in finally liquidated entries that need CIT suits (lawyer-only work), a possible deadline around Feb 2027, and ongoing drawback (about $15B "unclaimed annually" is a vendor claim, unverified).
- **Underserved segments:**
  - (a) SMB IORs who haven't enrolled in ACH or filed CAPE declarations.
  - (b) Non-IOR / DDP buyers who paid tariff surcharges and may have *contract* claims against suppliers. This is legal work, but data reconstruction is a software task.
  - (c) Drawback for SMBs exporting or destroying imported goods, a structurally ongoing need since tariffs persist under Sections 301 and 232.
- **Crowding verdict:** **Overcrowded** for IEEPA refunds. **Competitive-but-open** for SMB drawback.
- **Replicability:** Very high. Brokers own the data and the relationship.
- **Solo-founder differentiation:** Minimal for IEEPA. Two constraints apply:
  - Non-lawyers cannot represent at the CIT.
  - Fee-splitting with law firms is restricted (ABA Model Rule 5.4 [prior knowledge]).
  - The only legitimate role is a lead-gen/data-prep layer paid a flat fee.
- **CAC reality:**
  - Google Ads on "tariff refund" is saturated by the ~10+ firms above; CPC data not found, but expect high CPCs.
  - Partnerships with brokers are the only scalable channel, and brokers are competitors.
- **Entry pricing:** 15–25% contingency (market), or $500–2,500 flat "refund-readiness report" built from the ACE ES-003 report.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 8 | 6 | 2 | 6 | 4 | 5 | 4 | 2 | 7 | **52** | 6 |

- **Kill criteria:**
  - Can't sign a licensed broker/attorney partner in 2 weeks.
  - Appellate ruling makes finally liquidated refunds automatic (no finder needed).
  - It's past the 1581(i) window.
  - CPC above $30 with under 2% lead-to-sign.
- **Verdict:** The time-limited opportunity is real but already swarmed, mostly lawyer-gated, and one-time revenue. Skip IEEPA recovery. SMB drawback is a slower, durable niche, best done as a broker-partner software play.

---

## Idea 15 — Multi-PSP / marketplace payout reconciliation for SMB e-commerce & cross-border sellers

- **Direct competitors:**

| Name | Reported price |
|---|---|
| A2X | Multi-channel from $89/mo; PayPal from $29/mo |
| Link My Books | About $20–21/mo entry, up to $176/mo for 20k orders |
| Synder | $48–65/mo entry; charges per transaction |
| Webgility | $69–599/mo |
| Taxomate | — |
| Acodei | — |
| Newer entrants: reconciler.co, finlens, syncmycart, ledgerbrief, eightx | — |

  Most of the newer entrants publish competitor-comparison SEO pages, which is itself a crowding signal. Sources: [eightx](https://eightx.co/blog/compare/how-much-does-a2x-cost), [reconciler](https://reconciler.co/blog/ecommerce-accounting-software-pricing), [syncmycart](https://syncmycart.com/blog/best-ecommerce-quickbooks-integrations-2026), [ledgerbrief](https://www.ledgerbrief.co/alternatives/link-my-books).
- **Indirect competitors / incumbents:**
  - The free Intuit Amazon connector.
  - Xero/QBO native bank feeds.
  - Shopify, Stripe and PayPal reporting.
  - Payability, Payoneer, Airwallex dashboards [prior knowledge].
  - Ecommerce bookkeeping firms.
- **Complaints:**
  - Synder users report clearing accounts that won't zero out across multiple marketplaces ([syncmycart](https://syncmycart.com/blog/best-ecommerce-quickbooks-integrations-2026)).
  - A2X's own support admits Shopify Installments data mismatches after a 2024 API change ([A2X support](https://support.a2xaccounting.com/en/articles/8897665-shopify-installment-payouts-in-january-2024)).
  - Multi-currency PayPal pain ([QuickBooks community](https://quickbooks.intuit.com/community/banking-27/reconciling-multi-currency-paypal-transactions-shopify-store-owner-297607)).
  - TikTok Shop payouts not matching ([Link My Books blog](https://linkmybooks.com/blog/tiktok-shop-payout-doesnt-match-xero-a2x-switch)).
  - Reddit was not reachable.
- **Demand signals:** Many vendors with paying users; this is a proven category.
- **Underserved segments:** TikTok Shop, Temu/Shein seller programs, and non-US cross-border sellers using local PSPs (e.g. LatAm and SEA wallets). This is a narrow, long-tail niche.
- **Crowding verdict:** **Overcrowded**.
- **Replicability:** Trivial for A2X, Link My Books and Synder to add channels.
- **Solo-founder differentiation:** Only a niche channel or geography, or a bookkeeper-firm console.
- **CAC reality:**
  - SEO is saturated by competitor comparison pages.
  - The app-marketplace listings (Xero/QBO/Shopify) are the main channel, and incumbents have the reviews.
- **Entry pricing:** $19–79/mo; very price-compressed.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 6 | 6 | 2 | 6 | 4 | 8 | 4 | 3 | 7 | **52** | 7 |

- **Kill criteria:**
  - No channel or region where A2X/LMB/Synder lack coverage *and* more than 2,000 sellers have the pain.
- **Verdict:** Proven demand, but a red ocean with commodity pricing. Avoid unless a specific uncovered PSP/marketplace niche is validated.

---

## Idea 16 — Payee verification & vendor bank-detail-change fraud defense (SMB AP, title/escrow, credit unions)

- **Direct competitors:**
  - **Enterprise / mid-market AP:**
    - Trustpair: enterprise/mid-market, quote only ([Trustpair](https://trustpair.com/blog/best-bank-account-verification-software/)).
    - Eftsure: vendor portal plus bank ownership verification and OFAC screening.
    - Trustmi ([Trustmi](https://trustmi.ai/resource/best-b2b-fraud-detection-tools-software/)).
    - Relish: claims to be a Nacha Preferred Partner ([Relish](https://relishiq.com/blog/supplier-bank-account-verification-tools/)).
    - MonitorPay ([MonitorPay](https://monitorpay.ai/top-bank-account-verification-providers-in-2026-9-vendors-compared/)).
    - Scry AI.
  - **Title/escrow:**
    - CertifID: pricing "Custom". Up to $2M insurance per wire; claims 1.48M wires verified ([CertifID](https://www.certifid.com/roles/title-agent)).
    - Closinglock, FundingShield, Qualia Shield [prior knowledge].
  - **Bank-side rails:** Early Warning's account-owner authentication, Plaid Identity Match, Nacha Phixius [prior knowledge].
- **Indirect competitors / incumbents:**
  - AP automation tools with vendor-change controls: Stampli, Bill.com, Tipalti, Ramp, Medius, Paymode [prior knowledge for most].
  - Banks: Positive Pay.
  - Email security vendors (Mimecast, Abnormal).
- **Complaints:** Not reachable. A structural gap is that SMB tools lock vendor records but rarely independently verify the account owner. Enterprise tools are quote-only and priced for large AP teams.
- **Demand signals:**
  - FBI IC3 2025: **BEC losses about $3.05B across 24,768 incidents, average about $123k per case**, mostly via wires ([SecurityWeek](https://securityweek.com/fbi-cybercrime-losses-neared-21-billion-in-2025), [ABA Banking Journal](https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/)).
  - Real-estate fraud: $275M ([HousingWire](https://www.housingwire.com/articles/fbi-cybercrime-losses-real-estate-fraud-hits-275m/)).
  - CertifID reports 60% of title pros see rising attempts.
  - Nacha's risk-based fraud-monitoring rule (verified on [nacha.org](https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-1)) creates a compliance hook for SMB originators:
    - **Phase 1, 20 Mar 2026:** all ODFIs, plus non-consumer originators, TPSPs and TPSs with 6M+ ACH originations in 2023.
    - **Phase 2, 19 Jun 2026:** *all other non-consumer originators*, TPSPs, TPSs and RDFIs.
    - These businesses must now have "risk-based processes and procedures reasonably intended to identify ACH Entries initiated due to fraud".
- **Underserved segment:**
  - SMB and lower-mid-market AP ($5–100M revenue) and their **outsourced bookkeeping/fractional-CFO firms**.
  - The offer: a "verify before you pay" check on every bank-change request and each payment run, priced per verification, embedded in the firm's workflow.
  - Title/escrow is well served by CertifID.
  - Credit unions buy through core/fintech vendors, which means long cycles.
- **Crowding verdict:** **Competitive-but-open** in SMB/bookkeeper-channel AP. Crowded in title/escrow.
- **Replicability:** AP platforms (Bill, Ramp) can add this cheaply.
- **Solo-founder differentiation:**
  - Wrap existing rails (Plaid, account validation APIs) with a callback-verification workflow and an audit log.
  - Sell to bookkeeping firms as a multi-client console.
  - Data/API costs and liability are real; you need insurance or a careful disclaimer.
- **CAC reality:**
  - Fear-driven SEO ("vendor changed bank details email").
  - Partnerships with bookkeeping firms, cyber-insurance brokers and MSPs.
  - Outbound after BEC news.
  - No CPC data found.
- **Entry pricing:** $99–499/mo per entity, or $3–10 per verification; bookkeeper bundles $299+/mo.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 7 | 7 | 5 | 5 | 4 | 8 | 7 | 5 | 6 | **63** | 5 |

- **Kill criteria:**
  - Account-ownership data APIs cost more than $2 per check, or need bank partnerships a solo founder can't get.
  - Fewer than 5 bookkeeping firms pilot in 45 days.
  - Bill.com/QBO ship native verification.
- **Verdict:** Severe, insurable pain with a compliance tailwind. Most promising of the payments ideas if sold through bookkeeping firms rather than direct to title or credit unions.

---

## Idea 17 — 13-week cash-flow & lender pack, white-labelled for turnaround advisors

- **Direct competitors:**
  - Float: 13-week rolling, Xero/QBO; price reported anywhere from $25 to $215/mo.
  - Cash Flow Frog: accountant multi-client plan.
  - Agicap: quote.
  - Dryrun: enterprise, quote.
  - Fathom: reporting suite.
  - Sources: [Float](https://floatapp.com/blog/compare-cash-flow-forecasting-tools), [Capterra](https://www.capterra.com/p/226486/Float-Cash-Flow/pricing/), [Cash Flow Frog](https://cashflowfrog.com/compare/).
  - Newer 13-week-specific sites: use13weeks.com, finlens, Transformance, Decipher ([13WEEKS](https://www.use13weeks.com/), [finlens](https://www.finlens.app/guides/13-week-cash-flow-forecast)).
  - **No dedicated white-label restructuring/lender-reporting platform surfaced** in search.
- **Indirect competitors / incumbents:**
  - Excel templates, the dominant tool.
  - Custom model builders: $3k–15k+ per restructuring engagement ([CFO-fractional](https://www.cfo-fractional.com/13-week-cash-flow-template)).
  - Big restructuring firms' in-house models.
  - Kyriba (enterprise treasury) [prior knowledge].
- **Complaints:** Not reachable directly. Implied pain:
  - The weekly roll-forward and variance reporting is manual.
  - Forbearance agreements and DIP orders *require* weekly budget-vs-actual reporting ([Decipher](https://decipherhq.com/blog/13-week-cash-flow-forecast), [kayone](https://kayoneconsulting.com/13-week-cash-flow/)).
- **Demand signals:**
  - Contractual requirement in distressed credits.
  - Advisors pay $3–15k for custom models.
  - Elevated distress from tariffs and rates in 2026 (macro; not quantified here).
- **Underserved segment:** Small and independent turnaround advisors, fractional CFOs in distress work, and ABL/credit-fund portfolio managers who need standardized weekly variance packs.
- **Crowding verdict:** **Underserved** in the niche, but the niche is small.
- **Replicability:** Float or Fathom could add a "lender pack" template. They probably won't prioritize the court/lender formatting nuances.
- **Solo-founder differentiation:**
  - QBO/Xero plus bank-feed actuals, auto roll-forward, and variance commentary drafted by AI.
  - Lender/court-ready PDF in the advisor's branding.
  - Covenant tracking.
- **CAC reality:**
  - Tight community: TMA chapters, ABL/secured-lender associations, restructuring LinkedIn.
  - Partner-led; low paid-ads relevance.
  - Each advisor brings many client entities.
- **Entry pricing:** $300–1,000/mo per advisor firm plus $100–250 per active engagement per month.
- **$1M ARR ceiling risk:** About 400 firms at $2.5k/yr isn't enough. It needs lenders/credit funds or fractional-CFO firms as the second segment.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 6 | 4 | 7 | 8 | 6 | 8 | 6 | 4 | 8 | **64** | 5 |

- **Kill criteria:**
  - Fewer than 5 of 20 advisors say they'd switch from Excel.
  - Advisors insist on custom models per engagement.
  - No lender-side buyer emerges by month 3.
- **Verdict:** Clear white space and a fast MVP, but a niche ceiling. Good as a wedge into ABL/private-credit monitoring.

---

## Idea 18 — Fixed-fee / subscription pricing engine for accounting, MSP and agency firms (from timesheet history)

- **Direct competitors:**
  - **Accounting:**
    - Ignition (proposals/pricing; its survey found 80% of firms plan price rises in 2026) ([Accounting Today](https://www.accountingtoday.com/news/accounting-and-tax-firms-plan-to-raise-fees-in-2026)).
    - GoProposal (Sage-owned) [prior knowledge].
    - Uku (getuku.com).
    - Karbon/Financial Cents profitability reports [prior knowledge].
  - **MSP:**
    - MSPCFO: agreement/engineer/client profitability, **from $175 per 3 users per month** ([SourceForge](https://sourceforge.net/software/product/MSPCFO/)).
    - Acronis PSA predictive profitability report.
    - Syncro, Kaseya, SuperOps, ConnectWise/BrightGauge reporting.
  - **Agencies:** Productive.io, Scoro, Accelo, Harvest/Forecast [prior knowledge].
- **Indirect competitors / incumbents:** PSA and practice-management suites, which hold the timesheet data and could add a "suggested fixed fee" feature cheaply.
- **Complaints:** Not reachable. Vendor guidance says fixed fees are "a guess" without time-against-fee visibility ([Bright](https://brightsg.com/resources/value-based-pricing-accounting-practices-2026)).
- **Demand signals:**
  - 80% of firms are raising prices.
  - The shift to fixed fees is broad. Typical compliance/bookkeeping fixed fees are $300–3,000/mo ([Debits](https://www.debits.com/how-to-price-bookkeeping-services-2026/)).
- **Underserved segment:** 5–50-person accounting/bookkeeping firms using Karbon/Xero Practice Manager. They need a scope-creep and under-priced-client report plus repricing letters, as distinct from proposal tools, which price new clients.
- **Crowding verdict:** **Competitive-but-open**. Proposal tools are crowded; repricing from historical timesheets is thinner.
- **Replicability:** High. Ignition and Karbon can add this.
- **Solo-founder differentiation:** An AI "repricing audit" that ingests timesheets and invoices, flags unprofitable clients, and drafts engagement-letter repricing. Firm-level benchmarks come later.
- **CAC reality:**
  - Accounting-firm communities (pricing coaches, Facebook/LinkedIn groups), app marketplaces (Xero, Karbon), and podcasts.
  - MSP communities (r/msp, peer groups) are another route.
  - Low CAC is plausible via content.
- **Entry pricing:** $99–399/mo per firm, or a $500–1,500 one-off repricing audit.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 6 | 5 | 7 | 6 | 8 | 6 | 3 | 8 | **60** | 5 |

- **Kill criteria:**
  - Firms' timesheet data is too sparse (many fixed-fee firms stopped tracking time).
  - Under 10% trial-to-paid.
  - Ignition ships a similar feature.
- **Verdict:** A credible small SaaS with good community channels, but feature-like and with thin defensibility. Pick one vertical (accounting firms) only.

---

## Idea 19 — Tax audit-readiness & IDR evidence packs for mid-market multinationals

- **Direct competitors:**
  - RSM ResolutionSight (AI controversy management) ([RSM](https://www.rsmus.com/services/business-tax/tax-controversy)).
  - PwC's audit-management tool ([PwC](https://www.pwc.com/gx/en/services/tax/tax-controversy-dispute-resolution.html)).
  - Caseware IDEA (analytics).
  - Thomson Reuters ONESOURCE and Bloomberg Tax workflow [prior knowledge].
  - Transfer-pricing documentation vendors [prior knowledge].
- **Indirect competitors / incumbents:** Big 4 and RSM/Grant Thornton controversy practices (bundled with services), and GRC/document tools (Workiva, SharePoint).
- **Complaints:** None found. Search returned only low-quality listicles.
- **Demand signals:**
  - IDRs are iterative and deadline-driven ([PKF O'Connor Davies](https://www.pkfod.com/insights/what-you-should-know-when-your-corporation-faces-an-irs-audit/)).
  - Accounting firms building platforms signals they monetize this, mostly as services.
- **Underserved segment:** Mid-market multinational tax teams of 2–10 people without a Big 4 controversy budget.
- **Crowding verdict:** **Unclear-demand** for standalone software. Buyers prefer advisor-bundled solutions.
- **Replicability:** High by advisory firms, which own the relationship.
- **Solo-founder differentiation:** Low. It requires tax-domain credibility the founder lacks; trust and security reviews are long.
- **CAC reality:** Enterprise outbound with long cycles (6–12 months), SOC 2 expected. Partnering with mid-tier CPA firms is possible but slow.
- **Entry pricing:** $15–50k/yr per entity group. Hard to validate.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 7 | 4 | 6 | 4 | 2 | 7 | 5 | 5 | 5 | **51** | 4 |

- **Kill criteria:**
  - Fewer than 3 tax directors take a discovery call in 30 days of outbound.
  - SOC 2 is demanded before pilot.
- **Verdict:** Poor founder-market fit and enterprise sales. Pass.

---

## Idea 20 — PE value-creation-plan execution tracker for lower-mid-market operating partners

- **Direct competitors:**
  - Maestro: thesis-to-exit value creation ([Maestro](https://www.go-maestro.com/valuecreationsolutions/)).
  - Planr: monitoring plus 100-day plans ([Planr](https://planr.com/)).
  - Conductor by Sensei Labs ([Conductor](https://www.getconductor.com/solutions/pe-value-creation)).
  - ValoremIQ: built for operating partners, with EBITDA-impact tracking ([ValoremIQ](https://valoremiq.co/)).
  - Iris Finance ([Iris](https://www.irisfinance.co/industries/private-equity)).
  - PlanMagnet (concept).
  - None publish prices.
- **Indirect competitors / incumbents:**
  - 73 Strings: about $65M raised, including a $55M Series B in Feb 2025 led by Goldman Sachs Alternatives ([Nasdaq](https://www.nasdaq.com/press-release/73-strings-secures-55m-series-b-led-growth-equity-goldman-sachs-alternatives-2025-02)).
  - Chronograph, iLEVEL (S&P), Cobalt (FactSet) [prior knowledge].
  - Asana/Monday/Smartsheet plus Excel, the real incumbent.
- **Complaints:** Not reachable.
- **Demand signals:**
  - Multiple vendors exist, and funds pay for monitoring.
  - Lower-mid-market funds often have only 1–3 operating partners, which makes for small seat counts.
- **Underserved segment:** Funds under $1B AUM with 5–15 portfolio companies. Arguably served by the newer entrants (ValoremIQ, Planr) already.
- **Crowding verdict:** **Competitive** and moving toward crowded.
- **Replicability:** High. Portfolio-monitoring vendors add initiative tracking easily.
- **Solo-founder differentiation:** Weak, unless it is bundled with idea 21 as the tracking layer for AI initiatives.
- **CAC reality:**
  - Small, relationship-driven buyer universe: operating partner networks and events such as the PE operating partner forums.
  - Outbound on LinkedIn works but volume is limited.
- **Entry pricing:** $1–3k/mo per fund.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 6 | 4 | 3 | 7 | 4 | 8 | 5 | 3 | 7 | **52** | 6 |

- **Kill criteria:**
  - Operating partners say "we use Smartsheet/Excel and it's fine" in more than 70% of 15 calls.
- **Verdict:** Pass as a standalone product. At most, a module within idea 21.

---

## Idea 21 — Productized 30-day AI deployment sprint across a PE fund's portfolio

- **Direct competitors:**
  - **Ode**, Anthropic's JV with Blackstone and Hellman & Friedman, seeded with $1.5B ([Axios](https://www.axios.com/2026/05/05/openai-anthropic-private-equity)).
  - An OpenAI venture seeded with $4B, with about 20 investors including Bain Capital and TPG.
  - Fractional AI (reportedly absorbed into the Anthropic JV; single source, unverified) ([fixedlabs list](https://www.fixedlabs.ai/blog/best-ai-consultants-private-equity)).
  - BaseForge (middle-market PE) ([BaseForge](https://www.baseforge.co/blog/ai-implementation-partners-for-private-equity-portfolios-9-firms-compared-(2026))).
  - Fixed Labs (Atlanta).
  - Ideas2it ([Ideas2it](https://www.ideas2it.com/blogs/ai-transformation-partners-private-equity)).
  - WorkWise Solutions.
  - None publish prices.
- **Indirect competitors / incumbents:**
  - McKinsey/Bain/BCG, Accenture.
  - PE funds hiring in-house AI leads and placing AI experts in portfolio companies ([PYMNTS](https://www.pymnts.com/news/artificial-intelligence/2026/private-equity-groups-begin-placing-ai-experts-in-portfolio-companies/)).
- **Complaints:**
  - Not reachable on forums.
  - Labor groups criticize PE AI deals ([PESP](https://pestakeholder.org/news/private-equity-industry-teams-up-with-ai-companies-to-fast-forward-deployment-of-ai-at-portfolio-companies-putting-millions-of-jobs-at-risk/)).
- **Demand signals:** The strongest of the group. Billions are being committed by mega-funds, and PE firms are actively mandating AI at portfolio companies. The large ventures target mega-fund portfolios, which leaves the lower-mid-market less served.
- **Underserved segment:** Lower-mid-market funds ($200M–$2B AUM) with $10–150M portfolio companies in e-commerce, distribution and services, where the founder's e-commerce/marketing background is directly relevant. Examples: customer-service, marketing-ops and quoting automation.
- **Crowding verdict:** **Competitive-but-open**. The top end is captured by Ode/OpenAI/the big consultancies; the low end is fragmented boutiques.
- **Replicability:** High (services). Differentiation comes from vertical playbooks, documented EBITDA impact, and speed.
- **Solo-founder differentiation:**
  - A fixed-scope, fixed-price sprint: diagnostic in week 1, 2–3 shipped automations in weeks 2–4, and an EBITDA case.
  - Reusable agents for e-commerce/distribution ops.
  - The idea-20 tracker as the reporting layer.
- **CAC reality:**
  - One fund relationship gives access to 5–15 portfolio companies; that is the best leverage in this group.
  - Channels: operating-partner networks, LinkedIn thought leadership, and warm intros.
  - A solo founder caps out at roughly 1–2 concurrent sprints and must hire to scale.
- **Entry pricing:** $25–75k per portfolio-company sprint; $5–15k/mo run-and-improve retainer.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 8 | 7 | 4 | 9 | 5 | 5 | 9 | 3 | 9 | **66** | 6 |

- **Kill criteria:**
  - No fund signs a paid pilot in 60 days.
  - The first two sprints fail to show measurable EBITDA or time savings.
  - Delivery can't be templated below about 60 founder-hours per sprint.
- **Verdict:** The fastest route to $1M revenue (about 20–30 sprints) with strong timing. It is services, not SaaS: plan to productize the repeatable agents.

---

## Idea 65 — Customs/HS-code classification copilot for small customs brokers & e-commerce exporters

- **Direct competitors:**

| Name | Price | Funding / notes |
|---|---|---|
| Gaia Dynamics | Reported $99–1,399+/mo (per a competitor) | $7M seed, Corazon Capital ([pulse2](https://pulse2.com/gaia-dynamics-raises-7-million-seed-round-led-by-corazon-capital)) |
| Amari AI | — | $4.5M; First Round, Pear; serves brokers ([TechCrunch](https://techcrunch.com/2026/02/19/this-former-big-tech-engineers-are-using-ai-to-navigate-trumps-trade-chaos/)) |
| Caspian | — | $5.4M seed, Primary ([pulse2](https://pulse2.com/caspian-5-4-million-seed-funding-raised-for-ai-based-customs-compliance/?noamp=mobile)) |
| BITE Data | — | $3M |
| Digicust | — | €2.3M |
| Nabu | — | €3M |
| CustomsLogIQ | $495/mo | — |
| TariffClassify | $25–250/mo (broker tier) | — |
| HS Code Finder | $19/mo | — |
| GingerControl | $150/mo for 300 credits | — |
| TariffLens | — | — |
| Apify actor | — | — |
| Avalara | Quote | — |
| Descartes | About $10k/mo reported | — |
| Zonos, 3CE [prior knowledge] | — | — |

  Pricing sources: [TariffLens](https://www.tarifflens.ai/blog/best-ai-hts-classification-tools-2026), [GingerControl](https://gingercontrol.com/blog/best-automated-hts-classification-tools), [CustomsLogIQ](https://customslogiq.ai/), [TariffClassify](https://tariffclassify.ai/), [HS Code Finder](https://hscodefinder.ai/).
- **Indirect competitors / incumbents:**
  - Broker ABI software (Descartes, CargoWise).
  - Freight forwarders.
  - Shopify/Zonos/Global-e checkout classification.
  - Raw LLMs.
- **Complaints:** Not reachable. Competitor pages note opaque 10-digit US accuracy and credit pricing that scales with SKU count.
- **Demand signals:**
  - The de minimis suspension is upheld and indefinite. Statutory repeal arrives 1 Jul 2027.
  - Section 301/232 stacking.
  - VC money is flowing in, which validates demand and also signals crowding.
- **Underserved segment:** Possibly non-US-to-US small e-commerce exporters in a specific vertical (e.g. apparel/textiles with complex chapter 61/62 rules) or a specific language market. This is thin.
- **Crowding verdict:** **Overcrowded**. More than 15 tools, with price points down to $19/mo.
- **Replicability:** Trivial. It is LLM plus HTS data.
- **Solo-founder differentiation:** Near none, beyond binding-ruling (CROSS) citation and audit-defensible rationale, which others already claim.
- **CAC reality:** SEO is contested by many AI-generated comparison sites. Brokers are being courted by funded startups.
- **Entry pricing:** $25–300/mo; commoditizing.
- **Scores:**

| Severity | WTP | Market | Comp. opp | MVP | Acquisition | Margins | Timing | Defensibility | Capital | **Total** | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 5 | 6 | 2 | 8 | 4 | 7 | 6 | 2 | 8 | **55** | 7 |

- **Kill criteria:** Already arguably met: no defensible wedge versus more than 6 funded startups and cheap LLM tools.
- **Verdict:** Easy to build and impossible to stand out. Pass.

---

## Ranked summary

| Rank | # | Idea | Total /100 | Crowding | One-line verdict |
|---|---|---|---|---|---|
| 1 | 21 | PE portfolio 30-day AI sprint | 66 | Competitive-but-open | Fastest to revenue, strong timing; services-heavy, so productize. |
| 2 | 17 | 13-week cash/lender pack for turnaround advisors | 64 | Underserved (small niche) | White space, fast MVP; needs a lender/credit-fund second segment to reach $1M. |
| 3 | 16 | Payee/bank-change verification (SMB AP via bookkeepers) | 63 | Competitive-but-open | Severe pain plus Nacha tailwind; avoid title/escrow (CertifID) and credit unions. |
| 4 | 12 | Distributor margin-leakage audit → monitor (gainshare) | 62 | Competitive-but-open (low end) | Proven gainshare economics; sales-heavy, so lead with paid audits. |
| 5 | 18 | Fixed-fee repricing engine (accounting firms) | 60 | Competitive-but-open | Good community channels; feature risk from Ignition/Karbon. |
| 6 | 13 | Tariff surcharge/landed-cost repricer | 59 | Competitive-but-open | Pivot to the "tariff surcharge & refund pass-through ledger". |
| 7 | 65 | HS classification copilot | 55 | Overcrowded | Funded startups plus $19/mo tools; pass. |
| 8 | 14 | Tariff refund / drawback finder | 52 | Overcrowded (IEEPA) | Swarmed, lawyer-gated, window closing; SMB drawback only as a slow niche. |
| 8 | 15 | Payout reconciliation | 52 | Overcrowded | Red ocean (A2X, Link My Books, Synder, Webgility). |
| 8 | 20 | PE VCP tracker | 52 | Competitive → crowded | Fold into idea 21 as a module. |
| 11 | 19 | Tax IDR evidence packs | 51 | Unclear-demand | Enterprise sales, wrong founder fit; pass. |

## Biggest surprises

1. **The IEEPA refund is mostly done and self-serve.** CAPE has accepted about $134.7B and sent about $122B to Treasury by mid-September 2026, and a swarm of 10+ contingency shops appeared within months. Refund claims even trade at about 60¢ on the dollar.
   - The leftover finally-liquidated tranche (about $11.4B) needs CIT litigation, possibly before about Feb 2027, which is lawyer territory.
   - One possible solo-founder niche: the 20k refunds ($1.3B) held for missing bank details, plus SMB importers who never filed. This is small and one-off.
2. **The more interesting tariff opportunity is downstream.** More than 100 class actions argue over who keeps refunds, and the outcome hinges on whether surcharges were separately invoiced. That makes a "tariff surcharge ledger" for distributors more urgent than generic repricing.
3. **Tariffs persisted despite the ruling.** Section 122 ran Feb–Jul 2026, Section 301 at 10–12.5% on 60 economies followed, Section 232 continues, and the de minimis suspension was upheld with statutory repeal in Jul 2027. Tariff tooling demand continues, but so does crowding.
4. **AI-for-distributors is a hot VC category.** Canals, Plato, WizCommerce, Modern Industrials and Splink raised more than $60M combined in 2025–26. An incumbent wave is forming around idea 12.
5. **Frontier labs entered PE AI deployment directly** (Ode with $1.5B; the OpenAI venture with $4B). That validates idea 21 and pushes boutiques toward the lower-mid-market.
6. **HS classification commoditized fastest:** at least 6 funded startups, and tools as cheap as $19/mo.
