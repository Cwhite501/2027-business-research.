# Windows code signing for ALNO (paste this into Claude in Chrome)

Paste everything below the line into Claude in Chrome. It works in your own logged-in Chrome.
You must do the parts that need you personally: payment, identity checks and approvals. Never
paste keys or passwords into a chat. Values go only into GitHub's secret and variable pages.

---

Help me set up Microsoft **Azure Artifact Signing** (formerly "Trusted Signing") so the ALNO
desktop app for Windows is code-signed by **ALNO LLC**. Our GitHub Actions workflow
`.github/workflows/alno-desktop.yml` in the private repo **Cwhite501/lumetask** already supports
it. It only needs the six settings at the end. Work step by step in my Chrome. Stop and ask me
before every payment, every identity or business-document step, and every "Create" or "Submit"
button. Never type a password or card number yourself: I will do those.

1. **Azure account.** Open https://portal.azure.com. If I have no subscription, open
   https://azure.microsoft.com/free and let me sign up ("Pay as you go" is fine). I enter the card.
2. **Resource provider.** In the Azure portal, open Subscriptions, then my subscription, then
   Resource providers. Register `Microsoft.CodeSigning`.
3. **Artifact Signing account.** Search the portal for "Artifact Signing" (or "Trusted Signing").
   Create an account:
   - Resource group `alno-signing` (new)
   - Account name `alnosigning`
   - Region **East US**
   - Pricing tier **Basic** (about $9.99/month)
   Ask me before you press Create. Note the account's **endpoint** URI, for example
   `https://eus.codesigning.azure.net`.
4. **My role.** Open the signing account, then Access control (IAM), then Add role assignment.
   Give my own user the **Artifact Signing Identity Verifier** role. On older portals the role is
   called "Trusted Signing Identity Verifier".
5. **Identity validation.** In the signing account open Identity validation, then New, then
   **Public**:
   - Organization: **ALNO LLC**
   - The state of New Hampshire registration and its details, which I will provide
   - Website alno.ai
   - Email on the alno.ai domain
   I fill in and upload the documents myself. Microsoft needs a verifiable business history,
   reportedly 3 or more years for organisations. **If it refuses for business age, stop and tell
   me.** Do not try another identity type without asking me. Validation can take several days.
   Leave the page once it's submitted.
6. **Certificate profile.** After validation is **Completed**, create a certificate profile.
   Type **Public Trust**, name `alno-public`, using the validation from step 5. Note the
   profile's **subject name**, for example `ALNO LLC`.
7. **App registration for GitHub.** Open https://entra.microsoft.com, then App registrations,
   then New registration:
   - Name `alno-github-signing`
   - Single tenant
   - Note its **Application (client) ID** and the **Directory (tenant) ID**.
   Then open Certificates & secrets, then Federated credentials, then Add credential:
   - Scenario: GitHub Actions deploying Azure resources
   - Organization: `Cwhite501`, Repository: `lumetask`
   - Entity type: **Branch**, Branch: `main`
   - Name: `lumetask-main`
8. **Signer role.** Back in the signing account, open Access control (IAM), then Add role
   assignment. Give **Artifact Signing Certificate Profile Signer** (older name: "Trusted
   Signing Certificate Profile Signer") to the app `alno-github-signing`.
9. **GitHub settings.** Open https://github.com/Cwhite501/lumetask/settings/secrets/actions:
   - Under the **Secrets** tab, add `DESKTOP_WIN_AZURE_CLIENT_ID` (client ID, step 7) and
     `DESKTOP_WIN_AZURE_TENANT_ID` (tenant ID, step 7).
   - Under the **Variables** tab, add:
     - `DESKTOP_WIN_SIGNING_ENDPOINT` = the endpoint from step 3
     - `DESKTOP_WIN_SIGNING_ACCOUNT` = `alnosigning`
     - `DESKTOP_WIN_SIGNING_PROFILE` = `alno-public`
     - `DESKTOP_WIN_PUBLISHER` = the exact subject name from step 6
   Ask me to confirm each value before saving.
10. Tell me: "Windows signing settings are saved." I will then tell my Claude Code session, which
    builds the signed installer and publishes it at alno.ai/download.

If Azure refuses ALNO LLC (for business age), the fallback is an OV code-signing certificate with
cloud signing, for example SSL.com eSigner, at about $300–$700 a year. Stop and ask me before
buying anything.
