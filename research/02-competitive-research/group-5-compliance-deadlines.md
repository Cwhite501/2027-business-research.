# Group 5: Competitive and demand research on EU/UK/US compliance deadlines (ideas 35–46)

Analyst: independent competitive-research agent. Date: 2 Dec 2026.
Budget used: 24 WebSearch calls. Pages were read with curl, because WebFetch could not resolve most domains in this session.
Starting point: `research/01-source-notes/batch-F-regulatory-and-independent.md`. Every deadline below was checked again this session against an official or primary page where one could be reached.

**Evidence tags**
- **[V]**: I read it this session on an official or primary page (URL given).
- **[V2]**: I read it this session on a reputable secondary page (law firm, vendor, trade press).
- **[PN]**: taken from the earlier batch-F source notes and not re-fetched.
- **[U]**: from memory or a single unconfirmed snippet. Treat it as a hypothesis.

**Pages I could not read**
- Reddit: both the JSON and HTML versions of old.reddit.com return a bot block.
- federalregister.gov HTML (CAPTCHA). The FR JSON API did work.
- bundesfinanzministerium.de (503).
- Several vendor pricing pages that only render with JavaScript.

Because Reddit was blocked, customer-complaint evidence is thin throughout. I have not made up any complaints. Where none were found, I say so.

**Scoring.** Each idea gets 10 scores from 0 to 10. Total out of 100. Confidence is scored separately (0–10).

---

## 35. Micro-business e-invoicing inbox/issuer for France and Germany, sold through accountants

### Regulation status

**France**
- impots.gouv.fr says generalised B2B e-invoicing has been "effective depuis le 1er septembre 2026" [V] (https://www.impots.gouv.fr/professionnel/je-passe-la-facturation-electronique).
- Every business must now be able to receive e-invoices.
- Micro, SME and auto-entrepreneur issuance starts **1 Sep 2027** through a *plateforme agréée* (PA) [V2: JDN, Sage and others; PN].
- Micro-entrepreneurs under the VAT franchise are also covered [V2].

**Germany**
- The EC eInvoicing country page (last updated 19 Oct 2026) [V] (https://ec.europa.eu/digital-building-blocks/sites/display/DIGITAL/eInvoicing+in+Germany):
  - Receiving has been mandatory since 1 Jan 2025.
  - Issuing is mandatory from **1 Jan 2027** for turnover above €800k.
  - All businesses must issue from **1 Jan 2028**.
  - BMF guidance says simply providing an email address is enough to receive.
- Germany has no platform accreditation.
- Small businesses under the VAT exemption scheme (Kleinunternehmer) are excluded [U: the details were cut off in the page snippet].

**Penalties (France):** a fine per non-compliant invoice. Exact amounts were not re-verified this session [PN].

### Direct competitors

**France: free approved platforms dominate.** The official impots.gouv list "PA en attente du rapport d'audit" (downloaded 2 Dec 2026) contains **159 operators that have already been given a registration number** [V] (https://www.impots.gouv.fr/je-consulte-la-liste-des-plateformes-agreees). Among them:
- Pennylane, Qonto, Shine, Tiime PDP, Indy, Abby, Dougs ("Facturation gratuite"), Sage, Cegid, Sellsy, Axonaut, Agicap, Fulll, Dext, Avalara, Basware, Esker, Fonoa, Invopop, B2BRouter, Billit, Chaintrust by Visma.
- Indy markets "Facturation électronique gratuite … 100% gratuit et sans limite d'usage" [V] (https://www.indy.fr/facturation-electronique/).

**Germany**
- Lexware Office: plans shown from €5.00 to €21.90 per month [V] (https://office.lexware.de/preise/).
- sevdesk: offers a free "E-Rechnungsgenerator" [V] (https://sevdesk.de/preise/).
- easybill [V], plus DATEV and many others.

**API layer**
- DDD Invoices raised a €1.31m seed in May 2026 for a multi-country e-invoicing API [V2] (https://tech.eu/2026/05/14/ddd-invoices-raises-eur131m-to-simplify-global-e-invoicing-compliance/).

### Indirect competitors and incumbents

- Every bank and neobank (Qonto, Shine) and every accounting suite has added this for free.
- In France, accountants are being captured by Pennylane, Tiime and Fulll, which are themselves PAs.

### Customer complaints

- One parliamentary written question says the cost of going through an approved platform is "non-négligeable" relative to auto-entrepreneurs' revenue [V2: summarised from questions.assemblee-nationale.fr QANR5L17QE10484/15776 via search].
- No forum complaints were readable (Reddit blocked).

### Demand signals and evidence customers pay

- Demand is universal: about 4m+ French firms [PN].
- Willingness to pay is close to zero for micro firms, because the core service is free.

### Underserved segment

- Possibly French or German micro firms whose current invoicing tool is not a PA, such as vertical trade apps. This is a B2B2B plugin opportunity, not a direct SMB product.

### Crowding verdict

**Overcrowded.**

### Replicability and differentiation for a non-native solo founder

- Becoming a French PA requires state registration, interoperability tests with the PPF and an audit [V: impots.gouv page]. That is impossible within 30 days and $10k.
- A non-PA "solution compatible" has to ride on a PA, and free PAs undercut it.
- French and German language and accountant trust are required.

### CAC reality

- Accountants are already tied to PA vendors.
- Large funded players are bidding on Google Ads for "facture électronique gratuite".
- No CPC data found.

### Realistic entry pricing

- €0–€5 per month, effectively a free market.

### Scores

| Criterion | Score |
|---|---|
| Severity | 6 |
| Willingness to pay | 2 |
| Market size | 8 |
| Competitive opportunity | 1 |
| MVP speed | 5 |
| Acquisition | 2 |
| Margins/recurring | 5 |
| Timing | 7 |
| Defensibility | 2 |
| Capital efficiency | 4 |
| **Total** | **42** |
| Confidence | 8 |

### Kill criteria

- Already met: free PAs exist, and 159 operators are registered.

### Verdict

Do not build. This market went to 159 approved platforms and free tiers before the SME wave arrived.

---

## 36. UK Making Tax Digital for Income Tax app for landlords and trades

### Regulation status

GOV.UK, page updated 26 Mar 2026 [V] (https://www.gov.uk/guidance/check-if-youre-eligible-for-making-tax-digital-for-income-tax):

| Qualifying income | Tax year assessed | Start date |
|---|---|---|
| Over £50k | 2024–25 | 6 Apr 2026 |
| Over £30k | 2025–26 | 6 Apr 2027 |
| Over £20k | 2026–27 | 6 Apr 2028 |

- **Penalty soft landing** [V] (https://www.gov.uk/guidance/penalties-for-making-tax-digital-for-income-tax, updated 19 Nov 2026):
  - No penalty points for late quarterly updates in the first tax year.
  - For the April 2026 cohort, the first possible point is for missing the **7 Aug 2027** quarterly deadline.
- **Affected people:** about 864k in the 2026 cohort and about 970k more in 2027 [PN: GOV.UK press releases].
- **HMRC recognition is required**: "All software listed has been through HMRC's recognition process" [V] (https://www.gov.uk/guidance/find-software-thats-compatible-with-making-tax-digital-for-income-tax).

### Direct competitors

Prices include VAT, from August's own comparison dated October 2026 [V2] (https://www.augustapp.com/blog/cheapest-mtd-software-for-landlords-uk; August ranks itself in this list).

| Product | Price |
|---|---|
| Clear Books Property Free | £0 (paid plan £6/mo) |
| Sage Sole Trader Free | £0 |
| RentalBux | Free for one property until Mar 2028 |
| Landlord Studio MTD Go | £5 per submission |
| FreeAgent | Free with a NatWest/RBS/Mettle account, otherwise £12/mo |
| Coconut bridging | £49.99/yr, plus £49.99 for the final declaration |
| AbraTax | £6/mo |
| Xero Simple | £8.40/mo |
| August | £8.99/mo |
| Landlord Vision | £9.59/mo |
| Hammock | £8, £15, £25 and £31.50 + VAT tiers [V] (https://www.usehammock.com/pricing) |
| Affordable MTD | Free for 2026–27, then £19.99/yr [V2: Capterra snippet] |

- Xero, Sage and QuickBooks were offering **90% off for six months** in October 2026 [V2: August page].

### Indirect competitors and incumbents

- Accountants and agents (who file on clients' behalf).
- Letting-agent platforms.
- Banks: NatWest bundles FreeAgent.

### Customer complaints

- None readable (Reddit blocked).
- Trade-press coverage (TaxAdviser, NRLA, Which?) focuses on joint ownership, agent statements and digital reluctance. I could not read them in full.

### Demand signals and evidence customers pay

- Demand is mandated and large, about 1.8m people by 2027.
- Payment evidence exists: Hammock, Landlord Vision and Coconut charge £50–£300 per year. But the median landlord can now pay £0.

### Underserved segment

- Possibly accountants who handle many small landlords and want bulk bridging.
- Possibly jointly owned property or digitally reluctant users who need a done-for-you service.
- Both are service-heavy.

### Crowding verdict

**Overcrowded.**

### Replicability and differentiation for a non-native solo founder

- An English speaker is not disadvantaged here.
- HMRC recognition is feasible for a non-resident developer, but it takes time; recognition timelines were not verified this session.
- No realistic differentiation against free plus 90%-off incumbents.

### CAC reality

- Incumbents' heavy discounting implies high CAC.
- SEO for "cheapest MTD software" is already held by comparison posts.
- No CPC data.

### Realistic entry pricing

- £0–£8 per month.

### Scores

| Criterion | Score |
|---|---|
| Severity | 7 |
| Willingness to pay | 3 |
| Market size | 7 |
| Competitive opportunity | 2 |
| MVP speed | 4 |
| Acquisition | 3 |
| Margins/recurring | 6 |
| Timing | 8 |
| Defensibility | 2 |
| Capital efficiency | 5 |
| **Total** | **47** |
| Confidence | 8 |

### Kill criteria

- Already met: at least three free recognised products and 90%-off promotions from the big three.

### Verdict

Good timing, but the market is commoditised. Only consider it as a done-for-you service for accountants, not as an app.

---

## 37. Public-sector PDF/document accessibility remediation (ADA Title II), AI plus human QA, priced per page

### Regulation status

- DOJ interim final rule FR Doc 2026-07663, published 20 Apr 2026 [V: Federal Register JSON API abstract] (https://www.federalregister.gov/documents/2026/04/20/2026-07663/...):
  - State and local governments with population of **50,000 or more: 26 Apr 2027** (was 24 Apr 2026).
  - Population under 50,000 and special districts: **26 Apr 2028**.
- The standard is WCAG 2.1 AA.
- The 2024 rule exempts archived content and pre-existing "conventional electronic documents" unless they are currently used to access services [U: from the 2024 rule text, not re-fetched]. This shrinks the backlog.
- DOJ said it plans further rulemaking on substance [PN].
- About 90k local government units [U: Census of Governments].

### Direct competitors

**Washington State DES cooperative contract #02024 (Document Accessibility & PDF Remediation)** [V] (https://apps.des.wa.gov/DESContracts/Home/ContractSummary/02024; price sheet https://apps.des.wa.gov/contracting/02024p06.xlsx, effective 1 May 2026)
- 21 awarded vendors, including Technology Crest, Optimal Solutions Group, iAccess Digital, AMA Consulting, NetCentric Technologies, BarrierBreak, Avantpage, Prisma, Trillium, Anthro-Tech, iAccessible and Word Wizards.
- Estimated annual worth **$4.5m**. Term runs to 2029, extendable to 2032.
- My calculation from the sheet: Category 1 generic documents, more than 500 pages, standard turnaround:

| Measure | Simple page | Complex page |
|---|---|---|
| Range | $1.50 to $17 per page | — |
| Median | **$4.00 per page** | **$5.95 per page** |

**AI-native entrants, already on AWS Marketplace** [V]
- **QyrosXS** (QyrosCloud): "Built for state and local government agencies facing the DOJ Title II ADA mandate", "powered by Claude on AWS Bedrock".
- **AccessibleDocs** (Group107): plan for 100 pages per month.
- **Tech Reformers**: installs the open-source ASU/AWS PDF remediation solution.
- **Fruition**: $0.50 per page basic, $2 per page full AI remediation, 10 free pages per month [V] (https://fruition.net/ai-platforms/pdf-accessibility).

**Open source**
- ASU AI Cloud Innovation Center plus Ohio State released a free PDF remediation and PDF-to-HTML solution [V] (https://smartchallenges.asu.edu/challenges/pdf-accessibility-ohio-state-university).

**Established players**
- Published rates from secondary sources [V2: search snippets]:
  - Allyant/CommonLook: $5–$8 per page.
  - Documenta11y: from $4 per page.
  - Accessible.org: $7.50–$11.50 per page [V2] (https://accessible.org/pricing/).
  - Softek: $5–$30 per page.
- Also Equidox, AbleDocs, Adobe (PDF auto-tag API) and accessiBe "file accessibility". Their prices were not re-verified.

### Indirect competitors and incumbents

- Web-accessibility platforms: Level Access, Deque, AudioEye, Siteimprove.
- CMS and agenda vendors such as Granicus and CivicPlus could bundle remediation [U].

### Customer complaints

- Not found directly.
- DOJ itself cited the limits of generative AI for remediation [PN]. That is a quality risk for pure-AI vendors.

### Demand signals and evidence customers pay

Active procurements:
- NJ Dept. of Education RFQ #26-006 for PDF/UA remediation (closed Feb 2026) [V2] (https://nj.gov/education/purchasing/docs/26006_RFQ.docx).
- Jacksonville ADA Compliance Project (tagging PDFs) [V2: HigherGov].
- Harper College digital accessibility RFP [V2].
- Dakota County, MN, reusing a remediation vendor contract [V2].
- The WA contract's $4.5m per year in a single state.

### Underserved segment

- Small entities facing the 2028 deadline: counties, school districts, transit agencies, special districts. They have little budget and need fixed-price "agenda packet / board minutes" subscriptions.
- Fast-turnaround, recurring documents, such as weekly agendas.

### Crowding verdict

**Competitive-but-open.** Volume is very large, but price is collapsing toward $1.50–$4 per page.

### Replicability and differentiation for a non-native solo founder

- English-language work, US buyers.
- Needs a US entity (LLC), W-9, insurance and vendor registrations to win procurement.
- Differentiation: AI plus human QA with PDF/UA validation reports, a recurring "meeting-packet" subscription and a cooperative-contract piggyback.
- Many new entrants are building exactly this, so the moat is low.

### CAC reality

- Public procurement. Channels: RFP aggregators (HigherGov, BidNet), cooperative contracts, state municipal leagues and school-board associations.
- Sales cycles are slow, but buyers are findable.
- No Google Ads CPC data found.

### Realistic entry pricing

- $1.50–$3 per page at volume.
- Or $300–$1,500 per month subscriptions for recurring packets.

### Scores

| Criterion | Score |
|---|---|
| Severity | 7 |
| Willingness to pay | 6 |
| Market size | 7 |
| Competitive opportunity | 5 |
| MVP speed | 7 |
| Acquisition | 5 |
| Margins/recurring | 6 |
| Timing | 8 |
| Defensibility | 3 |
| Capital efficiency | 7 |
| **Total** | **61** |
| Confidence | 7 |

### Kill criteria

- DOJ further rulemaking weakens WCAG 2.1 AA or extends the deadline again.
- Fewer than 3 paid pilots from 30 outreach attempts by Mar 2027.
- Blended margin under 50% at $2 per page.

### Verdict

Best idea in this group. Real procurement money and an English-language market. Win with recurring public-meeting documents and human-verified PDF/UA, not a cheaper AI.

---

## 38. EU battery passport-as-a-service for e-bike/LMT brands and importers (from 18 Feb 2027)

### Regulation status

- **European Commission guidance news, 21 Aug 2026** [V] (https://single-market-economy.ec.europa.eu/news/guidance-support-preparations-digital-batteries-passport-2026-08-21_en): "From 18 February 2027, each EV battery, **each LMT battery** and each industrial battery with a capacity greater than 2 kWh … shall have a battery passport."
  - The 2 kWh threshold applies only to industrial batteries. One search snippet wrongly applied it to LMT batteries.
- **Reusch Law** [V2] (https://www.reuschlaw.de/en/news/two-years-of-the-battery-regulation-developments-to-date-and-what-lies-ahead/):
  - The passport date is unchanged.
  - Due diligence was postponed to 18 Aug 2027 by Regulation (EU) 2025/1561.
  - The carbon-footprint methodology is still at draft stage.
- **Pending changes**
  - The implementing act on access rights reportedly slipped to Q4 2026 [V2: snippet].
  - EUROBAT's July 2026 omnibus proposal asks for public-data-only scope at the start, with other fields added from 2030 [V2] (https://eurobat.org/wp-content/uploads/2026/08/EUROBATs-Proposed-Amendments-to-the-Environmental-Omnibus-06.07.2026.pdf). This has not been adopted.
- **Who is responsible:** the economic operator that places the battery on the market. That is usually the importer, or a brand treated as manufacturer under Article 44 [V2: osapiens and S-GE snippets].

### Direct competitors

- **DPP Hero** (Hanover, GS1 Germany partner) [V] (https://www.dpphero.com/en/pricing):
  - €49/mo for 100 passports, €99/mo for 250, €249/mo for a larger quota.
  - Works out to **€0.25–€0.49 per passport**.
  - Free test passport.
- **DPP-Tool**: free plan, paid plan €7/mo excluding VAT [V] (https://dpp-tool.com/en/pricing/).
- **PassportLab**: Starter plan €149 [V2: Capterra].
- Enterprise players (pricing not public): AVL, Siemens, osapiens, Circunomics, SAP [V2]. Circulor, Minespider and Circularise are also known players [U: not checked this session].

### Indirect competitors and incumbents

- Cell and pack OEMs and drive-system suppliers (Bosch, Shimano and similar) may issue passports for brands. This is plausible but **not verified** [U].
- GS1 Digital Link providers.
- Fraunhofer's BatteryPass-Ready test environment [V2].

### Customer complaints

- None found.
- Electrek notes that smaller e-bike brands may struggle [V] (https://electrek.co/?p=490469).

### Demand signals and evidence customers pay

- The deadline is hard, 11 weeks away.
- Funding: CeLLife raised a €4m post-seed in 2026 for battery diagnostics, tied to passports [V2: Dealroom].
- No evidence of LMT-brand willingness to pay above about €50–€250 per month.

### Underserved segment

- Non-EU (Indian, Chinese) LMT battery makers and small EU importers of e-scooters and e-bikes that lack data from upstream cell makers.
- The hard part is **collecting the data**, not hosting the passport.

### Crowding verdict

**Competitive-but-open.** Hosting is already commoditised (€7–€49 per month). A data-collection service is open.

### Replicability and differentiation for a non-native solo founder

- English works with Asian OEMs, and German is less necessary.
- Differentiation: an "OEM data-chase and validation" service using DIN DKE SPEC 99100 field mapping.
- But price anchors are very low.

### CAC reality

- Channels: trade fairs (Eurobike), ZIV/LEVA-EU associations, importer lists, Alibaba OEMs.
- No CPC data.

### Realistic entry pricing

- €99–€299 per month SaaS, plus €500–€2,000 onboarding service.

### Scores

| Criterion | Score |
|---|---|
| Severity | 7 |
| Willingness to pay | 4 |
| Market size | 4 |
| Competitive opportunity | 4 |
| MVP speed | 7 |
| Acquisition | 4 |
| Margins/recurring | 7 |
| Timing | 8 |
| Defensibility | 3 |
| Capital efficiency | 7 |
| **Total** | **55** |
| Confidence | 6 |

### Kill criteria

- The omnibus restricts the 2027 scope to public data.
- Drive-system OEMs issue passports for brands.
- Fewer than 5 paying importers by the 18 Feb 2027 deadline.

### Verdict

A narrow, time-boxed window. Only worth doing as a data-collection service for non-EU OEMs and importers, not as yet another passport host.

---

## 39. EUDR geolocation and due-diligence-statement tool for SME importers

### Regulation status

- **European Commission, 13 Jul 2026** [V] (https://environment.ec.europa.eu/news/commission-updates-product-scope-and-tools-support-eudr-2026-07-13_en):
  - Applies **30 Dec 2026** to large and medium operators, and to micro and small operators already covered by the EU Timber Regulation.
  - Applies **30 Jun 2027** to other micro and small operators.
  - Scope narrowed: hides and leather, retreaded tyres, vulcanised rubber articles and some seats are out.
  - New products added to scope apply from 30 Dec 2027.
  - The Information System offers simplified declarations for micro and small primary operators, plus APIs.
- **Hogan Lovells, 15 May 2026** [V2] (https://www.hoganlovells.com/en/publications/eu-deforestation-regulation-commission-publishes-simplification-package-ahead-of-december-2026):
  - "There will be no third extension."
  - Downstream obligations are "passive".
  - Simplified due diligence for low-risk countries.
  - The Commission estimates about 75% lower compliance cost.
- **Penalties:** up to 4% of EU turnover (as stated on osapiens' page [V2]).

### Direct competitors

- **LiveEO TradeAware** [V] (https://www.live-eo.com/tradeaware-pricing):
  - Free tier for downstream users.
  - Professional **€3,990 per year**: 50 DDS, 5 suppliers, unlimited plots, a 3-month opt-out.
- **osapiens HUB** [V] (https://osapiens.com/eudr-for-sme/): free supplier portal, native TRACES integration, SAP connector. Pricing not public.
- **Epoch** (London): raised **$4.25m seed** in Oct 2026, total $6.26m, SME-first, starting with EUDR [V2] (https://www.esgtoday.com/epoch-raises-4-25-million-to-help-smes-comply-with-eudr-supply-chain-deforestation-regulation/).
- **IntegrityNext EUDR Starter**: for up to 50 suppliers. Price not public [V2].
- **"EUDR Compliance System"**: $29 per user per month per Capterra, conflicting listings [V2].
- Also Satelligence, Meridia, Koltiva, Sourcemap, and Global Forest Watch (free data) [U: not re-checked].

### Indirect competitors and incumbents

- The EU Information System itself is free for manual DDS filing.
- Certification schemes (FSC, Rainforest Alliance).
- Customs brokers and ERP vendors (SAP).

### Customer complaints

- None readable.

### Demand signals and evidence customers pay

- A hard, confirmed deadline.
- Funded entrants (Epoch, LiveEO, osapiens) prove buyers pay in the mid-market.

### Underserved segment

- Micro and small roasters, chocolatiers and furniture or timber importers due by 30 Jun 2027. But simplified declarations reduce their pain.
- Exporters in producer countries collecting plot polygons (coffee co-ops) are poorer buyers.

### Crowding verdict

**Competitive-but-open, trending crowded.**

### Replicability and differentiation for a non-native solo founder

- English is fine (guidance is now in all EU languages; buyers are multilingual).
- Differentiation: a vertical "specialty coffee importer" DDS pack (polygon capture app for farms plus TRACES API filing) at under €1k per year.

### CAC reality

- Channels: SCA and coffee and cocoa associations, timber trade federations, customs brokers.
- No CPC data.

### Realistic entry pricing

- €49–€149 per month.

### Scores

| Criterion | Score |
|---|---|
| Severity | 6 |
| Willingness to pay | 4 |
| Market size | 5 |
| Competitive opportunity | 4 |
| MVP speed | 6 |
| Acquisition | 4 |
| Margins/recurring | 6 |
| Timing | 7 |
| Defensibility | 3 |
| Capital efficiency | 6 |
| **Total** | **51** |
| Confidence | 7 |

### Kill criteria

- TradeAware's free tier or osapiens' supplier portal serves micro operators.
- Simplified declarations make tooling unnecessary.

### Verdict

Real but shrinking pain, with funded players already present. Only viable as a niche vertical (specialty coffee) at a low price point.

---

## 40. Supplier-side carbon data responder (Scope 1/2 from bills; VSME/VS standard; answers SB 253 and CSRD value-chain requests)

### Regulation status

**EU**
- The **Voluntary Standard (VS)** delegated act was published in the Official Journal and **entered into force on 24 Sep 2026** [V2] (https://www.xbrl.org/news/voluntary-sustainability-standard-and-value-chain-cap-enter-eu-law/).
- **Value-chain cap:** CSRD reporters cannot demand more than the VS from partners with 1,000 or fewer employees. The cap applies from FY2027 [V2: search summary of Commission and law-firm texts].
- CSRD itself now covers only companies with more than 1,000 employees and more than €450m turnover [PN].

**California**
- SB 253 Scope 1 and 2 reports were due 10 Nov 2026 [PN; V2: GT Law].
- Scope 3 is only *proposed* for the 2027 cycle and covers 5 categories.
- **Spend-based or industry-average data is allowed**, which reduces the need for supplier primary data [V2] (https://www.morganlewis.com/pubs/2026/08/carb-extends-sb-253-deadline-and-previews-2027-reporting-rules).

### Direct competitors

- **Free tools:** SME Climate Hub free calculators [V] (https://smeclimatehub.org); Greenly free calculators [V].
- **Manufacture 2030 / Secaro:** supplier platform [V] (https://www.manufacture2030.com).
- **osapiens Reporting Cockpit:** maps to VSME/ESRS [V].
- Also Normative, Sweep, Plan A, EcoVadis Carbon Action Manager, CDP supply chain [U: not re-checked].
- An EFRAG VSME digital template exists [U].

### Indirect competitors and incumbents

- Accounting suites and utility-bill AI (for example Dext-style capture).
- Buyers' supplier portals: EcoVadis, CDP.

### Customer complaints

- None found.

### Demand signals and evidence customers pay

- Weak. The cap limits requests.
- SB 253 Scope 3 permits spend-based estimates.
- Large buyers pay, not suppliers.

### Underserved segment

- Suppliers to automotive and electronics OEMs that do require primary data.

### Crowding verdict

**Unclear-demand.**

### Replicability and differentiation for a non-native solo founder

- Very easy to build (OCR bills, emission factors, PDF output), which also means easy to copy.
- No moat.

### CAC reality

- Suppliers pull only when asked, which makes for poor acquisition timing.
- Better to sell to buyers' procurement teams, which means enterprise sales.

### Realistic entry pricing

- $0–$29 per month for suppliers.
- Or a buyer-paid $5–$20 per supplier per year.

### Scores

| Criterion | Score |
|---|---|
| Severity | 4 |
| Willingness to pay | 3 |
| Market size | 6 |
| Competitive opportunity | 4 |
| MVP speed | 8 |
| Acquisition | 3 |
| Margins/recurring | 7 |
| Timing | 5 |
| Defensibility | 2 |
| Capital efficiency | 7 |
| **Total** | **49** |
| Confidence | 6 |

### Kill criteria

- CARB finalises 2027 Scope 3 with spend-based estimates as the default.
- No buyer is willing to pay for supplier onboarding.

### Verdict

Regulation actively *capped* this demand in 2026. Skip unless the founder lands a large-buyer anchor customer.

---

## 41. CBAM threshold monitor and supplier-emissions collector for EU importers and customs brokers

### Regulation status

**EU**
- The definitive regime has applied since **1 Jan 2026**, covering authorisation, declarations and certificates [V] (https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en).
- **50-tonne** annual de minimis per importer. Exceeding it brings the whole year's imports into scope [V2: Finnish Customs, Luxembourg authority].
- Importers who applied for authorisation by 31 Mar 2026 can keep importing while pending [V2].
- Certificate sales start 1 Feb 2027. First annual declaration due 30 Sep 2027 [PN].

**UK**
- **UK CBAM starts 1 Jan 2027.** Record keeping is required from that date. Registration opens 1 Jan 2028 [V] (https://www.gov.uk/government/collections/carbon-border-adjustment-mechanism).
- £500 fixed penalty for failing to keep records [V] (https://www.gov.uk/guidance/keeping-records-for-carbon-border-adjustment-mechanism-cbam).
- UK threshold value not verified [U: about £50k per 12 months].

### Direct competitors

- **cbamguide.com** lists **39 CBAM software vendors as of 23 Oct 2026**. Nine publish prices; 11 are in DACH; **only 4 cover UK CBAM** (Oportax, Dubrink, kolum, CBAMable) [V2] (https://cbamguide.com/de/software/vergleich/; the site discloses that it can take referral fees).
- **The Sustainability Cloud:** €50/mo or €480/yr, plus a free tier [V2].
- **Dubrink:** €1,990–€2,990/yr (conflicting reports) [V2].
- **CBAMBOO:** about €9k+/yr (third-party estimate) [V2].
- **CarbonChain** [V] (https://www.carbonchain.com/cbam).
- **ARTEM:** €1.5m seed [V2].

### Indirect competitors and incumbents

- Customs-software vendors: AEB, Digicust, Descartes.
- Customs brokers.
- Commission default values and the free CBAM Registry.

### Customer complaints

- None readable.

### Demand signals and evidence customers pay

- Yes for importers above 50 t. The roughly 90% of importers below the threshold are exempt [PN: Commission estimate], so a "threshold monitor" sells to people who mostly don't need it.

### Underserved segment

- **UK CBAM (Jan 2027):** only 4 tools cover it, and every importer needs record-keeping from day one.
- Brokers needing a white-label tool.

### Crowding verdict

**Overcrowded (EU). Competitive-but-open (UK).**

### Replicability and differentiation for a non-native solo founder

- UK CBAM plus HMRC customs data in English is a credible wedge.
- EU: no.

### CAC reality

- Channels: customs brokers and freight forwarders (BIFA in the UK), steel and aluminium distributors.
- No CPC data.

### Realistic entry pricing

- £49–£199 per month for UK importers.
- White-label per declarant for brokers.

### Scores

| Criterion | Score |
|---|---|
| Severity | 5 |
| Willingness to pay | 4 |
| Market size | 4 |
| Competitive opportunity | 3 |
| MVP speed | 6 |
| Acquisition | 4 |
| Margins/recurring | 7 |
| Timing | 7 |
| Defensibility | 3 |
| Capital efficiency | 6 |
| **Total** | **49** |
| Confidence | 7 |

### Kill criteria

- The UK threshold exempts most SMEs.
- EU vendors (Dubrink and others) add UK coverage cheaply.

### Verdict

The EU market is saturated with 39 vendors. A UK-CBAM-first pivot is the only interesting slice, and it is small.

---

## 42. NIS2 starter pack for newly regulated German Mittelstand firms

### Regulation status

- The BSI page states: "Die gesetzliche Registrierungsfrist ist bereits abgelaufen" (the statutory registration deadline has passed). Registration runs via an ELSTER organisation certificate in the BSI portal [V] (https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/nis-2-regulierte-unternehmen_node.html).
- About 29,000–30,000 affected entities [V2: heise, IHK].
- The statutory deadline was 6 Mar 2026. Grace periods ran to 31 Jul 2026, and possibly 30 Sep 2026 [V2, conflicting].
- About 20,000 had registered per Tagesspiegel. BSI is checking whether the estimate was too high [V2: search snippet].
- Fines up to €10m or 2% of turnover [PN/U].

### Direct competitors

- **secjur:** "NIS2-Compliance binnen einer Woche" (NIS2 compliance within a week) [V] (https://www.secjur.com/nis2).
- **Kertos:** ISO 27001, NIS2 and TISAX [V].
- **DataGuard** [V].
- **verinice:** open-source ISMS with a BSI licence [V].
- **ISMS.online** [V].
- **Perseus** [V].
- Also Proliance, heyData, Vanta and Drata [U].
- Pricing is mostly not public.

### Indirect competitors and incumbents

- IT managed service providers, TÜV and DEKRA.
- IHKs and BSI (free guidance and checklists).
- G DATA (free SME checklist) [V2].

### Customer complaints

- None readable.

### Demand signals and evidence customers pay

- Yes. Funded vendors exist, and the IHKs are pushing actively.

### Underserved segment

- Very small "important entities" (50–250 staff) in niche sectors such as waste, food or chemicals that want a fixed-fee managed pack.

### Crowding verdict

**Overcrowded for an English-speaking founder.**

### Replicability and differentiation for a non-native solo founder

- Poor. German-language trust and audit relationships are required.

### CAC reality

- Channels: IHK events, MSP partners.
- Paid search is likely expensive. No CPC data found.

### Realistic entry pricing

- €200–€800 per month.

### Scores

| Criterion | Score |
|---|---|
| Severity | 7 |
| Willingness to pay | 6 |
| Market size | 6 |
| Competitive opportunity | 2 |
| MVP speed | 5 |
| Acquisition | 2 |
| Margins/recurring | 8 |
| Timing | 5 |
| Defensibility | 3 |
| Capital efficiency | 5 |
| **Total** | **49** |
| Confidence | 7 |

### Kill criteria

- The founder cannot sell in German or recruit an MSP partner within 60 days.

### Verdict

The pain and willingness to pay are real, but the market belongs to German-native vendors. Not a fit for this founder.

---

## 43. EU pay-transparency pay-band and gap-report builder (100–500 staff)

### Regulation status

Directive (EU) 2023/970; transposition deadline **7 Jun 2026**.

- **Littler** [V2] (https://www.littler.com/news-analysis/asap/did-member-states-meet-deadline-status-implementation-eu-pay-transparency):
  - Only **Slovakia, Malta and Italy** transposed comprehensively on time.
  - Lithuania, Poland and Czechia transposed partially.
  - Denmark and the Netherlands signal 2027.
  - Austria, Germany and Ireland had no specific bill.
- **Baker McKenzie, Sep 2026** [V2] (https://www.bakermckenzie.com/en/insight/publications/2026/09/germany-missed-pay-transparency-directive-implementation-deadline):
  - Germany has no draft. Implementation is "not expected before early 2027".
  - Reporting obligations are unlikely to be enforceable against private employers before national law exists.
- **Reporting cadence under the directive:**
  - 250+ employees: annual from 7 Jun 2027.
  - 150–249 employees: from 7 Jun 2027.
  - 100–149 employees: from 2031.
  - [U: from directive text, not re-fetched]

### Direct competitors

- **Figures** (FR): pay gap, salary bands, a Directive module [V] (https://figures.hr/en). Pricing is JavaScript-rendered and not public.
- **Syndio** (EU directive page) [V].
- **HiBob** pay-transparency features [V].
- Also Ravio, PayAnalytics, Trusaic, Gapsquare (XpertHR), beqom, Mercer and WTW [U: pricing not public or not read].

### Indirect competitors and incumbents

- HRIS and payroll: Personio, HiBob, DATEV, Workday, SAP SuccessFactors. They will bundle gap reports.

### Customer complaints

- None found.

### Demand signals and evidence customers pay

- The vendors' existence suggests demand. National deadlines are uncertain.

### Underserved segment

- Employers with 150–249 staff in countries that have transposed (IT, SK, MT, then NL and DK in 2027) and want a one-off joint-pay-assessment pack.

### Crowding verdict

**Competitive-but-open**, but with timing risk.

### Replicability and differentiation for a non-native solo founder

- The analytics are easy to build.
- Legal variation by country is the hard part.
- English works for multinationals' HR teams.

### CAC reality

- Channels: HR consultancies, employment-law firms, payroll bureaus.
- No CPC data.

### Realistic entry pricing

- €1,500–€5,000 per year, or a one-off €2k–€8k report.

### Scores

| Criterion | Score |
|---|---|
| Severity | 5 |
| Willingness to pay | 5 |
| Market size | 6 |
| Competitive opportunity | 4 |
| MVP speed | 6 |
| Acquisition | 4 |
| Margins/recurring | 8 |
| Timing | 5 |
| Defensibility | 3 |
| Capital efficiency | 6 |
| **Total** | **52** |
| Confidence | 6 |

### Kill criteria

- Large markets (DE, FR, NL) delay first reporting beyond 2027.
- HRIS vendors ship free gap reports.

### Verdict

A medium opportunity hostage to national timing. Revisit in Q2 2027.

---

## 44. FSMA 204 food-traceability app for small growers and distributors

### Regulation status

- **FDA rule page** [V] (https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods):
  - Compliance date moved to **20 Jul 2028**; Congress barred enforcement before then [V2/PN].
  - The 24-hour sortable-spreadsheet requirement is unchanged.
  - FDA provides a free spreadsheet template and an exemption tool.
  - FDA has **a new draft enforcement-discretion policy for smaller retail food establishments and restaurants**, a further narrowing.

### Direct competitors

- **ReposiTrak Traceability Network** [V].
- **Trustwell/FoodLogiQ:** includes FSMA 204 consulting [V].
- **Wherefour:** from about $600/mo [V2].
- **Digit:** from $199/mo [V2].
- **iFactory:** under $500/mo [V2].
- **Share-ify Trace-ify:** small firms can upload files [V2].
- **Fusionware** [V2].
- Also iFoodDS, TraceGains, FoodDocs, TagOne [V2/U].

### Indirect competitors and incumbents

- Produce ERPs (Famous, Produce Pro).
- Retailer mandates (Walmart, Kroger) and their chosen networks [U].

### Customer complaints

- None readable.

### Demand signals and evidence customers pay

- Weak before 2028.
- US federal deregulation is a risk (see BOI elimination in batch-F).

### Underserved segment

- Small packers and distributors without an ERP. Small farms are partly exempt [U].

### Crowding verdict

**Unclear-demand.**

### Replicability and differentiation for a non-native solo founder

- Easy to build.
- US agricultural trust and field sales are needed.

### CAC reality

- Channels: produce associations (IFPA), extension services.
- No CPC data.

### Realistic entry pricing

- $49–$199 per month.

### Scores

| Criterion | Score |
|---|---|
| Severity | 4 |
| Willingness to pay | 4 |
| Market size | 5 |
| Competitive opportunity | 5 |
| MVP speed | 7 |
| Acquisition | 3 |
| Margins/recurring | 7 |
| Timing | 3 |
| Defensibility | 3 |
| Capital efficiency | 6 |
| **Total** | **47** |
| Confidence | 6 |

### Kill criteria

- Any further FDA narrowing or delay.
- No retailer pushes suppliers before 2028.

### Verdict

Too early and too politically fragile. Park until 2027 and watch for retailer mandates.

---

## 45. UK failure-to-prevent-fraud "reasonable procedures" platform

### Regulation status

- In force since **1 Sep 2025**. Applies to **large** organisations, including subsidiaries and incorporated charities. The only defence is reasonable procedures [V] (https://www.gov.uk/government/publications/offence-of-failure-to-prevent-fraud-introduced-by-eccta).
- "Large" means 2 of 3: more than 250 staff, more than £36m turnover, more than £18m assets [U].
- **No enforcement action to date** as of the first anniversary [V2] (https://www.tlt.com/insights-and-events/insight/the-failure-to-prevent-fraud-offence---one-year-on).

### Direct competitors

- **TLT Failure to Prevent Fraud Risk Assessment Tool:** law firm, free lead-gen [V].
- BDO and Osborne Clarke frameworks [V2].
- NAVEX, Diligent, Ethixbase360 [U].
- Controls vendors: Coupa, Bottomline, FISCAL Technologies [V2].

### Indirect competitors and incumbents

- Big Four, law firms, existing ABC (Bribery Act s.7) compliance programmes. Firms are extending existing tooling.

### Customer complaints

- None found.

### Demand signals and evidence customers pay

- Advisory spend, yes. SaaS-specific spend is unproven.

### Underserved segment

- UK subsidiaries of foreign groups that need a documented risk assessment refresh each year.

### Crowding verdict

**Unclear-demand.** Buyers prefer law firms.

### Replicability and differentiation for a non-native solo founder

- English is fine.
- But credibility with General Counsel requires a legal brand.

### CAC reality

- Enterprise sales. Partnering with a law firm is the realistic channel.

### Realistic entry pricing

- £3k–£15k per year.

### Scores

| Criterion | Score |
|---|---|
| Severity | 5 |
| Willingness to pay | 5 |
| Market size | 4 |
| Competitive opportunity | 5 |
| MVP speed | 6 |
| Acquisition | 3 |
| Margins/recurring | 8 |
| Timing | 4 |
| Defensibility | 3 |
| Capital efficiency | 6 |
| **Total** | **49** |
| Confidence | 5 |

### Kill criteria

- No first prosecution by end-2027.
- Law firms keep giving tools away.

### Verdict

Low urgency without enforcement. Only as a white-label for a law firm.

---

## 46. SDS / REACH regulatory-dossier automation for specialty-chemical SMEs

### Regulation status

- The CLP revision (Regulation (EU) 2024/2865) was "stop-the-clock" **postponed to 1 Jan 2028**. Published in the OJ in Dec 2025 [V2] (https://www.packaginginsights.com/news/eu-clp-delay-2028.html; DIHK/IHK).
- Omnibus VI part 2 may *remove* the mandatory label-formatting rules. Its adoption in 2026 is **not confirmed** [V2].
- SDS obligations under REACH Annex II continue.

### Direct competitors

- **SDS Manager / ExactSDS** [V] (https://sdsmanager.com/pricing/):
  - Authoring in 40+ languages.
  - $199 per SDS pay-as-you-go.
  - Plans $199–$2,299 per year.
  - SDS management at $9.99 per employee per month, plus a free tool.
- **Lisam** (SDS authoring and distribution) [V].
- **EcoOnline ALMEGO** [V].
- **UL WERCS** [V].
- **Sphera** Product Stewardship [V].
- **Chemwatch** [V].
- **Yordas** (consulting plus software) [V].
- **Complir:** raised $11m seed for product compliance (Sep 2026) [V2] (https://tech.eu/2026/09/16/copenhagens-complir-raises-11m-to-tackle-product-compliance-bottlenecks/).

### Indirect competitors and incumbents

- Regulatory consultancies, Only Representatives, and distributors' regulatory teams.

### Customer complaints

- None found.

### Demand signals and evidence customers pay

- Yes: $199 per SDS is a real price anchor.
- Translation and updates across 24 EU languages recur.

### Underserved segment

- Small formulators (cosmetics-adjacent, cleaning products, coatings) needing multilingual SDS updates when classifications change (ATP updates).

### Crowding verdict

**Competitive-but-open**, but expertise-gated.

### Replicability and differentiation for a non-native solo founder

- Needs a toxicology or regulatory partner. Liability for wrong classifications is real.
- AI translation plus change-tracking is a plausible wedge.

### CAC reality

- Channels: chemical distributors, trade associations (CEFIC national members), regulatory consultants as resellers.

### Realistic entry pricing

- $99–$199 per SDS, or $1.5k–$5k per year.

### Scores

| Criterion | Score |
|---|---|
| Severity | 6 |
| Willingness to pay | 6 |
| Market size | 5 |
| Competitive opportunity | 4 |
| MVP speed | 4 |
| Acquisition | 3 |
| Margins/recurring | 8 |
| Timing | 4 |
| Defensibility | 5 |
| Capital efficiency | 5 |
| **Total** | **50** |
| Confidence | 5 |

### Kill criteria

- No regulatory co-founder or partner within 60 days.
- The deadline relief (2028) removes urgency.

### Verdict

A real paid market with a defensible expertise moat, but the founder lacks the expertise and urgency is deferred to 2028.

---

## Ranked summary

| Rank | # | Idea | Crowding | Total /100 | Confidence | One-line verdict |
|---|---|---|---|---|---|---|
| 1 | 37 | ADA Title II PDF remediation | Competitive-but-open | **61** | 7 | Real procurement money in English; win on recurring meeting documents plus human-verified PDF/UA. |
| 2 | 38 | Battery passport (LMT) | Competitive-but-open | 55 | 6 | Hosting is commoditised (€0.25 per pass); only an OEM data-chase service, in a tight window to Feb 2027. |
| 3 | 43 | Pay-transparency reports | Competitive-but-open | 52 | 6 | Depends on national laws arriving in 2027; revisit in Q2 2027. |
| 4 | 39 | EUDR DDS tool | Competitive-but-open, trending crowded | 51 | 7 | Funded players plus simplification; niche vertical (specialty coffee) only. |
| 5 | 46 | SDS/REACH automation | Competitive-but-open | 50 | 5 | Good willingness to pay and moat, but needs a regulatory expert; CLP relief to 2028. |
| 6 | 41 | CBAM monitor | Overcrowded (EU) / open (UK) | 49 | 7 | 39 EU vendors; a UK-CBAM-first wedge (only 4 tools cover it) is the only angle. |
| 6 | 42 | NIS2 DE pack | Overcrowded for this founder | 49 | 7 | German-native market. |
| 6 | 45 | UK failure to prevent fraud | Unclear-demand | 49 | 5 | No enforcement; law firms give tools away. |
| 6 | 40 | Supplier carbon responder | Unclear-demand | 49 | 6 | VS value-chain cap and spend-based Scope 3 suppress demand. |
| 10 | 36 | UK MTD ITSA app | Overcrowded | 47 | 8 | Free tiers plus 90%-off incumbents. |
| 10 | 44 | FSMA 204 app | Unclear-demand | 47 | 6 | Deadline is 2028 and politically fragile. |
| 12 | 35 | FR/DE e-invoicing | Overcrowded | 42 | 8 | 159 registered French platforms, many free. |

## Biggest surprises

1. **France now has 159 registered e-invoicing platforms**, on the official list downloaded today. Several are 100% free (Indy, Dougs, Tiime and others). The best-known mandate turned out to be the worst market for a solo founder.
2. **Washington State's document-remediation contract shows a public price floor of $1.50 per page.** The median is $4 for simple pages at volume, across 21 vendors, on a contract estimated at $4.5m per year. An AI-native competitor ("powered by Claude on AWS Bedrock") is already on AWS Marketplace targeting Title II. A free ASU/AWS open-source remediation pipeline also exists.
3. **Battery-passport hosting cost already fell to €0.25–€0.49 per passport (DPP Hero) and €7 per month (DPP-Tool)**, before the mandate even starts.
4. **39 CBAM software vendors** existed by Oct 2026. But **UK CBAM (1 Jan 2027, record-keeping from day one, £500 penalty)** is covered by only 4 of them, a small overlooked opening.
5. **Regulators are actively capping demand.** The EU VS value-chain cap took effect 24 Sep 2026. CARB allows spend-based Scope 3. FDA added further FSMA 204 enforcement discretion. The EUDR package claims about 75% lower compliance cost. MTD gives no penalty points in the first year.
6. **No first prosecution yet under UK failure to prevent fraud** a year in. **About a third of German NIS2 entities had still not registered** after the deadline, and BSI is checking whether its estimate of about 29,500 entities is too high.

## Gaps and caveats

- **No CPC or CAC data** was found for any idea.
- **Reddit complaint mining was blocked**, so the complaint sections are thin.
- **Funding data for competitors** is limited to amounts seen in this session (Epoch, DDD Invoices, ARTEM, CeLLife, Complir).
- **Items marked [U]** should be checked before scoring is finalised:
  - UK CBAM threshold.
  - Failure-to-prevent-fraud size thresholds.
  - Pay-transparency reporting cadence.
  - ADA exceptions for pre-existing documents.
  - FSMA farm exemptions.
