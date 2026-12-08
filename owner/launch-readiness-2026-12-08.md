# ALNO: commercial launch readiness (2026-12-08)

Key:
- **VERIFIED**: checked in live production (app.alno.ai) by an automated customer run or by you.
- **TESTED (not live)**: passes automated tests in code or a test environment, but hasn't been run in production yet.
- **IN PROGRESS**: work is under way.
- **NOT BUILT / OFF**: doesn't exist yet, or is deliberately switched off.

## 1. Verified in production

| Area | Evidence |
|---|---|
| Sign-up open, sign-in, onboarding (7 screens, first assistant created) | Production smoke 47978534827, today |
| Billing: Stripe live checkout with a hard paywall, membership page, plan picker | Your real $9.99 Basic purchase; smoke billing step |
| AI tasks complete | Smoke step 4 |
| Research in the assistant's own cloud browser | Smoke step 7: read live Wikipedia and answered correctly |
| Assistants collaborating (handoff, shared file, combined result) | Smoke step 5 |
| Ask-first approvals on by default | Smoke step 6, settings and API |
| Settings, sign-out | Smoke steps 8–9 |
| Account deletion, including after computer and browser use | Production smoke reset, plus 7 requirements tested in code |
| Voice calls on desktop | Production voice run 47974918736. Each call type passed: <br>• simple question: first audio after 3.3 s, transcript exact <br>• interrupting ALNO: it stopped in 0.3 s <br>• starting a task by voice <br>• approvals: on screen only, a spoken "yes" doesn't approve <br>• after hang-up: "thinking…" clears and the mic turns off |
| Desktop apps: Windows (unsigned, with the warning note) and Mac (signed and notarised) | alno.ai/download, version 0.20.1 |
| Each customer's computer runs in its own gVisor sandbox, with DNS, the computer queue, idle release, storage limits, capacity alerts and the "ALNO is busy" message | Production diagnose: default runtime is gVisor (runsc) |
| Computer isolation: the agent can't capture, control or read the browser display. Checked on gVisor, standard Docker and the live server | Isolation run 47979377381, all 3 jobs passed |
| Image creation on Plus and Pro | Switched on in production, with no data retained by the provider. **Not yet run end to end**: it needs a paid test account |

## 2. In progress right now (parallel agents)

| Work | Status |
|---|---|
| ALNO operating outside websites | Code audit plus 4 live tests: download and deliver a file, upload a file, use an API key without the AI seeing it, hand sign-in to you. Running now |
| Which creative and business platforms ALNO can operate (Higgsfield, Runway, Kling, Canva, Suno and others) | Audit of routes and each platform's automation terms, under way. **Testing with real customer accounts needs accounts from you** (see section 4) |
| Voice | Longer conversations, accents, background noise, phone-sized screens. Queued after the website tests |
| Real-world tasks: Word, PowerPoint and Excel files, background and scheduled tasks, completion notifications, shopping up to the approval step | Queued after voice. Now possible because the fix that lets approved commands actually run is live |
| Image and video cost problems | Two holes being fixed in code, with video still off: <br>• charged by the provider but not saved, so the customer can retry for free <br>• several requests at once getting past the balance check |
| Email testing with a real inbox | Being built. Runs once you add the inbox secrets |
| Voice fix: a short "Hold on…" ending the caller's turn | Fixed in code; goes out in the next deploy |
| Logo | Five concepts ready for your choice |
| New landing page | Being built in preview, with the "ALNO operates your tools" demos |

## 3. Not built or deliberately off

| Item | Status |
|---|---|
| Real purchases, food ordering, Vault payments | **Off by design.** Needs your approval, a legal and PCI review, and a wallet provider |
| Vault (logins, keys) | Works today. The payment-controls switch stays off until you approve |
| Video creation inside ALNO | Off. Your direction: customers use their own video platforms through ALNO instead |
| Social media posting | Only possible through connected accounts, which haven't been tested in production |
| iPhone and Android apps | iOS in TestFlight (build 5), Android built for internal testing. **Not in the public stores** |
| Affiliate program | Built: 30% standard, 35% maximum. **Not activated** until you approve |

## 4. What needs you

1. **Choose a logo:** Echo, Glance, Lumen, Horizon or Knowing. Concepts: https://claude.ai/artifact/77zAJWbCeUQgDLqNN8Vc7r
2. **Meta tracking:** add the GitHub secrets `META_PIXEL_ID` and `META_CAPI_TOKEN`. Until then, no ad conversions are reported and no cookie banner appears.
3. **Test inbox:** create test@alno.ai (only if free) and add the 5 `SMOKE_IMAP_*` / `ALNO_SMOKE_EMAIL` secrets.
4. **OpenRouter balance:** about $18 left of the $50 limit. You chose to keep it for now. It must go up before ad traffic, or customers will see "ALNO is busy".
5. **Platform testing with real accounts:** to verify flows like "use my Higgsfield or Canva account", create free accounts on the platforms you care most about. Sign in through ALNO's sign-in handoff, or save the logins in ALNO's Vault yourself. Never share them in chat.
6. **Later decisions:**
   - image and video allowances per plan, and video privacy wording;
   - Vault-only activation;
   - affiliate launch;
   - publishing the mobile apps to the stores;
   - approving the new landing page.

## 5. What actually prevents paid advertising today

1. **Meta Pixel and Conversions API secrets are missing.** You can run ads, but you can't measure or optimise conversions. *Blocking for efficient ads.*
2. **OpenRouter balance is low (about $18).** An ad-driven traffic spike would exhaust it within hours to days. Customers would then see "busy" messages after paying. *Blocking.*
3. **The remaining production checks** (the isolation check has now passed):
   - voice on phones;
   - the real-world task run (documents, background tasks, notifications).

   These should pass first. They are running today, and I'll report any failure and fix it.

Not blocking, but recommended before scaling spend:
- the email delivery test with the real inbox;
- your logo choice and the new landing page, since the current live page is approved and works;
- the voice "Hold on" fix deploy.

**Bottom line:** after the checks running today pass, you add the Meta secrets and raise the OpenRouter limit. At that point ALNO is ready for a small, closely watched launch: modest daily budget, mobile-first ads. Purchasing, video creation and the native apps are not advertised until they're verified.
