# Brief for Top-5 MVP Implementation Plan Writers

Research-only project; today is 2026-12-02. Do NOT build the product. Write only your assigned plan files. Read first:
- The idea's full red-teamed profile in `research/deliverables/03-top-20-opportunity-reports/` (it contains competitors, pricing evidence, risks, financial scenarios). Stay consistent with it; where you disagree, say why.
- `research/00-progress/top20-profile-template.md` (founder context, writing rules, curl tip for web access; at most 8 WebSearch calls).

Founder: solo entrepreneur, experienced in operating businesses, e-commerce, digital marketing and building software with Claude Code. Budget ≤ $10k, 30 days, then decide go/no-go. Plain English throughout; define jargon. Label numbers [Fact]/[Estimate]/[Assumption]. No fabrication.

Each plan file (`research/deliverables/04-top-5-mvp-implementation-plans/0N-<slug>.md`) must contain:

1. **Summary box** — what we sell, to whom, price, why now, what would make us stop.
2. **30-day execution plan** — Days 1–3 market validation & customer discovery (who to contact, how many, scripts/questions); Days 4–7 product spec, landing page, prototype; Days 8–14 core MVP; Days 15–21 testing & onboarding early customers; Days 22–30 launch, acquisition, evaluation. Day-by-day tasks with owner (founder / Claude Code / contractor) and hours. Adjust the timeline honestly if the product needs longer (e.g., security review, design partners).
3. **Product requirements document (PRD)** — problem, users/personas, goals & non-goals, user stories, functional requirements (MVP vs later), non-functional (security, privacy, accuracy, uptime), acceptance criteria.
4. **Website & dashboard description** — pages, sections, key screens, what each shows.
5. **Core user journey** — step-by-step from first touch to paying and getting value.
6. **Architecture & database** — recommended stack (keep it simple and cheap), component diagram (ASCII or Mermaid), table-level schema (tables, key fields, relationships), data flows, where AI/LLMs are used and how errors are caught.
7. **Integrations** — exact third-party APIs/services, auth method, cost, access hurdles.
8. **Launch budget** — itemised table up to $10k (tools, data, legal/insurance, ads, contractors), plus monthly run-rate.
9. **Pricing page** — tier names, prices, inclusions, guarantee, FAQ.
10. **Landing page** — headline, sub-headline, value proposition, 3 proof points, CTA.
11. **Three advertising concepts** — channel (state whether Google, Meta, LinkedIn, or none is suitable and why), audience/targeting, hook, copy, creative description, expected CPC/CPL range with source or labelled assumption.
12. **Low-cost demand validation experiment** — design, cost, sample size, timeline.
13. **Success and failure criteria** — measurable thresholds at day 14 and day 30 (e.g., # discovery calls, # paid pilots, $ pre-sales, conversion rates), and the explicit kill rule.
14. **Ready-to-use Claude Code implementation prompt** — a complete prompt (in a fenced code block) the founder can paste into Claude Code to build the MVP after approval: stack, file structure, data model, features in priority order, testing requirements, security requirements, what NOT to build, and step-by-step milestones. Include a line reminding that this should only be run after the founder approves the opportunity.

Length: roughly 4,000–6,000 words per plan. Be concrete and practical.
