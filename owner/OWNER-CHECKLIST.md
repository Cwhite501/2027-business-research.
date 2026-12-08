# ALNO: everything that needs you (one list)

Updated 2026-12-08. Tick items when you have time. Nothing here blocks the work agents are doing tonight.

## Morning: stop the repeated approval prompts (5 minutes)
- [ ] **Rename the GitHub repo** `Cwhite501/2027-business-research.` to `Cwhite501/2027-business-research` (no trailing dot): GitHub → the repo → Settings → General → Repository name → Rename. GitHub keeps redirects from the old name, and no data is lost.
  - **Why:** the session's folder is named after the repo, and a folder name ending in "." looks like a risky Windows path. Claude Code therefore always requires your manual approval for file writes there; no setting can turn that safety check off.
  - **After renaming:** start a new Claude Code session on the renamed repo (branch `claude/autonomous-ai-saas-product-nnso4j`). All work is pushed to GitHub, and the ALNO product repo is unaffected.
  - **Tonight:** I write the owner files in a normal-path copy and push them from there, so nothing waits on you.

## Before paid ads (the real blockers)
- [ ] **Email sending limit (blocks launch). Needs your approval to pay.** ALNO sends its emails through Resend on the free plan, which allows 100 emails a day. That limit was reached today (8 Dec), partly by our own test runs, so until it resets, password-reset and sign-up emails can fail. I've stopped the tests from sending sample emails, so this can't happen again from testing. With paying customers, 100 a day is still too low. To raise it:
  1. Go to resend.com and sign in, then open Settings → Billing.
  2. Choose **Pro** (about $20 a month for 50,000 emails; check the price shown).

  About 3 minutes. Until then, launch only with ad spend kept small.
- [ ] **Meta tracking.** In GitHub, go to Cwhite501/lumetask → Settings → Secrets and variables → Actions, and add:
  - `META_PIXEL_ID`: in Events Manager, open your pixel → Settings → Dataset ID (digits only);
  - `META_CAPI_TOKEN`: on the same Settings page → Conversions API → Generate access token.

  About 10 minutes. Then tell me, and I'll deploy.
- [ ] **OpenRouter limit.** Raise it on the day ads start; about $18 of the $50 is left. You've chosen to keep it for now.

- [ ] **Web search for research tasks (affects research quality). Needs your decision.** ALNO has no search service, so agents search on public results pages, and search engines often block our cloud computers. When that happens, research tasks find fewer sources. The legitimate fix is an official search API. ALNO already supports Brave Search, which has a small free monthly allowance; check the current price at brave.com/search/api. To turn it on:
  1. Sign up at brave.com/search/api and create a key.
  2. Add it in GitHub (Cwhite501/lumetask → Settings → Secrets and variables → Actions) as `BRAVE_SEARCH_API_KEY`, then tell me.

  About 10 minutes. Not a hard blocker: research still works, just less reliably.

## Brand and website (your decisions)
- [x] **Logo chosen: Glow 1.6 XL** (round 3, approved 2026-12-08). Rolling out to the app, site and apps. A trademark professional check is still recommended before heavy advertising.
- [ ] **Approve the new landing page.** The improved preview, with before and after review scores, is coming.

## Social sign-in (free; it switches on as soon as the keys are added)
Built and tested, and off until the keys are added. The full click-by-click guide is `docs/lumetask/social-sign-in.md` in the lumetask repo. Add each value as a GitHub secret (Cwhite501/lumetask → Settings → Secrets and variables → Actions), then tell me, and I'll deploy.
- [ ] **Google** (about 15 minutes): go to console.cloud.google.com, then APIs & Services → Credentials → OAuth client (Web).
  - Redirect URI: `https://app.alno.ai/api/auth/callback/google`.
  - Secrets: `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`.
- [ ] **Apple** (about 20 minutes): go to developer.apple.com, then Identifiers → Services ID `ai.alno.signin`, with Sign in with Apple turned on.
  - Return URL: `https://app.alno.ai/api/auth/callback/apple`.
  - Create a key with Sign in with Apple turned on.
  - Secrets: `APPLE_CLIENT_ID`, `APPLE_TEAM_ID`, `APPLE_KEY_ID` and `APPLE_PRIVATE_KEY`.
- [ ] **Microsoft** (about 15 minutes): go to entra.microsoft.com, then App registrations → New, and choose "any organization and personal accounts".
  - Redirect URI: `https://app.alno.ai/api/auth/callback/microsoft`.
  - Secrets: `MICROSOFT_CLIENT_ID` and `MICROSOFT_CLIENT_SECRET`.
- [ ] **Facebook** (about 20 minutes, plus Meta's app review): go to developers.facebook.com, then create an app with Facebook Login.
  - Redirect URI: `https://app.alno.ai/api/auth/callback/facebook`.
  - Secrets: `FACEBOOK_CLIENT_ID` and `FACEBOOK_CLIENT_SECRET`.

## Phones and computers (device checks, about 10 minutes each)
- [ ] **iPhone:** install TestFlight build 5 (or the newer build I send) and run the short checklist in `docs/lumetask/mobile-launch-status.md`.
- [ ] **Android:** install from the internal testing link and run the same checklist.
- [ ] **Windows PC and Mac:** download from alno.ai/download and run the 10-minute checklist in `docs/lumetask/desktop-launch-status.md`. Also run a Mac update test (install the old version, then let it update).
- [ ] **Voice on a real phone with Bluetooth headphones:** use the checklist in `docs/lumetask/voice-device-test.md`.
- [ ] **Push notifications (iPhone and Android): all code is done; about 30 minutes of free account setup.** Exact clicks: `docs/lumetask/mobile-push-setup.md` (lumetask repo).
  - Expo (free): create the project, then add the GitHub variable `RAKAZO_EXPO_PROJECT_ID` (not a secret).
  - Apple Developer: create an APNs key and upload it to Expo (Credentials → iOS → ai.alno.app).
  - Firebase (free): add the Android app `ai.alno.app` and add the whole `google-services.json` as the GitHub secret `GOOGLE_SERVICES_JSON`.
  - Firebase → Service accounts → generate a key, then upload it to Expo (Credentials → Android → FCM V1).
  - Then tell me: I rebuild both apps with one command, and push is tested on TestFlight (and on Android once the Play app exists).
- [ ] **TestFlight:** accept the TestFlight invite in your email (your tester status is still "Invited").
- [ ] **App Store Connect, before submitting:**
  - rename version "1.0" to "1.0.0", then select build 5;
  - fill in App Privacy using the answers in `docs/lumetask/app-store-privacy-answers.md`;
  - set the Privacy Policy URL to https://alno.ai/app/privacy/ (the support URL and description are already set);
  - add App Review contact info and a demo account.
- [ ] **Google Play as ALNO LLC (recommended):** register a NEW organization Play developer account. Organization accounts skip the "12 testers for 14 days" rule for new personal accounts. You'll need: the D-U-N-S number (check whether ALNO LLC already has one from Apple enrollment; otherwise it's free from Dun & Bradstreet, up to ~30 business days), the $25 one-time Google fee (your approval), the company website, phone and email, and your ID. Details: `owner/app-store-policy-2026-12-08.md`.
- [ ] **Google Play Console:** create the ALNO app. Enter the listing, data safety and content rating from the prepared files. Add 12 testers for 14 days (required for new personal accounts). **Tip:** registering the Play developer account as an organization (ALNO LLC, with a D-U-N-S number) skips the 12-tester rule. Also accept any pending Apple and Google agreements yourself; no agent accepts them.
- [ ] **Store submission:** approve submitting the iPhone app to App Store review and publishing Android on Google Play, when the agents say they're ready. A new personal Google Play account needs 12 testers for 14 days before it can publish.

## Outside platforms
- [ ] For real-platform tests, create free accounts on the services that matter most to you (Higgsfield, Runway, Canva, Google). Then sign in through ALNO's sign-in screen, or save the logins in ALNO's Vault. Never in chat.

## Purchasing (when you're ready; nothing goes live without you)
- [ ] **Key decision: how ALNO buys at big stores.** Amazon, DoorDash, Uber Eats, Instacart, Walmart, Target, Booking.com, Expedia and standard Shopify stores all forbid an unapproved AI agent buying on a customer's account in their terms. ALNO is set to refuse them. Recommendation:
  - use official agent channels instead: Walmart Agent Gateway, Instacart Developer Platform (shopping-list links), Amazon product links, and Stripe Link agentic checkout;
  - keep "your own store account" purchasing for smaller merchants whose terms allow it.

  Each official channel needs you to apply or sign an agreement. Details: `docs/lumetask/retailer-access.md` and `merchant-account-purchases.md` (lumetask repo).
- [ ] **Purchase safety defaults** (current settings; change any you like): first purchase at a new site up to $200; 3 purchases an hour; 10 a day; 5 different stores a day; stop after 3 declines a day; gift cards, crypto and money transfers always blocked; alcohol needs extra confirmation.
- [ ] **Stripe Dashboard steps** for Link Agent Wallet production access. The exact clicks will be in `docs/lumetask/link-agent-wallet.md`.
- [ ] **Legal:** review of Link's terms and our purchase terms (outside lawyer; you approve the cost first).
- [ ] **PCI:** the card-security assessment the agents identify (a QSA opinion, roughly $2k–$10k; you approve the cost first).
- [ ] **Approve the first real test purchase** (a small amount, with you watching).

## Deferred (preserved, resume any time)
- [ ] **Test email inbox:**
  - Create test@alno.ai if your Namecheap Private Email plan has a free slot. Otherwise, use a new Gmail account with an app password.
  - Add the 5 secrets: `ALNO_SMOKE_EMAIL`, `SMOKE_IMAP_HOST`, `SMOKE_IMAP_PORT`, `SMOKE_IMAP_USER`, `SMOKE_IMAP_PASSWORD`.

  The tests are built and waiting. The production check skips email until then.
- [ ] **Later decisions:**
  - video allowances and privacy wording (video stays off);
  - activating Vault-only;
  - launching the affiliate program (30% standard, up to 35%).
