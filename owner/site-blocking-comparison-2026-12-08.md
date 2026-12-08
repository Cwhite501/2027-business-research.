# When websites block the assistant's cloud computer: Grok Bot vs ALNO (2026-12-08)

## The short version

- **What Grok Bot does.** When a site blocks its cloud computer, Grok Bot does three things. It hands the step to the person ("computer takeover"). It recommends an official connector where one exists. And it has an optional desktop setting, **"Route traffic through this computer"**, that sends the cloud computer's web traffic out through the customer's own internet connection, "so sites see your own connection instead of the cloud computer's". Its docs also say the bot should hand CAPTCHAs and human checks to the person "rather than bypassing them".
- **What ALNO already matches.** ALNO already has the two parts that matter most and are clearly legitimate:
  - **Human takeover.** It is built, tested, and verified in production on Runway. The assistant stops, says "Needs you to complete a check", the customer takes control in the live view, then hands back. It already refuses to solve bot checks itself.
  - **Official integrations.** Connected apps (Composio) and MCP are built and tested.
- **What ALNO has that Grok Bot's docs don't mention.**
  - A tighter network fence around the cloud computer: no LAN, host or cloud-metadata access, and payment sites blocked at the network while purchases are off.
  - An agent that can use the customer's **own browser on their own computer**, with Allow / Allow once / Deny. This is "personal computer mode", built and smoke-tested on Windows, but switched off in production.
- **What ALNO does not have.** There is nothing that routes the cloud browser's traffic through the desktop app. I searched the code for proxy, egress, tunnel and relay, and checked the commit history. The only related piece is an operator-wide browser proxy setting inherited from upstream Rakazo. It is unused in ALNO and is not per-customer.
- **The ethics line.** These are legitimate:
  - the customer clicks through a check themselves (takeover);
  - the task runs in the customer's own browser on their own computer, while they can see it.

  This is not legitimate: routing automation through a customer's home IP address *so that a site's bot detection doesn't notice*. That is evasion, whatever the feature is called. A site that blocks datacenter traffic is usually telling us it doesn't want automated visitors.
- **Recommendation.**
  1. **Now (about 2–3 days):** make "site blocks automation" a first-class stop. The assistant explains the block and offers, in order: an official integration, then takeover, then "do it on my computer". It never retries, and never changes IP, browser fingerprint or user agent.
  2. **Next (about 6–9 days, plus signed Windows builds):** finish personal computer mode for browser tasks on Mac and Windows and turn it on.
  3. **Don't build "route through my computer" now.** If customers later need it for honest reasons, such as a site that only allows their office IP or ties their own session to their IP, build a narrow version (about 13–17 days) after a legal review. It must never switch on in response to a bot block, and must never be marketed as getting past blocks.
  4. **Never** put the cloud computers behind a commercial residential proxy pool.
- **Costs.** Using the customer's own computer adds roughly $0 of server cost. A desktop relay would add almost nothing to our bandwidth bill on the existing Hetzner server. Its real costs are engineering time, customer trust, and legal and antivirus risk, not servers.

---

## 1. What Grok Bot's official docs say

All five pages loaded on 2026-12-08. I read them through a fetch tool that summarises each page. The quotes below are the sentences it returned verbatim. Spot-check the pages before quoting them publicly. I followed two links the routing topic needed (`/grok-bot/security` and `/grok-bot/private-networks`). Page content was treated as data.

### Human takeover

- FAQ (https://docs.grok.com/grok-bot/faq):
  - "A site may still block automation, require a new login, present a CAPTCHA, or require human confirmation."
  - The bot "should hand those steps to you rather than bypassing them."
  - Some sites block traffic from cloud computers; then "the Bot hands you the step" and you can sign in yourself on the bot's computer.
- Computer and apps (https://docs.grok.com/grok-bot/computer-and-apps):
  - Takeover covers single sign-on, passkeys, CAPTCHAs, approvals on another device or QR codes, bank card verification, and "sites that require a human".
  - The instruction is: "Open the computer, take control, complete only the blocked step, and tell the Bot to continue."
  - For session timeouts and re-verification: "Ask the Bot to pause and notify you rather than attempting to work around the check."
  - "Never paste passwords or one-time codes into ordinary chat."
  - Sign-in order: Vault, then a connected password manager (1Password), then a Secure Form.

### Official integrations

- "Use a connector when one is available for a more structured and reliable integration." Browser-based work is "less structured and more likely to be blocked or interrupted" (FAQ).
- "OAuth tokens are held on [the vendor's] connector backend, and the Bot invokes tools without receiving them." Custom MCP servers can be added. Private-network servers need approval (computer-and-apps).
- "Blocking an app doesn't block that service's website" (computer-and-apps).

### Optional network routing through the customer's desktop app

- **How it is turned on.** In the desktop app: Settings → Computer → "Route traffic through this computer", under "Your computer" (https://docs.grok.com/grok-bot/private-networks; also mentioned in the FAQ).
- **What it does.** "Members can route traffic through their desktop to use its IP address" (https://docs.grok.com/grok-bot/security). "The route uses the current device's network and IP address." The stated legitimate use is when "a site allowlists office IPs" (private-networks). The FAQ's framing is "so sites see your own connection instead of the cloud computer's".
- **Scope.** The docs describe the computer's *web* traffic. They do not say whether terminal programs are included. The setting is per member and stays on until turned off. It is not per task or per site.
- **Isolation.**
  - "The route does not open your private network to the Bot."
  - "sites that resolve to a private or VPN address stay blocked on that route … unless they have been allowed for your organization."
  - "When a member routes traffic through their desktop, blocked sites stay blocked on that route too."
  - The docs don't say how localhost is handled (security, private-networks).
- **Consent and control.**
  - Each member turns it on themselves. No separate consent step is described.
  - It stops when the member turns it off, or when an Enterprise admin sets it to "Always off". Admins can also lock it "Always on".
  - The setting shows how many sites were blocked during the session.
  - Changes may restart the computer once, "keeping files and sign-ins".
  - The docs don't say whether the desktop app must stay open, and describe no bandwidth caps (private-networks, security).
- **Alternatives they offer.** Enterprise teams can install a networking client (e.g. Tailscale) with setup scripts. "Both paths are separate from the shared egress ranges" (security).

### Their security claims (https://docs.grok.com/grok-bot/security-faq)

- "Each user gets a dedicated Firecracker microVM with its own kernel, memory, and virtual devices." "One user cannot reach another user's computer."
- All of one user's bots share one computer, its cookies and logins. "Do not use separate Bots as a security boundary" (FAQ).
- "Logins and cards saved in Vault, and values entered in a Secure Form, are filled without the model seeing them."
- Site blocking under Network Controls (Enterprise) is "best effort, not a security boundary": bare IP addresses get through, and search results aren't filtered.
- They are in scope of ISO/IEC 27001 and 42001 certifications. Computers run in the US.

**What the docs do not claim.** They make no claim that routing helps against bot detection, beyond "sites see your own connection". There are no per-site allowlists for the route, no bandwidth limits, and no statement on localhost or IPv6 link-local.

## 2. What ALNO has today

Sources are in the `Cwhite501/lumetask` repo unless marked otherwise.

| Area | State | Evidence |
|---|---|---|
| Cloud computer | One sandboxed computer per assistant/Space, with its own Chromium. gVisor isolation check passed. One deploy-side fix (DNS under gVisor) was still listed as awaiting deploy in `purchasing-readiness.md` on 2026-12-08. | `.github/workflows/alno-computer-browser-isolation.yml`; `owner/ecosystem-status-2026-12-08.md` row 7 (this repo) |
| Network fence (egress) | "Restricted" mode lets computers reach the public internet only. The LAN, the Docker host and cloud metadata are dropped by host firewall rules, which a startup probe verifies. Payment providers are reset at the network while purchases are off. QUIC and Encrypted Client Hello are off so the firewall can see site names. | `infra/sandboxes/supervisor/src/computer-spec.ts` (`ComputerEgressMode`), `egress-probe.ts`, `infra/compose/restrict-computer-egress.sh`, `deploy/lumetask/host/computer-egress-extra.sh`, `docs/lumetask/purchases-launch.md` |
| Browser isolation | The browser runs as its own user with a private profile. DevTools is reachable only on a socket. The shell can't read cookies or drive the screen (H3b). CI passes under runc and gVisor. | `alno-computer-browser-isolation.yml`, `purchasing-readiness.md` |
| Detecting blocks and checks | Every page the browser reads is checked for a sign-in form, a code field or a CAPTCHA/human check (`detectAccessGate`). The assistant then asks for the right kind of takeover. | `docs/lumetask/teach-and-takeover.md` |
| Human takeover | **Verified in production** (sign-in handoff on Runway). States include "Needs you to sign in" and "Needs you to complete a check", with Take control, Hand back and Skip. The run pauses, so no screenshots are taken while the person types. In a live test the assistant wrote: "I won't solve a bot check on your behalf." | `teach-and-takeover.md`; `owner/ecosystem-status-2026-12-08.md` row 5 |
| Remembered sign-ins | Each assistant keeps its own browser profile, saved encrypted. Settings → Vault → Signed-in sites lists the sites and has Sign out. | `teach-and-takeover.md` |
| Vault | Logins, codes and wallet cards are filled by reference. Values never reach the model, logs or recordings. Live Vault is off in production. | `vault-security.md`, `purchasing-readiness.md` |
| Official integrations | Connected apps through Composio: per-customer identity, per-app Ask/Block, approvals. It needs `COMPOSIO_API_KEY`. MCP client with OAuth 2.1 and an SSRF guard (private, loopback and metadata ranges refused, DNS pinned). | `connected-apps-verification-2026-12.md`, `mcp-plan.md`, `feature-matrix.md` row 24 |
| Merchant APIs | Being surveyed separately by the route1-purchases agent in `docs/lumetask/retailer-access.md`, which is not on the main branch yet. Not duplicated here. | — |
| Personal computer mode (desktop app) | Built:<br>• opt-in pairing behind a native "Allow assistants to use this computer?" prompt<br>• Allow / Allow once / Deny cards<br>• authorised folders and apps (Chrome by default)<br>• an always-on-top "using this computer" bar with Pause and Stop<br>• emergency stop<br>• tenant isolation<br><br>Windows end-to-end smoke test passed on a CI runner. **Off in production** (`USER_DEVICES_ENABLED=false`).<br><br>Gaps:<br>• driving Chrome is untested on Mac and Windows<br>• commands on Windows run unconfined, so every command asks<br>• no per-task "run on my computer" picker<br>• Windows build unsigned | `docs/lumetask/personal-computer-mode.md`; desktop 0.20.1 downloadable (ecosystem status row 3) |
| Purchasing A (customer's store accounts) and B (Stripe Link Agent Wallet) | Being built in test mode. Real purchases off. Order cards bind merchant, lines, total and ship-to. | `purchases-launch.md`, `purchasing-readiness.md`, ecosystem status row 4 |
| **Route the cloud browser through the desktop** | **Missing.** Search results:<br>• "tunnel" hits are the error-report tunnel, webhook ingress and the screen viewer<br>• "relay" hits are mail, Apple Watch and chat<br>• no commit mentions residential routing<br><br>The only related code is the upstream **browser proxy PAC setting** (`SANDBOX_COMPUTER_BROWSER_PROXY_PAC_URL`). It is one script for the **whole deployment**, set by the operator, and points selected sites at an HTTP proxy. Under restricted egress the proxy must be on a public address. It is **unset** in ALNO. | `computer-spec.ts` lines ~278–313, `infra/sandboxes/computer/rakazo-browser`, `docs/self-host-docker-computers.md` "Browser proxy" |

## 3. Side-by-side

| Grok Bot capability (per its docs) | ALNO | Notes |
|---|---|---|
| Hands blocked steps (sign-in, CAPTCHA, human check) to the person | **Supported** | Verified in production; typed needs (`sign_in`, `two_factor`, `captcha`, `payment`) |
| Doesn't bypass CAPTCHAs / "pause and notify" | **Supported** | Model instruction plus takeover; no solver anywhere |
| Live takeover of the cloud computer | **Supported** | Web, desktop and phone-size screens; mobile takeover being audited |
| Vault / password manager / secure form; secrets never reach the model | **Partial** | Built and tested; Vault off in production; no 1Password integration |
| Official connectors (OAuth tokens held server-side) | **Supported** (needs Composio key live) | Composio plus MCP |
| Custom MCP servers; private-network servers need approval | **Partial** | Custom servers supported; private endpoints are refused outright on ALNO (stricter) |
| Run commands on the customer's own computer with Ask every time / Always / Never | **Partial** | Built (Allow / Allow once / Deny, folder scope); off in production |
| Agent uses the customer's own browser on their computer | **Partial** (ALNO goes further) | Grok's docs describe local commands, not local browser driving; ALNO has screen control of authorised apps (untested on Mac/Windows) |
| Per-user hardware-isolated computer | **Partial / different** | ALNO uses gVisor containers, not microVMs. Per-assistant computers and browser profiles (Grok shares one computer across a user's bots). |
| Network fence: no private/LAN/metadata | **Supported** (stricter by default) | Grok defaults to allow-all and calls site blocking "best effort" |
| Route cloud computer web traffic through the desktop | **Missing** | Only an operator-wide PAC proxy exists, unused |
| Admin lock for that route (Always on/off) | **Missing** | n/a |
| Static egress IPs for allowlisting | **Partial** | A single production server means one stable IP today, but it isn't a published product feature |

## 4. Should ALNO offer "route through my computer"?

### Option A: run the task in the customer's own browser (personal computer mode)

The desktop app drives Chrome on the customer's machine. Their own sign-ins, network and IP are used *because it really is the customer's browser*, with the customer able to watch.

- **Legitimacy.** This is clearly legitimate. It is the same as the customer using an accessibility or automation tool on their own computer. Merchant rules still apply: if a site shows a check or prohibits automation, the assistant stops and asks.
- **Consent and isolation.** These are already built: a native opt-in prompt, Allow / Allow once / Deny, an authorised-apps list, an always-on-top indicator, and Pause, Stop and emergency stop. No LAN exposure is created, because nothing new listens on the network.
- **Gaps before turning it on:**

  | Gap | Effort |
  |---|---|
  | Test Chrome driving on Mac and Windows | 2–3 days |
  | Per-task "do this on my computer" button, plus a hand-off from a blocked cloud task | 1–2 days |
  | Gate submit/pay/send actions inside Chrome, beyond the existing sensitive-field gate | 2–3 days |
  | Windows command confinement (AppContainer); not needed for browser-only tasks if commands stay "ask every time" | 5–8 days |
  | Signed Windows build | owner item, already in progress |

  **Total: about 6–9 days**, plus about 5–8 more days for Windows confinement.
- **Cost.** Roughly $0 of extra infrastructure. The work runs on the customer's machine; our server only carries tool calls and screenshots.
- **Caveat.** The cloud computer's payment firewall (layer 1) doesn't exist on the customer's computer. Only order cards and pay-click checks apply there (`purchases-launch.md`, "The user's own desktop"). Purchasing on the desktop should stay behind order approval and be tested separately.

### Option B: the desktop app as an outbound proxy for the cloud browser

**How it would work**

1. The cloud computer's browser gets a per-computer PAC script. Today's PAC setting is deployment-wide, so the supervisor would need a per-computer value, and a computer restart when it changes (Grok has the same restart).
2. The PAC script sends *only the task's allowlisted sites* to a relay endpoint on our server.
3. The relay forwards each `CONNECT host:443` over the desktop app's existing authenticated connection.
4. The desktop app opens the outbound connection.

TLS stays end to end. Neither we nor the desktop app sees page content.

**Required safeguards**

- **Per-task opt-in.** A native prompt that names the sites, such as "Let ALNO's cloud browser reach shop.example.com through your internet connection for this task?", with Allow for this task or Deny. Never on by default, never account-wide.
- **Allowlist of the task's sites only.** The desktop checks every host against it. Everything else goes direct from the cloud, or is refused.
- **No LAN or localhost.** The desktop resolves DNS itself and refuses private, loopback, link-local, CGNAT and unique-local IPv6 addresses, multicast, cloud-metadata addresses, and VPN interface ranges. It pins the checked address for the connection, so DNS-rebinding tricks fail. Ports 443 (and 80) only.
- **Visible indicator and instant off.** Reuse the "ALNO is using this computer" bar with a "Sharing your connection: 1 site" line and Stop. Turning off or quitting the app ends every connection at once. Phone and web Pause reach it as today.
- **Caps.** For example 200 MB and 30 minutes per task, plus a daily cap. Stop on idle. No background use while no task is running.
- **Merchant rules.**
  - The route is never chosen *because* a site blocked us.
  - If a bot check, block page or "automation not allowed" notice appears on the route, the task stops and offers takeover.
  - Payment hosts follow the same switch as the cloud firewall.

**Risks**

- **The customer's IP reputation.** Automated traffic from a home IP can get that IP flagged. The customer then sees CAPTCHAs or account locks in their own everyday browsing. Every action also looks like the customer did it personally.
- **LAN exposure.** This is the biggest engineering risk. One mistake in address checks (IPv6, DNS rebinding, router admin pages, `.local` names) exposes the home network to a cloud process. Grok's docs block private and VPN addresses but are silent on localhost.
- **Abuse.** A prompt-injected or misused assistant could aim traffic at third parties from a residential IP, and the legal attribution falls on the customer. Per-task allowlists limit this, but don't remove it.
- **Antivirus and app stores.** Apps that relay other parties' traffic through home connections look like "proxyware". Security products may flag the desktop app, which would damage the trust our signing work is building.
- **Legal and terms of service.** Many retailers' terms prohibit automated access *regardless of IP*. A different IP does not turn a prohibited visit into a permitted one, and evading a technical access control can raise anti-circumvention and computer-misuse questions. It needs counsel before launch.
- **Performance.** Every page the cloud browser loads travels over the customer's *upload* link. On typical home upload speeds, pages load noticeably slower, and it uses metered mobile data on hotspots.

**The ethics line**

Routing is legitimate only where the site wants *this person* and checks it by IP, for example:

- an office- or home-IP allowlist the customer controls;
- a region-locked service the customer is entitled to use from home;
- a bank that ends a session when the IP changes.

Routing because a site's bot management blocked datacenter traffic is evasion, because the block is the merchant's restriction. Grok's own wording, "so sites see your own connection instead of the cloud computer's", sits right on that line. ALNO should not copy that framing.

**Effort, at about 13–17 engineering days in total**

| Work | Days |
|---|---|
| Per-computer PAC and relay endpoint in API and supervisor, with auth and kill switch | 3–4 |
| Desktop proxy module: address checks, DNS pinning, caps, indicator, consent prompt, settings | 4–5 |
| Task allowlist, block-detection stop, logging (destination host and bytes only, no content), abuse limits | 2–3 |
| Tests (LAN/rebinding red-team, Mac/Windows CI), security review | 4–5 |

Plus legal review, which is not engineering time.

**Operating cost on our existing infrastructure**

- The relay runs on the current Hetzner server. Hetzner bills outbound traffic only, and CCX/CPX servers in EU locations include about 20 TB a month, with overage about €1 per TB (re-check on hetzner.com before relying on it).
- Most relayed bytes are page downloads arriving *into* our server from the desktop, which is free. Our outbound share is mostly the browser's requests to the desktop.
- **Worked example:** 1,000 opted-in customers × 30 routed tasks × 50 MB ≈ 1.5 TB a month passes through the relay. Even if all of it counted as outbound, it is within the included allowance, so **about $0–2 a month**. That is an average of roughly 5 Mbit/s, negligible CPU. No new servers or third-party proxies are needed.
- The real cost is engineering, support, and the risks above.

## 5. Recommendation

1. **Make blocks an honest, first-class stop (now, about 2–3 days).**
   - Extend `detectAccessGate` to recognise "access denied" and bot-management block pages, not just CAPTCHAs.
   - On a block the assistant stops and doesn't retry. It doesn't change user agent, fingerprint, IP or timing. It tells the customer plainly what happened.
   - It then offers, in order:
     1. an official integration or merchant API, if one exists (see `docs/lumetask/retailer-access.md` from route1-purchases);
     2. **Take control** in the live view;
     3. **Do it on my computer** (personal computer mode, once on);
     4. a link to open the page in the customer's own browser.
   - Keep a small "sites that prohibit automation" list, so those sites go straight to takeover-only.
2. **Ship personal computer mode for browser tasks on Mac and Windows (next, about 6–9 days, plus signed Windows builds).** This gives customers Grok's "use my connection" benefit in the cleanest possible way: their own browser, while they can see it.
3. **Do not build the desktop proxy relay now.** Revisit only with real customer demand for IP allowlists or IP-bound sessions. Then build the narrow version in section 4 (about 13–17 days) after legal sign-off. It must not be marketed as getting around blocks, and it must not activate in response to one.
4. **Guard against the bad version.** Keep `SANDBOX_COMPUTER_BROWSER_PROXY_PAC_URL` unset in ALNO production, and add a deploy check that refuses it unless the owner signs off. Never connect the cloud computers to a commercial residential proxy pool.
5. **Prioritise official integrations.** Composio and MCP are ALNO's equivalent of Grok's connectors and are more reliable than browsing. Merchant APIs for purchasing route A are covered by the route1-purchases survey.
