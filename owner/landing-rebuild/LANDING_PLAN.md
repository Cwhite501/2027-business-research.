# alno.ai landing rebuild: plan

Status: **plan only, waiting for the owner's go-ahead.** No page code is changed on this branch.
Branch: `design/alno-landing-rebuild`, from `origin/main` at `8edd9f916` (the same commit as
`archive/landing-approved-2026-12-08`, the approved page this rebuild starts from).

Inputs: the owner's rebuild brief (11 sections, conversion mechanics, performance bars), plus one
owner change to it:

> Show ALNO's full vision, as if every capability works. Every capability gets a strong, confident
> demo. The one guardrail: a demo of a feature that is not live for customers today keeps a small,
> tasteful label, "Example" or "Coming soon". Not loud, never dropped.

So this is **not** a verified-only page. The brief's rule 1 ("every claim must be true today") now
reads: every claim is either live today, or labelled on the page. `CLAIMS_CHECKLIST.md` (next to
this file) lists every capability a planned demo shows, whether it is live, the evidence, and the
label it carries. Still out, whatever the label: fake testimonials, customer counts, ratings, stats,
press logos, certifications, and any wording or asset copied from Grok's page.

---

## 1. What exists today (inspected)

| Area                        | Where                                                                                                                                                                                      | Notes                                                                                                                                                                                             |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Framework                   | Astro, `apps/www`                                                                                                                                                                          | `@alno/landing-page` alias (astro.config.mjs) points at the page chosen in `src/landing/design.ts` (`flagship`).                                                                                  |
| Page                        | `src/components/alno/flagship/FlagshipPage.astro`                                                                                                                                          | Order: Hero, Launch (team), Creative, Devices, Mobile, Gallery, Personal, Trust, Pricing (+FAQ), Download, Final.                                                                                 |
| Copy and demo data          | `src/landing/flagship/content.ts`                                                                                                                                                          | Hero requests, team demo, gallery, creations, FAQ extras, trust copy.                                                                                                                             |
| Build modes                 | `src/landing/flagship/mode.ts`                                                                                                                                                             | `preview` (illustrative scenes) and `public` (verified only). **Production builds preview** (`deploy/lumetask/preview/preview.sh`, `PUBLIC_ALNO_FLAGSHIP_PREVIEW="${ALNO_FLAGSHIP_PREVIEW:-1}"`). |
| Readiness                   | `src/landing/flagship/readiness.ts`, `READINESS.md`                                                                                                                                        | Capability states and the old publish gate. Superseded by `claims.ts` (below).                                                                                                                    |
| Player                      | `src/landing/flagship/player.ts`                                                                                                                                                           | Hero request picker, typing, approval cards; IntersectionObserver already used.                                                                                                                   |
| Glow cube (3D)              | `MascotSlot.astro`, `mascot.ts`, `mascot-renderer.ts`                                                                                                                                      | One shared WebGL context, 30 fps cap, off-screen paused, SVG fallback, reduced motion respected. Lazy chunk (5.4 KB gz).                                                                          |
| Characters                  | `public/crew/3d/<id>.webp` (about 24 KB), `public/crew/3d/sm/<id>.webp` (about 7 KB), `public/crew/svg/<id>/<state>.svg` (idle, thinking, success, celebrating, greeting, sleeping, still) | Roster and personalities: `packages/ui-web/src/alno-crew/crew.ts`. 12 characters.                                                                                                                 |
| Tokens                      | `src/styles/flagship/flagship.css`                                                                                                                                                         | `--fs-bg #faf8f5`, `--fs-orange #f57222`, `--fs-orange-ink #b84a06`, `--fs-night`, `--fs-r 28px`, one easing. Fonts: Inter + Inter Tight.                                                         |
| "Illustrative example" pill | `.fs-pass__demo` in `styles/flagship/sections-2.css` (Devices flight pass)                                                                                                                 | Small, 99px radius, `#fff4e8` on orange ink. The model for the new label.                                                                                                                         |
| Pricing                     | `Pricing.astro` reads `src/alno.ts` `PLANS` ← `@rakazo/contracts` `SUBSCRIPTION_PLANS` (`packages/contracts/src/billing/plans.ts`)                                                         | Prices and allowances cannot drift from billing. Bullet "$X of AI usage every month" is built in `alno.ts` line ~104.                                                                             |
| FAQ                         | `landing/flagship/faq.ts` (shared `SHOWCASE_FAQ` + `FAQ_EXTRA`)                                                                                                                            | Also feeds structured data and `pages/index.md.ts`.                                                                                                                                               |
| Chrome                      | `components/alno/landing/LandingChrome.astro`, `LandingHeader.astro`                                                                                                                       | Sticky phone bar (`.l-sticky`, shows after the hero CTA, dismissable), cookie banner, footer.                                                                                                     |
| Analytics                   | `src/analytics.ts` (`capture()` to PostHog after consent), `src/tracking/landing.ts` + `meta-pixel.ts`                                                                                     | Pixel: PageView, ViewContent (pricing), Lead (`[data-cta]` click). Sign-up, checkout and purchase go to Meta Conversions API from the server (`apps/api/src/marketing/meta-conversions.ts`).      |
| A/B                         | `src/landing/variants.ts`                                                                                                                                                                  | `?v=a                                                                                                                                                                                             | b`, sessionStorage, `<html data-variant>` before paint, carried on events. |
| Links                       | `src/landing/links.ts` (`signupHref`, `CtaId`)                                                                                                                                             | UTM tags appended by `tracking/attribution.ts`.                                                                                                                                                   |
| Tests                       | `e2e/flagship-landing.spec.ts`, `homepage-screenshots.spec.ts`, `consent.spec.ts`                                                                                                          | The flagship spec fails the public build on preview-only phrases.                                                                                                                                 |

### Measured baseline (production-style build of main, `PUBLIC_ALNO_FLAGSHIP_PREVIEW=1`, today)

| Item                                                                 | Size                                                                                 |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `index.html`                                                         | 111 KB raw, 21 KB gzip                                                               |
| JS on first load                                                     | about 7 KB gzip (3 entry scripts) + 5.4 KB lazy Glow renderer                        |
| CSS                                                                  | about 17.7 KB gzip                                                                   |
| **After marketing consent on an ad visit** (UTM or referrer present) | `browser-signup-attribution` chunk **136 KB gzip (348 KB raw)** + PostHog 68 KB gzip |

The page itself is light. The heavy part is the consent-gated attribution chunk that every ad
visitor who accepts cookies downloads: on its own it is most of the brief's 150 KB budget. It is
fixed in this plan (section 5).

Also from `docs/lumetask/performance-2026-12.md`: the app's sign-in page, where every CTA lands,
paints in 5.6 to 7.4 s (864 KB compressed preloaded). That is outside `apps/www`, but it is the
largest conversion leak after the tap, so it is listed as a dependency (section 7).

---

## 2. Files

### Change

| File                                                          | Change                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/components/alno/flagship/FlagshipPage.astro`             | New section order (section 3), new NAV, new head boot script (uc + flags), preload of the default hero tab's first image only.                                                                                                                                                     |
| `src/landing/flagship/content.ts`                             | Rewritten: hero scenes, team demo, notices, capability cards, jobs, trust, final. Each demo names its capabilities (`needs`).                                                                                                                                                      |
| `src/landing/flagship/mode.ts`                                | Two modes become `vision` (default, ships: every demo, labels on) and `verified` (fallback kill switch: hides every labelled demo, for an ad-review emergency). `PUBLIC_ALNO_FLAGSHIP_PREVIEW` is replaced by `PUBLIC_ALNO_LANDING_MODE`; `preview.sh` updated in the same change. |
| `src/landing/flagship/readiness.ts`, `READINESS.md`           | Replaced by `claims.ts` and `CLAIMS_CHECKLIST.md`; `READINESS.md` keeps a pointer.                                                                                                                                                                                                 |
| `src/landing/flagship/faq.ts`                                 | 8 questions from the brief, answers matching the claims table.                                                                                                                                                                                                                     |
| `src/landing/flagship/player.ts`                              | Becomes the hero chat engine: tabs, typing pace, snag, decision, approval slide-up, final state, loop of about 12 s, `?uc=` default tab, Try-it playback, pause off-screen.                                                                                                        |
| `src/components/alno/flagship/Hero.astro`                     | Rebuilt as `HeroChat` (below), keeps headline markup and the orange second line.                                                                                                                                                                                                   |
| `src/components/alno/flagship/Launch.astro`                   | Becomes "One sentence. A whole team on it.": 5 messages + snag, result carousel.                                                                                                                                                                                                   |
| `src/components/alno/flagship/Trust.astro`                    | Three pillars + footer row.                                                                                                                                                                                                                                                        |
| `src/components/alno/flagship/Pricing.astro`                  | Outcome-first plans, Plus first on mobile, collapsed "What's included", quiz. FAQ moves to its own component.                                                                                                                                                                      |
| `src/components/alno/flagship/Final.astro`                    | Adds "Your first task takes one sentence."                                                                                                                                                                                                                                         |
| `src/components/alno/landing/LandingChrome.astro`             | Sticky bar text "ALNO · from $9.99/mo", hides over `#pricing`, 64 px max, safe-area padding. Footer gains "Desktop apps" → `/download`.                                                                                                                                            |
| `src/alno.ts`                                                 | Plan headline bullets lose "$X of AI usage every month" (moves into "What's included"); adds an outcome line per plan.                                                                                                                                                             |
| `src/landing/links.ts`                                        | `signupHref({ plan, prompt, agent })`; `CtaId` gains `tryit`, `job-<id>`, `proof`, `quiz`.                                                                                                                                                                                         |
| `src/landing/variants.ts`                                     | Generalised into flags (section 4.6).                                                                                                                                                                                                                                              |
| `src/analytics.ts`                                            | `capture(event, props)`; events from section 4.5.                                                                                                                                                                                                                                  |
| `src/tracking/landing.ts`                                     | Pixel `ViewContent` on hero tab view; `Lead` on CTA; `InitiateCheckout` on plan click (dedupe ids, see 4.5).                                                                                                                                                                       |
| `src/analytics.ts` → `@rakazo/core/signup-attribution` import | Replace with a slim cookie writer (no schema library in the browser), target under 5 KB gzip.                                                                                                                                                                                      |
| `src/pages/index.md.ts` / `src/landing/home-markdown.ts`      | The Markdown twin restates the new copy, labels included ("(example)", "(coming soon)").                                                                                                                                                                                           |
| `src/landing/structured.ts`                                   | FAQ structured data from the new FAQ; no review or rating markup.                                                                                                                                                                                                                  |
| `src/styles/flagship/*.css`                                   | New section styles; generalise `.fs-pass__demo` into `.fs-tag`.                                                                                                                                                                                                                    |
| `deploy/lumetask/preview/preview.sh` (`ship_www`)             | New env name for the mode; default `vision`.                                                                                                                                                                                                                                       |
| `e2e/flagship-landing.spec.ts`                                | Rewritten for the label rule (section 4.7) and the new sections; `homepage-screenshots.spec.ts` at 390×844 and 1440×900.                                                                                                                                                           |

### Reuse as they are

`MascotSlot.astro`, `mascot.ts`, `mascot-renderer.ts` (Glow cube), `Device.astro` (phone and laptop
frames), the 3D crew renders and SVG states, `LandingHeader.astro`, the cookie banner and consent
(`tracking/consent.ts`), `meta-pixel.ts`, `attribution.ts` (`tagSignupLinks`), `dots.ts`, the
generated images in `public/showcase/img/` (AVIF/WebP, 480/960), `public/flagship/app/voice-call-*.webp`
(see Chief in section 6), the `Personal.astro` maker logic (moved into Jobs), `/download` page.

### New

| New file                                                                       | What it is                                                                                                                                                                                     |
| ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/landing/flagship/claims.ts`                                               | One table: capability → `live: "yes"                                                                                                                                                           | "no" | "unsure"`, evidence path, label. `labelFor(needs)`returns`null`, `"Example"`or`"Coming soon"`. The single source the page, FAQ and Markdown twin read. Mirrors `CLAIMS_CHECKLIST.md`. |
| `components/alno/flagship/ClaimTag.astro`                                      | The label pill. Text exactly "Example" or "Coming soon"; 11–12 px, `#fff4e8` on `--fs-orange-ink` (AA), inline next to the step it qualifies; `aria-label` "Example scenario" / "Coming soon". |
| `components/alno/flagship/Character.astro`                                     | 3D avatar (`sm` in chat, full size in cards), name, idle blink-and-bob (transform only, under 2 s, paused off-screen and under reduced motion).                                                |
| `components/alno/flagship/HeroChat.astro`                                      | Six-tab chat card, tab pills in one scrolling row, approval card, final state, labels.                                                                                                         |
| `components/alno/flagship/TryIt.astro` + `landing/flagship/tryit.ts`           | Hero input, rotating placeholder, keyword matcher (no backend), "Sign up to run this for real →".                                                                                              |
| `components/alno/flagship/Proof.astro`                                         | Real-run player slot (poster, no play count, "Real run · date" badge), founder strip slot, hidden social-proof slots with `// TODO: real data only`. Renders nothing for an empty slot.        |
| `components/alno/flagship/Notices.astro`                                       | Lock-screen mockup, four notifications in sequence, tap opens a mini approval card.                                                                                                            |
| `components/alno/flagship/HowItWorks.astro`                                    | Three steps on one screen: You ask (voice screen), Its own computer (cloud browser), Or yours (folder tidy, Pause/Stop). Replaces Devices + Mobile.                                            |
| `components/alno/flagship/Capabilities.astro`                                  | Six cards with tiny loops.                                                                                                                                                                     |
| `components/alno/flagship/Jobs.astro`                                          | Life / Work tabs, horizontal job cards with Hire → sign-up `?agent=<id>`, plus the "Pick a face" maker. Replaces Gallery + Personal.                                                           |
| `components/alno/flagship/PlanQuiz.astro`                                      | Three questions, highlights a plan, no data sent.                                                                                                                                              |
| `components/alno/flagship/Faq.astro`                                           | 8-question accordion (`<details>`), `faq_open` event.                                                                                                                                          |
| `landing/flagship/uc.ts`                                                       | `?uc=` / `utm_content` → tab + subhead; inline boot string.                                                                                                                                    |
| `landing/flagship/events.ts`                                                   | Event names and scroll-depth observer.                                                                                                                                                         |
| `apps/www/TODO_ASSETS.md`                                                      | Real recording, founder photo, OG image, measured numbers (build phase).                                                                                                                       |
| `apps/www/CHANGELOG_LANDING.md`, `docs/landing-before/`, `docs/landing-after/` | Build-phase deliverables from the brief.                                                                                                                                                       |

### Retire from the main flow

`Creative.astro` (folded into the hero Create tab and the Content Studio job), `Devices.astro` and
`Mobile.astro` (into HowItWorks and Notices), `Gallery.astro` and `Personal.astro` (into Jobs),
`Download.astro` (footer link + `/download`). Files stay in the repo until the new page has been live
a week, then are deleted.

---

## 3. Section-by-section design

Mobile first at 390 px. One idea per screen. Each section has exactly one lead character; every
character used appears at least twice. Dark sections: Team and Final only (the brief allows two).
Target scroll time on a phone: under 70 s (today 130+ s).

### Mobile order (top to bottom)

| #   | Section                                         | Lead character       | Screens on a phone                         |
| --- | ----------------------------------------------- | -------------------- | ------------------------------------------ |
| 1   | Hero + Try it                                   | Pebble (default tab) | 1                                          |
| 2   | Proof                                           | ALNO Glow cube       | 1 (0 if no recording and no founder strip) |
| 3   | One sentence. A whole team on it. (dark)        | Tofu                 | 1.5                                        |
| 4   | It notices things for you                       | Pebble               | 1                                          |
| 5   | Its own computer. Or yours.                     | Pip                  | 1.5                                        |
| 6   | What it can do (six cards, swipe row on mobile) | one per card         | 1                                          |
| 7   | Pick a face. Give it a job.                     | Orbit                | 1.5                                        |
| 8   | Powerful. And polite about it.                  | Pip                  | 1                                          |
| 9   | Simple plans. Real work.                        | Pebble               | 1.5                                        |
| 10  | FAQ                                             | Orbit                | 1 (collapsed)                              |
| 11  | More life. Less work. (dark)                    | Glow cube            | 0.5                                        |

That is 11 blocks in about 11 to 12 screens. To get "about 8 sections" of scrolling, Proof hides
itself when empty, the capability grid is one swipe row on mobile, and the FAQ is collapsed.

On desktop (1440): hero is two columns (copy + CTA left, chat card right), capability grid 2×3,
jobs 6 across, pricing 3 across with Plus in the middle and lifted.

### 1. Hero

- Headline "You ask. / ALNO does." unchanged, orange second line. About 56 px on mobile, 96 px on
  desktop, Inter Tight, tight leading.
- Subhead A/B (flag `sub`):
  - A: "Your own AI team that actually does the errands, the research and the busywork. You just approve."
  - B: "Hand off the to-do list. A team of AI agents does it on their own computer and checks with you first."
- CTA "Get started →", microcopy "From $9.99/mo · Cancel anytime" (+ guarantee line only if the
  owner confirms one, section 6).
- Try it input directly under the CTA (section 4.3).
- Chat card below the CTA on mobile, at most 55% of the viewport (about 464 px at 844), tab pills in
  one horizontally scrolling row. Loop about 12 s per tab; types at a reading pace; approval card
  slides up. Character avatar beside every agent message; handoffs shown with "→".
- Tabs (default Deals; never start on Business):

| Tab      | Speaker                   | Snag → decision → approval                                                                                                             | Final state                             | Label                                                                                                     |
| -------- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Deals    | Pebble                    | Cheapest is refurbished; best new $549 at Store B; Store C $559 with a free battery. "Add Store C to cart?" [Add to cart] [Show all 9] | "Ordered · arrives Thursday"            | "Coming soon" on the Ordered card (buying for you); "Example" on "Add to cart" (carts not confirmed live) |
| Trip     | Nimbus                    | $412 lands 11:40 pm vs $468 lands 6:05 pm. [$468, land at 6pm] [$412, late]                                                            | Flight card "Booked · seat 14C (aisle)" | "Coming soon" on the booking card; the comparison itself is research (live)                               |
| Bills    | Pebble                    | Speaks first: internet bill $65 → $89, area plans from $55. "Send this message to your provider?"                                      | "Sent · reply expected in 2 days"       | "Example" (reading your bills and sending need connected accounts)                                        |
| Errand   | Pip                       | Warranty form needs the serial number, "Snap a photo?" User sends it. "Form filled in. Submit?"                                        | "Claim submitted · Ref W-20481"         | "Example" (submitting on a maker's site with your account)                                                |
| Create   | Comet                     | "Make 3 Instagram ads for my candle shop." Three real generated images. "Version B fits your shop's style best. Want captions too?"    | Three ads + captions                    | none (images live on Plus and Pro). A small "Video · Coming soon" chip under the images.                  |
| Business | Tofu → Zip, Pebble, Comet | Short Driftfield launch with the Workshop A/B snag                                                                                     | Store · brand kit · launch plan         | "Example" (building a store on your account)                                                              |

- Copy fix against the brief: "Version B tests best" becomes "fits your style best": we have no ad
  test data.
- Trust strip under the card: "Asks before it pays or sends · Works while you're away · We don't
  train AI on your chats or files." (The brief's "Asks before anything important" is broader than
  what the approval system enforces; see the checklist.)

### 2. Proof

- Real, unedited, sped-up screen recording (20–30 s) of one live hero task, with a "Real run ·
  <date>" badge, poster frame, no play count, under 1.5 MB. Recommended task: the Deals research up
  to "cart ready" or a Zip comparison, both live today.
- Founder strip: photo slot and one sentence, wording from the brief, **only if the owner confirms
  he wants that personal detail public** (section 6).
- Hidden slots for testimonials, ratings, user counts, each with `// TODO: real data only`. They
  render nothing until data exists.
- If neither the recording nor the founder strip is ready at launch, the section does not render.

### 3. One sentence. A whole team on it. (dark)

- Group chat in five messages, with the snag:
  1. Tofu → team: "Brief: Driftfield. Coastal sneakers first."
  2. Zip → Pebble: "Workshop A can't do under 300 pairs."
  3. Pebble: "Then Workshop B. Margin drops to 61%, still fine."
  4. Comet → Tofu: "Brand kit and launch images done."
  5. Tofu → you: "Store is ready to open. One OK: the ad budget." [Approve] [Change]
- Result carousel (swipe): Store ("Example"), Ad images (none), Brand kit (none), Launch plan docx
  (none). The "Drop 02" placeholder swatches are removed; every card uses a real generated image.
- Team handoffs themselves are live (verified team project run); only the store carries a label.

### 4. It notices things for you

Lock-screen mockup, notifications in sequence; a tap opens a mini approval card. One "Example" pill
on the phone frame covers the whole scene (phone push and reading your accounts are not live).

- Pebble: "3 subscriptions renew this week. You haven't opened one since August. Cancel it? Saves $13.99/mo."
- Nimbus: "Your Saturday flight is delayed 2h. I found a nonstop that keeps your dinner plans. Switch?"
- Jelly: "12 new emails. 2 need you today. Drafts are ready for the rest."
- Bean: "School picture day is Thursday. Form's filled in. Sign it?"

### 5. Its own computer. Or yours.

Three steps on one screen (no empty desktop area):

1. **You ask**: by text or voice, the real voice-call screenshot (casting caveat in section 6).
2. **It works on its own computer**: cloud browser mockup. Pip: "Sign in to your airline so I can
   change the seat. Your password stays with you." Label "Example" on the sign-in handoff (takeover is
   built and tested, not confirmed in production).
3. **Or on yours**: Bolt tidies Downloads on a Mac, with Pause / Stop. Label "Coming soon"
   (personal computer mode is off for customers). Line: "Other bots live in a work chat app. ALNO
   lives on your phone, your laptop and its own computer." The competitor is named only if the
   owner approves.

### 6. What it can do (six cards)

| Card         | Character | Title                         | Loop                                                                    | Label                                                        |
| ------------ | --------- | ----------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------ |
| Initiative   | Pebble    | It speaks up first            | Price-drop watch ping                                                   | Example                                                      |
| Own computer | Pip       | It uses websites like you do  | Returns form on a store site                                            | Example                                                      |
| Teach once   | Bolt      | Show it once. It remembers.   | Record "download last week's sales into my sheet", replays every Monday | Example                                                      |
| Memory       | Bean      | It learns how you like things | "FYI, I'm vegetarian" → "Saved" → dinner plan adjusts                   | Example (until memory is confirmed in production; then none) |
| Teamwork     | Tofu      | Agents hand off to each other | Zip → Pebble → Comet relay                                              | none                                                         |
| Meetings     | Jelly     | It takes the notes            | Video-call grid with Jelly's tile → "Follow-up email drafted"           | Coming soon                                                  |

The bill-increase alert from the brief's Initiative card is already in the hero and in Notices, so
this card uses a price-drop watch instead (no repeated demos).

### 7. Pick a face. Give it a job.

Life / Work tabs, horizontal card row, each card: 3D character, job, one line, "Hire" (sign-up with
`?agent=<crew id>`). The "Pick a face" maker (name + character) sits under the row.

| Job                    | Character | Label                                                       |
| ---------------------- | --------- | ----------------------------------------------------------- |
| Deal Hunter            | Pebble    | none (finding prices is research)                           |
| Trip Planner           | Nimbus    | none (plans; does not claim booking)                        |
| Subscription Cleaner   | Pebble    | Example                                                     |
| Returns and Warranties | Pip       | Example                                                     |
| Family Organizer       | Bean      | Example                                                     |
| Homework Helper        | Sprout    | none                                                        |
| Inbox Keeper           | Jelly     | Example                                                     |
| Content Studio         | Comet     | none ("posts, ads and images" are made, not published)      |
| Business Launcher      | Tofu      | Example                                                     |
| Researcher             | Zip       | none                                                        |
| Invoice Chaser         | Pebble    | Example                                                     |
| Weekly Routines        | Bolt      | Example (until scheduled routines are confirmed; then none) |

Pebble leads three jobs. Wisp and Orbit get no job card in the brief; Orbit leads the maker and the
FAQ, Wisp appears in the maker only (no medical claims).

### 8. Powerful. And polite about it.

Three pillars, one visual each; the page's only standalone approval card lives here.

- **It asks first**: "In Ask, the default, paying, sending email and changing your calendar wait for
  your tap. You choose the rest in Settings." (The brief's "Buying, sending, booking and deleting
  always wait" overstates it: "Never ask" mode exists, and file actions on its own computer don't ask
  by default. Trust copy is not a demo, so it carries no label and must be literally true.)
- **Your logins stay yours**: "You sign in yourself. ALNO doesn't see or keep your password."
  ("Card number" is dropped until agent purchases and the Vault are live.)
- **Your data isn't training data**: "We don't use your conversations or files to train AI models.
  Delete your account and data anytime." (Privacy policy's own words.)
- Footer row: Stripe-secured checkout · Cancel in Settings · support@alno.ai · Security · Privacy.

### 9. Simple plans. Real work.

- Outcome first; credits, computer hours, voice minutes, storage and tasks at once in a collapsed
  "What's included" row (still read from `plans.ts`).
- Basic $9.99: "Everyday errands and research. About N tasks a month." Plus $19.99 (Most popular,
  first on mobile, highlighted): "Hand off real work every week. Images included." Pro $39.99:
  "Long-running tasks, routines and up to 5 agents working at once." (Pro `concurrentRuns` is 5.)
- N per plan: owner question 1 (estimate there).
- "Which plan is right for me?" three-question quiz, highlights a plan, no data leaves the page.
- Risk reversal only if the owner confirms one.

### 10. FAQ (8, accordion)

What is ALNO? · How is it different from ChatGPT? · Will it buy or send anything without asking? ·
Is my data safe? · Is there a free trial or guarantee? · What counts as a task? · Can I cancel
anytime? · Is there an app?

The answers agree with the labels: buying and booking "are coming soon; today ALNO gets you to a
ready cart or plan and you check out"; video "is coming soon"; "Is there an app?": "ALNO works in
your phone's browser and as a desktop app for Windows and Mac. iPhone and Android apps are coming
soon." The 72-hour grace period after a failed payment goes into the cancel answer.

### 11. Final CTA (dark)

"More life. Less work." with the big Glow cube, "Your first task takes one sentence.", "Get
started". The Download section leaves the flow; "Desktop apps" goes in the footer.

### Visual and motion

Orange is the only accent; warm off-white `--fs-bg`. One type family (Inter Tight display, Inter
text, as today). Body 16–17 px. Section titles at most two lines at 390 px. Cards 20–24 px radius,
soft shadows. CSS + WAAPI only; no animation library. `prefers-reduced-motion`: no typing, final
states shown. IntersectionObserver pauses everything off-screen.

---

## 4. Conversion mechanics

### 4.1 Ad-matched hero (`?uc=`)

- Values: `deals` (default), `travel`, `bills`, `errands`, `create`, `business`. If `uc` is absent,
  `utm_content` is searched for the same keywords.
- An inline boot script in `<head>` (like `VARIANT_BOOT`) sets `<html data-uc>` before first paint.
  All six tabs are server-rendered; CSS shows the matched one, so there is no layout shift and no
  hydration wait. The subhead gets a matched line per uc (copy table in `uc.ts`), still under the
  `sub` flag.
- The matched tab's first image is the only preloaded image; the default preload is Deals.

### 4.2 Sticky mobile CTA

Reuse `.l-sticky`. Text "ALNO · from $9.99/mo" + "Get started". Shows after the hero CTA leaves the
screen; hides while `#pricing` is on screen; height ≤ 64 px plus `env(safe-area-inset-bottom)`;
dismiss kept. `data-cta="sticky"`.

### 4.3 "Try it" input (no backend)

- Field with a rotating placeholder ("Find me a cheaper phone plan…", "Plan a weekend in Denver…",
  "Make 3 ads for my candle shop…").
- On submit: keyword match to the closest tab (deal/price/cheap → Deals; flight/trip/hotel → Trip;
  bill/subscription/internet → Bills; return/warranty/form → Errand; ad/post/logo/image → Create;
  business/launch/store → Business; else Deals), play it, then "Sign up to run this for real →" to
  `signupHref({ prompt })`.
- The typed text is never sent to analytics (only the matched tab and the length bucket).
- **Dependency:** the app does not read `?prompt=` or `?agent=` today (only `next`, `plans`,
  `plan`). Plan: carry them through `next=/app?prompt=…&agent=…` and add a small app change to
  prefill the composer and preselect the character. Until that ships, the links still work and the
  extras are ignored.

### 4.4 Exit-intent / scroll-depth nudge

Built behind a flag, off by default; only if the owner approves (section 6). Never in the first
10 s, once per visit, opens the proof video. Needs the proof recording first.

### 4.5 Analytics

PostHog after consent (`capture(event, props)`), every event carries the flags and uc:

`hero_tab_view`, `hero_tab_click`, `try_it_submit` (tab, length bucket), `proof_video_play`,
`job_card_click` (job, agent), `pricing_view`, `plan_click` (plan), `cta_click` (location: header,
hero, sticky, tryit, job, plan, final), `faq_open` (question id), `scroll_25/50/75/100`.

Meta: Pixel already sends PageView, ViewContent (pricing) and Lead (CTA); add ViewContent on the
first hero tab view. Sign-up, checkout and purchase already go through the Conversions API from the
server with event ids. A browser `InitiateCheckout` on plan click is added only with the server's
event id scheme so Meta deduplicates it; otherwise it is left to the server. All of it stays behind
the existing cookie banner and Global Privacy Control.

### 4.6 A/B flags

Generalise `variants.ts` into flags set before paint and kept for the tab's visit:
`sub=a|b` (hero subhead), `tab=<uc id>` (default tab when no uc), `order=plus|basic` (pricing order
on mobile). URL: `?f=sub:b,order:basic`; random 50/50 assignment for `sub` only when the owner turns
the test on. Flags go on `<html data-*>` and on every event.

### 4.7 Label rule, enforced

- Every demo element carries `data-needs="cap1 cap2"`. `labelFor(needs)` picks the label: any `no`
  → "Coming soon"; else any `unsure` → "Example"; else none.
- The e2e spec loads the page and fails if any element whose needs are not all `yes` has no visible
  `ClaimTag` inside it, or if a label is hidden, under 11 px, or below AA contrast.
- It also fails on banned phrases: testimonial / user-count / rating patterns, "Grok" (unless the
  owner approves naming), and any number on the forbidden list in the checklist.
- `verified` mode (kill switch) hides every labelled element; the same spec checks that build too.

---

## 5. Performance bars

| Bar                     | Target                                                                    | Plan                                                                                                                                                                                                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Lighthouse mobile       | Perf ≥ 90, A11y ≥ 95, Best Practices ≥ 95, SEO ≥ 95                       | Run in CI on the built `dist`; block on regression.                                                                                                                                                                                                                                  |
| LCP                     | < 2.0 s, mid-range phone, 4G                                              | The headline text is the LCP element; one preloaded hero image (≤ 25 KB AVIF); fonts already preloaded.                                                                                                                                                                              |
| JS on the landing route | < 150 KB gzip, **including the consent-gated chunks an ad visitor loads** | Today: about 12 KB before consent, about 216 KB after consent on an ad visit. Replace the 136 KB signup-attribution chunk with a slim writer (< 5 KB); load PostHog (68 KB) after `requestIdleCallback`. New page JS budget: ≤ 25 KB gzip for player, Try it, notices, quiz, events. |
| HTML                    | ≤ 30 KB gzip                                                              | Today 21 KB; six server-rendered tabs add some.                                                                                                                                                                                                                                      |
| Images                  | AVIF/WebP, explicit width/height; characters lazy below the fold          | Chat avatars use `sm` (7 KB); 3D full renders only in cards.                                                                                                                                                                                                                         |
| Video                   | Hero/proof video < 1.5 MB, poster frame, `preload="none"`                 |                                                                                                                                                                                                                                                                                      |
| Layout                  | No horizontal scroll at 360 px; tap targets ≥ 44 px; AA contrast          | e2e checks at 360 and 390 px.                                                                                                                                                                                                                                                        |
| Social cards            | OG/Twitter image with a character and the headline                        | New 1200×630 image (TODO_ASSETS).                                                                                                                                                                                                                                                    |
| Scroll time             | < 70 s on a phone                                                         | Measured with a scripted scroll at a steady reading speed in the screenshot spec.                                                                                                                                                                                                    |

---

## 6. Owner questions (answers needed before coding)

1. **Tasks per plan.** No real usage data exists yet. Estimate from `plans.ts` and
   `docs/lumetask/unit-economics-2026-12.md` / `unit-economics.md` §2.1: an average task on the
   default model costs about $0.33 of plan credit (benchmark, two searches included). That gives
   **about 30 (Basic), 60 (Plus) and 120 (Pro) average tasks a month**, but only about 9 / 19 / 39 if
   the customer picks a pricier model, and a long computer task can use far more. Recommendation:
   show the rounded-down "about 25 / 50 / 100 everyday tasks a month", with "varies by task" in
   "What's included", until real usage replaces it. Confirm, or give other numbers.
2. **Guarantee or free first task.** Today the FAQ says "No free trial", and the refund policy
   (`src/legal/refunds.md`) says payments are generally non-refundable, case by case. A "7-day
   money-back guarantee" needs that policy changed first. A free first task needs a trial credit in
   the app. Which one, if any?
3. **Name the competitor?** Recommendation: no. Say "Other bots". Naming invites trademark and
   comparative-ad issues and Meta ad review problems.
4. **Exit-intent / scroll nudge.** Approve or not. Recommendation: scroll-depth nudge only, and only
   once the proof recording exists.
5. **Founder strip.** The brief's wording names the founder and his town. Do you want that personal
   detail public? If yes: a photo (square, at least 400 px) and one sentence.
6. **Proof recording.** None exists in the repo (only the illustrative serum ad and character
   loops). Who records it, and which task? Recommendation: a live research task (Deals to "cart
   ready", or a Zip comparison) on production with a test account, unedited, sped up, dated.

Also needed (found while planning):

7. **Chief.** The brief's voice agent "Chief (orange fruit)" is not in the 12-character cast. The
   name comes from the existing voice screenshot (`public/flagship/app/voice-call-300.webp`), whose
   orange-fruit avatar is from the older character set. Options: re-shoot the voice screen with a
   cast character (Orbit, the default), or keep the screenshot and drop the name from copy.
8. **Confirm three "unsure" capabilities** so their labels can come off: shopping carts prepared up to
   approval, memory, and scheduled routines (one `alno-production-smoke` run with
   `scenario=realworld`, `tasks=shopping,schedule` would settle carts and schedules).
9. **Invented stores and prices.** Demos of live capabilities use invented stores (Store A/B/C) and
   prices. They get no label under your rule. Do you also want one quiet line under the hero, "Stores
   and prices in these demos are examples"? Recommendation: yes; it costs nothing and helps with ad
   review.

## Character casting

| Brief name | Crew id   | Asset                                   | Job on the page                       | Notes                                                                                                |
| ---------- | --------- | --------------------------------------- | ------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Orbit      | `orbit`   | `crew/3d/orbit.webp`, `crew/svg/orbit/` | All-rounder, the maker and FAQ        | Rose planet, golden ring                                                                             |
| Nimbus     | `nimbus`  | `crew/3d/nimbus.webp`                   | Travel                                | White cloud                                                                                          |
| Pebble     | `pebble`  | `crew/3d/pebble.webp`                   | Money: Deals, Bills, notices, pricing | Midnight stone                                                                                       |
| Comet      | `comet`   | `crew/3d/comet.webp`                    | Creative                              | Magenta star                                                                                         |
| Tofu       | `tofu`    | `crew/3d/tofu.webp`                     | Business partner, team lead           | Butter-yellow cube                                                                                   |
| Zip        | `zip`     | `crew/3d/zip.webp`                      | Researcher                            | Blue triangle (today's page uses Zip for gift shopping; moves to research)                           |
| Jelly      | `jelly`   | `crew/3d/jelly.webp`                    | Inbox keeper, meetings                | Aqua jellyfish                                                                                       |
| Pip        | `pip`     | `crew/3d/pip.webp`                      | Errands, own computer, trust          | Peach mochi                                                                                          |
| Bolt       | `bolt`    | `crew/3d/bolt.webp`                     | Routines, teach once, "or yours"      | Pearl robot                                                                                          |
| Bean       | `bean`    | `crew/3d/bean.webp` (teal little house) | Home and family, memory               | Redrawn as a teal house in `8edd9f916`; today's page uses Bean for dinner ordering, which is dropped |
| Sprout     | `sprout`  | `crew/3d/sprout.webp`                   | Tutor                                 | Green egg                                                                                            |
| Wisp       | `wisp`    | `crew/3d/wisp.webp`                     | Wellbeing (maker only)                | Lilac ghost; no medical claims                                                                       |
| **Chief**  | **none**  | `flagship/app/voice-call-*.webp` only   | Voice                                 | **Not in the cast.** See question 7. No character is invented.                                       |
| (ALNO)     | Glow cube | `MascotSlot`                            | The company's face: proof, final CTA  | Not a crew member                                                                                    |

---

## 7. Effort and risk

| Work                                                                           | Effort                                               |
| ------------------------------------------------------------------------------ | ---------------------------------------------------- |
| `claims.ts`, ClaimTag, label e2e rule, mode change, deploy script              | 0.5 day                                              |
| Hero chat (six tabs, player rewrite, uc boot, flags) + Try it                  | 2 days                                               |
| Proof, Team, Notices, HowItWorks                                               | 1.5 days                                             |
| Capabilities (six loops), Jobs + maker                                         | 1.5 days                                             |
| Trust, Pricing + quiz, FAQ, Final, sticky bar, footer                          | 1 day                                                |
| Analytics events, Pixel changes, slim attribution writer                       | 0.5 day                                              |
| Markdown twin, structured data, OG image                                       | 0.5 day                                              |
| Performance pass, Lighthouse, screenshots before/after, changelog, TODO_ASSETS | 1 day                                                |
| **Total**                                                                      | **about 8.5 working days**, plus owner review rounds |
| App side (outside www): read `?prompt=` and `?agent=` after sign-up            | 0.5 day, separate change                             |

| Risk                                                                            | Likelihood | Mitigation                                                                                                               |
| ------------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------ |
| Meta rejects ads, or customers complain, because demos show unlaunched features | Medium     | Labels on every not-live claim, enforced by e2e; FAQ agrees; `verified` kill switch rebuilds without them in one deploy. |
| A label is lost in a later edit                                                 | Medium     | The e2e rule fails the build.                                                                                            |
| Trust copy overstates approvals or password handling                            | Medium     | Trust copy is limited to what `docs/approvals.md` and the privacy policy say; listed in the checklist.                   |
| Chargebacks from "Ordered"/"Booked" scenes read as promises                     | Low–medium | "Coming soon" on the outcome card itself, FAQ says it plainly.                                                           |
| JS budget blown by consent-gated chunks                                         | High today | Slim attribution writer; idle-load PostHog.                                                                              |
| Sign-up page is slow (5.6–7.4 s LCP)                                            | High       | Outside www; flagged as the biggest leak after the tap.                                                                  |
| Scroll time still over 70 s                                                     | Medium     | Proof hides when empty; capability row swipes; measured in the screenshot spec.                                          |
| Branch collision                                                                | Low        | A local branch with the same name exists in another worktree; this branch was pushed from its own clone.                 |
| Real-run recording or founder photo not ready                                   | High       | Proof section hides itself; launch does not wait on it.                                                                  |
