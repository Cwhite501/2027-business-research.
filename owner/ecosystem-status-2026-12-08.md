# ALNO ecosystem status (2026-12-08)

Key:
- **VERIFIED**: proven in live production.
- **TESTED**: passes automated tests or a test environment, but not proven in production.
- **BUILDING**: work in progress.
- **NEEDS YOU**: waiting on the owner.

| # | Component | Status now | Remaining work | Estimate | Needs you |
|---|---|---|---|---|---|
| 1 | **Landing page** | First complete preview published: https://claude.ai/artifact/3U37PD5tjsLsyy4C6sKBe5 (desktop and phone). 10 sections. Mobile LCP 1.8 s, Lighthouse 96–99. Live alno.ai unchanged | Independent review is running, then one fix round, then republish | ~1 day | Review and approve; choose a logo |
| 1 | **Logo and mascot** | Five concepts with 3D mascot states: https://claude.ai/artifact/77zAJWbCeUQgDLqNN8Vc7r | Refine the chosen concept, then roll it out everywhere, including voice | 1–2 days after your choice | **Choose a concept** |
| 2 | **iPhone app** | TESTED: TestFlight 1.0.0 build 5. Never submitted for review | Agent auditing: store compliance (web-only billing wording, account deletion), push, takeover on phones, screenshots, review notes | 1–2 days of engineering, then Apple review (~1–3 days) | Device test via TestFlight; approve submission |
| 2 | **Android app** | TESTED: AAB built. Not on Google Play | Agent auditing: Play Console listing, data safety, signing, push. New personal Play accounts need 12 testers for 14 days | 1–2 days of engineering, then the testers rule and review | Play Console access and testers; approve publishing |
| 3 | **Windows and Mac apps** | VERIFIED downloadable at alno.ai/download (0.20.1). Mac signed and notarised; Windows unsigned, with the warning note | Agent testing install, sign-in, updates, computer control, files, notifications, voice and uninstall on CI runners | ~1 day | 10-minute physical checks on your PC and Mac; a Mac update test |
| 4 | **Purchasing: A (your store accounts) and B (Stripe Link Agent Wallet)** | Vault, approvals and the purchase record exist. Live purchasing OFF | Two agents building in test mode: approval card with every cost line, re-approval on change, duplicate prevention, limits, lookalike-store checks, blocked categories, no blind retries; Link wallet and Payments & Wallet settings; Stripe, legal and PCI requirements | ~2–4 days in test mode. First real purchase depends on Stripe approval, legal and PCI | Stripe Dashboard steps (coming); legal and PCI decisions; approve the first real purchase |
| 5 | **Outside-website automation** | VERIFIED: download into chat, API key never seen by the AI, sign-in handoff on Runway. Upload FIXED in code, now in security checks | Deploy, then 12 workflow tests (all file types, sign-in and resume, remembered sessions, expired login, real tool use, 3-site chain, CAPTCHA, site errors). Connected Accounts page and phone sign-in being built | ~1–2 days | Free accounts on Higgsfield, Runway, Canva and Google, for real-platform tests |
| 6 | **Voice** | VERIFIED on desktop and phone-size screens: 3.3–3.5 s first reply, interrupt stops in 0.17–0.3 s, 7-turn memory, approvals screen-only. "Hold on" fix verified | Two small fixes (sentence pauses, loud noise) finishing, then frozen for launch | Next deploy | 10-minute check on a real phone and Bluetooth headset |
| 7 | **Commercial launch** | VERIFIED: sign-up, checkout, onboarding, billing, AI tasks, team work, approvals, settings, account deletion, computer isolation (gVisor and server check passed), monitoring and alerts, storage limits | Real-world run 3 now (documents, background tasks and notifications, shopping to approval). Cost-protection deploy. $0 Plus test subscription, then full Plus tests incl. image creation. Email delivery tests waiting on the inbox | ~1 day | **Meta Pixel ID and CAPI token secrets**; test@alno.ai inbox secrets; **raise OpenRouter before ads** |

## Genuine blockers to paid advertising
1. **Meta Pixel and Conversions API secrets are not set.** Without them, ad conversions can't be measured. Owner action, about 10 minutes.
2. **The OpenRouter balance (about $18) can't absorb ad traffic.** You chose to keep it unchanged for now. Raise it on the day ads start.
3. **Today's in-flight checks must pass:** the real-world run and the post-deploy smoke.

**Not blockers:** these can follow a soft launch.
- the new website (the live one is approved and works);
- the new logo;
- the store apps (the web works on phones; desktop is live);
- purchasing (the site labels it "coming soon" or "illustrative").

## Fastest path to ads
Today's checks pass, you add the Meta secrets and raise OpenRouter, then you start a small mobile-first Meta campaign on the current site. Swap in the new website and logo as soon as you approve them, which is about one day of work after your choices.
