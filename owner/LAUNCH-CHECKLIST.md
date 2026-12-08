# ALNO commercial launch: your checklist (one list)

Updated 2026-12-08. Everything below needs you: your accounts, keys, money or legal judgement. All the engineering work is done or in progress by the agents. Times are estimates.

**Never paste keys, passwords or tokens into chat.** Put them only in GitHub secrets, your password manager or the service's own settings.

GitHub settings used below (ALNO product repo):

- Secrets: https://github.com/Cwhite501/lumetask/settings/secrets/actions
- Variables: https://github.com/Cwhite501/lumetask/settings/variables/actions

---

## 1. Protect the business before taking money (about 35 minutes)

### 1a. Create your backup key (10 minutes)
Nightly backups are encrypted with a key only you hold. Without the key, nobody can read them, including GitHub and us. If you lose the key, the backups can't be read.

1. Install the free tool `age`:
   - **Mac:** open Terminal and run `brew install age`. If you don't have Homebrew, use the download below.
   - **Windows:** open PowerShell and run `winget install FiloSottile.age`.
   - **Download:** https://github.com/FiloSottile/age/releases
2. In Terminal or PowerShell, run:
   `age-keygen -o alno-backup-key.txt`
   It prints a line like `Public key: age1qxyz...`. Copy that `age1...` text.
3. **Store the key file securely** (this is the recovery key):
   - Open `alno-backup-key.txt` and copy its whole contents into your password manager (1Password, Bitwarden or Apple Passwords) as a secure note named **"ALNO backup recovery key"**.
   - Make a second, offline copy: print it, or put it on a USB stick kept somewhere safe.
   - Then delete `alno-backup-key.txt` from your computer.
   - Never put the key in GitHub, email or chat.
4. Add the **public** key (the `age1...` text, which is safe to share) as a GitHub **variable**, not a secret:
   https://github.com/Cwhite501/lumetask/settings/variables/actions → New repository variable
   - Name: `ALNO_BACKUP_AGE_RECIPIENTS`
   - Value: `age1...`
5. Tell me. I'll run a backup straight away and confirm the encrypted off-server copy exists.

**What the backup covers:**
- the database: accounts, subscriptions, agents and conversations;
- customer files;
- the server's settings and encryption keys;
- the push-notification keys.

Copies are kept in GitHub Actions, encrypted. A full restore from that off-server copy has been tested with a throwaway key; the agents will confirm the result in the launch report.

### 1b. Save the server's master keys in your password manager (5 minutes, after 1a)
The server's secret keys (`ENCRYPTION_KEY`, `BETTER_AUTH_SECRET` and the database passwords) are in every nightly backup, encrypted to your key. Losing them makes backups unreadable, so keep a copy:
1. The morning after 1a, open the latest successful run at https://github.com/Cwhite501/lumetask/actions/workflows/alno-production-backup.yml and download the artifact named `alno-backup-db-<number>`.
2. Unzip it. Paste your recovery key from the password manager into a temporary file `alno-backup-key.txt`, then run:
   `age -d -i alno-backup-key.txt settings-*.tar.age > settings.tar`
3. Open `settings.tar`; on a Mac, double-click it. In the `.env` file inside, copy `ENCRYPTION_KEY`, `BETTER_AUTH_SECRET`, `POSTGRES_PASSWORD` and any other `*_PASSWORD` lines into a password manager entry named **"ALNO production server keys"**.
4. Delete `alno-backup-key.txt`, `settings.tar` and the extracted files.

A full restore from this off-server copy was tested today: the database, all 3,410 customer files and the settings matched the server exactly. The restore runbook is `docs/lumetask/backup-and-restore.md` in the lumetask repo.

### 1c. Uptime alerts with UptimeRobot (10 minutes, free)
GitHub already checks the site every hour, but that's only a backstop. UptimeRobot checks every 5 minutes and alerts your phone.

1. Sign up at https://uptimerobot.com/signUp (the free plan) and install the UptimeRobot app on your phone.
2. Choose **+ New monitor** → type **HTTP(s)**, interval **5 minutes**, and create three monitors:
   - `https://alno.ai/`, named "ALNO homepage";
   - `https://app.alno.ai/health`, named "ALNO app";
   - `https://app.alno.ai/ready`, named "ALNO database" (this one turns red if the database is down).
3. Under alert contacts, tick your email and the mobile app for each monitor.
4. To check it works, open https://dashboard.uptimerobot.com: all three should show green "Up" within 5 minutes.

### 1d. Turn on Hetzner delete protection (2 minutes, free)
Go to https://console.hetzner.cloud → your project → the ALNO server → **Rescue & protection**, and turn on **Delete protection** and **Rebuild protection**.

### 1e. Confirm customers can reach support (3 minutes)
From your personal email, send a test message to **support@alno.ai** and check that it arrives in your Namecheap Private Email inbox (https://privateemail.com). Every ALNO email's reply-to and the Help page point to that address.

### 1f. Stripe: show the Terms checkbox at checkout (2 minutes)
Go to https://dashboard.stripe.com/settings/public and set the **Terms of service** URL to `https://alno.ai/legal/terms`, then Save. Stripe Checkout then makes customers tick "I agree to the Terms (renews monthly)". This is part of the auto-renewal consent.

---

## 2. Before you start Meta ads (about 1 hour, plus Meta's processing time)

### 2a. Email capacity: Resend Pro (3 minutes, about $20 a month; needs your approval)
ALNO's free email plan allows only 100 emails a day. It ran out once today, and when it does, sign-up and password-reset emails can't be sent; customers see an honest "try again later" message. An ad campaign will exceed it.
- Go to https://resend.com/settings/billing → choose **Pro** → confirm.

### 2b. Meta Pixel and Conversions API (30 minutes)
Tracking is built and tested. It's off only because these two values are missing.

1. Go to https://business.facebook.com/events_manager2 → **Connect data** → **Web**, name the pixel "ALNO", and copy its **Dataset ID** (digits only).
2. On that pixel, go to **Settings** → **Conversions API** → **Generate access token**, and copy the token.
3. Add both as GitHub **secrets**: https://github.com/Cwhite501/lumetask/settings/secrets/actions
   - `META_PIXEL_ID` = the digits;
   - `META_CAPI_TOKEN` = the token.
4. Verify the domain: go to https://business.facebook.com/settings/owned-domains → **Add** → `alno.ai`, choose the **DNS TXT** method, and add the TXT record at your DNS provider. Or tell me and I'll add the meta-tag method instead.
5. Tell me. I'll deploy, then use **Events Manager → Test events** to confirm PageView, ViewContent, Lead, CompleteRegistration, InitiateCheckout and Purchase.
6. In Ads Manager, optimise for **Purchase**. Use **CompleteRegistration** until you reach about 50 purchases a week. Put UTM tags on every ad link.
7. After launch, refresh the link preview at https://developers.facebook.com/tools/debug/ by entering `https://alno.ai/` and clicking **Scrape again**.

Note: tracking only starts after a visitor accepts cookies, so Meta will count fewer sales than Stripe shows. Judge campaigns by Stripe revenue too.

### 2c. OpenRouter limit: raise it on the day ads start (2 minutes)
All AI usage (chat, voice, images) runs on one OpenRouter key with a hard $50 limit, and about $18 of it is left. Customers prepay their credit, so this limit is not a cost: it's a safety fuse. **If it's reached, every customer's AI stops at once.** It must sit above what paying customers can use.

**Recommended limit:** about $100 for us, plus about $5 per active paying subscriber a month. Review it weekly.

| Paying subscribers | Typical AI cost a month | Worst case (everyone maxes every cap) | Recommended limit |
|---|---|---|---|
| up to 10 (first week) | under $20 | about $45 | **$150** |
| 20 | about $35 | about $85 | **$200** |
| 50 | about $80 | about $210 | **$350** |
| 100 | about $160 | about $415 | **$600** |

These numbers assume 60% Basic, 30% Plus and 10% Pro, using the per-plan costs in `docs/lumetask/unit-economics-2026-12.md`, rounded up. Worst case per subscriber: Basic about $2.50, Plus about $5.25, Pro about $10.65. Revenue from those subscribers is roughly 4 to 10 times their AI cost, so raising the limit never puts you at a loss. ALNO also emails a warning when less than $10 is left.

- **On ad day:** go to https://openrouter.ai/settings/keys → the ALNO key → set the limit to **$150**. Make sure your OpenRouter credit balance (https://openrouter.ai/settings/credits) is at least as high, with auto top-up on if you like.

---

## 3. Optional, but recommended soon

- [ ] **Brave Search API (search reliability):** search engines often block our cloud computers, so research tasks can come back with fewer sources. Get a key at https://brave.com/search/api/ (it has a small free allowance) and add it as the GitHub secret `BRAVE_SEARCH_API_KEY`.
- [ ] **Lawyer review (1–2 hours of counsel time):**
  - the auto-renewal disclosures and checkout consent;
  - the cookie and opt-in model and the "Do Not Sell or Share" wording;
  - the Terms, Privacy and Refund pages;
  - the illustrative purchase, booking and video scenes on the homepage, which ALNO can't yet do for customers.
- [ ] **Homepage version for Meta ad review:** the homepage shows the version you approved, including example scenes of purchases, bookings and a video ad. If Meta rejects ads as misleading, I can switch to the verified-only version with one setting, keeping the same design.
- [ ] **Hetzner server backups:** an extra off-site copy for about 20% of the server price. Console → server → Backups.
- [ ] **Trademark check on the ALNO name and the Glow logo** before heavy ad spend.
- [ ] **Test email inbox for automated checks:** create `test@alno.ai`, or a Gmail with an app password. Then add the secrets `ALNO_SMOKE_EMAIL`, `SMOKE_IMAP_HOST`, `SMOKE_IMAP_PORT`, `SMOKE_IMAP_USER` and `SMOKE_IMAP_PASSWORD`, so password reset and account deletion are re-tested in production automatically.

## 4. Not needed for the web launch (external, do any time)

- **Social sign-in:** Google, Apple, Microsoft and Facebook keys. Built and off until keys are added; the steps are in `docs/lumetask/social-sign-in.md`.
- **Phone apps:**
  - push setup (Expo, APNs, Firebase);
  - App Store and Google Play listings and submission;
  - a Google Play organisation account (D-U-N-S number, $25 fee).

  The details are in the older list, `owner/OWNER-CHECKLIST.md`.
- **Real purchases:**
  - official merchant channels;
  - Stripe Link production access;
  - a PCI review;
  - a first supervised test purchase.

  Real purchases stay off.
- **The GitHub repo name with a trailing dot:** rename `2027-business-research.` to `2027-business-research` to stop repeated approval prompts in Claude Code sessions. GitHub → repo → Settings → General → Repository name.
