# #11 (overall rank 12 of 65, weighted score 54.5/100) — AI Shelf: agent-ready catalogs and AI-assistant visibility (GEO) for Shopify/DTC brands

**Idea ID:** 31 | **Weighted score:** 54.5 / 100 (red-teamed; competitive-research pass was 61.0 on the same weights) | **Verdict in one sentence:** **Avoid as a standalone venture.** The catalog half is now native to Shopify, the tracking half is venture-saturated, and the app tier is already churning. The only wedge with any defensibility is a done-for-you "AI shelf" service for one regulated-claims vertical, sold white-label through Shopify agencies. That is a good consulting sideline for this founder, not a scalable company.

---

## 1. Business concept

**Plain-English summary.** Shoppers increasingly ask AI assistants (ChatGPT, Google's AI Mode/Gemini, Perplexity, Copilot) what to buy. Those assistants recommend products based on structured product data (titles, attributes, variants, GTINs, which are global product barcodes), reviews, policies and what the web says about a brand. **GEO** (generative engine optimisation) is the practice of improving how often and how favourably a brand is recommended in AI answers. "Agent-ready catalog" means product data that AI shopping agents can read and act on.

The original idea was a Shopify app that (a) cleans and enriches catalog data for AI agents and (b) tracks "share of AI answers" against competitors.

**The red-teamed version** we would actually consider is a **managed service plus light software** for one vertical. For example, supplements and functional foods, or clean beauty/skincare. These categories have both heavy "which product is best for X" AI queries and **claims rules** (FTC/FDA-style restrictions on health claims), which make generic AI-written content risky.

Each month we:
1. run a fixed panel of shopper prompts across assistants;
2. diagnose why the brand loses (missing attributes, thin FAQs, no third-party citations, review gaps);
3. ship the fixes (metafields, product copy within claims rules, FAQ/policy pages, comparison content, review-request campaigns);
4. report on AI-referred sessions and orders.

**Worked example (illustrative persona; numbers are [Assumption]).** *Maya, founder of "Root & Rise"*, a $6M-GMV (gross merchandise value) magnesium/sleep supplement brand on Shopify. Her AI-referred orders are growing, but Perplexity and ChatGPT recommend two Amazon-native competitors for "best magnesium for sleep."
- Month 1 audit ($750 one-off): 40 prompts × 4 assistants. Root & Rise appears in 6% of answers vs. 31% for the leader. The causes: no dosage/form attributes, no third-party lab-test page, and few independent reviews.
- Months 2–4 ($900/month retainer): we add structured attributes, a "lab results" page, compliant FAQ copy and outreach to two review sites. Appearance rises to 14% [Assumption]. AI-referred orders (in GA4, where many land as "direct," which is a known attribution gap) grow from ~40 to ~70 per month.
- Maya renews if she believes the lift is real. **The weak point is that the lift is hard to prove, and Shopify does much of the plumbing for free.**

---

## 2. Market opportunity

**Total industry size vs. addressable market**
- [Consulting forecast] McKinsey: agentic commerce could orchestrate **up to $1T of US B2C retail revenue** and **$3–5T globally by 2030** (Oct 2025; search-summary level, not in the verification pass).
- [Consulting forecast] Oliver Wyman: agentic commerce reaches at least **12% of e-commerce by 2029**.
- [Fact] Shopify reports AI-referred US orders at **5× the same window last year** (Shopify holiday 2026 post). Earlier Shopify figures: AI-driven orders up 15× and traffic up 8× since Jan 2025. These are first-party vendor claims.
- [Fact] Funding and revenue in the tracking layer:
  - Profound raised a **$96M Series C (Feb 2026)** and a **$180M Series D at $1.8B (Sept 2026)**.
  - Peec AI passed **>$10M ARR** (May 2026) and added AI Shopping Analytics (Jun 2026).
  - Sitecore **acquired Scrunch AI** (~$225M reported, Jun 2026).

Those are the *industry* signals. The market for a *small Shopify-focused service* is far smaller.

**Bottom-up realistic addressable market ([Our estimate])**
| Step | Number | Label |
|---|---|---|
| Shopify/DTC brands with $2M–$50M GMV in one vertical (e.g., supplements + skincare, US) | ~3,000–6,000 | [Assumption]. Verify with Store Leads/BuiltWith category counts |
| Share willing to pay ≥$500/month for AI visibility work in 2027 | ~5–10% | [Assumption]. App-store evidence suggests low SMB willingness to pay |
| Buyers | ~150–600 | [Our estimate] |
| ARPA | ~$10.8k/yr | [Our estimate] |
| **Serviceable market** | **~$1.6M–$6.5M ARR** | [Our estimate] |

This is small. Expanding to more verticals or agencies multiplies it, but also multiplies competition.

**Supporting consulting reports**
| Firm | Title | Date | URL | Finding | How it supports |
|---|---|---|---|---|---|
| McKinsey | The agentic commerce opportunity | Oct 2025 | https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-agentic-commerce-opportunity-how-ai-agents-are-ushering-in-a-new-era-for-consumers-and-merchants | [Forecast] up to $1T US / $3–5T global orchestrated revenue by 2030 (search summary only) | Merchants must become "legible" to agents |
| Bain & Company | Agentic AI in Retail: How Autonomous Shopping Is Redefining the Customer Journey | Nov 2025 | https://www.bain.com/insights/agentic-ai-in-retail-how-autonomous-shopping-redefining-customer-journey/ | 30–45% of US consumers use gen AI for product research; AI is up to 25% of referral traffic for some retailers but **<1% of total traffic** | Supports visibility over autonomous checkout, and also shows AI traffic is still tiny |
| Capgemini Research Institute | What matters to today's consumer 2026 | Jan 2026 | https://www.capgemini.com/insights/research-library/what-matters-to-todays-consumer-2026 | 25% used gen-AI shopping tools in 2025, 31% more plan to; only 19% would pay for shopping assistants | Merchant, not consumer, is the payer |
| Alvarez & Marsal | Consumer Sentiment Survey, Spring 2026 | Spring 2026 | https://retaildive.com/news/most-consumers-arent-using-ai-for-product-discovery-yet/833604 | 25–41% of consumers use AI for product discovery in apparel, beauty and grocery (V2, trade-press) | Category-level discovery shift; supports a vertical focus |
| Oliver Wyman | Known Unknowns: key debates on the future of financial institutions in the age of AI | Jan 2026 | https://www.oliverwyman.com/our-expertise/insights/2026/jan/key-debates-future-of-financial-institutions-in-age-of-ai | [Forecast] agentic commerce ≥12% of e-commerce by 2029 | Long-run tailwind |

**Independent cross-check:**
- [Fact] A 2026 curl of the Shopify App Store found **4 of 10 sampled GEO apps already delisted**, no live app with more than 43 reviews, and prices as low as $9.99–14/month (competitive pass, group-4 addendum).
- [Fact] Several agency roundups list a crowded field of "GEO agencies for Shopify brands," including white-label GEO offerings that agencies resell at 30–50% margins (Passionfruit, NewEngen, Debutify, DEV/Searchless).

**Contradicting evidence (decisive):**
- [Fact] Shopify Catalog "structures a merchant's product data so agents can read it," and **Agentic Storefronts put products in front of shoppers in ChatGPT, Google and Muse** by default (Shopify holiday 2026). The "agent-ready catalog" problem is being solved natively and for free for Shopify merchants.
- [Fact] Bain: AI is **<1% of total traffic**.
- [Customer demand evidence] Thin app reviews and delistings point to weak small-merchant willingness to pay.

---

## 3. Customer profile

- **Customer:** US DTC brands on Shopify/Shopify Plus with $2–50M GMV, in a single vertical with high "best X for Y" AI query volume and claims sensitivity (supplements, skincare, baby, pet health).
- **Decision-maker:** founder/CEO at the smaller end; head of growth/e-commerce at the larger end. Often influenced by their Shopify agency.
- **Frequency of pain:** monthly, when they review channel reports. Urgency is low unless the brand sees a competitor recommended by ChatGPT.
- **What they spend today:**
  - SEO/content retainers (typically $2–10k/month, [Assumption]);
  - feed tools;
  - review apps;
  - some test a $29–249/month GEO app [Fact, app listings].
- **Where to reach them:**
  - Shopify Plus agency partners.
  - DTC communities (e.g., 2PM, DTC newsletters, Slack groups).
  - Vertical trade shows (e.g., Natural Products Expo; Cosmoprof for beauty).
  - LinkedIn and X.
  - The founder's existing e-commerce network. **This is a genuine founder-fit advantage.**

---

## 4. Product and differentiation

**What we build:**
- A prompt-panel runner across 4–5 assistants, with stored answers and citation sources.
- A per-vertical attribute schema (e.g., supplements: form, dosage, third-party testing, allergens).
- A Shopify metafield writer.
- A claims-safe copy checker (a rules list plus human review).
- An AI-referral attribution report: GA4 + UTM, landing-page heuristics, and post-purchase "how did you hear" survey integration.
- Mostly delivered as a service.

**Competitor table**
| Name | Price | Strengths | Weaknesses |
|---|---|---|---|
| Shopify Catalog + Agentic Storefronts | Free/native | Default syndication to ChatGPT, Google, Copilot, Perplexity | Plumbing only; no strategy or claims-aware content |
| Profound | Not public ($335M raised, $1.8B valuation) | Enterprise-grade tracking | Expensive; enterprise focus |
| Peec AI | Not verified in this pass | >$10M ARR; agency-friendly; shopping analytics | Tracking, not fixes |
| Semrush / Ahrefs AI-visibility trackers | Bundled with suites (background knowledge) | Existing SEO budget lines | Generic |
| Shopify GEO apps (StoreRank AI $29–79; LinkGPT $47; Vizby $249–599; ShopRank AI from $9.99; Visibly AI free–$199; AIVisible $14–64) | $9.99–599/month | Cheap, self-serve | 4 of 10 sampled delisted; ≤43 reviews |
| Pattern (GEO Scorecard) | Not public | Large e-commerce agency/marketplace | Mid-market and enterprise |
| GEO/SEO agencies (Netalico, Go Fish Digital, Charle, Elogic, NewEngen and many others) | Retainers | Relationships, full service | Generalist; many now white-label GEO |

**Why switch?**
- Vertical depth: claims-safe content and vertical attribute schemas.
- Fixes, not dashboards.
- Monthly pricing below agency retainers.

**What incumbents could copy:** almost everything. Shopify can extend Catalog guidance, Peec/Profound can add "recommendations," and agencies can buy white-label tools. **Defensibility is low.**

**Honest wedge assessment.** We tested the four plausible wedges:

| Wedge | Defensible? | Evidence |
|---|---|---|
| Another Shopify GEO app | **No** | Race to $9.99/month; 40% sampled delisting; Shopify native |
| Catalog/feed "agent-readiness" | **No** | Shopify Catalog + Agentic Storefronts make it default |
| Outcome-based pricing (pay per AI-referred order) | **Weak** | Attribution is unreliable (AI traffic often lands as "direct"; Shopify itself says attribution is partial), so outcome contracts invite disputes |
| Agency channel (white-label service to Shopify Plus agencies) | **Weak–moderate** | White-label GEO providers already exist; margins 30–50% to agencies; but agencies need vertical expertise and claims-safe content |
| **Vertical + claims-compliance specialism (supplements/skincare)** | **Moderate at best** | Claims risk is a real reason not to let generic AI write copy; expertise compounds; still copyable |

**Recommendation:** avoid as the founder's main venture. If the founder wants low-risk cash flow from existing e-commerce skills, run the vertical specialism as a productised service, sold through 3–5 Shopify Plus agencies. Cap the time invested, and use it as a learning channel for other commerce ideas.

---

## 5. Business model

**Pricing ([Our estimate]):**
| Tier | Price | Includes |
|---|---|---|
| AI Shelf Audit | $750 one-off | 40 prompts × 4 assistants, gap report |
| Monitor | $400/month | Monthly panel, competitor share, alerts |
| Monitor + Fix | $900/month | Plus 10 product fixes per month, FAQ/policy content, claims check |
| Agency white-label | $500/month per client brand | Agency resells at $800–1,200 |

**Margins ([Our estimate]):**
- Variable delivery cost (contract content specialist ~2–4h per client per month, plus prompt-run API costs ~$30–80) ≈ 35% of revenue. Gross margin **~60–65%**.
- Operating margin 20–30% if delivery is systematised; lower with agency revenue shares.

---

## 6. Customer acquisition

**First 10:**
- Founder network.
- Free 10-prompt "AI shelf snapshot" posted publicly for named categories (e.g., "who ChatGPT recommends for magnesium").
- Outreach to brands that lose in those snapshots.

**First 100:**
- 3–5 Shopify Plus agency partners (white-label).
- A monthly vertical "AI shelf index" newsletter.
- Speaking slots at vertical trade events.
- Case studies.

**First 1,000:** not realistic as a service without a large delivery team. That would require becoming software, which puts us back into the saturated app tier.

**Channel verdicts:**
- **Google Ads:** **no.**
  - [Fact] The 2025 average CPC across industries was **$5.26** (LocaliQ via MediaPost).
  - "GEO agency" and "AI visibility" keywords are bid on by funded tools and agencies. Keyword-level CPC is unknown; check Keyword Planner.
  - A $900/month service with uncertain retention can't absorb high CPCs.
- **Meta Ads:** **limited.** Possible for retargeting DTC founders with the free snapshot, but intent is low.
- **Best channels:** agency partnerships, founder content, the public category-snapshot content engine.

**CAC estimate ([Our estimate]):**
- ~$600–1,200 per customer via content plus founder sales.
- Via agencies: near-zero up-front, but a 30–40% margin share.

**Payback:** ~1–2 months on gross margin. The real risk is **churn**: we assume 5–8% per month because value is hard to prove.

---

## 7. MVP development

**Smallest useful product:**
- A prompt-panel script (assistant APIs where allowed, plus manual capture where not).
- A Google Sheet/Looker report.
- A Shopify Admin API metafield writer.
- A claims checklist.

**Essential features:**
- Prompt panel.
- Answer storage and diffing.
- Competitor share.
- Fix tracker.
- GA4 AI-referral segment.
- Post-purchase survey hook.

**Deliberately excluded:**
- Public app-store app.
- Self-serve onboarding.
- Multi-platform (Woo/BigCommerce).
- Automated content publishing.

**Tech stack:**
- Python or TypeScript.
- Postgres.
- LLM APIs.
- Shopify Admin GraphQL API.
- GA4 Data API.
- Simple dashboard (Next.js or Looker Studio).

**Data access:** Shopify collaborator access, GA4 read access, review platform exports.

**Build time with Claude Code:**
- **Demo:** 5–7 days.
- **Reliable paid product/service:** 3–4 weeks.

**Costs:**
- Development: <$3k.
- Operating ~$500–800/month at 10–20 clients, including API calls.

**Legal and regulatory:**
- **Claims compliance.** Health and cosmetic claims (FTC substantiation; FDA rules for supplements and cosmetics) mean our copy must be reviewed. We need E&O insurance and client sign-off.
- **Terms of service.** Automated querying of consumer AI products may breach their terms; prefer official APIs.
- **No guaranteed placement.** Reviewers note that "no agency can guarantee AI inclusion."

---

## 8. Financial potential (scenario model, not a forecast)

Staffing excludes the founder's own pay. Gross profit = MRR − 35% variable delivery cost − infrastructure, tools and overhead.

**Conservative** (ARPA $600/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | $600 | $1,800 | $300 | $500 | $0 | $670 | $370 |
| 6 | 6 | $600 | $3,600 | $500 | $600 | $0 | $1,740 | $1,240 |
| 12 | 12 | $600 | $7,200 | $800 | $800 | $2,000 | $3,880 | $1,080 |
| 24 | 20 | $600 | $12,000 | $1,000 | $1,500 | $4,000 | $6,300 | $1,300 |
| 36 | 25 | $600 | $15,000 | $1,200 | $2,500 | $5,000 | $7,250 | $1,050 |

ARR at month 36: $180,000

**Base** (ARPA $900/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 5 | $900 | $4,500 | $500 | $500 | $0 | $2,425 | $1,925 |
| 6 | 12 | $900 | $10,800 | $1,000 | $600 | $0 | $6,420 | $5,420 |
| 12 | 25 | $900 | $22,500 | $1,500 | $800 | $4,000 | $13,825 | $8,325 |
| 24 | 50 | $900 | $45,000 | $3,000 | $1,500 | $12,000 | $27,750 | $12,750 |
| 36 | 80 | $900 | $72,000 | $5,000 | $2,500 | $20,000 | $44,300 | $19,300 |

ARR at month 36: $864,000

**Optimistic** (ARPA $1,200/mo)

| Month | Paying customers | ARPA | MRR | Marketing /mo | Infra + tools/overhead /mo | Staffing /mo | Gross profit /mo | Operating profit /mo |
|---|---|---|---|---|---|---|---|---|
| 3 | 8 | $1,200 | $9,600 | $1,000 | $500 | $0 | $5,740 | $4,740 |
| 6 | 20 | $1,200 | $24,000 | $2,000 | $600 | $3,000 | $15,000 | $10,000 |
| 12 | 45 | $1,200 | $54,000 | $4,000 | $800 | $8,000 | $34,300 | $22,300 |
| 24 | 100 | $1,200 | $120,000 | $8,000 | $1,500 | $25,000 | $76,500 | $43,500 |
| 36 | 170 | $1,200 | $204,000 | $12,000 | $2,500 | $45,000 | $130,100 | $73,100 |

ARR at month 36: $2,448,000


**Assumptions:**
- ARPA $600 / $900 / $1,200.
- Audit-to-retainer conversion 25% / 35% / 45%.
- Monthly churn 8% / 6% / 4%. The customer counts shown are net of churn.
- CAC ~$800.
- Agency-sourced share 30% / 40% / 50%.
- No outside funding.

**Initial capital required:** <$5k.

**Break-even:** effectively from the first few clients (service model). With a $10k/month founder salary: base ~month 15–18; conservative never; optimistic ~month 6.

**Takeaway:** the base case reaches ~$860k ARR by month 36, as a services-like business with 60–65% gross margins. The $1M ARR path exists only in the optimistic case, and $10M+ is implausible without becoming a software company in a saturated tier.

---

## 9. Risks and failure scenarios

1. **Platform absorption.** Shopify's Catalog and Agentic Storefronts, plus Google/OpenAI merchant tooling, remove the technical half of the value.
2. **VC-funded tracking players** (Profound, Peec) add "fix" recommendations and agency plans.
3. **Unprovable ROI → churn.** AI attribution is partial, and AI is still <1% of total traffic for most retailers (Bain).
4. **Assistant volatility.** Answers change with model updates, so results look noisy and clients blame the service.
5. **Commoditised agencies.** Hundreds of SEO agencies rebranded as GEO; price pressure follows.
6. **Founder opportunity cost.** It is easy to get busy on low-margin service work.

**Abandon if:**
- fewer than 10 of 50 vertical brands buy a $750 audit after a free snapshot; **or**
- fewer than 30% of audit buyers convert to a ≥$400/month retainer; **or**
- no measurable lift in AI-answer share or AI-referred orders for 3 of the first 5 retainers within 90 days; **or**
- monthly churn >8% after month 6; **or**
- no Shopify Plus agency signs a white-label deal within 90 days.

---

## 10. Scores

| Criterion (weight) | Competitive-research score | Red-teamed score | Reason for change |
|---|---|---|---|
| Problem severity (15) | 6 | **5** | Shopify Catalog/Agentic Storefronts now handle catalog legibility by default; remaining pain is optional optimisation |
| Willingness to pay (15) | 4 | 4 | — |
| Market size/growth (15) | 8 | **7** | Industry forecasts are huge, but realistic serviceable market for a small vertical service is ~$2–7M ARR; AI <1% of traffic (Bain) |
| Competitive opportunity (10) | 2 | 2 | — |
| MVP speed/feasibility (10) | 9 | **8** | Reliable measurement across volatile assistants is harder than a demo |
| Acquisition feasibility (10) | 6 | 6 | — (founder network and agency channel help) |
| Margins/recurring (10) | 8 | **6** | The only defensible version is service-heavy (~60–65% gross margin) with high churn |
| Timing (5) | 8 | **7** | Timely, but the platform layer has already moved |
| Defensibility (5) | 2 | 2 | — |
| Capital efficiency (5) | 8 | 8 | — |
| **Weighted total (Σ score×weight/10)** | **61.0** | **54.5** | |

**Founder fit:** high. E-commerce and digital-marketing experience makes delivery and sales easy. But founder fit cannot fix a market where the platform gives the core away free.

**Ratings (/10):**
| Rating | Score |
|---|---|
| Overall attractiveness | 3 |
| Potential to reach $1M ARR | 4 |
| Potential for a $100M company | 2 |
| Potential for a $1B company | 1 |
| Confidence in evidence | 6 |

---

## 11. Sources

1. McKinsey, "The agentic commerce opportunity" (Oct 2025): https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-agentic-commerce-opportunity-how-ai-agents-are-ushering-in-a-new-era-for-consumers-and-merchants
2. Bain, "Agentic AI in Retail" (Nov 2025): https://www.bain.com/insights/agentic-ai-in-retail-how-autonomous-shopping-redefining-customer-journey/
3. Capgemini Research Institute, "What matters to today's consumer 2026": https://www.capgemini.com/insights/research-library/what-matters-to-todays-consumer-2026
4. Retail Dive on A&M Spring 2026 consumer survey: https://retaildive.com/news/most-consumers-arent-using-ai-for-product-discovery-yet/833604
5. Oliver Wyman, "Known Unknowns" (Jan 2026): https://www.oliverwyman.com/our-expertise/insights/2026/jan/key-debates-future-of-financial-institutions-in-age-of-ai
6. Shopify, "Agentic holiday 2026": https://shopify.com/news/agentic-holiday-2026
7. Shopify, "AI commerce at scale": https://www.shopify.com/news/ai-commerce-at-scale
8. Digital Commerce 360, Shopify–ChatGPT integration changes (Mar 2026): https://www.digitalcommerce360.com/2026/03/17/shopify-integration-with-chatgpt-changes/
9. Shopify Enterprise blog, generative engine optimization: https://www.shopify.com/enterprise/blog/generative-engine-optimization
10. Fortune, Profound $96M: https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible/
11. CMSWire, Profound $180M: https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/
12. Sacra, Peec vs Profound: https://sacra.com/research/peec-vs-profound/
13. ValueAddVC, AI search optimization startups 2026: https://valueaddvc.com/blog/ai-search-optimization-startups-2026-geo-aeo-funding-investors
14. Passionfruit, best GEO agencies for Shopify brands: https://getpassionfruit.com/blog/best-geo-agencies-for-shopify-brands
15. NewEngen, best GEO agencies for e-commerce: https://newengen.com/insights/best-geo-agencies-ecommerce-brands/
16. DEV/Searchless, white-label GEO practice: https://dev.to/searchless_ai/why-every-digital-agency-needs-a-white-label-geo-practice-in-2026-and-how-to-build-one-m4o
17. Debutify, Shopify GEO agencies ranked: https://debutify.com/blog/best-shopify-geo-agencies-ranked
18. eCommerce Fastlane, AI visibility agencies: https://ecommercefastlane.com/ai-visibility-agencies-ecommerce-brands/
19. MediaPost, LocaliQ 2025 Google Ads benchmarks: https://www.mediapost.com/publications/article/406007/cost-of-google-ads-rises-as-conversions-improve.html
20. Shopify App Store listings (fetched via curl by the competitive pass): apps.shopify.com/visibly-ai, /aivisible-ai-geo-aeo, /semly, /geo-kit-app (see group-4 addendum)
21. Internal: research/02-competitive-research/group-4-commerce-realestate-verticals.md; research/01-source-notes/batch-A, batch-C, batch-E
