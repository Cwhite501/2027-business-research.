# ALNO: everything that needs you (one list)

Updated 2026-12-08. Tick items when you have time. Nothing here blocks the work agents are doing tonight.

## Before paid ads (the real blockers)
- [ ] **Meta tracking.** In GitHub, go to Cwhite501/lumetask → Settings → Secrets and variables → Actions, and add:
  - `META_PIXEL_ID`: in Events Manager, open your pixel → Settings → Dataset ID (digits only);
  - `META_CAPI_TOKEN`: on the same Settings page → Conversions API → Generate access token.

  About 10 minutes. Then tell me, and I'll deploy.
- [ ] **OpenRouter limit.** Raise it on the day ads start; about $18 of the $50 is left. You've chosen to keep it for now.

## Brand and website (your decisions)
- [ ] **Choose a logo** from round 2 (bigger eyes, Glance+Lumen). The link is coming.
- [ ] **Approve the new landing page.** The improved preview, with before and after review scores, is coming.

## Phones and computers (device checks, about 10 minutes each)
- [ ] **iPhone:** install TestFlight build 5 (or the newer build I send) and run the short checklist in `docs/lumetask/mobile-launch-status.md`.
- [ ] **Android:** install from the internal testing link and run the same checklist.
- [ ] **Windows PC and Mac:** download from alno.ai/download and run the 10-minute checklist in `docs/lumetask/desktop-launch-status.md`. Also run a Mac update test (install the old version, then let it update).
- [ ] **Voice on a real phone with Bluetooth headphones:** use the checklist in `docs/lumetask/voice-device-test.md`.
- [ ] **Store submission:** approve submitting the iPhone app to App Store review and publishing Android on Google Play, when the agents say they're ready. A new personal Google Play account needs 12 testers for 14 days before it can publish.

## Outside platforms
- [ ] For real-platform tests, create free accounts on the services that matter most to you (Higgsfield, Runway, Canva, Google). Then sign in through ALNO's sign-in screen, or save the logins in ALNO's Vault. Never in chat.

## Purchasing (when you're ready; nothing goes live without you)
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
