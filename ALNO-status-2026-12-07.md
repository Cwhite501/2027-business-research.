# ALNO: status summary (Dec 6–7, 2026)

A briefing on the new **ALNO consumer AI assistant**: what was built, what is running now and what is still open. No credentials or private URLs are included.

## 1. What ALNO is
- A consumer "AI that actually gets things done". You give it a task and it works on its own cloud computer (browser, files, research, documents, spreadsheets), runs routines in the background, and asks before anything important (sending, paying, deleting).
- **Business model:**
  - Managed AI models, so customers never need their own API keys. We use OpenRouter, priced at roughly 6x provider cost.
  - Subscriptions at **$9.99 / $19.99 / $39.99** with a hard paywall.
  - Target gross margin is 75–85%.
- **Codebase:** a private fork of the Apache-2.0 open-source project Rakazo, rebranded as ALNO. Licence notices are kept.
  - Stack: Node/TypeScript, Postgres, Stripe, Better Auth, and web, iOS/Android (Expo) and Windows/macOS (Electron) apps.
- **Relationship to the existing platform:** the original **ALNO platform** at alno.ai (repo ALNO-LLC/ALNO-Lovable, on Railway + Supabase) is a separate product: an MCP-driven hosting platform for founders' coding agents, on a $29 plan. It is **untouched** and being backed up. The new assistant will eventually take over the alno.ai homepage, but only after owner approval.

## 2. Done and merged (working)
- **Private preview server (Hetzner):**
  - Sign-in is limited to the owner's email.
  - Separate addresses for the marketing site, the app, the API and the docs, deployed through GitHub Actions.
  - Real AI tasks work on it.
- **Download fix:** file downloads (XLSX and others) now go through a secure server endpoint. The "opens ChatGPT" issue turned out to be a Windows file association on the owner's PC.
- **Model benchmark** (13 real tasks):
  - Claude Haiku 5.5 stays the default: 85% pass at about $0.045 per task.
  - DeepSeek V4.1 Flash passed 92% but is slower and about 3.5x the cost.
  - The Qwen and Kimi models scored lower and cost more.
- **ALNO brand:** logo, orange palette and fonts across the web, emails, mobile and desktop, with contrast-checked colours.
- **Chat redesign:** a reading column, a new composer, a new sidebar, clearer file cards, approval cards, the computer view docked beside the chat, and light and dark themes.
- **Model selector:**
  - "ALNO" with a plan badge, then Auto / Fast / Balanced / Advanced, then submenus for Claude, GPT, Gemini, Grok, DeepSeek, Qwen and Kimi. There are 16 models, each checked for zero data retention.
  - Plan limits are enforced on the server.
  - Per-task spend caps: Basic $1.50, Plus $3, Pro $8.
  - An admin page shows margins.
  - Caveat: only Haiku has been fully tested so far (see section 3).
- **Onboarding:**
  - An animated intro: meet ALNO, its own computer, works while you're away, Vault, assistants.
  - A chat-style setup: name your assistant and pick interests, with three suggested first tasks that start real runs.
  - A pricing screen.
- **Landing page:**
  - Hero "Your AI that actually gets things done.", task-box CTAs, use cases, pricing and FAQ.
  - Meta Pixel and Conversions API are built in. They stay off until keys are added, load only after consent, and never send conversation content.
  - UTM tracking.
- **First character set** (logo-based mascot plus 8 roles), with assets generated on fal.ai.
- **Desktop app:**
  - An unsigned Windows installer builds in GitHub Actions.
  - Personal-computer control works: pairing, permissions, tray, emergency-stop hotkey, and approvals for destructive actions.
  - It was tested with a real AI task, but only on Linux. The Windows .exe has not been run on Windows yet.
- **Apple setup:** workflows for App Store Connect, TestFlight and a notarised macOS DMG are ready. They are waiting on the owner's Apple API key and Expo token. There is also an iOS payments plan: in-app subscriptions through StoreKit, plus a US web link.
- **Composio app marketplace:** built, but switched off because it needs a project API key.
- **Backup tooling** for the original platform. Today we fixed a bug that would have stopped the backup workflow from running.

## 3. In progress right now
Each of these runs in parallel as its own agent or cloud session.

- **Character universe:** 12 original characters (Pip, Nimbus, Bolt, Tofu, Sprout, Comet, Wisp, Pebble, Jelly, Bean, Zip, Orbit).
  - Each has 19 animated states (thinking, browsing, using the computer, waiting for approval, success, sleeping and more).
  - Users can create and customise assistants: character, colour, name, personality, style, specialty, memory, apps, permissions, routines.
  - Also: an "Explore Assistants" area with 18 templates and a "My Assistants" dashboard.
- **Premium chat experience:**
  - An animated character header whose expressions follow real activity.
  - Character-based "working" states, expandable task cards showing the live computer, message animations, reactions, regenerate/edit, conversation search, rich tables and files.
  - Polished approval cards and a full-screen voice mode (depends on a voice provider).
- **Website showcase redesign:**
  - A premium desktop and mobile product showcase and a design system.
  - Animated demos: shopping, Tokyo travel, sales analysis, ads, birthday gift, research, voice, cloud computer.
  - Redesigned sections: models (with provider logos where allowed), security/Vault, approvals, privacy, and "How it works" (the robot-vacuum story).
  - A new /security page that makes only verified claims.
- **Website sections:** "Build your business with ALNO" (8 business categories) and "ALNO for everyday life", with animated demos. "Coming soon" labels are being removed: unverified features are hidden instead.
- **ALNO Vault:** saved logins with secure sign-in (passwords never reach the AI), secure forms in chat, password imports from Chrome, Apple, 1Password, Bitwarden and LastPass, saved addresses, spending limits, and order approval cards bound to the exact order.
  - Real purchases stay off until payment-provider, security and compliance checks pass.
- **Computer control and Teach ALNO:**
  - Take over the computer to sign in or handle 2FA/CAPTCHA, then hand back.
  - Saved sign-in sessions that can be revoked.
  - Record a workflow once and have it replayed or scheduled, without recording secrets.
- **Collaboration, memory and meetings:**
  - Assistants work together on shared projects.
  - Memory the user can edit and delete; assistants can never widen their own permissions.
  - Meeting-assistant research and build (Meet, Zoom, Teams), with no paid sign-ups without approval.
  - A master feature matrix covering everything requested and its status.
- **MCP support:** customers can connect their own MCP servers, and ALNO's own MCP server lets outside agents use ALNO. Its first pass is complete.
- **Affiliate programme:**
  - 30% lifetime recurring commission, a 30-day hold and a $50 minimum payout.
  - An affiliates page, dashboard, admin, fraud checks, network research and a database of 300+ prospects.
  - Kept private and disabled; no outreach.
- **Model verification:** every model is being tested end to end through real ALNO conversations (tools, computer tasks, metering, limits, fallbacks, Auto routing). Only models that pass will be offered.
- **New sign-in and sign-up:**
  - Google, Apple, email, passkeys, forgot password.
  - A split-screen design.
  - Journey: Get Started → account → verify → personalise assistant → plan → checkout → app.
  - Affiliate attribution is preserved throughout.
- **Original-platform reuse audit:** the original ALNO repo was connected today. The audit identifies what can be reused (sign-in setup, email provider, MCP tools and more) without running two sign-in or two billing systems.

## 4. Waiting on the owner (credentials and decisions)
Credentials go in as GitHub secrets or secure forms, never in chat.
- **Backup:** `SUPABASE_DB_URL`, `AGE_RECIPIENT` (the public half of an encryption key), and read access for the backup workflow to ALNO-LLC/ALNO-Lovable.
- **Stripe decision:** create a second Stripe account inside the same organisation (recommended), or share the existing account. A shared account is safe only if the two products never share customers.
- **Sign-in:** a Google OAuth client, an Apple Services ID and key, and an email provider key. The original platform's existing ones can be reused if suitable.
- **Apple:** an App Store Connect API key (Key ID, Issuer ID, .p8 file), the Team ID, a signing passphrase and an Expo token. Then create the iOS app record, and the Account Holder creates a Developer ID certificate.
- **Windows signing:** Azure Artifact Signing (about $10/month; may require 3+ years of business history) or a standard certificate. Until then, SmartScreen will warn.
- **Optional:** a Composio project key (for app integrations), Meta Pixel ID and CAPI token, and a voice provider (if needed).

## 5. Safety rules everyone follows
- Nothing on the live alno.ai, its database, DNS, Stripe or customers changes without the owner's approval.
- No public launch, app store submission or real purchases without approval.
- Passwords, card details and codes never reach the AI.
- No fabricated testimonials, statistics or certifications.
- Features are shown only once verified; otherwise they stay hidden.

## 6. Next steps
1. Merge each workstream as it finishes and passes its tests.
2. Rebuild and redeploy the private preview.
3. Send the owner screenshots, recordings and test results.
4. Deliver the final feature matrix and the launch-readiness report.
