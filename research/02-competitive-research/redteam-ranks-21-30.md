# Light red-team pass: ideas ranked 21–30 (written 2026-12-02)

**Method.** I took the starting scores from `research/00-progress/final_rankings.json`, which match the competitive-research files. I then ran 15 web searches and curl fetches looking for competitors, incumbent features and regulatory facts that the earlier pass missed. Evidence labels: **[V-curl]** means I fetched the page and read it. **[S]** means the claim comes from a search-result summary and the page itself was not read. Treat [S] items as leads to check. The weighted score is Σ(score × weight)/10, out of 100. As with the top 20, every idea lost points. Funded competitors and incumbents shipping the same feature caused most of the losses.

| ID | Idea | Before | Red-teamed |
|---|---|---|---|
| 13 | Tariff surcharge / refund pass-through ledger | 59.5 | 52.0 |
| 64 | Immigration case-prep copilot | 59.0 | 54.5 |
| 48 | Submittal & RFI automation for MEP subs | 58.5 | 53.0 |
| 11 | SMB collections / AR agent | 58.0 | 52.5 |
| 07 | Right-to-a-human QA / mystery-shopper bots | 58.0 | 52.5 |
| 02 | Shadow-AI & agent inventory | 57.5 | 51.5 |
| 47 | Maintenance troubleshooting copilot | 57.5 | 53.5 |
| 28 | Submission-intake copilot for MGAs | 57.5 | 53.5 |
| 49 | Industrial master-data clean-up + monitoring | 57.5 | 53.5 |
| 05 | Agent output QA desk | 57.0 | 53.0 |

---

## Idea 13 — Tariff surcharge & landed-cost repricing engine (pivot: surcharge & refund pass-through ledger)
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 6 | 6 | Unchanged. The pass-through class actions are real, but the exposure falls mostly on importers of record (IORs: the party that files the import and pays the duty) and on large retailers. |
| Willingness to pay (15) | 5 | 4 | Refunds go to the IOR, which is often not the distributor. Many SMB distributors therefore hold no refund that a ledger would track. Rerivo sells a repricer for $24. |
| Market size/growth (15) | 6 | 5 | The ledger need is one-off and forensic: rebuild 2025 entries once. It is not a recurring need, and the refund tail is shrinking month by month. |
| Competitive opportunity (10) | 6 | 5 | Reform offers a refund calculator, Deloitte sells "Tariff Vision" and Pricefx markets surcharge line items. Law firms and Big-4 firms own the litigation-driven reconstruction work. |
| MVP speed/feasibility (10) | 8 | 7 | A defensible ledger needs entry-level data (entry numbers, HTS codes, duty paid) traced to SKU cost and then to customer invoices. That mapping is messy per ERP. |
| Acquisition feasibility (10) | 5 | 4 | Buyers with real exposure will turn first to their customs lawyer or accountant rather than to a SaaS tool. |
| Margins/recurring (10) | 7 | 6 | A clean-up project, followed by low-value monitoring. |
| Timing (5) | 5 | 5 | Urgent now: the §2636(i) limit may run out as early as Feb 2027. After that the need decays quickly. |
| Defensibility (5) | 3 | 2 | ERPs and pricing tools can add an "authority tag" on surcharges. |
| Capital efficiency (5) | 8 | 8 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 1 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 5 |

- Refund rights sit with the IOR. Any pass-back to distributors or customers depends on the contract and on the surcharge wording, and nothing makes it automatic. Advisers say pass-through has to be traced transaction by transaction using entry numbers, HTS codes and duty amounts. That is a consulting-style reconstruction job. [S] https://www.supplychainbrain.com/technology/sc-finance-revenue-management/blog/15882093/preparing-for-tariff-refunds-starts-with-rebuilding-the-data ; https://www.mdm.com/?p=437053 (MDM: "The Tariff Pricing Hangover Distributors Must Fix Before 2027")
- Incumbents already promote the surcharge workflow. Epicor's 2026 guidance tells distributors to append duty fees to quotes and invoices automatically. Pricefx says its AI pricing agents detect surcharge shifts. [S] https://www.epicor.com/en/blog/supply-chain-management/managing-tariff-pressure-in-2026-cost-pricing-and-compliance-challenges-for-distributors/ ; https://www.businesswire.com/news/home/20250115113813/en
- Adjacent tools the earlier pass missed: Reform's Tariff Refund Calculator, which takes uploaded entry summaries; Deloitte's Tariff Vision refund-planning service; and UPS, which as an IOR reconciles CBP refunds before paying customers. [S] https://www.reformhq.com/blog/turn-the-tariff-ruling-into-recoverable-cash-introducing-reforms-tariff-refund-calculator ; https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/solutions/2026/ieepa-scenario-planning-refund-actions.pdf ; https://www.ups.com/ca/en/fragments/ieepa-faq
- Suppliers report that passing refunds down the chain is "unrealistic" in practice (PPAI). That is evidence of pain, but it also suggests many firms will simply not attempt reconciliation. [S] https://www.ppai.org/media-hub/unrealistic-the-complicated-supplier-perspective-of-passing-down-tariff-refunds/
- None of my searches found a dedicated SaaS "surcharge ledger", so the niche is open. It also looks like a 6–12-month window rather than a company.

**Verdict:** A short-lived forensic need best sold as a fixed-fee service through customs brokers and CPAs. It does not justify a SaaS company.

---

## Idea 64 — Immigration case-prep copilot (one case type: O-1/EB-1/NIW or RFE responses)
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. Reports that USCIS's AI-assisted adjudication is raising RFE (request for evidence) and denial rates support the pain. |
| Willingness to pay (15) | 6 | 5 | MeritDraft sells exactly the O-1/EB-1A/NIW drafting wedge at **$79 per petition with no subscription**, which anchors prices low. |
| Market size/growth (15) | 5 | 5 | Unchanged: a niche of roughly 16k AILA members. |
| Competitive opportunity (10) | 3 | 2 | Both proposed wedges are taken. MeritDraft and EB1AExperts' LevelUp cover O-1/EB-1/NIW. Visalaw (2026 release notes) and Drafty AI cover RFE responses, and Visalaw also does asylum declarations. INSZoom and Visalaw have integrated. |
| MVP speed/feasibility (10) | 7 | 7 | Unchanged. |
| Acquisition feasibility (10) | 6 | 5 | AILA channels are now contested by several AI vendors exhibiting at AILA 2026. |
| Margins/recurring (10) | 8 | 7 | Per-petition pricing is spreading, which weakens recurring revenue. |
| Timing (5) | 5 | 6 | Rising RFE rates under AI-assisted adjudication add urgency. |
| Defensibility (5) | 3 | 2 | MeritDraft is already grounded in a 5,000+ AAO-decision corpus. |
| Capital efficiency (5) | 8 | 8 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 5 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 6 |

- **MeritDraft** is aimed at solo immigration attorneys and paralegals. It drafts O-1 and EB-2 NIW support letters, narratives and exhibit lists from a CV, priced at $79 per petition. It claims grounding in 5,000+ published AAO decisions and zero data retention. This is exactly the proposed niche. [V-curl] https://meritdraft.com/
- **Visalaw.ai** added an "RFE Response" case type and an "Asylum Applicant Declaration" case type in its 2026 updates, which removes the RFE wedge. [V-curl] https://intercom.help/visalawai/en/articles/15565688-what-s-new-in-visalaw-2-0-june-2026
- **Mitratech INSZoom and Visalaw AI** partnered so that case data flows into drafting "to reduce RFEs", and demoed it at AILA 2026. Incumbent case-management software now ships with AI drafting attached. [S] https://mitratech.com/resource-hub/blog/inszoom-and-visalaw-ai-are-partnering-to-reduce-rfes-with-better-immigration-petition-drafting/
- Other drafters: Drafty AI (RFE responses, hardship waivers, asylum), EB1AExperts LevelUp (EB-1A/NIW/O-1A case building) and Toorey (RFE). [S] https://www.g2.com/products/drafty-ai/reviews ; https://eb1aexperts.com/levelup-unlocked-whats-new-whats-better-whats-next ; https://toorey.com/blogs/rfe-response-management-how-immigration-firms-handle-requests-for-evidence-without-losing-time/
- Demand tailwind: Cozen (2026) reports that agencies' expanding use of AI is driving higher RFE and denial rates. [S] https://www.cozen.com/news-resources/publications/2026/growing-use-of-artificial-intelligence-in-u-s-immigration-adjudications-is-driving-higher-rfe-and-denial-rates

**Verdict:** Still the best founder fit in its group, but both named wedges now have $79-per-case or bundled competitors. It needs a narrower, unserved case type such as VAWA/U-visa or consular processing, or it should be skipped.

---

## Idea 48 — Submittal & RFI automation for MEP subcontractors
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. |
| Willingness to pay (15) | 7 | 6 | Submittals are now bundled into takeoff and project-management (PM) tools (Bobyard, Buildertrend, Procore), so a standalone budget is shrinking. |
| Market size/growth (15) | 7 | 7 | Unchanged. |
| Competitive opportunity (10) | 2 | 1 | Bobyard launched AI-prepared submittals for MEP trades in Oct 2026. Remarcable moved into mechanical/plumbing and joined MCAA. Buildertrend added AI Submittals. |
| MVP speed/feasibility (10) | 5 | 4 | To compete, the product must read drawings, and Bobyard's in-house models set that bar. |
| Acquisition feasibility (10) | 4 | 3 | The NECA/SMACNA/MCAA channels are already worked by funded vendors. |
| Margins/recurring (10) | 8 | 8 | Unchanged. |
| Timing (5) | 8 | 7 | The window closed during 2026. |
| Defensibility (5) | 3 | 2 | Bobyard says submittals "took one engineer about two months" to build, so any moat is thin. |
| Capital efficiency (5) | 5 | 5 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 2 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

- **Bobyard** (29 Oct 2026) extended AI takeoff, already used across mechanical, electrical and plumbing trades, into estimates, proposals and AI-prepared submittals in one product. Its CEO says submittals took one engineer about two months to build. [V-curl] https://www.constructiondive.com/press-release/20261029-bobyard-moves-ai-beyond-the-takeoff-carrying-contractors-from-drawings-to/
- **Remarcable** expanded its procurement platform from electrical to mechanical and plumbing and joined MCAA (Jul 2026). [S] https://www.constructiondive.com/press-release/20260707-remarcable-expands-its-procurement-and-material-operations-platform-to-mech-2/
- **Buildertrend** added AI Submittals that generate and manage the submittal log. **Stratus**, an MEP fabrication platform, raised a $32M Series B, and **Rebar** raised a $14M Series A for AI in HVAC/electrical/plumbing supply. [S] https://www.newsfilecorp.com/release/316422 ; https://www.constructiondive.com/news/6-contech-startups-unicorn-buildops-lumber/744179/ ; https://venturebeat.com/business/rebar-closes-14m-series-a-led-by-prudence-to-rapidly-scale-its-ai-platform-for-hvac-electrical-and-plumbing-industries
- These add to mbue (aimed at electrical subs), Procore AI Submittal Builder, Parspec ($20M) and Primepoint ($10M) from the earlier pass.

**Verdict:** Avoid. Funded players and project-management incumbents now serve the exact buyer and trade.

---

## Idea 11 — SMB collections / AR follow-up agent
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Intuit's 2026 report says 59% of SMBs have invoices 30+ days overdue, up from 47%. The pain is real. |
| Willingness to pay (15) | 5 | 4 | The QuickBooks Payments Agent now drafts reminders, suggests schedules and adds late fees inside QBO (QuickBooks Online). |
| Market size/growth (15) | 7 | 7 | Unchanged. |
| Competitive opportunity (10) | 2 | 1 | The platform owner ships the feature natively, alongside $19–89/mo tools. |
| MVP speed/feasibility (10) | 8 | 8 | Unchanged. |
| Acquisition feasibility (10) | 5 | 4 | Intuit's in-product agent reaches the buyer at zero CAC. |
| Margins/recurring (10) | 7 | 6 | Low ARPU and high churn risk. |
| Timing (5) | 6 | 5 | The native agent is live. |
| Defensibility (5) | 2 | 1 | None. |
| Capital efficiency (5) | 7 | 7 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 2 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 1 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

- **The Intuit QuickBooks Payments Agent** writes editable invoice-reminder messages, suggests reminder schedules, detects overdue invoices, drafts follow-ups and suggests late fees. Intuit claims customers are paid about 5 days faster. [S] https://quickbooks.intuit.com/learn-support/en-us/help-article/intuit-assist/get-started-payments-agent/L0FyKj9NL_US_en_US ; https://quickbooks.intuit.com/payments-agent/ (page is JS-rendered; curl returned empty)
- Intuit's August 2026 update keeps a human approving AI-drafted reminders. That is the same "copilot" position a startup would take. [S] https://quickbooks.intuit.com/r/product-update/whats-new-quickbooks-online-august-2026/
- QuickBooks now exposes invoicing through connectors in Claude and ChatGPT, so general-purpose assistants can also chase invoices. [S] https://www.intuit.com/blog/news-social/quickbooks-expands-into-claude-and-chatgpt-with-new-sales-invoicing-payroll-and-lending-features/
- Demand data point: 59% of small businesses have invoices overdue by 30+ days (Intuit 2026 late-payments report, via search summary). [S] https://smallbiztrends.com/?p=1676206

**Verdict:** Drop the horizontal version. Revisit only a vertical one where QBO's generic agent is weak, such as construction retainage and lien deadlines.

---

## Idea 07 — AI customer-service "right-to-a-human" QA / mystery-shopper bots
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 6 | 5 | AB 1609 creates **no private right of action**. Enforcement is by public prosecutors only, with penalties reported at $5k for a first violation and $10k for later ones. That is a weak compliance stick for $500M+ firms. |
| Willingness to pay (15) | 5 | 4 | A small penalty means a small compliance budget. Buyers can run internal test calls instead. |
| Market size/growth (15) | 6 | 5 | Few covered firms, and plaintiff-firm demand is limited because there is no private action. |
| Competitive opportunity (10) | 6 | 6 | None of my searches found an external "time-to-human" monitoring vendor, so the niche is still open. |
| MVP speed/feasibility (10) | 7 | 7 | Unchanged. |
| Acquisition feasibility (10) | 4 | 4 | Unchanged. The PR/index wedge still works: Five9 and Glance surveys show the media wants this story. |
| Margins/recurring (10) | 6 | 6 | Unchanged. |
| Timing (5) | 8 | 7 | The law is signed, but enforcement is light and its details are reported inconsistently (the 15-minute rule appears as 5 minutes in early coverage). |
| Defensibility (5) | 4 | 3 | Voice-AI builders such as Retell already publish AB 1609 guidance and can add compliance tests. Cyara and Coval can add a SKU. |
| Capital efficiency (5) | 7 | 7 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 3 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 5 |

- AB 1609 (Ch. 733, Stats. 2026) "expressly creates no private right of action". Enforcement is left to public prosecutors, with civil penalties reported at up to $5,000 for a first infraction and $10,000 for later ones. [S] https://www.govbuddy.com/california/bills/ab-1609/ ; https://hlc.com/en/publications/california-imposes-new-human-requirements-for-ai-customer-service ; https://calmatters.digitaldemocracy.org/bills/ca_202520260ab1609
- A CalChamber-led coalition opposed the bill, which suggests covered companies will comply minimally. [S] https://ccianet.org/wp-content/uploads/2026/06/CalChamber-Led-Coalition-Letter-on-CA-AB-1609.pdf
- Voice-agent platforms (Retell AI) publish AB 1609 explainers to their own customers, so compliance will likely be built into the bot platforms. [S] https://www.retellai.com/blog/california-ab-1609-ai-customer-service-law
- Demand and PR evidence: Five9's 2026 survey says 92% of consumers give AI under 10 minutes before asking for a human. CX Today frames "time to human" as a reliability metric. No vendor sells this as an external benchmark. [S] https://cordcuttersnews.com/companies-are-rushing-to-adopt-ai-but-92-of-consumers-want-a-human-in-under-10-minutes/?amp=1 ; https://cxtoday.com/six-minute-gap-customer-service-connectivity

**Verdict:** The space is still open, but the law has no teeth. Test it as a media/benchmark product, such as a public index plus paid reports, not as compliance SaaS.

---

## Idea 02 — Shadow-AI & agent inventory for mid-market CISOs
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. |
| Willingness to pay (15) | 7 | 6 | Microsoft bundles agent inventory into Agent 365 and Microsoft 365 E7. |
| Market size/growth (15) | 8 | 7 | Platform bundling compresses the standalone market. |
| Competitive opportunity (10) | 2 | 1 | Microsoft Agent 365 went GA on 1 May 2026. It has an agent registry and Defender local-agent discovery (GA), and shadow-AI discovery and blocking are in preview. |
| MVP speed/feasibility (10) | 4 | 4 | Unchanged. |
| Acquisition feasibility (10) | 3 | 2 | Competing against the default Microsoft tenant makes this harder still. |
| Margins/recurring (10) | 8 | 8 | Unchanged. |
| Timing (5) | 7 | 6 | Incumbents arrived in 2026. |
| Defensibility (5) | 3 | 2 | The identity providers (IdPs) and Microsoft own the data needed for discovery. |
| Capital efficiency (5) | 5 | 5 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 2 |
| Potential to reach $1M ARR | 2 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

- Microsoft Agent 365 has been generally available since 1 May 2026 as a central agent registry. Local-agent discovery in Defender is GA. Network-level discovery (Entra Global Secure Access) and shadow-AI discovery in the registry were in preview at Ignite 2026. Registry sync with AWS Bedrock and Google Cloud is in preview. [S] https://microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations ; https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753 ; https://venturebeat.com/technology/microsoft-takes-agent-365-out-of-preview-as-shadow-ai-becomes-an-enterprise-threat
- Secondary sources report $15 per user per month standalone, or included in Microsoft 365 E7. This is not confirmed on a Microsoft pricing page. [S] https://enterprisedna.co/resources/news/microsoft-agent-365-ga-local-ai-agent-controls-2026 ; https://redmondmag.com/articles/2026/05/01/microsoft-agent-365-goes-live-as-company-unveils-e7-suite.aspx
- These add to Okta agent discovery, C1, Nudge, Reco ($55M) and JetStream ($34M seed) from the earlier pass.

**Verdict:** Drop. Microsoft and Okta now provide the default inventory.

---

## Idea 47 — Maintenance-technician troubleshooting copilot
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. |
| Willingness to pay (15) | 5 | 4 | MaintainX CoPilot and UpKeep Nova (included in the $24 Essential tier) make AI an expected bundled feature. |
| Market size/growth (15) | 7 | 7 | Unchanged. |
| Competitive opportunity (10) | 3 | 2 | More 2026 entrants: Zymbly (YC W2026, voice copilot over manuals), Syncrowin ($3M pre-seed), Dovient Maintenance Copilot and Oxmaint's copilot, on top of Edmund, LineWise, Rotomate and Circuit. |
| MVP speed/feasibility (10) | 7 | 7 | Unchanged. |
| Acquisition feasibility (10) | 4 | 3 | Plant-by-plant selling against free bundled CMMS features. |
| Margins/recurring (10) | 7 | 7 | Unchanged. |
| Timing (5) | 7 | 7 | Unchanged. |
| Defensibility (5) | 3 | 2 | RAG (retrieval-augmented generation) over manuals is a commodity. |
| Capital efficiency (5) | 6 | 6 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 3 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

- MaintainX, which raised $150M in Jul 2025, positions CoPilot as giving technicians real-time answers instead of making them dig through manuals. That is the core of this idea. [S] https://www.manufacturing.net/artificial-intelligence/news/22945300/ai-asset-management-platform-raises-150m-funding
- New entrants: Zymbly (YC W2026) builds a voice-first copilot for aircraft maintenance on top of existing systems. Syncrowin raised a $3M pre-seed. Dovient launched a maintenance copilot on Product Hunt. Oxmaint markets AI copilots for HVAC and facilities technicians. [S] https://www.startuphub.ai/ai-news/claudes-corner/2026/claudes-corner-zymbly-yc-w2026 ; https://www.producthunt.com/products/dovient-maintenance-copilot/launches/dovient-maintenance-copilot ; https://oxmaint.com/industries/hvac/ai-hvac-maintenance-copilot-technicians
- Edmund is expanding to the US with its €2.5M round (Apr 2026). [S] https://www.inddist.com/operations/news/22964477/edmund-to-expand-aipowered-debugging-platform-for-industrial-maintenance
- UpKeep Essential costs $24/user/mo including Nova AI credits (verified in the group-6 late pass).

**Verdict:** Overcrowded. Pursue only if founder access to an OEM manual library or an equipment-vertical channel creates a real wedge.

---

## Idea 28 — Submission-intake copilot for MGAs
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. |
| Willingness to pay (15) | 7 | 7 | Unchanged. Multiple funded vendors confirm budget. |
| Market size/growth (15) | 7 | 7 | Unchanged. |
| Competitive opportunity (10) | 2 | 1 | FurtherAI raised a $25M Series A (a16z), sells to MGAs, and publishes small-MGA buyer guides. Pibit raised $7M. Vertafore launched Velocity intake plus "Digital Underwriter" agents for MGAs. |
| MVP speed/feasibility (10) | 6 | 5 | Carrier vendor-risk teams expect SOC 2 and NPI handling, and the accuracy bar is set by funded rivals. |
| Acquisition feasibility (10) | 4 | 3 | The few thousand buyers are heavily prospected by funded sales teams. |
| Margins/recurring (10) | 7 | 7 | Unchanged. |
| Timing (5) | 6 | 5 | The window closed in 2026. |
| Defensibility (5) | 2 | 1 | None for a solo entrant. |
| Capital efficiency (5) | 6 | 6 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 2 |
| Potential to reach $1M ARR | 3 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

- FurtherAI's site advertises a "$25M Series A from Andreessen Horowitz" and a 2026 MGA buyer's guide covering intake, underwriting and policy checking, with segment pages for MGAs, E&S, commercial auto and cyber. [V-curl] https://www.furtherai.com/blog/best-agentic-ai-platform-for-mgas
- Pibit.AI closed a $7M Series A (Stellaris) for intake, triage and enrichment. [S] https://coverager.com/pibit-raises-7-million/
- Vertafore launched the Velocity AI Submission Processing Agent (Jul 2026) and separately "Digital Underwriter" AI agents for MGAs. [S] https://fintech.global/2026/07/09/vertafore-launches-ai-agent-to-tackle-mga-submission-delays/ ; https://beinsure.com/news/vertafore-launches-digital-underwriter-ai-agents-for-mgas/
- Adjacent funded entrants: Ancep ($8.5M, broker placement agents) and Comeryx ($7.5M seed). [S] https://thenextweb.com/news/ancep-8-5m-ai-agents-insurance-brokers ; https://fintech.global/?p=233656

**Verdict:** Avoid. The market has real budget but is saturated by a16z-funded specialists and core-system vendors.

---

## Idea 49 — Industrial master-data clean-up + monitoring productized service
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 6 | 6 | Unchanged. |
| Willingness to pay (15) | 6 | 5 | SPARETECH's free analysis and trial anchor price expectations low. Mid-market budget evidence is still thin. |
| Market size/growth (15) | 6 | 6 | Unchanged. |
| Competitive opportunity (10) | 5 | 4 | SPARETECH raised a $20M Series B (Insight, Blume) in Nov 2026, has grown 5x and is pushing in the US. Sphera launched MDM-for-MRO (Jul 2026). Verdantis launched enrichment agents. |
| MVP speed/feasibility (10) | 7 | 7 | Unchanged. |
| Acquisition feasibility (10) | 4 | 4 | Unchanged. The ERP-partner route is still plausible. |
| Margins/recurring (10) | 6 | 5 | Services-heavy, and monitoring is a weak recurring hook. |
| Timing (5) | 6 | 6 | Unchanged. |
| Defensibility (5) | 4 | 3 | SPARETECH's 40M+ verified-parts catalog and 15k supplier network is a data moat a solo founder cannot match. |
| Capital efficiency (5) | 7 | 7 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 4 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 6 |

- SPARETECH raised a $20M Series B (10 Nov 2026), co-led by Blume Equity and Insight Partners. It says it has "established itself in the United States", grown revenue fivefold since 2024, built a 40M+ verified-parts catalog with 15,000 manufacturer/supplier partners, and rolled out to 320 Nestlé plants. It is also moving from data clean-up into inventory reduction. [V-curl] https://www.manufacturingdive.com/press-release/20261110-sparetech-raises-20m-series-b-to-help-manufacturers-cut-industrial-spare-p/
- Sphera launched an MDM (master-data management) AI offering for MRO in Jul 2026. Verdantis launched Auto-Enrich and Auto-Spec AI agents. [S] https://sphera.com/wp-content/uploads/2026/07/Sphera_MDM-AI-Launch_Infographic_FINAL_07302026.pdf ; https://theprint.in/ani-press-releases/verdantis-launches-next-gen-ai-solutions-to-transform-enterprise-master-data-management/2567051
- Validio raised a $30M Series A for agentic data quality, with manufacturing among its customers. That is horizontal, not MRO-specific. [S] https://siliconangle.com/2026/03/05/data-quality-automation-startup-validio-raises-30m/
- The non-SAP mid-market (Epicor, Infor, NetSuite) still looks under-served. I found no mid-market-specific funded entrant.

**Verdict:** Still a viable cash-flowing productized service for non-SAP mid-market plants. Expect SPARETECH to move down-market, and don't count on monitoring revenue.

---

## Idea 05 — Agent output QA desk
| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 7 | Unchanged. |
| Willingness to pay (15) | 6 | 5 | Agent vendors bundle human-in-the-loop (HITL: a person reviews before an action takes effect) review and audit trails into their own products (Liberate, StitchStudio, Taktile, Ancep), so buyers get QA "free" from the vendor. |
| Market size/growth (15) | 6 | 6 | Unchanged. |
| Competitive opportunity (10) | 6 | 4 | There is a new third-party assurance category: AIUC ($40M, agent audit, certification and insurance) and Klaimee ($5.5M YC, 100+ behavioural probes plus liability cover). They compete for the "independent assurance" budget. |
| MVP speed/feasibility (10) | 5 | 5 | Unchanged. |
| Acquisition feasibility (10) | 3 | 3 | Unchanged: enterprise insurance and lending sales. |
| Margins/recurring (10) | 6 | 6 | Unchanged. |
| Timing (5) | 7 | 7 | Unchanged. |
| Defensibility (5) | 5 | 4 | Insurer-backed certification could become the standard instead of ops QA. |
| Capital efficiency (5) | 5 | 5 | Unchanged. |

| Rating | Score |
|---|---|
| Overall attractiveness | 3 |
| Potential to reach $1M ARR | 3 |
| Potential for a $100M company | 3 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 4 |

- Liberate raised $50M (Battery) for P&C insurance agents. Its interactions are auditable, it has HITL safeguards, and it escalates to a human when the AI goes off track. That is QA built into the agent. [S] https://techcrunch.com/?p=3057753
- Taktile raised $110M (reported Jun 2026). It pairs agents with rules and a HITL framework for banks and insurers, which covers the lender side. [S] https://completeaitraining.com/news/taktile-raises-110-million-to-automate-high-stakes-banking/
- StitchStudio ($8M) lets insurers trace and audit each agent action. Ancep ($8.5M) has brokers review every agent output. [S] https://thenextweb.com/news/stitchstudio-8m-insurance-ai-agents-voyager-capital ; https://thenextweb.com/news/ancep-8-5m-ai-agents-insurance-brokers
- AIUC ($40M, secondary source) and Klaimee ($5.5M seed, YC) evaluate agents and insure their failures. This is an emerging "assurance" layer that may absorb independent QA budgets. [S] https://fourweekmba.com/ai-aiuc-ai-agent-audit-certification-insurance/ ; https://coverager.com/klaimee-raises-5-5-million/

**Verdict:** The gap is narrower than it looked. Vendor-native HITL and insurer-backed certification are closing it from both sides. Park it unless a design partner appears.
