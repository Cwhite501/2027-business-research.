# ALNO Vault and purchasing: what you need to do

Vault and purchasing stay OFF until you approve activation.

## 1. Payment wallet: Stripe "Link Agent Wallet"
ALNO pays through Stripe Link's wallet for AI agents. The card stays in Link; you approve each
purchase in Link, which issues a single-use card. Preview program; US and Canada only for now.

1. Sign in to your existing Stripe account (the one ALNO billing uses). No new account needed.
2. Read: https://docs.stripe.com/agentic-commerce/link-agent-wallet
3. Apply for an OAuth client: https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth
   (app name: ALNO).
4. When Stripe approves, save the client ID as a GitHub secret (never paste it in chat). Claude
   wires it in.
5. Lawyer review of Link's preview terms: Link as the default payment method, loss and transaction
   caps, no profiling, American Express AI-training ban.

## 2. PCI compliance: a scoping opinion
- What: a short opinion from a Qualified Security Assessor (QSA) confirming ALNO's scope. ALNO
  never stores card numbers or security codes; Link holds the card. Questions: does ALNO stay in
  the lightest self-assessment category (SAQ A)? Does typing a single-use card at a shop's checkout
  make ALNO a "service provider"?
- Who: an assessor from https://www.pcisecuritystandards.org/assessors_and_solutions/qualified_security_assessors
  (also ask Stripe support for a recommendation).
- Rough cost/time (general market estimate, not a quote): about $2,000-$10,000, 1-4 weeks. Get two quotes.
- Claude writes the technical brief (where card data goes, what ALNO stores) on request.

## 3. Controlled test purchase (prepared; about 30 minutes of your time)
1. Purchasing is switched on for test shops only.
2. You watch one purchase: approval card, approve in Link, pay, receipt email, purchase history entry.
3. Emergency stop pressed; a second order must be refused.
4. Switch off again unless you approve going live.

## 4. Security gaps
- Stronger computer isolation (gVisor): live since 2026-12-08.
- Command tool can no longer see or control the browser screen: fixed and tested; deploying.
- No card or password ever reaches the AI; no security codes kept; approval before every purchase;
  emergency stop; purchase history that can't be edited: done and tested.

## 5. Vault without purchasing
Possible: Vault and purchasing have separate switches. After a live isolation check and a test
account check, Claude will ask you to approve turning on Vault only (saved logins and keys,
filled without the AI seeing them, activity history, limits, emergency stop).

## Your to-do, in order
1. Apply for the Link Agent Wallet OAuth client.
2. Lawyer review of the Link terms.
3. Two PCI scoping quotes (ask Claude for the technical brief).
4. Later: approve Vault-only, then join the 30-minute test purchase.
