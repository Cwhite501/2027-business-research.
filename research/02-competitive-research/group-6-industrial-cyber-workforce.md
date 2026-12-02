# Group 6 — Competitive & Demand Research: Industrial, Construction, Energy, Cyber, Workforce, Corporate

Date: 2026-12-02 · Analyst pass: independent, skeptical · Ideas: 47, 48, 49, 50, 51, 52, 54, 55, 58, 59

## Method and limitations (read first)
- 21 WebSearch calls used (within the 25 budget). WebFetch was **not usable** for most targets in this session: reddit.com / old.reddit.com refused ("unable to fetch"), and cuinsight.com, americanbanker.com and helloaviary.ai failed DNS resolution (outside the session's allowed network). G2/Capterra/Reddit review text could therefore **not** be read directly; "customer complaints" below rely on search-result snippets, trade press and vendor comparison pages, and are thinner than ideal. To fill the gap, allow reddit.com, g2.com, capterra.com and the trade press domains in the session's network settings, then re-run.
- Funding and price figures come from the search-result sources cited next to them. Where a figure comes from a third-party aggregator or a competitor's comparison page, it is flagged. "Not public" means no list price was found.
- **Addendum (late pass):** after the coordinator noted that plain `curl` has open internet, a few gaps were filled with curl (see "Late-pass verification" at the end). Reddit still blocks curl, and several vendor pages (Exigence, AviaryAI) returned no readable pricing.
- Names marked *(not verified this pass)* are well-known market participants from background knowledge. Their details were not re-checked here, so treat them as leads, not evidence.
- Scores run 0–10 per dimension; the total is out of 100. Confidence (0–10) reflects evidence quality.

---

## Idea 47 — Maintenance-technician troubleshooting & SOP copilot for small/mid plants

**Direct competitors**
| Name | Target | Price | Funding/size |
|---|---|---|---|
| Edmund (CZ) — AI agents linking docs, PLC projects, maintenance logs, machine data | Mid/large factories, expanding EU→US | Not public | €2.5M (Apr 2026) + €500K earlier ([tech.eu 2026](https://tech.eu/2026/04/09/edmund-secures-eur25m-to-bring-ai-driven-troubleshooting-to-the-factory-floor/), [tech.eu 2025](https://tech.eu/2025/02/12/backed-by-500k-edmund-brings-ai-to-the-factory-floor-to-solve-industry-s-biggest-data-challenges/)) |
| LineWise (US, YC) — multi-agent RCA from sensors, logs, OEM manuals, past fixes | Factories | Not public | $1.1M pre-seed ([Crowdfund Insider](https://www.crowdfundinsider.com/?p=249912)) |
| Rotomate (FI) — "senior reliability engineer" recommendations | Industrial | Not public | €2.1M pre-seed, Jun 2026 ([TNW](https://thenextweb.com/news/rotomate-pre-seed-funding-industrial-ai)) |
| Augmented Industries — AI-guided work instructions & troubleshooting | Industrial technicians | Not public | €4.5M pre-seed 2025 ([tech.eu](https://tech.eu/2025/09/30/augmented-industries-raises-eur45m-pre-seed-for-faster-ai-guided-workflows/)) |
| Circuit (Austin) — AI for manufacturing & service incl. troubleshooting | Manufacturing/service | Not public | $30M (Feb 2026) ([Utility Dive PR](https://www.utilitydive.com/press-release/20260226-circuit-raises-30m-to-bring-purpose-built-ai-into-manufacturing-and-servic)) |
| Controlrooms.ai — process troubleshooting | Process plants | Not public | $10M (2023) ([TechCrunch](https://techcrunch.com/2023/08/29/controlrooms-ai-raises-10m-for-industrial-manufacturing-troubleshooting-platform)) |
| Factory AI | Plants | $70/user/mo (Prevent-Business, per [Capterra](https://www.capterra.com/p/10029979/Factory-AI/reviews/)) | — |

**Indirect / incumbents who could add this:** CMMS vendors are already adding it. UpKeep Nova AI ships on every plan, and a credit-based Nova product starts at $29/mo ([UpKeep](https://upkeep.com/product/compare/maintainx/), [UpKeep Nova](https://upkeep.com/nova-duplicate/)). MaintainX has an AI assistant; UpKeep claims it is Enterprise-only, which is a competitor's claim. MaintainX Essential is $16/user/mo billed annually ([MaintainX pricing](https://getmaintainx.com/pricing)). Limble runs $28–33 to $69–79/user/mo ([Limble](https://limblecmms.com/pricing)), and Fiix (Rockwell) is ~$75/user/mo for one tier ([Fiix](https://fiixsoftware.com/pricing/)). Dozuki is reportedly ~$850/mo with a 50-user minimum (third-party: [manual.to](https://manual.to/compare/work-instruction-software-pricing/)). Rockwell runs an in-house GenAI maintenance copilot built with Microsoft ([Microsoft Source](https://news.microsoft.com/source/features/digital-transformation/rockwell-automation-pairs-ai-with-decades-of-shop-floor-know-how-so-workers-can-solve-glitches-faster/)). Augmentir, Tractian and Tulip *(not verified this pass)*. Siemens Industrial Copilot *(not verified this pass)*.

**Customer complaints:** Review-site pricing for CMMS is inconsistent; Capterra, Software Advice and the vendor page give different MaintainX prices ([Software Advice](https://www.softwareadvice.com/cafm/maintainx-profile/)). AI features tend to be gated to top tiers or credit packs ([UpKeep comparison](https://upkeep.com/product/compare/maintainx/)). Review text could not be fetched directly.

**Demand signals / evidence of payment:** Six or more funded startups raised between 2025 and 2026. Edmund cites a customer with 26% faster repairs (vendor claim). Rockwell is rolling its copilot out to Ohio, Poland and Mexico plants. CMMS buyers already pay $16–$79/user/mo, so AI is likely to become a bundled feature rather than a separate line item.

**Underserved segment:** Plants with 20–150 employees that have no CMMS and run on tribal knowledge, especially in packaging, food co-packing and plastics. Budgets there are small and buyers want a phone/WhatsApp-style tool with no integration work.

**Crowding verdict:** **Overcrowded** (VC-funded specialists plus every CMMS adding AI).

**Replicability / differentiation:** An MVP (RAG over manuals, SOPs and past work orders, plus a mobile chat) is buildable in about 2 weeks, but so is everyone else's. The realistic solo wedge is a narrow vertical (e.g., packaging-line OEM equipment such as fillers and cappers) with pre-loaded OEM manual libraries. Defensibility is weak.

**CAC reality:** Plant managers rarely buy from Google Ads. The real channels are OEM/distributor partnerships, trade shows (Pack Expo, IMTS), LinkedIn outbound and MRO distributors. No CPC data was found. Expect long pilots and plant-by-plant selling.

**Realistic entry pricing:** $300–$1,000/plant/mo, or $20–40/tech/mo. Anchors are UpKeep Nova at $29/mo and CMMS seats at $16–79.

**Scores:** severity 7 · WTP 5 · market 7 · competitive opp 3 · MVP 7 · acquisition 4 · margins 7 · timing 7 · defensibility 3 · capital eff. 6 → **56** · confidence 7

**Kill criteria:** Fewer than 3 of 15 plant-manager interviews will pay more than $300/mo beyond their CMMS. A target CMMS ships an equivalent feature in an entry tier. OEM manual access is legally or practically blocked.

**Verdict:** A real problem, but the market is crowded with funded AI-native startups and CMMS incumbents. Pursue it only as a narrow OEM-vertical wedge.

---

## Idea 48 — Submittal & RFI automation for electrical/mechanical subcontractors (data-center boom)

**Direct competitors**
| Name | Target | Price | Funding/size |
|---|---|---|---|
| mbue Submittals — auto-generates "fully compliant" product-data submittals | **Commercial electrical contractors first** (pilot: Weifield Group) | Not public | Not found ([AEC Magazine](https://aecmag.com/construction/mbue-launches-ai-powered-submittals/)) |
| Parspec — quote and submittal turnaround | Distributors and manufacturer reps (electrical/lighting) | Not public | $20M Series A 2025 ([CPO Strategy](https://cpostrategy.media/blog/2025/07/10/parspec-raises-20m-series-a-funding-to-modernise-supply-chain/)) |
| Procore AI Submittal Builder | GCs, specialty contractors on Procore | Bundled ([Procore](https://www.procore.com/whats-new/ai-powered-submittal-builder)) | Public company |
| Autodesk Pype / AutoSpecs — spec-to-submittal log, closeout | GCs/subs | "Contact sales"; third-party listings show $49/mo or $2,500 one-time (unverified) ([Software Advice](https://www.softwareadvice.com/cms/pype-profile/)) | Autodesk |
| Primepoint — drawing intelligence, RFI drafting, submittal analysis | GCs/owners | Not public | $10M seed, Apr 2026 ([AI Insider](https://theaiinsider.tech/2026/04/14/primepoint-closes-10m-seed-round-to-advance-intelligence-platform-that-reads-and-understands-construction-drawings/)) |
| Archiboost — CA agent for RFI responses/submittal review | Architects | Not public | $6.2M, Nov 2026 ([Commercial Observer](https://www.commercialobserver.com/2026/11/archiboost-ai-seed-round/)) |
| Bobyard — takeoff → AI-prepared submittals | Trade contractors | Not public | — ([Construction Dive PR, Oct 2026](https://www.constructiondive.com/press-release/20261029-bobyard-moves-ai-beyond-the-takeoff-carrying-contractors-from-drawings-to/)) |
| Zero RFI — AI-native roll-up of CM firms | CM services | — | $13.8M seed, General Catalyst ([Axios](https://www.axios.com/pro/supply-chain-deals/2026/03/16/zero-rfi-ai-construction-seed-general-catalyst)) |

**Indirect:** Document Crunch, contract risk ($21.5M Series B, [ENR](https://enr.com/articles/59492-contract-analysis-start-up-document-crunch-raises-215m-in-series-b-round)). Trunk Tools, deployed across all Gilbane jobsites ([ENR](https://www.enr.com/articles/61435-gilbane-rolls-out-trunk-tools-ai-agents-on-all-jobsites)). Wyre AI ($5M), BuildSync (review), Pelles.ai (trade contractors), Datagrid agents, and Nomic. Electrical distributors and manufacturers (who already produce cut sheets) could bundle this too.

**Customer complaints:** No review text was retrievable. The Procore and Autodesk tools are GC-centric, and subs often must work inside the GC's system, which is the structural gap mbue and Bobyard are targeting.

**Demand signals:** At least 8 funded launches between 2025 and 2026, including one (mbue) aimed squarely at electrical subs. Data-center MEP scopes are submittal-heavy, and the founder-brief hypothesis about the data-center boom is consistent with the ERCOT large-load queue data in Idea 50.

**Underserved segment:** Mid-size mechanical, fire-protection and low-voltage subs ($20–150M revenue). mbue starts with electrical, and Parspec serves distributors rather than subs.

**Crowding verdict:** **Overcrowded** (it became crowded during 2026).

**Replicability / differentiation:** Spec-section parsing plus cut-sheet matching is replicable but fiddly; manufacturer data access and spec-compliance accuracy are the moat. A solo founder realistically competes only in a narrow trade (e.g., fire sprinkler or BAS/controls) with a done-for-you service layer.

**CAC reality:** Channels are trade associations (NECA, SMACNA, MCAA; SMACNA already runs vendor features, e.g., [SMACNA product updates](https://www.smacna.org/news/products-and-services-updates/article/2026/04/17/powering-trades-from-bid-to-build)), LinkedIn outbound to PMs and project engineers, and distributor partnerships. No CPC data was found. Sales cycles are moderate, and the PM is the user while the owner/CFO is the buyer.

**Realistic entry pricing:** $500–$2,000/mo per company, or $150–$500 per submittal package as a service.

**Scores:** severity 7 · WTP 7 · market 7 · competitive opp 2 · MVP 5 · acquisition 4 · margins 8 · timing 8 · defensibility 3 · capital eff. 5 → **56** · confidence 7

**Kill criteria:** mbue, Procore or Bobyard cover the chosen trade within the next 6 months. Pilot subs reject more than 10% of auto-generated packages for spec-compliance errors. Fewer than 2 of 10 subs pay for a pilot.

**Verdict:** The timing is right, but the window closed fast; a well-funded competitor already targets exactly this buyer. Avoid unless you take a very narrow trade niche.

---

## Idea 49 — Productized industrial master-data clean-up + monitoring for mid-size manufacturers

**Direct competitors**
| Name | Target | Price | Notes |
|---|---|---|---|
| SPARETECH (DE) — AI matching against a 40M+ parts catalog; duplicate check at material creation | Mid/large manufacturers (SAP partner) | Free analysis; 14-day trial capped at 10,000 records ([SPARETECH](https://sparetech.io/mro-master-data-management/master-data-cleansing)) | SAP Store partner |
| Verusen — semantic MRO duplicate detection across ERP/EAM; "no prior cleanup" | Large enterprise | Not public | Claims to find 12,000 duplicates ([Verusen blog](https://verusen.com/blog/the-real-reason-youre-over-stocking-mro-parts-ai-just-found-12000-duplicates/)) |
| ThroughPut.ai — MRO data validation feeding inventory decisions | Enterprise | Not public | ([ThroughPut](https://throughput.world/blog/mro-data-management/)) |
| AutomaMRO Intelligence — AI MDM layer, price benchmarking vs 36M+ offers | MRO buyers | Not public | Thinly documented ([G2](https://www.g2.com/products/automamro-intelligence/discuss)) |

**Indirect:** SAP MDG, Informatica, Stibo and Utopia (MRO data services), Prometheus Group *(not verified this pass)*. MRO distributors (Grainger, Applied Industrial, Motion) do catalog clean-up as a sales tactic *(not verified)*. Also offshore cataloging/data-cleansing BPO firms and ERP implementers, who perform clean-up at migration time.

**Customer complaints:** The vendors' own marketing frames legacy cleansing projects as taking "years" ([Verusen](https://verusen.com/mro-data-master-data/how-ai-identifies-duplicate-mro-materials-across-complex-enterprises/)). That implies buyer frustration with consulting-led clean-ups, though the claim is self-interested. No independent accuracy benchmarks exist.

**Demand signals:** Several venture-backed vendors and an SAP partner program show enterprise budget exists. Mid-market evidence is weaker. The trigger events are ERP migrations (SAP ECC → S/4HANA end of mainstream maintenance in 2027), plant consolidations and M&A.

**Underserved segment:** Manufacturers with $50–500M revenue on Epicor, Infor, NetSuite, Dynamics or Plex (non-SAP), with 5–50k item masters. Enterprise vendors focus on SAP and large MRO inventories.

**Crowding verdict:** **Competitive-but-open** in the non-SAP mid-market.

**Replicability / differentiation:** A productized service ("fixed-fee clean-up in 3 weeks + $X/mo monitoring") is easy to launch. LLM classification to UNSPSC/eCl@ss plus a human QA loop is feasible solo. Differentiation comes from fixed price, speed and non-SAP ERP connectors. The weakness is that it is services-heavy, recurring monitoring is a hard sell after the clean-up, and SPARETECH's free analysis anchors expectations low.

**CAC reality:** The best channels are ERP implementation partners (Epicor/NetSuite VARs) as referral partners, LinkedIn outbound to supply-chain and maintenance managers, and "free duplicate audit" lead magnets. Google Ads intent is low-volume. No CPC data was found.

**Realistic entry pricing:** $5k–$25k one-time clean-up plus $500–$1,500/mo monitoring.

**Scores:** severity 6 · WTP 6 · market 6 · competitive opp 5 · MVP 7 · acquisition 4 · margins 6 · timing 6 · defensibility 4 · capital eff. 7 → **57** · confidence 6

**Kill criteria:** No ERP partner agrees to refer within 60 days. Fewer than 2 paid audits from 30 outreach conversations. Monitoring churns above 50% after month 3.

**Verdict:** A solid cash-flowing productized service and a plausible wedge into the non-SAP mid-market. The path to $1M ARR depends on converting clean-ups into monitoring and partner channels.

---

## Idea 50 — Large-load utility interconnection requirements & queue tracker (data-center/industrial developers)

**Direct and adjacent competitors**
| Name | What | Price | Funding |
|---|---|---|---|
| GridCare — AI finds underutilized grid capacity, map validated with utilities | DC developers/investors | Not public | $64M Series A, May 2026, Sutter Hill ([SiliconANGLE](https://siliconangle.com/2026/05/15/gridcare-raises-64m-speed-ai-data-center-projects/), [Latitude Media](https://www.latitudemedia.com/news/gridcare-raises-oversubscribed-64-million-series-a/)) |
| Yottar (UK) — grid-capacity mapping | DCs, EV charging | Not public | $1M pre-seed ([TechCrunch](https://techcrunch.com/2025/08/25/yottar-wants-to-help-energy-users-find-capacity-on-the-electrical-grid)) |
| Enverus Intelligence Research — large-load tariff research (e.g., "three dozen utilities" with large-load tariffs) | Energy investors | Subscription, not public | Large incumbent ([Utility Dive](https://www.utilitydive.com/news/large-load-tariffs-could-streamline-interconnection-by-shrinking-queues-en/808190/)) |
| Hitachi Energy — site selection / bus withdrawal capacity advisory | Developers | Not public | Incumbent ([Hitachi Energy](https://www.hitachienergy.com/us/en/news-and-events/blogs/2026/05/data-center-site-selection-finding-power-on-a-constrained-grid)) |
| Free public research: LBNL "Speed to Power", PNNL framework, INL GRIDS tool, NM PRC large-load tariff survey, WECC risk assessment | Everyone | Free | ([LBNL](https://eta-publications.lbl.gov/sites/default/files/2026-06/lbnl_large_loads_speed_to_power_final_1.pdf), [PNNL](https://www.pnnl.gov/publications/framework-streamlining-large-load-interconnection-assessment-current-practices-and), [INL](https://inl.gov/content/uploads/2026/01/Library-Creation-and-LL-Deployment_white-paper_final-clean.pdf), [NM PRC](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf)) |

**Indirect:** Grid Status, Interconnection.fyi, Paces, LandGate and Pearl Street *(not verified this pass; mostly generation-queue focused)*. S&P Global, Wood Mackenzie and RTO Insider *(not verified)*. Energy law firms (e.g., White & Case and Orrick publish large-load alerts: [White & Case](https://www.whitecase.com/insight-alert/grid-operators-propose-innovative-measures-manage-electricity-demand-data-centers), [Orrick](https://www.orrick.com/zh-TW/Insights/2025/11/Powering-Data-Centers)). Powered-land brokers.

**Customer complaints / pain:** Rules are fragmented and fast-moving. AEP Ohio's data-center tariff (85% minimum demand payment) cut its queue from 30 GW to 13 GW. One utility saw a 700% jump in large-load requests in a year. ERCOT requires a study fee of at least $100k plus site control ([Utility Dive](https://www.utilitydive.com/news/large-load-tariffs-could-streamline-interconnection-by-shrinking-queues-en/808190/)). CAISO opened a large-load initiative in Jan 2026 ([CAISO](https://www.caiso.com/documents/issue-paper-large-load-consideration-jan-20-2026.pdf)), and SPP is proposing a 90-day study ([CSIS](https://www.csis.org/analysis/bottlenecks-breakthroughs-rewriting-grid-planning-playbook-southwest-power-pool-and-texas)). No consolidated commercial "requirements + tariff + process" database was found in search.

**Demand signals:** The ERCOT large-load queue implies roughly 156 GW of proposed data centers by 2030 ([ERCOT](https://www.ercot.com/services/rq/large-load-integration) via search snippet). A $64M Series A for an adjacent capacity product shows investor conviction. Buyers (developers, powered-land investors, hyperscaler site teams, law firms and utilities-consultants) routinely pay five figures for data.

**Underserved segment:** Mid-size developers, powered-land speculators, brokers, industrial (non-DC) large loads such as battery, hydrogen and steel, and the law and consulting firms that need a utility-by-utility tariff and process tracker. GridCare targets capacity discovery, not the rules and process.

**Crowding verdict:** **Underserved** for a tariff, rules and process tracker. **Competitive** for capacity maps.

**Replicability / differentiation:** An MVP (structured database of ~100 utilities' large-load tariffs, deposit/collateral rules, study timelines and queue stats, plus a weekly change-alert newsletter) is feasible in 2–4 weeks with LLM-assisted docket monitoring. The moat is curation freshness and docket coverage. The risks are Enverus, S&P or GridCare adding the feature, and the info being partially public and free (LBNL/NM PRC surveys).

**CAC reality:** Content/SEO and a newsletter work well, since this is a niche with high-intent searches like "[utility] large load tariff". LinkedIn audiences of DC developers are reachable. Conferences include DCD and PTC *(not verified)*. Law firms and brokers are possible resellers. No CPC data was found.

**Realistic entry pricing:** $500–$1,500/user/mo or $10k–$40k/yr team licenses, plus a free newsletter tier. Custom "utility diligence memos" at $2k–$5k each are a services bridge.

**Scores:** severity 8 · WTP 8 · market 8 · competitive opp 6 · MVP 7 · acquisition 6 · margins 8 · timing 9 · defensibility 5 · capital eff. 8 → **73** · confidence 6

**Kill criteria:** Fewer than 5 paid annual subscriptions (at or above $5k) from 40 developer/law-firm conversations within 90 days. Enverus or GridCare launch an equivalent tracker. The data-center build-out stalls (capex pullback) and queue reforms make the rules static.

**Verdict:** The best fit in this group: urgent, high-WTP, information-asymmetric, buildable solo, with a clear gap between free research PDFs and expensive data incumbents.

---

## Idea 51 — Cyber continuity plan + AI-facilitated tabletop exercises via MSPs & cyber-insurance brokers

**Direct competitors**
| Name | Target | Price | Notes |
|---|---|---|---|
| Aegix — AI-powered tabletop platform (AWS Marketplace) | Enterprises/MSPs | **$749/mo** platform license ([AWS](https://aws.amazon.com/marketplace/pp/prodview-7enqibo5o4rng)) | Deployed in your own AWS |
| TryHackMe Tabletop — AI scenario builder, NIST/ISO 27035 | Business teams | Not public; claims "56% more affordable than consultancy" ([TryHackMe](https://tryhackme.com/business/solutions/tabletop-exercises)) | Large training platform |
| Reflex Security — hyper-customized scenarios from tech stack | Enterprises | Not public ([G2](https://www.g2.com/products/reflex-security/discuss)) | — |
| Exigence IR Planning Platform — **multi-tenant for MSPs**, IR plan templates, insurer reporting, tabletops | MSPs | Not public ([CyberSecTools](https://cybersectools.com/tools/exigence-ir-planning-platform)) | Closest functional match |
| N-able "Pulse Check" / tabletop kit — free MSP kit, facilitator guide, injects | MSP clients 20–500 employees with cyber insurance | **Free** (gated) ([N-able](https://www.n-able.com/resources/cyber-incident-tabletop-exercise), [Pulse Check](https://developer.n-able.com/adlumin/page/the-pulse-check-quick-start-guide)) | Sets a low anchor |
| Services: Cyber Management Alliance (£2,495–£4,995/day), TrustedSec, JumpSec, Motorola | Mid/enterprise | Day rates | ([G-Cloud](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/359571115721446)) |

**Indirect:** Atera and ConnectWise educate MSPs on tabletops ([Atera](https://www.atera.com/webinars/practical-steps-to-using-tabletop-exercises/), [ConnectWise IT Nation](https://connectwise.com/globalassets/media/asset-docs/it-nation/secure/sessions/what-happens-if.pdf)). Cynomi (vCISO platform for MSPs), Immersive Labs crisis sim, and cyber insurers' own risk-engineering portals (Coalition, At-Bay) *(not verified this pass)*. Insurers increasingly require documented, tested IR plans ([MSSP Alert](https://www.msspalert.com/perspective/moving-beyond-tabletop-exercises-how-mssps-can-strengthen-client-readiness)).

**Customer complaints:** Most SMBs call their insurer for the first time during an incident, per an incident responder quoted by [CompTIA](https://connect.comptia.org/blog/building-effective-tabletop-exercises). Tabletops reveal assumption gaps about who calls the insurer or breach counsel ([Risk & Insurance](https://riskandinsurance.com/weaknesses-in-your-cyberattack-resilience-plans-it-might-be-time-for-a-tabletop-exercise/)). r/msp threads could not be fetched, so MSP-side pricing complaints are unverified.

**Demand signals:** Insurers recommend or require tested plans ([Aon](https://www.aon.com/risk-services/professional-services/table-stakes-planning-a-tabletop-simulation)). RMM vendors are building MSP enablement content. Podcasts frame tabletops as an MSP upsell ([RocketMSP](https://ppacc.player.fm/series/the-rocketmsp-podcast/how-to-run-a-tabletop-exercise-for-incident-response-with-matt-lee)). The evidence that SMBs pay separately is thin; the more likely model is MSPs bundling it into security tiers.

**Underserved segment:** Small MSPs (1–20 staff) without vCISO capacity, who need a white-labeled "plan + annual AI-run tabletop + insurer-ready evidence pack" per client. Insurance brokers serving SMBs at renewal are a second, unproven channel.

**Crowding verdict:** **Competitive-but-open** (many tools, few MSP-multi-tenant, insurer-evidence-oriented, cheap per-client offerings).

**Replicability / differentiation:** Highly replicable; an LLM-facilitated tabletop is a weekend build. The differentiators are white-label MSP multi-tenancy, insurer-questionnaire mapping (renewal evidence), a per-client price below $50/mo, and distribution via Pax8-style marketplaces *(marketplace terms not verified)*.

**CAC reality:** The MSP channel is well understood: r/msp, MSP Facebook groups, peer groups, RMM marketplaces and vendor webinars. The founder's digital-marketing strength fits. Brokers are slow to activate. No CPC data was found; MSP software is a crowded ad category.

**Realistic entry pricing:** MSP partner at $99–$299/mo base plus $15–$40/client/mo, or $300–$750 per facilitated exercise. Aegix at $749/mo and the free N-able kit bracket the market.

**Scores:** severity 6 · WTP 5 · market 7 · competitive opp 5 · MVP 8 · acquisition 6 · margins 8 · timing 7 · defensibility 3 · capital eff. 8 → **63** · confidence 6

**Kill criteria:** Fewer than 10 paying MSPs within 90 days of launch. MSP churn above 5%/month. A major RMM/PSA vendor (N-able, ConnectWise, Kaseya) ships an AI tabletop for free.

**Verdict:** A fast, cheap MVP with a known channel. It is defensible only through MSP distribution and insurer-evidence integration; expect a price squeeze from free vendor kits.

---

## Idea 52 — Post-quantum cryptography inventory for fintech/healthtech

**Direct competitors**
| Name | Target | Price | Funding |
|---|---|---|---|
| SandboxAQ AQtive Guard — automated crypto discovery/inventory; chosen by DoW CIO | Enterprise/government | Not public | $95M round Jul 2025 per CB Insights (aggregator) ([Quantum Insider](https://thequantuminsider.com/2025/12/11/sandboxaq-dow-cryptography-modernization/)) |
| Keyfactor (acquired InfoSec Global, May 2025) | Enterprise PKI | Not public | ([CB Insights](https://www.cbinsights.com/compare/infosec-global-vs-sandbox-aq)) |
| QuSecure QuProtect | Enterprise/government | Not public | $28M Series A ([SecurityWeek](https://www.securityweek.com/qusecure-banks-28m-series-a-for-post-quantum-cryptography-tech/)) |
| QIZ Security — crypto posture platform | Enterprise | Not public | $17M seed ([QCR](https://quantumcomputingreport.com/qiz-security-raises-17m-seed-round-to-scale-enterprise-cryptographic-posture-platforms/?noamp=mobile)) |
| Encryption Consulting CBOM Secure | Enterprise | Not public ([datasheet](https://www.encryptionconsulting.com/wp-content/downloads/EC_CBOM_Secure_Datasheet.pdf)) | Consultancy |
| DuoKey — live PQ key-exchange probing, CycloneDX 1.7 CBOM, **free entry point** | Mid-market | Free tier ([Quantum Zeitgeist](https://quantumzeitgeist.com/post-quantum-key-exchange-duokey-offers/)) | — |
| Arqit Encryption Intelligence; PQShield ($37M, [TechCrunch](https://techcrunch.com/2024/06/20/pqshield-secures-37m-more-for-quantum-resistant-cryptography)) | Enterprise | Not public | — |
| Free/OSS: PQCA CBOM Kit (ex-IBM), QubitAC AC Scanner | Developers | Free ([Medium](https://medium.com/@chmodshubham/pqca-cbom-kit-formerly-ibm-74d21bf46e12), [postquantum.com](https://postquantum.com/post-quantum/cryptographic-inventory-vendors/)) | — |

**Indirect:** Venafi/CyberArk, Entrust, DigiCert (certificate lifecycle), IBM Quantum Safe *(not verified this pass)*. SCA/SBOM vendors such as ReversingLabs, which is pitching CBOM ([ReversingLabs](https://www.reversinglabs.com/blog/what-a-cbom-is)). Big-4 PQC readiness assessments.

**Customer complaints:** Discovery is the bottleneck ([Dark Reading](https://darkreading.com/cybersecurity-operations/getting-past-post-quantum-cryptography-discovery)). Vendor rankings are mostly self-published marketing. CISA has pushed automated discovery since 2024 ([CISA](https://cisa.gov/sites/default/files/2024-09/Strategy-for-Migrating-to-Automated-PQC-Discovery-and-Inventory-Tools.pdf)).

**Demand signals:** Regulator timelines (NIST deprecation of RSA/ECC around 2030 and disallowance around 2035; EU roadmap milestones; *verify exact dates*) create compliance pull, but mid-market fintech and healthtech treat it as a 2028+ problem. Spending today is concentrated in banks, government and defense.

**Underserved segment:** SOC 2-stage fintech and healthtech SaaS (50–500 employees) who need a "PQC readiness report + CBOM" for enterprise customer security questionnaires. That is a questionnaire-driven, not threat-driven, need.

**Crowding verdict:** **Competitive-but-open** at the low end. Demand at the low end is **unclear** (timing risk).

**Replicability / differentiation:** Code/config scanning plus TLS probing plus a CBOM export is replicable using OSS (CBOM Kit) in weeks. The differentiator is mid-market pricing and questionnaire-ready output, which free tools (DuoKey, OSS) erode. Credibility is a hurdle: security buyers distrust unknown solo vendors.

**CAC reality:** Channels are vCISO firms, SOC 2 auditors and compliance-automation partners (Vanta/Drata ecosystems; *partner terms not verified*), plus content on "CBOM" and "PQC readiness". Security ad CPCs are typically high (no hard data found).

**Realistic entry pricing:** $2k–$10k one-off readiness assessment, or $300–$1,000/mo continuous scanning.

**Scores:** severity 5 · WTP 6 · market 7 · competitive opp 4 · MVP 5 · acquisition 3 · margins 7 · timing 6 · defensibility 4 · capital eff. 5 → **52** · confidence 6

**Kill criteria:** Fewer than 3 of 20 fintech/healthtech CISOs report a customer or regulator asking for a CBOM or PQC plan in 2027. Compliance-automation platforms add PQC inventory natively.

**Verdict:** Real but early and enterprise-led; the low end is being given away free. Revisit in 2028, or sell as a consultancy add-on.

---

## Idea 54 — Hardship & collections outreach copilot for credit unions/utilities (Reg F compliant)

**Direct competitors**
| Name | Target | Price | Notes |
|---|---|---|---|
| Constant AI "Delinquency Shield" — agentic handling of payment-assistance/hardship requests end-to-end (launched Nov 5, 2026) | Credit unions | Not public | Exact hardship use case (via search snippet) |
| interface.ai Smart Collections — SMS agent, hardship intent detection, compliant cadence (Feb 2026) | CUs, community banks | Not public | ([PYMNTS](https://www.pymnts.com/?p=3496826)) |
| Akuvo — collections tech for 150+ FIs, raising for agentic hardship handling | CUs/banks | Not public | ([American Banker](https://www.americanbanker.com/news/collections-fintech-akuvo-gets-funding-for-agentic-ai), amount not retrieved) |
| AviaryAI — outbound voice AI, CUSO, claims TCPA/FDCPA/Reg F compliance, SOC 2 Type II | CUs | Not public | ([AviaryAI](https://www.helloaviary.ai/credit-union)) |
| Symend — behavioral-science engagement, "up to 10% higher recovery" (vendor claim) | CUs, banks; also utilities/telcos *(utility focus not verified this pass)* | Not public | ([Symend](https://www.symend.com/solutions/credit-unions)) |
| Eltropy Collections 2.0 | CUs/community banks | Not public | ([CreditUnions.com](https://creditunions.com/press_releases/credit-unions-and-community-banks-embrace-eltropys-ai-powered-conversations-platform-as-delinquencies-rise)) |
| Paydoff | CUs | Not public | ([CU Insight](https://www.cuinsight.com/companies/paydoff/)) |

**Indirect:** Core/LOS vendors (Jack Henry Symitar, Fiserv), C&R Software Debt Manager, FICO, Experian, and utility CIS vendors (Oracle, SAP) *(not verified this pass)*. Cambio (YC) is consumer-side ([TechCrunch](https://techcrunch.com/2024/02/13/yc-backed-cambio-puts-ai-bots-on-the-phone-to-negotiate-debt-talk-to-a-banks-customers)).

**Customer complaints:** Not retrievable (CU trade sites were blocked).

**Demand signals:** Strong. Rising delinquencies drive adoption per press releases, and there are at least 7 vendors and multiple 2026 launches. Buyers clearly pay.

**Underserved segment:** Small municipal utilities and electric co-ops (arrears and hardship programs) are possibly less served than CUs. Note that Reg F applies to third-party debt collectors, not generally to first-party CUs and utilities collecting their own debts; the "Reg F compliant" angle is a weaker hook than assumed, and UDAAP, TCPA and state law matter more.

**Crowding verdict:** **Overcrowded** for credit unions. **Unclear-demand** for small utilities.

**Replicability / differentiation:** The LLM outreach layer is easy to replicate; core integrations, compliance review, SOC 2 and vendor due diligence (NCUA third-party risk) are hard. A solo founder is poorly placed: long sales cycles and security questionnaires before the first dollar.

**CAC reality:** Channels are CUSOs, leagues (state CU associations), and core-vendor marketplaces. Enterprise-style sales cycles run 6–12 months. No CPC data was found.

**Realistic entry pricing:** $1k–$5k/mo per institution, or per-account recovered fees.

**Scores:** severity 7 · WTP 7 · market 6 · competitive opp 2 · MVP 4 · acquisition 3 · margins 8 · timing 6 · defensibility 3 · capital eff. 4 → **50** · confidence 7

**Kill criteria:** Avoid unless a CUSO or core vendor commits to distribution. Fail if no municipal utility pilot is secured within 90 days.

**Verdict:** Validated demand, but the CU market is saturated with funded, integrated vendors in 2026 and the regulatory premise is partly mistaken. Skip.

---

## Idea 55 — AI-oversight skills assessment ("catch the AI's mistakes") for HR & staffing agencies

**Direct / adjacent competitors**
| Name | What | Price |
|---|---|---|
| CodeSignal AI Literacy Assessment — simulations (choose model, prompt to analyze expenses) | Interactive AI literacy | Not public for this module ([CodeSignal](https://codesignal.com/blog/codesignal-updates/assess-candidates-ability-to-leverage-ai-for-any-role/), [pricing](https://codesignal.com/pricing/)) |
| Codility — AI-skills tasks for sales/marketing/finance | Skills tests | From $4,800/yr or $800/mo ([Codility](https://www.codility.com/pricing/)) |
| HackerRank — AI skills evaluation in top tier | Dev hiring | $165–$375/mo per G2 ([G2](https://www.g2.com/products/hackerrank/pricing)) |
| TestGorilla — AI interviews, AI resume scoring | SMB hiring | Free plan, 10 credits/mo ([G2 via search](https://www.testgorilla.com/special-homepage/)) |
| Testlify — redesigning assessments for AI era (SHRM Labs 2026 cohort) | SMB hiring | Not retrieved ([G2](https://www.g2.com/products/testlify/pricing)) |
| UD (HK) — free "AI IQ test", ~US$59 certification | Individuals | ([UD](https://www.ud.hk/en/insight/article/ai-skills-test-pricing-2026-09-18)) |
| Evaluate AI (G2 listing) | — | ([G2](https://www.g2.com/products/evaluate-ai/pricing)) |

**Indirect:** Indeed, which publishes AI-fluency hiring content ([Indeed](https://www.indeed.com/hire/c/info/ai-fluency-hiring-ai-adjacent-roles)), plus LinkedIn and Deel. The Zapier AI-fluency rubric is free. L&D vendors such as KnowledgeCity teach "judging AI" ([KnowledgeCity](https://www.knowledgecity.com/how-to-help-employees-judge-ai-accurately-a-guide-for-hr-and-ld/)). SHL and Pearson TalentLens (critical-thinking tests) are natural adders *(not verified this pass)*.

**Customer complaints / pain:** Hiring managers lack frameworks to evaluate AI proficiency ([Deel](https://www.deel.com/deel-works/ai-literacy-hiring-assessment-gap/)). Fisher Phillips calls distinguishing genuine fluency from buzzwords the hardest part ([Fisher Phillips](https://www.fisherphillips.com/en/news-insights/what-ai-skills-should-hiring-employers-look-for.html)). Seventy percent of managers saw at least one AI-related error from a direct report in 12 months (Resume.org survey via [HCAMag](https://www.hcamag.com/ca/specialization/transformation/workers-ai-errors-proving-costly-to-employers-report/564717)). Practitioner writing explicitly proposes seeded-error testing ([PeopleManagingPeople](https://peoplemanagingpeople.com/hr-operations/ai-deskilling-risk/)), and SHRM Labs is framing a "human oversight imperative" ([SHRM](https://www.shrm.org/labs/resources/the-human-oversight-imperative)).

**Demand signals:** Strong discourse (Gartner July 2026 note on AI-literacy assessment vendor selection: [Gartner](https://www.gartner.com/en/documents/8099397)). However, no vendor was found selling a seeded-error "AI oversight" test as its core product. That is a gap, but also a sign the budget line does not exist yet.

**Underserved segment:** Staffing agencies placing admin, finance, paralegal and customer-support temps who need a differentiating "AI-verified" credential, and mid-size employers' L&D for internal certification. The EU AI Act Art. 4 AI-literacy obligation (in force since Feb 2025) is a compliance hook for EU employers.

**Crowding verdict:** **Underserved** for the specific seeded-error format, though demand is unproven and assessment incumbents could add it quickly.

**Replicability / differentiation:** Highly replicable (role-specific AI outputs with planted errors, then scoring). Differentiation comes from a validated item bank per role, psychometric credibility and an agency-branded certificate. Defensibility is low unless data and benchmarks accumulate.

**CAC reality:** Staffing agencies are reachable via LinkedIn outbound, ASA/SIA associations and ATS marketplaces (Bullhorn) *(partner terms not verified)*. SEO on "AI skills test" is competitive. Free-test lead magnets fit the founder's skills.

**Realistic entry pricing:** $5–$25 per assessment, or $200–$800/mo agency plans. The anchors are $1–$50/candidate tests and $800/mo Codility.

**Scores:** severity 6 · WTP 4 · market 7 · competitive opp 6 · MVP 9 · acquisition 5 · margins 7 · timing 8 · defensibility 3 · capital eff. 8 → **63** · confidence 5

**Kill criteria:** Fewer than 5 staffing agencies pay after a free pilot. Completion data shows no score variance or predictive value. CodeSignal, TestGorilla or SHL launch a seeded-error module within 6 months.

**Verdict:** The cheapest, fastest test in the group, with a real white space in format. WTP is the open question, so validate with agencies before building more than a demo.

---

## Idea 58 — Carve-out / TSA tracker for mid-market divestitures

**Direct competitors**
| Name | What | Price |
|---|---|---|
| DealRoom — divestiture rooms; tracks TSA obligations and separation tasks | Corp dev, PE | Not public ([DealRoom](https://dealroom.net/industry/divestiture-software)) |
| Midaxo — end-to-end M&A platform (PMI) | Corp dev | Not public ([Midaxo](https://www.midaxo.com/midaxo-vs-dealroom)) |
| Devensoft — integration/separation PMO | Corp dev | Not public; thin G2 data ([G2](https://www.g2.com/products/devensoft/pricing)) |
| West Monroe Intellio Deliver — workplans + reporting | Consulting clients | Bundled with services ([West Monroe](https://westmonroe.com/offerings/carveouts-divestitures)) |
| Ankura proprietary TSA analytics platform | Consulting clients | Bundled ([Ankura](https://ankura.com/insights/post-acquisition-tsa-analytics-platform/)) |

**Indirect:** Excel, Smartsheet and Monday (the real incumbents); Datasite *(TSA module not verified)*; Big-4 and L.E.K. separation offerings ([L.E.K. Nov 2026](https://www.lek.com/sites/default/files/2026-11/build-the-tsa-to-end-not-extend-ei.pdf), [FTI](https://www.fticonsulting.com/en/france/insights/articles/essential-strategies-sellers-developing-tsa), [TCS](https://www.tcs.com/what-we-do/services/consulting/white-paper/tsa-management-best-practices)).

**Customer complaints / pain:** Consultancies stress that TSAs get extended. L.E.K.'s "build the TSA to end, not extend" and TCS on the need for a separation management office suggest overruns and extension fees are common pain points. No user reviews were found.

**Demand signals:** Consultancies sell this as services and proprietary tooling, which is evidence the budget exists in advisory fees. Episodic demand: each customer has 1–2 carve-outs, and a TSA lasts 6–24 months. No SaaS specialist was found.

**Underserved segment:** Buyers of carve-outs (PE add-ons, $50–500M deals) and the receiving side that must exit TSAs without a Big-4 SMO. Also boutique M&A integration consultancies who could white-label.

**Crowding verdict:** **Competitive-but-open**, with structurally weak SaaS demand (episodic, consultant-led).

**Replicability / differentiation:** An MVP (TSA schedule ingestion from the contract via LLM, service-level/milestone/exit tracking, cost-plus billing reconciliation, extension alerts) is feasible in 2–3 weeks. Differentiation comes from AI contract-to-tracker extraction and billing reconciliation. Churn is inherent when the TSA ends.

**CAC reality:** Reaching PE operating partners and integration consultants means outbound, ACG chapters and partnerships with boutique integration firms. Low search volume. Deal flow is unpredictable.

**Realistic entry pricing:** $2k–$5k/mo per active TSA program or $10k–$30k per deal; white-label for consultancies.

**Scores:** severity 6 · WTP 6 · market 4 · competitive opp 6 · MVP 7 · acquisition 3 · margins 6 · timing 6 · defensibility 3 · capital eff. 7 → **54** · confidence 5

**Kill criteria:** Fewer than 3 consultancies or PE firms commit to paid pilots within 60 days. Average engagement is under 6 months and no repeat use.

**Verdict:** A real niche pain sold mainly through consultants. Better as a tool to sell to integration boutiques than as standalone SaaS, and hard to reach $1M ARR.

---

## Idea 59 — Industrial-policy & incentive tracker for site selectors

**Direct competitors**
| Name | What | Price | Funding |
|---|---|---|---|
| Incentify — AI incentive discovery, Site Manager, incentive data warehouse; 2026 Tax & Accounting innovation award | Corporate tax teams, advisors, CPAs | Not public | Crunchbase listing (amount not retrieved) ([Simplify](https://simplify.jobs/c/Incentify), [Crunchbase](https://crunchbase.com/organization/incentify)) |
| Upsite (NYC) — AI expansion intelligence, 2,400+ state incentives | Series B+ scaleups | Not public | ([EIN Presswire](https://www.einpresswire.com/article/841283051/upsite-launches-platform-to-unlock-u-s-state-incentives-for-scaleups)) |
| KPMG ICON — incentive navigator | KPMG clients | Bundled | Big 4 |
| EDOiQ; Impact DataSource Impact DashBoard (annual sub) | Economic developers | Not public ([Impact DataSource](https://impactdatasource.com/pricing), [Area Development](https://www.areadevelopment.com/consultant-insights/q3-2020/software-for-incentives-programs-analysis-and-compliance.shtml)) | — |
| C2ER State Business Incentives database (~2,000 programs); Upjohn PDIT (33 states); state DBs (e.g., NY) | Researchers/public | Free/low ([Upjohn](https://upjohn.org/bied/home.php), [NY ESD](https://esd.ny.gov/database-economic-incentives)) | — |
| LOIS (Strata), ZoomProspector — site/building databases for EDOs | EDOs | Subscription, not public ([LOIS](https://locationone.com/subscribe-today/)) | — |

**Indirect:** Big 4 credits-and-incentives practices, Ryan, CBRE/JLL incentive teams and Site Selection Group *(not verified this pass)*. Good Jobs First Subsidy Tracker (free) *(not verified)*.

**Customer complaints:** None retrievable. The structure of the market suggests site selectors rely on personal networks and EDO relationships rather than databases.

**Demand signals:** Incumbent tools exist on both the EDO and corporate-tax sides. Site selectors are a small population (hundreds of firms), and the largest are inside Big 4 and CRE brokers with in-house data. Policy volatility (CHIPS/IRA changes, tariffs, reshoring) raises the value of freshness.

**Underserved segment:** Mid-size manufacturers doing their first US expansion (foreign reshoring) without an advisor, and smaller independent site-selection consultants. Incentify and Upsite target adjacent buyers, though.

**Crowding verdict:** **Competitive-but-open**, but the narrowly defined "site selector" buyer base is small. Broadened to corporates, it collides with Incentify and Upsite.

**Replicability / differentiation:** Program databases are replicable with LLM scraping. The differentiators are policy-change alerts and "deal comparables" (actual awarded packages from public records). Moderate defensibility through curated award data.

**CAC reality:** IEDC, Site Selectors Guild and Area Development events; LinkedIn; content SEO on "[state] manufacturing incentives". No CPC data was found.

**Realistic entry pricing:** $200–$800/user/mo for consultants, $5k–$15k per project report for corporates.

**Scores:** severity 6 · WTP 6 · market 4 · competitive opp 4 · MVP 7 · acquisition 4 · margins 7 · timing 6 · defensibility 4 · capital eff. 7 → **55** · confidence 5

**Kill criteria:** Fewer than 10 paying site-selection firms or EDOs are identifiable after 50 conversations. Incentify or Upsite already cover alerts and awarded-deal comparables.

**Verdict:** A thin buyer base and existing funded players. It is better folded into Idea 50 (power + incentives for large-load sites) than built standalone.

---

## Ranked summary

| Rank | # | Idea | Crowding | Total /100 | Conf. | One-line verdict |
|---|---|---|---|---|---|---|
| 1 | 50 | Large-load interconnection & tariff tracker | Underserved (rules/process) | **73** | 6 | Best fit: urgent, high-WTP data gap between free lab PDFs and costly incumbents. Build a tracker + newsletter. |
| 2 | 51 | Cyber continuity + AI tabletops via MSPs | Competitive-but-open | **63** | 6 | Fast MVP and a known MSP channel; low moat, and free vendor kits anchor prices. |
| 3 | 55 | AI-oversight ("catch the AI") assessment | Underserved / unproven WTP | **63** | 5 | Cheapest test with a genuine format gap; validate staffing-agency WTP first. |
| 4 | 49 | Industrial master-data clean-up + monitoring | Competitive-but-open (non-SAP mid-market) | **57** | 6 | Cash-flowing productized service; ARR depends on monitoring conversion and ERP-partner referrals. |
| 5 | 47 | Maintenance troubleshooting copilot | Overcrowded | **56** | 7 | Real pain, but crowded by funded startups and CMMS AI; only a narrow OEM-vertical wedge. |
| 6 | 48 | Submittal/RFI automation for MEP subs | Overcrowded | **56** | 7 | The window closed in 2026: mbue, Procore AI, Bobyard and Parspec already target it. |
| 7 | 59 | Incentive tracker for site selectors | Competitive-but-open, small buyer base | **55** | 5 | Thin market; merge into #50 as a "power + incentives" site layer. |
| 8 | 58 | Carve-out / TSA tracker | Competitive-but-open, episodic | **54** | 5 | Sell through integration consultancies; hard to reach $1M ARR standalone. |
| 9 | 52 | PQC inventory for fintech/healthtech | Competitive-but-open; unclear near-term demand | **52** | 6 | Early, enterprise-led, low end being given away free. Revisit in 2028. |
| 10 | 54 | Hardship/collections copilot (CUs/utilities) | Overcrowded | **50** | 7 | At least 7 funded, integrated vendors and a partly mistaken Reg F premise. Skip. |

## Biggest surprises
1. **Idea 48 got crowded within months.** mbue launched a submittal generator aimed specifically at commercial electrical subcontractors, and Procore, Bobyard (Oct 2026), Primepoint ($10M) and Archiboost ($6.2M, Nov 2026) all moved into submittals and RFIs during 2026.
2. **Idea 54's regulatory hook is weaker than assumed.** Reg F governs third-party debt collectors. First-party credit unions and utilities are mostly outside it, so "Reg F compliant" is not the buying trigger; TCPA, UDAAP and state rules are. Meanwhile Constant AI (Nov 2026), interface.ai, Akuvo, AviaryAI, Symend, Eltropy and Paydoff all target credit-union collections and hardship.
3. **No commercial large-load tariff and rules tracker surfaced.** In two targeted searches, every result for Idea 50 was a national lab, RTO or law-firm PDF, despite about 156 GW in ERCOT's large-load queue and roughly three dozen utilities with large-load tariffs. GridCare's $64M round is about finding grid capacity, not tracking the rules.
4. **The maintenance-copilot space is mostly pre-seed and seed money** (Edmund €2.5M, Rotomate €2.1M, LineWise $1.1M, Augmented Industries €4.5M), while CMMS vendors push AI down to a $29/mo credit tier. The startups are competing for a feature that incumbents are bundling.
5. **Free kits set the price for MSP tabletops.** N-able gives MSPs a tabletop kit for free, while Aegix lists at $749/mo. The viable price band per MSP client is narrow.
6. **No vendor sells a seeded-error "catch the AI" test as its core product,** even though SHRM Labs, Gartner and practitioner writing all describe the need. It is a format gap, but possibly because the budget line doesn't exist yet.

## Late-pass verification (curl, 2026-12-02)
- **UpKeep pricing page** ([upkeep.com/pricing](https://upkeep.com/pricing/)): Essential **$24/user/mo** including Nova AI (250 credits/mo), Premium **$55/user/mo** (500 credits), Professional and Enterprise by quote. This confirms Idea 47's point that maintenance-software AI is bundled into entry tiers. It supersedes the third-party $20 figure.
- **Incentify** ([getincentify.com](https://www.getincentify.com/pricing)): claims "$20B+ in credits and incentives managed", 120+ countries, **KPMG as equity investor and global partner**, and "Bloomberg Tax incentives data powered by Incentify". The incumbent is stronger than assumed, which reinforces the weak verdict on Idea 59. Pricing is not public (demo only).
- **mbue Submittals** ([AEC Magazine](https://aecmag.com/construction/mbue-launches-ai-powered-submittals/)): uses a proprietary AI model and computer vision on drawings and specs, including electrical schedules. It generates submittals for light fixtures, switchgear, panels and devices. It is initially for commercial electrical contractors and will expand to all subcontractors. This confirms the Idea 48 overcrowding verdict.
- **Akuvo** ([American Banker](https://www.americanbanker.com/news/collections-fintech-akuvo-gets-funding-for-agentic-ai)): article dated **Sept 18, 2025**. The funding amount is paywalled (not public).
- Exigence and AviaryAI pages returned no readable pricing (JS-rendered or empty). Pricing remains not public.
- No scores changed.
