# Group 4: Competitive & Demand Research, Commerce / Real Estate / Property / Finance Verticals

Research date: 2026-12-02. Analyst stance: skeptical and evidence-first.
Founder profile assumed: solo; experienced in e-commerce, digital marketing and AI-assisted software development; MVP in 7–30 days for under $10k; needs a credible path to $1M+ ARR.

## Method and evidence limits (read first)

- I used all 25 web searches allowed. WebFetch could **not** reach `apps.shopify.com`, `old.reddit.com` or several vendor sites from this session (DNS/network block). So:
  - Shopify App Store listings were **later fetched with curl (2026-12-02)** for 11 apps (marked **[F]**); see the addendum below. Review *text* was not read. Reddit still blocks automated access.
  - Reddit complaint threads were **not** read. The "customer complaints" sections rely on search-snippet evidence such as vendor comparison pages, law-firm alerts and trade press, and are explicitly thin. **Before committing to any idea, a manual Reddit and App Store review pass is still required.**
- Tags used below:
  - **[S]**: verified in this session's search results (URL given).
  - **[BK]**: from background knowledge (pre-mid-2026), not re-verified here. Treat these as leads to check, not facts.
  - Where pricing was not found, it says "not public / not found".
- Some figures come from vendor-authored roundups, for example Billy writing about COI tools or LateShipment writing about parcel audit. These are flagged where used.

## Addendum: Shopify App Store and vendor pages fetched via curl [F]

GEO / AI-visibility apps (idea 31):

| App | Status | Rating (reviews) | Launched | Pricing |
|---|---|---|---|---|
| Semly (Droplo) | **Delisted:** "not currently available on the Shopify App Store" | n/a | n/a | n/a |
| GEOKit | **Delisted** | n/a | n/a | n/a |
| SeenByAI | **Delisted** | n/a | n/a | n/a |
| GEO Booster | **Delisted** | n/a | n/a | n/a |
| Visibly AI | Live | 5.0 (3) | 24 Jun 2026 | Free; $79/mo; $199/mo |
| StoreRank AI | Live | 5.0 (34) | 21 Aug 2025 | $29/mo; $79/mo |
| LinkGPT | Live | 4.8 (26) | 1 Jan 2026 | $47/mo |
| Vizby | Live | 5.0 (31) | 23 Oct 2025 | $249/mo; $599/mo |
| ShopRank AI | Live | 4.7 (43) | 4 Dec 2025 | Free; $9.99/mo per 100 products |
| AIVisible | Live | 5.0 (5) | 23 Sep 2025 | $14/mo; $64/mo plus usage |

**Read:** 4 of 10 sampled GEO apps have already been **pulled from the store**, and no live app has more than 43 reviews. Pricing has fallen as low as $9.99–14/mo. This is classic gold-rush churn: low barrier, low merchant traction. It reinforces the "Overcrowded" verdict and points to weak SMB willingness to pay.

Other listings:
- **EU Green Claims & EmpCo Check** (Appsentials; idea 33): Free (25 products); Basic $19.99/mo (500 products, AI rewording, audit PDF); Pro $49.99/mo (unlimited). It scans 9 languages. Its "Substantiation manager" is listed as *coming soon*. **Rating 5.0 from 1 review.** The core SMB feature set already exists at $20–50/mo, which caps entry pricing for #33.
- **Billy** (idea 63): pricing page says **"Plans start at $500 a year … priced per vendor contract, per year"**, free for subcontractors. It offers self-service and managed tiers ("same onboarding, training and check-ins"). So the market leader has a low-entry, per-contract model **and** a managed option, which narrows the "done-for-you" gap for #63.
- **Avalara MyLodgeTax** pricing page did not show STR-specific prices in the fetched text, so MyLodgeTax prices remain as cited from search.

## Regulatory status checks (verified)

| Item | Status as of Dec 2026 | Source |
|---|---|---|
| FTC "Click-to-Cancel" (Negative Option) Rule | **Vacated** by 8th Cir. on 8 Jul 2025. FTC issued an **ANPRM on 11 Mar 2026** (comments due 13 Apr 2026), so a re-do is years away. Enforcement continues under ROSCA/Section 5: Chegg settlement; **Hims & Hers sued 29 Jul 2026**; NextMed complaint. Civil penalties up to ~$53k per violation. | [Gibson Dunn](https://gibsondunn.com/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues/), [Jones Day May 2026](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses), [Alston Aug 2026](https://www.alston.com/en/insights/publications/2026/08/ftc-lawsuit-hims-hers-rosca), [Goodwin](https://www.goodwinlaw.com/en/insights/publications/2026/02/alerts-practices-ba-ftcs-click-to-cancel-rule-gets-new-life) |
| State auto-renewal laws | About **30 states** have ARL/negative-option laws. **California AB 2863** has been effective since 1 Jul 2025: express affirmative consent, annual reminders, 15–45 day pre-renewal notice for terms of a year or more, "one save" rule, click-to-cancel parity. Enforcement is led by the CA Automatic Renewal Task Force (DAs). | [Cooley](https://www.cooley.com/news/insight/2025/2025-06-04-california-automatic-renewal-law-amendments-take-effect-on-july-1-2025), [Venable](https://www.venable.com/insights/publications/2024/09/california-amends-autorenewal-law-with-stricter), [Crowell](https://www.crowell.com/en/insights/client-alerts/clicking-all-the-right-boxes-ftc-moves-to-revive-click-to-cancel-rule-following-eighth-circuit-vacatur) |
| EU Green Claims Directive (GCD) | **Effectively dead.** The Commission's 2027 Work Programme (4 Nov 2026) lists it for **withdrawal**. It stays formally pending until the procedure completes. | [Loyens & Loeff](https://www.loyensloeff.com/insights/news--events/news/esg-update-green-claims-directive-set-to-be-withdrawn-but-anti-greenwashing-rules-remain/), [Lewis Silkin Nov 2026](https://www.lewissilkin.com/insights/2026/11/07/the-green-claims-directive-is-dead-but-what-will-be-the-net-effect-of-zero-toler-102o8n1), [CMS](https://cms.law/en/bel/legal-updates/the-eu-green-claims-directive-where-are-we-now-and-what-s-next) |
| EU Empowering Consumers for the Green Transition (ECGT/EmpCo, Dir. 2024/825) | **Applies from 27 Sep 2026**, via amendments to the UCPD. Bans generic claims ("eco", "green", "climate neutral" via offsets) unless they are substantiated by recognised excellent performance, and bans uncertified sustainability labels. Enforcement is national. | Same sources |
| UK DMCC Act (CMA direct consumer fining) | Live since Apr 2025. First fines: Euro Car Parks £473k (procedural, Feb 2026); **AA £4.2m** (drip pricing, Apr 2026); StubHub £889k (Jun 2026). **No greenwashing fine under DMCC found** in my search. | [DLA Piper](https://www.dlapiper.com/insights/publications/2026/04/the-aa-agrees-a-fine-in-the-first-cma-consumer-protection-enforcement-under-the-dmcca), [Mayer Brown Aug 2026](https://www.mayerbrown.com/de/insights/publications/2026/08/were-just-getting-started-the-cmas-new-consumer-enforcement-powers-in-action), [Macfarlanes](https://www.macfarlanes.com/insights/102o47w/taking-stock-of-the-first-18-months-of-the-cmas-new-direct-consumer-enforcement/) |
| EU STR Regulation 2024/1028 | **Applies from 20 May 2026.** It is a data-sharing and registration-number framework, **not** an EU-wide licence. Host obligations only bite where a Member State or locality runs a registration scheme. Platforms must display and verify numbers and remove non-compliant listings. **One source (Minut) says Spain's Supreme Court annulled the national NRUA registry in May 2026; this is single-source and unverified.** | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1028/oj), [EU Tourism Platform](https://transition-pathways.europa.eu/tourism/articles/why-do-short-term-rental-hosts-now-need-registration-number), [Airbnb help](https://www.airbnb.com/help/article/4252), [Minut](https://www.minut.com/blog/eu-short-term-rental-regulations), [Chekin](https://chekin.com/en/blog/regulation-eu-2024-1028/amp/) |
| UPS/FedEx money-back guarantees | FedEx MBG **suspended from 1 Dec 2025 "until further notice"**. UPS guarantee is active only for select air/express services. **No ground guarantee from either carrier.** | [FreightWaves](https://www.freightwaves.com/news/fedex-suspends-money-back-guarantees-on-u-s-holiday-air-deliveries), [FreightWaves UPS](https://www.freightwaves.com/news/ups-partially-reinstates-money-back-delivery-guarantee-with-a-twist), [Fulfill](https://www.fulfill.com/blog-posts/ups-fedex-late-delivery-refunds) |

---

## Idea 31: Agent-ready catalog + AI-assistant visibility (GEO) for Shopify/DTC merchants

**Direct competitors**

Shopify apps were found via search listings [S]. App-store pages could not be fetched, so ratings and reviews are unverified. Pricing across the category runs from free to roughly $29–$200/mo per search summary.

| Name | URL | Target | Price | Notes |
|---|---|---|---|---|
| Semly: AI Visibility & GEO | apps.shopify.com/semly | Shopify SMB | not verified | Structures the catalog for AI chatbots |
| AIVisible | apps.shopify.com/aivisible-ai-geo-aeo | Shopify SMB | not verified | GEO/AEO |
| Visibly AI | apps.shopify.com/visibly-ai | Shopify SMB | not verified | Scheduled prompt runs, 0–100 visibility score, competitor comparison |
| GEOKit | apps.shopify.com/geo-kit-app | Shopify SMB | tiered | Audit, JSON-LD, IndexNow |
| LinkGPT, StoreRank, RushGPT, ShopRank AI, GEO Booster, SeenByAI, Vizby, Yumnaz | apps.shopify.com/… | Shopify SMB | $9.99–599/mo [F] | At least 12 near-identical apps; Semly, GEOKit, SeenByAI and GEO Booster are **already delisted** [F]; max 43 reviews among live apps [F] |
| Pattern GEO Scorecard for Shopify | pattern.com | Mid-market brands | not public | Large e-commerce agency/marketplace player |
| Profound | tryprofound.com | Enterprise brands | not public | **$96M Series C (Feb 2026) and $180M Series D (Sep 2026) at $1.8B**; ~$335M raised in total [S: [Fortune](https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible/), [CMSWire](https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/)] |
| Peec AI | peec.ai | SMB to mid-market and agencies | not verified | ~$20M Series A; **>$10M ARR (May 2026)**; **added "AI Shopping Analytics" (Jun 2026)** to track ChatGPT product recommendations [S: [Sacra](https://sacra.com/research/peec-vs-profound/), [ValueAddVC](https://valueaddvc.com/blog/ai-search-optimization-startups-2026-geo-aeo-funding-investors)] |
| Scrunch AI | scrunch.com | Enterprise | n/a | **Acquired by Sitecore, Jun 2026** (~$225M reported) [S] |

**Indirect competitors / incumbents**
- **Shopify itself.** It offers Agentic Storefronts, which give out-of-the-box distribution to ChatGPT, Copilot, Google AI Mode and Gemini. It also offers Shopify Catalog / Global Catalog and the UCP protocol co-developed with Google. In March 2026 Shopify moved from in-ChatGPT checkout to discovery-in-ChatGPT with checkout on the merchant store [S: [Shopify news](https://www.shopify.com/news/ai-commerce-at-scale), [DC360](https://www.digitalcommerce360.com/2026/03/17/shopify-integration-with-chatgpt-changes/)]. **This makes the "agent-ready catalog" half largely native.**
- Others: OpenAI ACP / Instant Checkout via Stripe and PayPal [S]; SEO suites such as Semrush and Ahrefs (both ship AI-visibility trackers [BK]); feed tools such as Feedonomics, DataFeedWatch and Channable [BK]; review and schema apps such as Judge.me, Yotpo and JSON-LD for SEO [BK].

**Customer complaints**
- Not directly verified (App Store and Reddit were blocked).
- The search summary notes that **most listings have very few reviews**. That signals many thin, new apps with low traction, which is a weak-demand and low-trust category signal.
- The skeptic case is that visibility scores built on sampled prompts are noisy and hard to tie to revenue. This is my inference and has not been verified here.

**Demand signals and evidence of payment**
- Shopify reports AI-driven traffic to Shopify stores up 8x and AI-driven orders up 15x since Jan 2025 (first-party claim) [S].
- Peec AI passing $10M ARR and Profound's $1.8B valuation prove that brands pay for AI-visibility tracking, but mostly at mid-market and enterprise level.
- Small Shopify merchants' willingness to pay is unproven.

**Underserved segments**
- Mid-size DTC brands ($2–50M GMV) that want **action, not dashboards**: fixing product attributes, variant data, reviews and policies so Shopify Catalog and agents parse them correctly, then measuring the effect on AI-referred orders.
- Agencies that need white-label reporting.

**Crowding verdict:** **Overcrowded.** The tracking layer is VC-saturated and the catalog layer is being absorbed natively by Shopify.

**Replicability and differentiation**
- Incumbents can replicate it very easily: Shopify, Semrush and Peec are already doing so.
- A solo founder could differentiate through an outcome-tied service-plus-software offer: an "AI shelf audit" plus done-for-you fixes for a vertical (e.g., supplements or apparel) with attribution to AI-referred orders. That is closer to an agency than SaaS.

**CAC reality**
- Shopify App Store organic: crowded, and ranking is hard against 12+ lookalikes.
- Content/SEO about GEO is itself hyper-competitive. Founder-led LinkedIn/X and agency partnerships are probably best.
- No CPC data gathered.

**Entry pricing:** live competitor apps charge $9.99–249/mo [F], so an app is a race to the bottom; $500–2,000/mo for a managed service to mid-size DTC brands.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 4 |
| Market size/growth | 8 |
| Competitive opportunity | 2 |
| MVP speed/feasibility | 9 |
| Acquisition feasibility | 6 |
| Margins/recurring | 8 |
| Timing | 8 |
| Defensibility | 2 |
| Capital efficiency | 8 |
| **Total** | **61/100** |
| Confidence | 7 |

**Kill criteria**
- Shopify's native Agentic Storefronts / Catalog closes the catalog-readiness gap.
- Fewer than 10 of 50 DTC brands contacted will pay $300+/mo after seeing a free audit.
- No measurable lift in AI-referred orders within 60 days for pilot customers.

**Verdict:** Hot market, wrong layer for a solo founder. It is only viable as a vertical, outcome-based service wedge, not as yet another GEO Shopify app.

---

## Idea 32: Multi-state auto-renewal / subscription compliance kit for Shopify/Stripe merchants

**Direct competitors (dedicated ARL compliance SaaS for SMB merchants)**
- **I found no dedicated product in my searches.** That is either white space or a sign of no demand.
- Adjacent options:

| Name | URL | Target | Price | Notes |
|---|---|---|---|---|
| Recharge | rechargepayments.com | Shopify subscriptions | public tiers [BK] | Owns the cancel flow; could add compliance features [BK] |
| Skio, Loop Subscriptions, Stay AI, Smartrr, Shopify Subscriptions (native) | — | Shopify subscription brands | various [BK] | Same position: they control the checkout consent and cancel UX [BK] |
| Chargebee, Recurly, Stripe Billing | — | SaaS/B2C | public [BK] | Billing platforms; can automate reminder notices [BK] |
| Law-firm compliance audits / templates (Venable, Kelley Drye, Frankfurt Kurnit, etc.) | — | Mid/large brands | hourly | The real incumbent for brands that care [S, law-firm alerts above] |
| Termly / iubenda / TermsFeed-style policy generators | — | SMB | ~$10–30/mo [BK] | Could add ARL disclosure templates [BK] |

**Indirect / incumbents who could add this:** Recharge, Skio and Shopify could ship it trivially, since they render the consent checkbox, reminder emails and cancellation flow. Stripe could too.

**Customer complaints**
- Not directly sampled.
- Evidence of pain is regulatory rather than user-voiced: CART enforcement in California; FTC ROSCA actions against Chegg and Hims & Hers over buried cancellation and enrollment disclosures [S].

**Demand signals and evidence of payment**
- Brands pay law firms after receiving demand letters or class-action threats; CA ARL class actions are common [BK].
- No evidence that SMB merchants proactively pay for an ARL SaaS.
- The FTC's ANPRM restart (Mar 2026) keeps the topic alive, but there is **no federal deadline** to sell against.

**Underserved segment:** $1–20M subscription DTC brands (supplements, coffee, pet, beauty) selling into CA, NY, CO, MN, VA and similar. A "compliance scan" checks:
- checkout consent language
- reminder cadence for annual plans
- price-change notices
- cancel-flow parity
- record retention

Output would be a remediation pack plus monitoring.

**Crowding verdict:** **Unclear-demand.** The space is open, but compliance for SMBs is a "vitamin until sued" purchase.

**Replicability and differentiation**
- Subscription apps can absorb it as a feature at high replicability.
- A solo founder could differentiate with a cross-platform rules engine (~30 state laws, mapped and monitored) plus evidence logs (consent screenshots, email proofs). Those logs are useful in litigation defence.

**CAC reality**
- Partner channel (subscription-app agencies, e-commerce lawyers) is the best route.
- Ads keyed to "auto renewal law" would hit a tiny, law-firm-dominated SERP.
- No CPC data gathered.

**Entry pricing:** $49–199/mo or $1–3k one-off audit. Reaching $1M ARR at about $100/mo needs roughly 830 paying brands, which is hard in a niche of tens of thousands of subscription merchants.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 4 |
| Market size/growth | 4 |
| Competitive opportunity | 6 |
| MVP speed/feasibility | 7 |
| Acquisition feasibility | 4 |
| Margins/recurring | 7 |
| Timing | 5 |
| Defensibility | 4 |
| Capital efficiency | 8 |
| **Total** | **55/100** |
| Confidence | 5 |

**Kill criteria**
- Fewer than 5 of 30 subscription brands or agencies pre-pay for an audit.
- Recharge, Skio or Shopify ship a "compliance mode".
- Legal-advice / UPL concerns force the product into a pure-template business.

**Verdict:** Real legal risk but weak pull and no deadline. Better as a lead-magnet audit for an e-commerce compliance agency than as a standalone SaaS.

---

## Idea 33: Green-claims substantiation checker for EU/UK consumer brands

**Direct competitors**

| Name | URL | Target | Price | Notes |
|---|---|---|---|---|
| Deloitte Green Claims Navigator | deloitte.com/ch | Enterprise | not public | AI scan of web, reports and packaging [S] |
| Clifford Chance "AI Greenwashing Scanner" | cliffordchance.com | Law-firm clients | not public | RED/YELLOW/GREEN claim classification; briefings dated Jul/Sep 2026 [S] |
| Bird & Bird Green Claims AI Scanner | twobirds.com | Law-firm clients | not public | [S] |
| EcoAppraise (Carbon Blue Solutions) | g2.com/products/ecoappraise | Brands | not public | EU/UK/US standards [S] |
| UnitMode | unitmode.com | Brands/agencies (Ireland) | not public | SaaS for compliant green advertising [S: [Irish Times](https://www.irishtimes.com/business/2024/12/12/irish-company-leveraging-ai-to-help-brands-communicate-climate-actions-responsibly-and-avoid-claims-of-greenwashing/)] |
| GreenClaims Scanner | producthunt.com | SMB | free plus paid monitoring/API | ClimateBERT, banned-terms list [S] |
| "EU Green Claims & EmpCo Check" (Appsentials) | apps.shopify.com/eu-green-claims-greenwashing | Shopify merchants | Free / $19.99 / $49.99 per month [F] | 9 languages, audit PDF; 5.0 rating from 1 review [F] |
| Lodestone Green Claims (WP plugin), greenwashing-checker.com | — | SMB | free/low | Indie builds [S] |

**Indirect / incumbents**
- Law firms, which are now productising scanners.
- Big 4.
- Certification bodies and LCA/PCF tools: Carbon Trust, Sphera, CarbonFact, Vaayu, Sustained [BK].
- Ad-review compliance tools such as Hive and Checkmate [BK].

**Customer complaints**
- Not sampled.
- One structural issue: free scanners are word-list based and cannot judge substantiation. Indie vendors admit "the human expert still needs to make the final call" [S].

**Demand signals**
- ECGT has been live since 27 Sep 2026 and national UCPD enforcement is rising [S].
- Big law and Big 4 building tools indicates enterprise demand.
- **Negative signals:**
  - The GCD withdrawal removes the pre-approval/verification regime that would have forced SMBs to buy substantiation tooling.
  - No CMA greenwashing fine under DMCC was found.

**Underserved segment:** EU/UK SME consumer brands (fashion, beauty, home, food) on Shopify that need:
- a claims inventory across PDPs, ads and packaging
- swaps to compliant wording
- a substantiation evidence file (certifications, LCA references) per claim

**Crowding verdict:** **Competitive-but-open** at SME level. The top end is covered by law firms and Big 4; the bottom is free scanners.

**Replicability and differentiation**
- High replicability for scanning; anyone with an LLM can build it.
- Differentiation would come from a per-claim evidence vault mapped to ECGT's "recognised excellent environmental performance" and certification-scheme rules, plus monitoring of new copy, plus a lawyer-partner sign-off option.

**CAC reality**
- Shopify App Store (EU merchants), sustainability-agency partnerships, LinkedIn content.
- EU SMB compliance buying is slow and fragmented across languages.

**Entry pricing:** €49–199/mo SaaS; €1–3k one-off "claims audit". At €100/mo, $1M ARR needs about 800 brands.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 4 |
| Market size/growth | 5 |
| Competitive opportunity | 5 |
| MVP speed/feasibility | 8 |
| Acquisition feasibility | 4 |
| Margins/recurring | 7 |
| Timing | 6 |
| Defensibility | 3 |
| Capital efficiency | 8 |
| **Total** | **56/100** |
| Confidence | 6 |

**Kill criteria**
- Fewer than 10 paying EU brands in 60 days.
- National regulators show little SME enforcement through 2027.
- Shopify or the big SEO/copy tools add a "claims check".

**Verdict:** Timing was the thesis, and it half-collapsed with the GCD withdrawal. ECGT alone supports a modest audit-led niche, not a $1M ARR rocket.

---

## Idea 34: Churn and price-increase simulator for regional ISPs / fiber overbuilders

**Direct competitors**

| Name | URL | Target | Price | Notes |
|---|---|---|---|---|
| Sonar Retain (Sonar Software + QueSee) | sonar.software/retain | US regional ISPs on Sonar billing | not public | AI analysis of support calls for churn signals; launched Sep 2025 [S] |
| Preseem | preseem.com | WISPs/fiber ISPs | not public | Network-QoE-based churn risk [S] |
| Digitata | digitata.com/ftth.html | Fiber operators | not public | Churn prediction **plus dynamic pricing per segment**, the closest to "price-increase simulation" [S] |
| Pecan AI | pecan.ai | Mid-market incl. fiber | not public | Clearwave Fiber case study [S] |
| Plume Harvest/Predict | plume.com | ISPs using Plume Wi-Fi | not public | [S] |
| Calix Engagement Cloud / Calix analytics | calix.com | Calix-equipped ISPs | bundled | [BK] |
| Evergent | evergent.com | Large operators | not public | Claims 94% churn prediction accuracy (vendor claim) [S] |

**Indirect / incumbents:** billing/OSS vendors (Sonar, Azotel, Powercode, Splynx, Visp [BK]), Calix, and generic BI consultants.

**Customer complaints:** none sampled. A Sonar blog says price is the #1 reason broadband customers switch [S].

**Demand signals**
- Vendors are actively launching churn products for small ISPs (Sonar Retain, Preseem), which shows budget exists.
- **No evidence found** that ISPs buy a standalone *price-increase simulator*. That is usually a one-off consulting question.

**Underserved segment:** fiber overbuilders with 5k–100k subscribers facing BEAD-era competition and needing to model rate increases. Price simulation itself is rare among small-ISP vendors; Digitata is the closest.

**Crowding verdict:** **Unclear-demand.** Churn tooling is competitive; price simulation is uncrowded but may be a once-a-year decision.

**Replicability:** high for billing vendors with the data (Sonar, Calix). Solo-founder differentiation would be a "pricing desk" service: elasticity analysis from billing exports, plus test design, plus communication templates.

**CAC reality:** a small universe (low thousands of US ISPs [BK]) reachable via WISPA, Fiber Broadband Association and NTCA events and via billing-vendor marketplaces. Outbound is feasible; sales cycles are moderate. The founder has no telecom network.

**Entry pricing:** $5–15k per pricing project; or $500–2,000/mo analytics.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 5 |
| Market size/growth | 4 |
| Competitive opportunity | 6 |
| MVP speed/feasibility | 5 |
| Acquisition feasibility | 4 |
| Margins/recurring | 6 |
| Timing | 6 |
| Defensibility | 5 |
| Capital efficiency | 7 |
| **Total** | **54/100** |
| Confidence | 4 |

**Kill criteria**
- Fewer than 3 ISPs share billing data for a pilot.
- Buyers treat it as a one-time project.
- Sonar or Calix bundle price simulation.

**Verdict:** Interesting niche, poor founder fit, and probably project-shaped rather than recurring.

---

## Idea 53: DDQ/RFP and client-reporting desk for boutique asset managers

**Direct competitors**

| Name | URL | Target | Price | Funding/size |
|---|---|---|---|---|
| Loopio | loopio.com | Mid/enterprise RFP teams | not public (sales-led) | Established [S]; funding not verified |
| Responsive (ex-RFPIO) | responsive.io | Enterprise | not public | [S] |
| Arphie | arphie.ai | Includes IR teams at VC/PE/asset managers | not public | Pushed DDQ messaging Feb 2026 [S] |
| Inventive AI | inventive.ai | RFP/DDQ/security questionnaires | not public | [S] |
| Ontra (DDQ product) | ontra.ai/products/ddq-software | Private markets firms | not public | Large legal-tech player [S] |
| Zeidler Group (ZDD, Autofill 2.0) | zeidlergroup.com | Fund managers | not public | [S] |
| BlueFlame AI | blueflame.ai | Alternative investment managers | not public | [S] |
| Assette | assette.com | Asset managers (client reporting + RFP/DDQ) | not public | [S] |
| Norm Ai | norm.ai | Financial services compliance | not public | DDQ/RFP product Jan 2026 [S] |
| Intralinks / DFIN-type platforms | intralinks.com | Fund managers | not public | AI DDQ content [S] |

**Indirect / incumbents:** fund administrators, investor-portal vendors (Juniper Square, Allvue, Carta [BK]), and Microsoft Copilot / ChatGPT Enterprise with a SharePoint answer library.

**Customer complaints:** not sampled. Vendor content describes a pain of "weeks to hours" for DDQs (Intralinks) [S]. Loopio's own survey says 79% of teams already use AI in RFP workflows [S], so this is no longer novel.

**Demand signals:** strong. At least 10 vendors launched or expanded AI DDQ products between Jan and Sep 2026, and buyers clearly pay because the tools are sales-led and enterprise-priced.

**Underserved segment:**
- Emerging and boutique managers (<$2B AUM, 2–10 people in IR/ops) who will not buy Loopio or Ontra seats.
- A **done-for-you desk** (AI plus a human reviewer) that keeps the answer library current and returns completed DDQs, ILPA templates and quarterly letters on SLA.

**Crowding verdict:** **Overcrowded** for software; **competitive-but-open** for a managed-service desk aimed at boutiques.

**Replicability:** very high. Differentiation could come from a service SLA, compliance-reviewed answer provenance, and a per-questionnaire price.

**CAC reality:** outbound to emerging-manager lists, plus fund admin, placement-agent and compliance-consultant partnerships. Finance buyers demand SOC 2 and data-handling assurances. The founder lacks domain credibility.

**Entry pricing:** $1–3k per DDQ, or a $1.5–5k/mo retainer. About 30–50 retainers gives roughly $1M ARR, which is plausible but service-heavy.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 7 |
| Willingness to pay | 7 |
| Market size/growth | 5 |
| Competitive opportunity | 3 |
| MVP speed/feasibility | 7 |
| Acquisition feasibility | 4 |
| Margins/recurring | 6 |
| Timing | 5 |
| Defensibility | 3 |
| Capital efficiency | 7 |
| **Total** | **54/100** |
| Confidence | 6 |

**Kill criteria**
- Fewer than 3 boutiques sign paid pilots after 40 conversations.
- Security reviews block onboarding.
- Ontra or Arphie launch an SMB tier.

**Verdict:** Proven willingness to pay but a saturated software market. Only a service-led boutique desk works, and the founder lacks a finance network.

---

## Idea 56: Lender early-warning monitor for private credit / regional banks

**Direct competitors**

| Name | URL | Target | Price | Notes |
|---|---|---|---|---|
| CovenantIQ | linkedin.com/company/covenantiq | Banks and private credit (middle-market cash-flow loans) | not public | Madrona-portfolio jobs page [S] |
| Carta Loan Operations (covenant monitoring) | carta.com | Private credit funds | not public | Covenant monitoring launched Sep 2026 [S] |
| Moody's (automated covenant management, CreditLens) | moodys.com | Banks | not public | [S] |
| Hebbia | hebbia.com | Credit funds | not public | Covenant-tracking content [S] |
| Cardo AI, Finley, Ontra | — | Private credit / agent banks | not public | Named by Hebbia [S] |
| 73 Strings, Chronograph | — | Private markets portfolio monitoring | not public | [BK; not verified here] |
| nCino, Abrigo, Baker Hill (spreading/monitoring) | — | Community and regional banks | not public | [BK] |

**Indirect / incumbents:** loan-admin providers (Alter Domus, Citco [BK]), fund admins, and core banking vendors.

**Customer complaints:** not sampled. Carta's launch copy states that manual covenant monitoring leads to "undetected breaches and uncollected fees" [S].

**Demand signals:** strong macro tailwind.
- BIS (Mar/Jul 2026) flags private-credit software-loan exposure; >$500B to SaaS companies, about 19% of direct loans [S].
- CAIA reports covenant defaults at 3.2% (Sep 2025) and argues par marks hide deterioration [S].
- Funded vendors and incumbents are launching products.

**Underserved segment:** small private-credit funds ($100M–$1B) and community banks with commercial books that are spreading Excel packs by hand.

**Crowding verdict:** **Competitive-but-open.** Demand is real, but buyers are slow and security-heavy.

**Replicability:** high for Carta and Moody's. A solo founder could differentiate with the AI-extraction accuracy of messy borrower packs, offered as an outsourced "monitoring analyst" service.

**CAC reality:** enterprise sales with 6–12 month cycles; SOC 2, vendor-risk reviews and bank regulators (third-party risk guidance [BK]). This is poor for a solo founder on <$10k.

**Entry pricing:** $2–10k/mo per fund; per-borrower pricing ($50–200 per borrower per month) [BK estimate].

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 8 |
| Willingness to pay | 8 |
| Market size/growth | 7 |
| Competitive opportunity | 4 |
| MVP speed/feasibility | 4 |
| Acquisition feasibility | 2 |
| Margins/recurring | 8 |
| Timing | 8 |
| Defensibility | 6 |
| Capital efficiency | 4 |
| **Total** | **59/100** |
| Confidence | 5 |

**Kill criteria**
- No design partner willing to share borrower packs within 45 days.
- Security questionnaires require SOC 2 before a pilot.
- Extraction accuracy is below 95% on real packs.

**Verdict:** The best market of the group but the worst founder fit. A venture-scale idea for a credit-domain team, not a $10k solo MVP.

---

## Idea 57: Commercial lease abstraction pipeline for property managers / CRE lenders

**Direct competitors**

| Name | URL | Target | Price |
|---|---|---|---|
| LeaseScale | capterra.com/p/10047639/LeaseScale | SMB | **$59/mo for 3 abstracts** (~$20 each) [S] |
| DealLink AI | capterra.com/p/10053627/DealLink-AI | Brokers/SMB | **$300/yr office licence plus per-document fees** [S] |
| Lextract | — | SMB | **~$12–15 per lease** (secondary source) [S] |
| LeasePilot | leasepilot.co | Landlords | **$250/lease, $100/amendment** (broader platform) [S] |
| Kira (Litera) | — | Law / enterprise | **~$2,500/mo** reported [S] |
| Prophia, Leasecake, Docsumo, Trullion, Visual Lease, LeaseQuery | — | Mid-market/enterprise | not public [BK] |
| Unframe, other AI services | unframe.ai | Enterprise | not public [S] |

**Indirect / incumbents**
- VTS, Yardi, MRI and AppFolio could add it, and several already have AI abstraction [BK].
- Outsourced abstraction BPOs (India/Philippines) [BK].
- **Generic LLMs:** ChatGPT and Claude with a template do a passable abstract for free.

**Customer complaints:** not sampled. Secondary sources warn that per-lease sticker prices understate real cost by 30%+ once human QA is added [S], so accuracy and QA are the pain.

**Demand signals:** the manual baseline is $225–1,200 per lease [S]. Buyers clearly pay, but prices are collapsing toward $10–30 per lease [S].

**Underserved segment:**
- CRE *lenders and debt funds*, which need loan-relevant fields (co-tenancy, SNDA, termination options, ROFR) and a rent-roll reconciliation.
- Small property managers onboarding a new portfolio (bursty demand).

**Crowding verdict:** **Overcrowded,** with fast price compression.

**Replicability:** trivial. The only moat is accuracy guarantees, human-verified QA and integrations (Yardi/MRI export).

**CAC reality:** CRE is relationship-driven. SEO on "lease abstraction" is contested by many vendor blogs [S]. Demand is project-based (acquisitions, refinancings), so it is not naturally recurring.

**Entry pricing:** $15–40 per lease self-serve; $75–150 per lease with human-verified QA.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 5 |
| Market size/growth | 5 |
| Competitive opportunity | 2 |
| MVP speed/feasibility | 8 |
| Acquisition feasibility | 4 |
| Margins/recurring | 4 |
| Timing | 4 |
| Defensibility | 2 |
| Capital efficiency | 8 |
| **Total** | **48/100** |
| Confidence | 7 |

**Kill criteria:** cannot beat $20 per lease at 98%+ field accuracy, or fewer than 3 repeat customers in 90 days.

**Verdict:** Commodity. LLMs collapsed the price, so avoid unless it is bundled into a lender-specific monitoring workflow (see #56).

---

## Idea 60: Short-term-rental permit, registration and occupancy-tax compliance for hosts/PMs

**Direct competitors**

| Name | URL | Target | Price |
|---|---|---|---|
| Avalara MyLodgeTax | avalara.com/mylodgetax | Hosts and PMs (US lodging tax) | **$15/return for 6+ properties** (Avalara page); a 2026 review cites **$27/mo per property + $299 setup** [S: [Avalara](https://www.avalara.com/mylodgetax/en/solutions/property-manager.html), [strspecialist](https://strspecialist.com/reviews/avalara-mylodgetax-tax-compliance-review)] |
| PermitAndGo | capterra.com/p/10042767/PermitAndGo | Hosts with 1–10 properties | **$19/mo per property**: permit verification, nightly status monitoring, alerts [S] |
| TIDY | tidy.com | Hosts | Positions against Avalara; estimates Avalara at $400–700/yr [S] |
| Granicus Host Compliance | granicus.com/product/host-compliance | **Governments** (enforcement side) | not public [S] |
| Deckard / Rentalscape, other gov-side vendors | — | Governments | not public [BK] |
| Chekin, Partee, other EU guest-registration tools | chekin.com | EU hosts/PMs | public tiers [BK]; Chekin publishes 2024/1028 content [S] |
| Minut | minut.com | Hosts/PMs (noise/occupancy) | public [BK]; publishes EU STR regulation guides [S] |

**Indirect / incumbents**
- PMS and channel managers (Guesty, Hostaway, Hospitable, Lodgify [BK]) could add registration-number fields and a permit tracker.
- Airbnb already handles tax collection and remittance in many jurisdictions and displays registration fields [S, Airbnb help].
- Local consultants and accountants.

**Customer complaints:** not sampled. Pricing confusion around Avalara is evident: three irreconcilable published figures [S].

**Demand signals**
- EU 2024/1028 has applied since 20 May 2026, and platforms must now verify numbers and delist [S].
- US city rules (NYC LL18, etc. [BK]) and government-side enforcement vendors (Granicus) push hosts toward compliance.
- Hosts already pay $19–27/mo per property for related tools [S].

**Underserved segments**
- (a) **EU multi-country property managers** (20–500 units) juggling different national/regional registration schemes, occupancy-night caps (e.g., Paris/Amsterdam [BK]) and tourist-tax filings.
- (b) US PMs spanning many cities who need permit renewals plus tax filings in one place.

**Crowding verdict:** **Competitive-but-open.** US tax filing is incumbent-held (Avalara); the EU registration/permit layer is fragmented and new.

**Replicability:** moderate. PMS vendors could add fields, but the jurisdiction rules database plus renewal and filing workflows are a real data moat that is tedious to maintain.

**CAC reality:** PMS marketplace integrations (Guesty/Hostaway app stores), STR Facebook groups and podcasts, SEO on city-specific "STR permit [city]" queries. Long-tail SEO is well suited to a marketer founder. No CPC data gathered.

**Entry pricing:** $10–25 per unit per month for PMs; $15–30 per filing.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 7 |
| Willingness to pay | 5 |
| Market size/growth | 6 |
| Competitive opportunity | 5 |
| MVP speed/feasibility | 6 |
| Acquisition feasibility | 6 |
| Margins/recurring | 7 |
| Timing | 7 |
| Defensibility | 5 |
| Capital efficiency | 7 |
| **Total** | **61/100** |
| Confidence | 5 |

**Kill criteria**
- Rules data for the first 3 target jurisdictions takes more than 30 days to build or changes monthly.
- A major PMS ships native registration tracking.
- Fewer than 5 PMs sign up at $10+ per unit.
- Spain-type registry reversals make rules too unstable.

**Verdict:** One of the better fits. Start with a single geography (one EU country or a cluster of US cities) and integrate with one PMS; SEO-led.

---

## Idea 61: Utility-bill audit and tariff optimisation for multi-site SMBs (contingency)

**Direct competitors**

| Name | URL | Target | Price |
|---|---|---|---|
| Cost Analysts | costanalysts.com | Mid-market/multi-site | Contingency, "no savings no fee"; rate not public [S] |
| ENGIE Impact (bill audit services) | engieimpact.com | Enterprise | not public [S] |
| EnergyCAP (bill auditing software) | energycap.com | Mid/enterprise, public sector | not public [S] |
| Arcadia (formerly Urjanet) data plus bill management, EnergyPrint | — | Enterprise/mid-market | not public [S names; BK] |
| BidEnergy, Utility InSite | capterra.com | Mid-market | Capterra listings [S] |
| FirstService Energy (NY condos/co-ops) | fsresidential.com | Residential buildings | not public [S] |
| Local independent "utility recovery" firms (e.g., TRI/ST Network presentation to Warren County, NY) | — | Municipal/SMB | contingency [S] |

**Indirect / incumbents:** energy brokers (who earn commission from suppliers [BK]), facility-management platforms, and accounts-payable automation (Bill.com, Ramp) that could flag anomalies.

**Customer complaints:** not sampled. Vendor sources say audits recover up to 36 months of errors [S]. Trade press (Food Industry Executive) writes about utilities overbilling food companies [S].

**Demand signals and evidence of payment**
- A long-established contingency industry exists, which proves buyers pay when it costs them nothing up front.
- Typical contingency percentages are **not public** in my results.
- Software Advice puts utility billing software at $71–225/mo [S], but that category is not the same thing.

**Underserved segment:** 5–100 location SMB chains (restaurants, gyms, c-stores, clinics, self-storage). They are too small for ENGIE/EnergyCAP and are served ad hoc by local auditors. AI bill parsing plus tariff-rule checks make a long-tail service economical.

**Crowding verdict:** **Competitive-but-open.** The market is fragmented and old-school, with no dominant SMB software player found.

**Replicability:** low interest from incumbents in the SMB tail. The key difficulty is tariff databases per utility (thousands of US utilities) and the regulatory refund-claim process.

**CAC reality:** outbound to multi-location operators and franchisees, partnerships with franchise associations and accountants. A contingency offer ("free audit") converts well in outbound [BK industry norm]. Revenue is lumpy at first, recurring through ongoing monitoring fees or savings share.

**Entry pricing:** 25–50% of recovered refunds (industry-typical range [BK], not verified here) plus $20–50 per site per month monitoring.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 6 |
| Willingness to pay | 7 |
| Market size/growth | 6 |
| Competitive opportunity | 6 |
| MVP speed/feasibility | 7 |
| Acquisition feasibility | 5 |
| Margins/recurring | 5 |
| Timing | 5 |
| Defensibility | 4 |
| Capital efficiency | 8 |
| **Total** | **59/100** |
| Confidence | 4 |

**Kill criteria**
- Audits of 10 pilot chains find recoverable errors below 2% of spend.
- Refund claims take more than 6 months to pay out (cash-flow death).
- Tariff modelling per utility takes days rather than hours.

**Verdict:** An unsexy, proven-payment model with an underserved SMB tail. Validate the error rate on real bills before building anything.

---

## Idea 62: Parcel/freight invoice audit and carrier refund recovery for SMB e-commerce shippers

**Direct competitors**

| Name | URL | Target | Price |
|---|---|---|---|
| Refund Retriever | refundretriever.com | SMB–mid shippers | Contingency tiers ~50/45/40% by spend band (page ambiguous) [S] |
| LateShipment OneAudit | lateshipment.com | SMB–enterprise | **35% of recovered credits** (25% in bundle) [S] |
| Shipware | shipware.com | Mid/enterprise; contract negotiation | not public [S] |
| 71lbs | 71lbs.com | SMB | not verified [BK] |
| Sifted, Reveel, dash.fi, ParcelPath, Intelligent Audit, Transimpact | — | SMB to enterprise | various [S names in roundups; BK] |
| Shipping platforms (EasyPost, Sendcloud, ShipStation) with built-in audit features | — | SMB | bundled [S roundups] |

**Indirect / incumbents:** 3PLs, shipping software and carriers' own claim portals.

**Customer complaints:** FreightWaves, "Where's my parcel refund? Don't hold your breath" [S].

**Demand signals (negative)**
- FedEx money-back guarantees have been suspended since 1 Dec 2025; UPS guarantees are partial and air-only; **neither covers ground** [S].
- A dash.fi analysis finds only ~3.5% of volume is in guaranteed services and total savings are 1.8–3.5% of spend [S].
- Sendcloud cites 1–5% [S].
- Only vendor marketing claims 6–20% [S].

**Underserved segment:** arguably none. A remaining niche is contract/rate negotiation and DIM/surcharge error recovery for $1–10M shippers, but Shipware, Reveel and Sifted cover it.

**Crowding verdict:** **Overcrowded** and the refund pool is **shrinking**.

**Replicability:** trivial. No defensibility.

**CAC reality:** Shopify App Store and 3PL partnerships, but buyers have been pitched constantly.

**Entry pricing:** 25–35% contingency (market rate) [S].

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 4 |
| Willingness to pay | 5 |
| Market size/growth | 4 |
| Competitive opportunity | 2 |
| MVP speed/feasibility | 8 |
| Acquisition feasibility | 5 |
| Margins/recurring | 5 |
| Timing | 2 |
| Defensibility | 2 |
| Capital efficiency | 8 |
| **Total** | **45/100** |
| Confidence | 7 |

**Kill criteria:** already met. The guarantee pool is gone and the market is saturated.

**Verdict:** Kill. The carriers removed the core refund source and a dozen vendors fight over the rest.

---

## Idea 63: Certificate-of-insurance and lien-waiver compliance chasing for small general contractors

**Direct competitors**

| Name | URL | Target | Price |
|---|---|---|---|
| Billy | billyforinsurance.com | Commercial GCs (Procore/Vista/Sage integrations) | **From $500/yr, per vendor contract per year; free for subs; self-service and managed tiers** [F] |
| myCOI | mycoitracking.com | Mid/large | **~$400–800/mo** (single unverified blog) [S] |
| CertCove | capterra listing | 2–50 employee firms | **Free version; flat rate** [S] |
| SubDoc | getapp listing | Contractors | **From $14/mo**, free version [S] |
| SmartCompliance | softwareadvice | Brokers/PMs | **From $1,000/yr** [S] |
| COI Pro | capterra | — | **From $5,000** [S] |
| BCS (getbcs.com), TrustLayer, Jones (getjones.com), CertFocus (Vertikal) | — | Mid/large | not public [S names] |
| Procore Qualifications; Levelset (Procore) lien waivers; Siteline; GCPay; Built | — | GCs | not public [S partial; BK for Levelset/Siteline/GCPay] |

**Indirect / incumbents:** Procore (owns Levelset), insurance brokers offering free COI tracking to clients [BK], and construction ERPs.

**Customer complaints:** not sampled. Vendor content says "spreadsheets are the #1 compliance risk for GCs" (dev.to) [S].

**Demand signals:** many paid tools, plus broker and ERP integrations, show established willingness to pay at the mid/large end. The small end already has free and $14/mo tools, so low-end software is commoditised.

**Underserved segment:** small GCs (10–60 subs per year, $5–50M revenue) who will not configure software. What they need is **AI-verified endorsements** (additional insured, waiver of subrogation, primary/non-contributory, limits per contract), plus automatic chasing by email/SMS, plus conditional and unconditional lien waiver collection tied to pay applications. That is done-for-you compliance at a flat fee.

**Crowding verdict:** **Competitive-but-open** at the "done-for-you small GC" tier; overcrowded for plain COI tracking.

**Replicability:** moderate. Billy and TrustLayer could go downmarket, and Procore could bundle. Differentiation would come from endorsement-level checks (reading the ACORD 25 plus endorsement pages against contract requirements), lien-waiver/pay-app linkage, and statutory waiver forms per state.

**CAC reality:** construction is reachable through local GC associations (AGC/ABC chapters), insurance-broker partnerships (brokers want compliant clients) and Google Ads on "COI tracking" (expect high B2B CPCs; not measured here).

**Entry pricing:** $99–399/mo flat by number of active subs. About 300–500 GCs at roughly $200/mo gives $1M ARR.

**Suggested scores**

| Dimension | Score |
|---|---|
| Problem severity | 7 |
| Willingness to pay | 6 |
| Market size/growth | 6 |
| Competitive opportunity | 4 |
| MVP speed/feasibility | 8 |
| Acquisition feasibility | 5 |
| Margins/recurring | 8 |
| Timing | 5 |
| Defensibility | 4 |
| Capital efficiency | 8 |
| **Total** | **61/100** |
| Confidence | 6 |

**Kill criteria**
- Fewer than 5 of 30 small GCs pay $150+/mo when free tools exist.
- Brokers will not partner.
- AI endorsement-reading accuracy is below 95%.

**Verdict:** Solid, boring, recurring. Winnable only as a done-for-you plus endorsement-intelligence offer through broker partners, not as another tracker.

---

## Ranked summary

Ordered by overall attractiveness for this founder: total score, adjusted down for overcrowding and up for founder fit. #31 ties on raw total but sits 3rd because it is overcrowded.

| Rank | # | Idea | Crowding | Total /100 | Conf. | One-line verdict |
|---|---|---|---|---|---|---|
| 1 | 60 | STR permit/registration/tax compliance | Competitive-but-open | 61 | 5 | Fresh EU regulation plus fragmented rules; build a jurisdiction data moat, SEO-led, one geography first |
| 2 | 63 | COI + lien-waiver chasing for small GCs | Competitive-but-open (low-end tracking crowded) | 61 | 6 | Recurring and boring; win via endorsement checks plus a done-for-you service through brokers |
| 3 | 31 | GEO / agent-ready catalog for Shopify | Overcrowded | 61 | 7 | Hottest market, but VC-saturated and Shopify-native; 4 of 10 sampled apps already delisted; only as a vertical outcome-based service |
| 4 | 61 | Utility-bill audit (contingency) for multi-site SMBs | Competitive-but-open | 59 | 4 | Proven payment model, fragmented SMB tail; validate error rates on real bills first |
| 5 | 56 | Lender early-warning monitor | Competitive-but-open | 59 | 5 | Best market and timing but enterprise sales and security make it a poor solo fit |
| 6 | 33 | EU/UK green-claims checker | Competitive-but-open | 56 | 6 | ECGT is live but GCD is withdrawn; small audit niche |
| 7 | 32 | Auto-renewal compliance kit | Unclear-demand | 55 | 5 | Real legal risk, no deadline, absorbable by Recharge/Skio |
| 8 | 34 | ISP churn/price simulator | Unclear-demand | 54 | 4 | Project-shaped, poor founder fit |
| 9 | 53 | DDQ/RFP desk for boutique AMs | Overcrowded (software) | 54 | 6 | At least 10 funded vendors; only a service desk remains |
| 10 | 57 | Lease abstraction | Overcrowded | 48 | 7 | Commoditised to ~$10–30 per lease by LLMs |
| 11 | 62 | Parcel audit/refunds | Overcrowded and shrinking | 45 | 7 | Kill: carriers suspended guarantees |

## Biggest surprises

1. **The EU Green Claims Directive is being withdrawn** (Commission 2027 Work Programme, 4 Nov 2026). The substantiation-tooling thesis loses its main forcing function; only ECGT (live 27 Sep 2026) remains.
2. **The FedEx money-back guarantee has been suspended since Dec 2025 and neither carrier guarantees ground.** The classic late-delivery refund business is structurally hollowed out. Independent estimates put audit savings at only 1.8–3.5% of spend.
3. **The GEO market went from new to consolidated within a year, with churn at the bottom: 4 of 10 sampled Shopify GEO apps are already delisted.** Profound reached $1.8B, Sitecore bought Scrunch (~$225M), Peec passed $10M ARR and added shopping analytics, there are 12+ lookalike Shopify apps, and Shopify's own Agentic Storefronts now syndicate catalogs to ChatGPT, Gemini and Copilot natively.
4. **FTC click-to-cancel is still vacated.** The new ANPRM (Mar 2026) means years before a rule, but ROSCA enforcement got *more* aggressive (Hims & Hers, Jul 2026). Risk is real, but there is no deadline to sell against.
5. **At least 10 vendors shipped AI DDQ tools in 2026** (Ontra, Zeidler, Norm Ai, BlueFlame, Assette, Arphie and others). DDQ automation is no longer white space.
6. **EU STR Regulation applies only where a registration scheme exists.** One source reports that Spain's Supreme Court annulled the national registry (May 2026, unverified), so rule instability is both the opportunity and the risk.
7. **No CMA greenwashing fine under DMCC was found.** All the big early DMCC fines were for drip pricing (AA £4.2m, StubHub £889k).

## Open validation gaps (do before scoring is final)

- Read Shopify App Store review text (listings were fetched; review text was not) and Reddit threads (r/shopify, r/airbnb_hosts, r/PropertyManagement, r/Construction). This session could not reach them.
- Get Google Ads Keyword Planner CPCs for: "COI tracking software", "short term rental permit [city]", "utility bill audit", "lease abstraction".
- Get contingency percentages from 3 utility-audit firms, and Billy/TrustLayer pricing, via quote requests.
- Confirm the Spain NRUA annulment and the status of national STR registration schemes in FR/IT/PT/NL/GR.
