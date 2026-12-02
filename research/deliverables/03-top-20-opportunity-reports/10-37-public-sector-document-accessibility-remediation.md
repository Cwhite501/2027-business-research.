# #10 (overall rank 10 of 65, weighted score 54.5/100) — "AgendaReady": AI-plus-human accessibility remediation of PDFs and documents for US local governments and schools (ADA Title II)

**Idea ID:** 37 | **Weighted score:** 54.5 / 100 after red-teaming (we'll finalise; the competitive pass gave 62) | **Verdict in one sentence:** A real, dated legal obligation with documented procurement money. But the per-page price is collapsing toward $0.50–$4, free open-source tools and agenda-platform bundles are arriving, and the 2028 small-government wave (most of the ~91,000 entities) faces live political and legal risk. Pursue it only as a recurring "accessible public-meeting packets" subscription for mid-size governments, not as per-page remediation.

---

## 1. Business concept

**What it does.** Under the Department of Justice's (DOJ) 2024 rule under Title II of the Americans with Disabilities Act (ADA), state and local governments must make their web content, including PDFs and Office documents posted online, meet **WCAG 2.1 AA** (*Web Content Accessibility Guidelines*, the international standard for making digital content usable by people with disabilities, e.g. screen-reader users). Most local-government web content is PDFs: agendas, minutes, board packets, budgets, forms and notices. Making a PDF accessible (*remediation*) means adding a correct tag structure (headings, reading order, table headers), alternative text for images, language and title metadata, and accessible form fields. The result is then validated against **PDF/UA** (the ISO standard for accessible PDF).

We sell a **subscription**: the client's clerk drops each week's agenda packet, minutes and new forms into a shared folder or email address. Our AI pipeline auto-tags them, a trained human reviewer fixes what the AI got wrong (tables, charts, scanned signatures, alt text), and we return validated files plus a compliance report within 48 hours (24 hours for urgent meeting packets). We also offer one-off backlog clean-ups for documents that are still "in use" (forms, applications) and a monthly scan that flags new inaccessible PDFs on the client's website.

**A worked example (illustrative).** *Maria, city clerk of "Brookfield", a city of 62,000 people in Wisconsin.* Brookfield must comply by **26 April 2027** [Fact, 28 CFR 35.200(b)(1)]. Its council, plan commission and five boards publish ~1,400 pages of meeting packets a month [Assumption]. Its website also holds ~600 forms and applications still in use [Assumption]. Maria buys (a) a one-time clean-up of the 600 in-use documents (~3,000 pages at $3.50/page = $10,500), then (b) the "Council" plan at $900/month for up to 1,500 pages/month with 48-hour turnaround. She buys through her state's cooperative contract or under her city's small-purchase threshold, so no full Request for Proposals (RFP) is needed. Year-one value to us: ~$21,300.

## 2. Market opportunity

**The rule, re-verified (2 Dec 2026).**
- DOJ interim final rule of 20 Apr 2026 moved compliance to **26 Apr 2027** for public entities with population ≥50,000, and **26 Apr 2028** for those under 50,000 and all special districts [Fact, Federal Register 2026-07663; current eCFR 28 CFR 35.200 shows the same dates].
- **Exceptions shrink the backlog:** archived content; *pre-existing* documents posted before the compliance date unless "currently used to apply for, gain access to, or participate in" services; third-party content; individualised password-protected documents; pre-existing social-media posts [Fact, 28 CFR 35.201]. The money is in **new documents going forward** plus in-use forms, not the whole archive.
- **Political and legal risk (red-team finding):**
  - The National Federation of the Blind sued DOJ and HHS on 21 May 2026 to vacate the extensions (NFB v. DOJ, D. Md. 1:26-cv-02007); the case was "ongoing" as of the Clearinghouse summary (Jul 2026) [Fact].
  - The SBA Office of Advocacy recommended in June 2026 that DOJ **withdraw the rule for small governments**, arguing it exceeds statutory authority [Fact, SBA Advocacy comment letter of 22 Jun 2026, via search results].
  - DOJ cited the "limits of generative AI for remediation" as one reason for the delay and signalled further rulemaking [Fact, batch-F source notes].
  - We found **no new DOJ rule or proposal** published in the Federal Register after the April IFR up to 2 Dec 2026 [Fact, Federal Register API search]. **Our read:** the April 2027 large-entity date probably holds; the April 2028 small-entity and special-district date is at material risk of further delay or narrowing [Our estimate].
- **Section 504 (HHS) extends the market:** HHS extended its parallel Section 504 web rule for recipients of HHS funding (hospitals, clinics, health departments, social-service providers) to **11 May 2027** (15+ employees) and **10 May 2028** (fewer than 15) [Fact, Federal Register 2026-09266]. This adds private and nonprofit health and human-services organisations as buyers with the same standard.
- **EU Accessibility Act (EAA):** in force since 28 Jun 2025 for private-sector e-commerce, banking, e-books, transport ticketing and telecoms; no confirmed fines as of mid-2026; microenterprises are exempt [Fact/[U] mix, batch F]. EU *public-sector* bodies are covered by a separate, older directive [Assumption: Web Accessibility Directive 2016/2102]. The EAA extends the private-sector market in Europe, but that is a different buyer, language and sales motion. It is not part of our initial addressable market.

**Count of target entities.**
- 2022 Census of Governments: **90,837 local governments**: 3,031 counties, 19,491 municipalities, 16,214 townships, 12,546 independent school districts, 39,555 special districts [Fact, Census Bureau, via search results]. The 2025 count is **91,438** [Fact, Census "Government Organization Summary Report: 2022 & 2025"].
- Plus 50 states and roughly 1,600 public colleges and universities [Assumption; check NCES IPEDS].
- Entities in the 2027 (≥50k population) wave: roughly 2,000–3,000 counties, cities and large school districts [Our estimate; verify from Census population-size tables].

**Total vs. our addressable market (bottom-up).**
- Entities that publish meaningful recurring document volume (counties, cities above ~10k population, school districts, transit and utility districts): ~15,000 [Our estimate].
- × ~$9,600/yr average subscription ≈ **$144M/yr** theoretical recurring market, plus one-time backlog work [Our estimate].
- Realistic for us in 3 years: 60–180 subscribers ≈ **$0.7–2.4M ARR** [Our estimate].
- Price evidence: one state cooperative contract (Washington DES #02024, 21 vendors) is estimated at **$4.5M/yr** [Fact, WA DES contract summary].

**Supporting consulting / independent reports**

| Firm / source | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| Batch F regulatory sweep (Federal Register, UNC School of Government, EDUCAUSE, Duane Morris) | Extension of Compliance Dates… (DOJ IFR) | 20 Apr 2026 | https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web | Firm new dates; DOJ cites limits of generative AI | The deadline is real and fixed; a human-in-the-loop service is the right shape |
| UNC School of Government | Deadlines to Comply with ADA Web Accessibility Requirements Extended by One Year | 20 Apr 2026 | https://canons.sog.unc.edu/blog/2026/04/20/deadlines-to-comply-with-ada-web-accessibility-requirements-extended-by-one-year/ | Local-government guidance on the new dates | Local governments are actively planning for it |
| Gartner / Forrester / McKinsey etc. | — | — | — | **No major consulting report found** that sizes public-sector document remediation | Weak consulting coverage. The case rests on regulation and procurement data, not consulting forecasts |
| Batch F (contrarian section) | Incumbent-risk note | 2026 | (batch F notes) | Accessibility has well-funded incumbents (Level Access, Deque, AudioEye) | **Contradicting**: crowded platform layer |

**Independent cross-check (procurement evidence).**
- Washington DES cooperative contract #02024 for document accessibility and PDF remediation: 21 awarded vendors, term to 2029 (extendable to 2032), ~$4.5M/yr. Category-1 per-page prices range from **$1.50 to $17**, with median **$4.00 (simple)** and **$5.95 (complex)** for >500-page jobs [Fact, WA DES price sheet, effective 1 May 2026, analysed in competitive research].
- Active bids found: NJ Dept. of Education RFQ #26-006 (PDF/UA remediation), Jacksonville ADA compliance project, Harper College, Dakota County MN [Customer demand evidence, competitive research].

**Contradicting evidence.**
- AI price floor: Fruition charges **$0.50/page basic and $2/page full AI remediation** [Fact, Fruition site]. Foresera pitches sub-60-second AI remediation against $3–$20/page manual vendors [Customer demand evidence of positioning, Product Hunt].
- Free and in-house options: ASU's AI Cloud Innovation Center and Ohio State released a free, open-source PDF remediation solution on AWS; UC San Diego runs its own "PDF Remediator"; Code for America is building AI PDF remediation with governments [Fact, ASU, OSU, UCSD, Code for America pages].
- Bundling: Allyant (CommonLook) launched AI auto-tagging and partnered with **CivicPlus**, a major local-government website and agenda vendor [Fact, Business Wire, Jul 2025 via search]. Agenda platforms bundling remediation is the single biggest threat to a standalone "meeting packet" service.

## 3. Customer profile

- **Exact customer:** cities and counties of 20k–500k population; school districts with 5k+ students; transit, water and park districts; community colleges. Later: HHS-funded clinics and health departments under Section 504.
- **Decision-makers:** city/county clerk (owns agendas and minutes), IT or web manager, ADA coordinator; the purchasing officer signs. In schools: the director of technology or communications.
- **How often they feel it:** weekly (every meeting packet) once the deadline passes. The pain spikes before council meetings and after any complaint to DOJ or the Office for Civil Rights.
- **What they spend today:** staff time in Adobe Acrobat (Acrobat Pro ~$19.99/month per user [Fact, ToolWorthy price check, 11 Nov 2026]); ad-hoc vendors at $1.50–$17/page [Fact, WA DES]; or nothing (non-compliant).
- **Where to reach them:** state municipal leagues and county associations, the International Institute of Municipal Clerks (IIMC) and state clerk associations, state school-board and school-business-official associations, cooperative-contract vehicles (state contracts like WA DES; national co-ops like Sourcewell/OMNIA [Assumption, check eligibility]), and bid aggregators (HigherGov, BidNet, DemandStar).

## 4. Product and differentiation

**What we build:** an intake → AI auto-tag → human QA → validation → delivery pipeline with per-client style rules (logo alt text, recurring table templates), plus a client dashboard showing documents processed, PDF/UA validation results and turnaround. Optional: a website crawler that finds untagged PDFs.

**Competitor table**

| Name | Price | Strengths | Weaknesses |
|---|---|---|---|
| WA DES contract vendors (Technology Crest, NetCentric/CommonLook services, BarrierBreak, Prisma, Anthro-Tech, iAccessible, etc.) | $1.50–$17/page; median $4.00 / $5.95 [Fact] | Already on contract; established | Per-page project work; slower turnaround |
| Allyant / CommonLook | ~$5–8/page services (secondary snippet) [Fact, low confidence]; software licences | Brand, AI auto-tagging, **CivicPlus partnership** [Fact] | Enterprise focus; can bundle into agenda platforms |
| Equidox (software + Equidox AI) | Software licence, not per-page; AI product for templated docs [Fact, ToolWorthy/Equidox] | Strong on recurring templates | Requires in-house operator |
| AbleDocs / AccessibleDocs, axes4 (axesPDF $650/user/yr), PDFix (Desktop Pro $599/yr; Enterprise $1,499/yr), Adobe Acrobat ($19.99/mo) [Fact, ToolWorthy price check, Nov 2026] | Licences | Good tools | DIY: staff still do the work |
| AI-native: Fruition ($0.50–$2/page), QyrosXS ("powered by Claude on AWS Bedrock"), Group107 AccessibleDocs, Foresera, ComplyLoft (pre-seed) [Fact] | Very low per page | Cheap, fast | Pure-AI quality risk (DOJ's own concern) |
| Free / in-house: ASU–OSU open-source solution, UCSD, Code for America [Fact] | $0 + staff | Free | Needs AWS skills; best for universities |
| Website accessibility platforms: Level Access, Deque, AudioEye, Siteimprove | Not public | Monitoring and enterprise relationships | Documents aren't their core |

**Why switch / buy:** a fixed monthly price, guaranteed turnaround before each meeting, a human-verified PDF/UA report for the file, and no RFP needed if priced under the small-purchase threshold or bought through a cooperative contract.

**What incumbents could copy:** all of it. CivicPlus/Granicus could add "remediate on upload" to agenda software at a marginal price. That is the kill threat.

## 5. Business model

- **Plans:** "Board" $400/mo (≤500 pages, 72h); "Council" $900/mo (≤1,500 pages, 48h); "County" $1,800/mo (≤4,000 pages, 24–48h, two-person QA on complex tables). Overage $1.25/page simple, $3.00 complex [Our estimate].
- **One-time clean-up:** $2.50–$4.50/page (at or below the WA median) for in-use forms and documents [Our estimate].
- **Add-ons:** website PDF scan $150/mo; accessible Word/PowerPoint templates $1,500 one-time.

**Cost per page** [Our estimate]: AI tagging and LLM alt text $0.05–0.15; human QA 2–6 minutes on average at $22–30/hr (US or nearshore reviewers trained to a checklist) = $0.75–3.00; validation and hosting ~$0.05. On a $900 plan using ~1,100 pages of mostly simple content, delivery costs ~$350–450, so **gross margin ≈ 50–62%**. Operating margin at scale is 15–25%, because procurement admin, insurance and QA management are heavy.

## 6. Customer acquisition

- **First 10:** pick 2 states. Email and call the clerks of every city/county above 50k (~150 entities). Offer to remediate the next council packet free and return a validation report. Present at a state clerks' association conference. Register on HigherGov/BidNet and bid on small RFQs. Expected: 5–7% pilot rate, 40% pilot-to-paid [Assumption].
- **First 100:** get onto 2–3 state cooperative contracts (the WA DES contract shows the format; new award windows are needed). Partner with smaller agenda/website vendors that lack remediation (white-label). Build referenceable case studies per state. Run webinars with municipal leagues before the April 2027 and April 2028 deadlines.
- **First 1,000:** only via channel partnerships (agenda/CMS vendors, regional councils of governments, education service agencies that buy for many school districts) and the HHS 504 segment.

**Google Ads verdict: minor.** No CPC data was found for "PDF remediation" keywords. The overall Google average was ~$5.26–$5.42 in 2025–26 [Fact, WordStream summary via search]. Government buyers search, but buy through procurement. Use a small search campaign for "ADA Title II PDF remediation" and "accessible agenda packets" to capture inbound demand. **Meta Ads: no.** LinkedIn ads to clerks/ADA coordinators: test only.

**CAC and payback** [Our estimate]: blended CAC $2,000–4,000 (long sales cycles of 2–6 months, conference costs, proposal writing). With ~$500/mo gross profit per subscriber plus a one-time clean-up margin of ~$3–5k, **payback is 4–8 months**.

## 7. MVP development

- **Smallest useful product:** email/folder intake → open-source or commercial auto-tagger (e.g., the ASU/AWS solution, PDFix SDK or Adobe PDF Services auto-tag API) → LLM-generated alt text and heading checks → a human QA tool showing the tag tree side by side → veraPDF validation → return with a report.
- **Essential:** batch intake per client; auto-tag; QA queue; PDF/UA plus WCAG checks (veraPDF, PAC-equivalent); report generator; turnaround SLA tracking; invoicing by page bucket.
- **Excluded:** website overlay widgets (FTC v. accessiBe shows the legal risk [U, batch F]), full web-accessibility auditing, video captioning, mobile-app audits.
- **Stack:** Python, PDFix SDK or the ASU/AWS open-source pipeline, Adobe PDF Services API (auto-tag), veraPDF, an LLM for alt text, Postgres, S3, a simple web app.
- **Data:** public documents mostly (low privacy risk); some draft packets contain non-public information, so use a basic data-handling agreement.
- **Build time with Claude Code:** demo in 1–2 weeks; reliable product in 4–6 weeks. The hard parts are complex tables, scanned pages (OCR), forms and consistent QA [Our estimate].
- **Costs:** build $2–5k; tooling/API $200–800/mo at pilot scale; reviewer labour variable. Procurement set-up: US LLC, W-9, general and professional liability insurance (~$1.5–3k/yr), state vendor registrations, possibly a VPAT/ACR [Our estimate].
- **Legal:** a warranty limited to "conforms to PDF/UA and WCAG 2.1 AA as validated"; no promise of legal compliance; follow DOJ technical guidance.

## 8. Financial potential (scenario model, not a forecast)

ARPA = monthly subscription plus amortised clean-up revenue.

**Conservative** (monthly figures at the month shown, US$)

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | $700 | $1,400 | $800 | $300 | $0 | $470 | $-330 |
| 6 | 5 | $750 | $3,750 | $1,200 | $400 | $0 | $1,662 | $462 |
| 12 | 12 | $800 | $9,600 | $1,500 | $600 | $2,000 | $4,680 | $1,180 |
| 24 | 28 | $800 | $22,400 | $2,500 | $1,000 | $6,000 | $11,320 | $2,820 |
| 36 | 40 | $800 | $32,000 | $3,000 | $1,300 | $8,000 | $16,300 | $5,300 |

**Base**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $800 | $2,400 | $1,000 | $300 | $0 | $1,140 | $140 |
| 6 | 9 | $850 | $7,650 | $2,000 | $500 | $1,500 | $4,090 | $590 |
| 12 | 22 | $900 | $19,800 | $3,500 | $900 | $5,000 | $10,980 | $2,480 |
| 24 | 60 | $950 | $57,000 | $6,000 | $1,800 | $14,000 | $32,400 | $12,400 |
| 36 | 100 | $1,000 | $100,000 | $8,000 | $2,800 | $22,000 | $57,200 | $27,200 |

**Optimistic**

| Month | Paying customers | ARPA / mo | MRR | Marketing | Infrastructure | Staffing (excl. founder draw) | Gross profit | Operating profit |
|---|---|---|---|---|---|---|---|---|
| 3 | 5 | $900 | $4,500 | $1,500 | $400 | $0 | $2,390 | $890 |
| 6 | 14 | $950 | $13,300 | $3,000 | $700 | $3,000 | $7,546 | $1,546 |
| 12 | 40 | $1,000 | $40,000 | $6,000 | $1,400 | $9,000 | $23,400 | $8,400 |
| 24 | 110 | $1,100 | $121,000 | $12,000 | $3,000 | $28,000 | $72,020 | $32,020 |
| 36 | 180 | $1,150 | $207,000 | $16,000 | $4,500 | $45,000 | $123,840 | $62,840 |

**Assumptions** [all Assumption / Our estimate]:
- Delivery margin 55% (conservative) to 62% (optimistic).
- Pilot rate 5–7% of contacted entities; 40% pilot-to-paid.
- Annual churn 10–15% (government contracts are sticky once awarded; conservative assumes the 2028 small-entity wave is delayed again, which caps growth after month 18).
- CAC $2–4k.
- Payment terms net-30 to net-60 (government), so working capital of about two months of costs is needed.

**Initial capital required:** ~$15–25k (build, insurance, registrations, conference travel, reviewer wages during pilots) [Our estimate]. **Break-even** (excluding founder pay): month ~3–6 in base. $1M ARR (~$83k MRR) is reached around month 30–33 in base, month ~20 in optimistic, and not reached in conservative.

## 9. Risks and failure scenarios

1. **Regulatory reversal.** The 2028 small-entity date could be delayed or narrowed (SBA Advocacy has asked DOJ to withdraw it). The NFB lawsuit could also *restore* earlier urgency. Either way the timing is unstable. **High impact.**
2. **Price collapse.** AI-only vendors at $0.50–$2/page and free open-source tools drag the per-page price toward cost. A subscription with a QA guarantee is our only defence.
3. **Bundling by agenda/CMS platforms** (CivicPlus–Allyant already partnered). If Granicus/CivicPlus auto-remediate on upload, standalone meeting-packet demand shrinks sharply.
4. **Procurement friction.** Slow sales cycles, insurance and registration requirements, net-60 payment.
5. **Quality liability.** A remediated document that still fails a screen reader leads to complaints and reputational damage.
6. **Post-deadline demand cliff.** Backlog work spikes before the deadlines and then falls. Only the recurring flow survives.

**Abandon if:**
- fewer than 3 paid pilots from 50 targeted entities by March 2027;
- DOJ proposes withdrawing or narrowing the rule for small entities *and* large-entity enforcement shows no activity by mid-2027;
- blended delivery cost exceeds 50% of revenue at $2/page-equivalent;
- a top-3 agenda platform ships bundled remediation at under $200/month.

## 10. Scores

| Criterion (weight) | Competitive-pass score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 7 | 6 | Exceptions exclude most archives; enforcement is complaint-driven |
| Willingness to pay (15) | 6 | 5 | Per-page price falling toward $0.50–$4; free tools exist |
| Market size / growth (15) | 7 | 6 | Large entity count, but the 2028 wave is politically at risk; HHS 504 and the EAA add some upside |
| Competitive opportunity (10) | 5 | 4 | CivicPlus–Allyant bundle, 21 contract vendors in one state, AI-native entrants, open source |
| MVP speed / feasibility (10) | 7 | 7 | Unchanged; good tooling exists |
| Acquisition feasibility (10) | 5 | 5 | Findable buyers, slow procurement |
| Margins / recurring (10) | 6 | 5 | Human QA keeps gross margin near 55–60% |
| Timing (5) | 8 | 6 | April 2027 holds today; April 2028 is uncertain |
| Defensibility (5) | 3 | 3 | Contract positions and references only |
| Capital efficiency (5) | 7 | 7 | Low capital |
| **Weighted total (Σ score × weight / 10)** | **62.0** | **54.5** | |

| Rating | /10 |
|---|---|
| Overall attractiveness | 5 |
| Potential to reach $1M ARR | 5 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 7 |

## 11. Sources

1. Competitive research file: research/02-competitive-research/group-5-compliance-deadlines.md (Idea 37)
2. Batch F regulatory notes: research/01-source-notes/batch-F-regulatory-and-independent.md (items 5 and 6)
3. Federal Register, DOJ IFR 2026-07663 (20 Apr 2026): https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web
4. Federal Register, HHS Section 504 IFR 2026-09266 (11 May 2026): https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web
5. eCFR 28 CFR 35.200 and 35.201: https://www.ecfr.gov/current/title-28/chapter-I/part-35/subpart-H
6. UNC School of Government: https://canons.sog.unc.edu/blog/2026/04/20/deadlines-to-comply-with-ada-web-accessibility-requirements-extended-by-one-year/
7. Duane Morris alert: https://www.duanemorris.com/alerts/doj_extends_ada_title_ii_digital_accessibility_deadlines_one_year_0426.html
8. Route Fifty, Disability advocates sue over website accessibility delays (27 May 2026): https://www.route-fifty.com/customer-experience/2026/05/disability-advocates-sue-over-website-accessibility-delays/413781/
9. Civil Rights Litigation Clearinghouse, NFB v. DOJ: https://clearinghouse.net/case/48281/
10. SBA Office of Advocacy, recommendation to withdraw the rule for small governments (Jun 2026): https://advocacy.sba.gov/2026/06/23/advocacy-recommends-that-doj-withdraw-ada-accessibility-rule-for-small-governments/ ; comment letter: https://advocacy.sba.gov/wp-content/uploads/2026/06/Comment-Letter-ADA-Title-II-Extension-of-Compliance-Dates-062226.pdf
11. NFB statement on the delay: https://nfb.org/node/16506
12. Census Bureau, Government Organization Summary Report: 2022 & 2025: https://www.census.gov/library/publications/2026/econ/govtorg2225.html
13. St. Louis Fed, Local Governments in the U.S.: A Breakdown by Number and Type: https://www.stlouisfed.org/publications/regional-economist/2024/march/local-governments-us-number-type
14. Washington DES contract #02024 summary: https://apps.des.wa.gov/DESContracts/Home/ContractSummary/02024 ; price sheet: https://apps.des.wa.gov/contracting/02024p06.xlsx
15. NJ DOE RFQ #26-006: https://nj.gov/education/purchasing/docs/26006_RFQ.docx
16. Fruition AI PDF accessibility pricing: https://fruition.net/ai-platforms/pdf-accessibility
17. ASU AI Cloud Innovation Center / Ohio State PDF accessibility: https://smartchallenges.asu.edu/challenges/pdf-accessibility-ohio-state-university
18. Ohio State AI-powered PDF remediation tool: https://asctech.osu.edu/teams/asc-digital-accessibility/ai-powered-pdf-remediation-tool
19. UC San Diego PDF Remediator: https://pdfremediator.apps.ucsd.edu/about
20. Code for America, Our AI Solution to Government's PDF Problem: https://codeforamerica.org/news/our-ai-solution-to-governments-pdf-problem/
21. Business Wire, Allyant AI-powered PDF remediation / CivicPlus (Jul 2025): https://www.businesswire.com/news/home/20250708014451/en
22. ToolWorthy, 6 Best PDF Accessibility Tools for Remediation in 2026 (prices checked 11 Nov 2026): https://www.toolworthy.ai/blog/best-pdf-accessibility-tools
23. Accessible.org pricing: https://accessible.org/pricing/
24. Crunchbase, ComplyLoft: https://www.crunchbase.com/organization/complyloft
25. Product Hunt, Foresera: https://www.producthunt.com/p/foresera/foresera
26. Taylor Wessing, EAA and BFSG recap (30 Jun 2026): https://www.taylorwessing.com/en/insights-and-events/insights/2026/06/the-eaa-and-bfsg-recap-and-update
27. Deque, Early signs of EAA enforcement: https://www.deque.com/blog/early-signs-of-eaa-enforcement-across-europe/
28. WordStream 2026 Google Ads benchmarks (via search summary): https://www.wordstream.com/blog/2026-google-ads-benchmarks
