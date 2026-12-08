# App store rules for ALNO: Google Play account and Apple subscriptions

Checked on 2026-12-08. Sources are linked in each section. Anything I could not confirm from an official page is marked **(unconfirmed)**.

## What this means for ALNO

1. **Register Google Play as an organization (ALNO LLC).** Google says only *personal* accounts have the extra rules: the closed test with 12 testers for 14 days, and the phone check. An organization account skips both, so you can publish as soon as Google approves the app.
2. **You need a D-U-N-S number first.** It is free from Dun & Bradstreet but takes up to 30 business days (about 6 weeks). Paying D&B for the fast service gets it in about 8 business days. **Check first whether ALNO LLC already has one.** Apple also asks for a D-U-N-S number when you enroll as an organization, so if your Apple developer account is in the name of ALNO LLC, you already have it.
3. **The Google fee is $25, paid once.** Google also verifies your ID, your company phone and email, and your website.
4. **Do not open a personal Play account "to save time".** With a personal account, the 14-day test with 12 testers must finish before you can publish. A personal account can be switched to an organization later, but the switch does not lift the test requirement for that account (unconfirmed). Wait for the D-U-N-S number and open the organization account.
5. **On Android, ALNO's current approach is allowed.** Google lets an app be "consumption-only", meaning people sign in to something they paid for elsewhere. The app may even say "choose a plan on our website" as long as it is plain text with no link.
6. **On iPhone there is no guaranteed approval without Apple's in-app purchase.** Apple's rule 3.1.3(b) lets an app unlock a plan bought on the web only if that plan is *"also available as in-app purchases within the app"*. Apple's own EU page says the same thing directly. Apps like yours, with sign-in only and no purchase screen, are sometimes approved and sometimes rejected.
7. **Best path without in-app purchase: send the app as it is now.** That means a free companion app for signing in, with no prices, no "subscribe" and no links. Use a demo account with a paid plan and clear review notes. Expect a real chance of a rejection under 3.1.1 or 3.1.3(b), and have the rejection playbook ready.
8. **US-only "Subscribe at alno.ai" button: legal, but keep it for later.** A US court order lets US apps link to web checkout, and Apple charges no commission on those sales for now. But the link does not fix the "no in-app purchase" problem, and the current iPhone build cannot actually show the button (details below). Add it in an update after the app is approved.
9. **The "reader app" link does not apply to ALNO.** It is only for apps whose main purpose is magazines, newspapers, books, audio, music or video.
10. **Small changes before sending the app to Apple:**
    - Point the App Store description's Terms and Privacy links to the `/app/` pages. The `/legal/` pages show a Pricing link in the site menu.
    - Rename the App Store version to 1.0.0.
    - Create the paid demo account.
    - The app strings that need attention are listed at the end of this report.

---

## Part 1. Google Play organization account

### Is an organization exempt from the 12-tester, 14-day test?

**Yes.** Google's rule covers personal accounts only.

- The rule, from Google's help page [App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en):
  > "Developers with personal accounts created after November 13, 2023, must run a closed test for their app with a minimum of 12 testers who have been opted in continuously for at least 14 days."
  - Until that is done, "Production" and "Pre-registration" stay locked.
  - A tester who leaves and comes back starts their 14 days again.
- **Scope:** personal accounts created after **November 13, 2023**. The page never mentions organization accounts.
- Google's [Get started with Play Console](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) page confirms that only personal accounts carry these extras. It says "Personal accounts have additional requirements": personal developers "must complete specific app testing requirements", and they must also verify access to a real Android phone with the Play Console app.
- The phone check is also personal-only, per [Device verification requirements for new developer accounts](https://support.google.com/googleplay/android-developer/answer/14316361?hl=en).
- Google does not say "organizations are exempt" in those words. The exemption follows from how Google words the rule, and every developer guide agrees.

### What organization verification needs

Sources: [Required information to create a Play Console developer account](https://support.google.com/googleplay/android-developer/answer/13628312?hl=en), [Choose a developer account type](https://support.google.com/googleplay/android-developer/answer/13634885?hl=en), [Get started](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en), [Dun & Bradstreet](https://www.dnb.com/en-us/smb/duns/get-a-duns.html).

| Item | What Google wants | Time |
| --- | --- | --- |
| **D-U-N-S number** | "You can't create an organization developer account without a valid D-U-N-S number." The company name and address must match the D&B record exactly. | Free from D&B, "in most cases… within 30 business days". Paid expedited service: within 8 business days. Google warns against third parties that charge high fees. |
| **Payments profile** | An organization-type Google payments profile with the D-U-N-S number, legal name and address. | Payment method check: up to 5 days. |
| **Website** | An organization website. Use alno.ai. | – |
| **Phone and email** | A company phone and email, each confirmed with a one-time code. Google advises against personal or generic addresses. These are shown on the Play listing. There is also a contact name, email and phone for Google only. | Minutes |
| **ID** | Government ID of an authorized representative. No D&B documents are needed, only the number. | A few days (typical, unconfirmed) |
| **Fee** | **US$25, paid once.** Card only, no prepaid cards. Not refunded if verification fails. | – |
| **Age** | You must be 18 or older. | – |

### Can a personal account become an organization account?

- **Yes, one way only (personal to organization).** Google's [Keeping your developer account information up to date](https://support.google.com/googleplay/android-developer/answer/13634888?hl=en) describes the switch: you create a new organization payments profile, verify it, and link it to the account.
- Google does **not** allow organization to personal: "Currently, we do not support changing an account from organization to individual."
- **Whether the switch removes the 12-tester rule is not stated (unconfirmed).** The rule is tied to "personal accounts created after November 13, 2023", so a converted account may still need the test.
- **The safe choice is a new organization account from the start.**

### Other requirements that also apply to organizations

- **Android developer verification (the 2026 sideloading rule).** Source: [developer.android.com/developer-verification](https://developer.android.com/developer-verification).
  - Since **September 30, 2026**, certified phones in Brazil, Indonesia, Singapore and Thailand block apps from developers who are not verified. Google expands this worldwide in **2027**.
  - A verified Play Console account covers this: "Google Play automatically registers 99% of apps."
  - ALNO only needs extra work if it ever gives out the Android app outside Play (for example, a download from alno.ai). That would need a separate registration of the app.
- **Target API level.** Since August 31, 2026, new apps must target Android 16 (API level 36) ([Target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)). ALNO's build targets 36, so this is done.
- **App signing.** New apps are enrolled in Play App Signing by default, and you upload an app bundle (.aab) ([Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756?hl=en)). ALNO already has a signed .aab. Keep the upload key safe.
- **Payments policy (Android).** ALNO may be consumption-only. From the [Payments policy FAQ](https://support.google.com/googleplay/android-developer/answer/10281818?hl=en):
  > "Google Play allows any app to be consumption-only, even if it is part of a paid service."
  - Plain-text pointers without links are allowed, for example "Go to our website to upgrade your subscription to Premium".
  - Links, buttons and sign-up flows that lead to checkout are not allowed ([Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en), section 4).
- **US external links on Play.** A US-only program allows links to web checkout, but Google charges a fee: 10% on subscriptions, plus a per-install fee on installs that come from links ([External content links program for US users](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en)). ALNO does not need it. Plain-text pointers cost nothing.
- **Forms you fill in by hand:**
  - Data safety, content rating, target audience and ads.
  - App access, with the demo account.
  - An account-deletion web address.

### Fastest path to a public Play listing

1. **Today:** look up whether ALNO LLC already has a D-U-N-S number. Try D&B's free lookup, or the number you used for Apple. If it does not, apply at dnb.com. Pay for the expedited service only if the 6-week wait matters.
2. **Make sure the D&B record matches the LLC's legal name and address exactly.** Mismatches are the most common reason organization verification stalls.
3. **Create the organization account** at play.google.com/console: pay the $25, confirm the phone and email, upload the ID, and wait for verification.
4. **Create the app "ALNO"** (`ai.alno.app`) and upload the signed .aab to **Internal testing** to check it on your phone.
5. **Fill in the forms** from the prepared files and **send it straight to Production** for review. Google's review of a new app usually takes a few days, sometimes 7 or more.

Rough total:
- **If you already have a D-U-N-S number:** about 1 to 2 weeks.
- **If you need a new one:** about 3 to 8 weeks, mostly waiting for D&B.

A personal account would add at least 14 days of testing, plus the time to find 12 real testers, and Google can still refuse production access afterwards.

---

## Part 2. Apple: selling ALNO only on the web

### What the rules say today

All quotes are from Apple's [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), as published on 2026-12-08. The last revision was October 16, 2026, which reworded 3.1.1(a) and added 2.5.19 on hidden features.

- **3.1.1 In-App Purchase:**
  > "If you want to unlock features or functionality within your app, (by way of example: subscriptions…, access to premium content…) you must use in-app purchase."
- **3.1.1(a):**
  - Outside the US, apps "and their metadata may not include buttons, external links, or other calls to action that direct customers to purchasing mechanisms other than in-app purchase".
  - The US storefront is exempt from that ban, and no entitlement is needed there.
- **3.1.2(a):** subscriptions must give ongoing value. Software as a service is a listed example. This only matters if you ever add Apple's billing.
- **3.1.3 (intro):** apps under these exceptions "cannot, within the app, encourage users to use a purchasing method other than in-app purchase, except for apps on the United States storefront". You may email your users about web pricing outside the app.
- **3.1.3(a) Reader apps:** only "magazines, newspapers, books, audio, music, and video". Reader apps "may offer account creation for free tiers".
- **3.1.3(b) Multiplatform Services:** apps may let users access subscriptions or features "acquired… on other platforms or your web site… **provided those items are also available as in-app purchases within the app**."
- **3.1.3(f) Free stand-alone apps:** only companions to paid web tools "for VoIP, Cloud Storage, Email Services, or Web Hosting", with "no purchasing inside the app, or calls to action for purchase outside of the app". An AI assistant is not on that list.
- **3.1.4 Hardware-specific content:** this is for features tied to physical devices, so it does not apply to ALNO.
- **5.1.1(v):** "If your app supports account creation, you must also offer account deletion within the app." ALNO has this: Settings → your name → Delete account, and on the no-plan screen.

**Apple's own reading of 3.1.3(b), in its own words.** Apple's EU payments page ([developer.apple.com/support/apps-using-alternative-payment-providers-in-the-eu](https://developer.apple.com/support/apps-using-alternative-payment-providers-in-the-eu/)) says:

> "apps subject to Guideline 3.1.3(b) Multiplatform Services must offer Apple In-App Purchase and/or alternative payment processing within the app as an option."

So Apple treats "sold on the web, unlocked in the app" as needing an in-app way to buy.

### Is a hard paywall with no in-app purchase, but with account creation, acceptable?

**By the letter of the rules: no.**
- 3.1.3(b) only protects web-bought plans that are *also* sold in the app.
- An app where a paid plan is required for everything is the clearest case of "unlocking functionality".

**In practice: sometimes.**
- Many business and productivity companion apps (Slack, Notion and others) ship without in-app purchase and are approved.
- Recent developer reports on Apple's forums show rejections for exactly ALNO's setup:
  - A web-sold SaaS app with no purchase screen was rejected because the reviewer's account "access[ed] subscriptions or premium content" ([thread 828238](https://developer.apple.com/forums/thread/828238), May 2026).
  - An existing-accounts-only app with no sign-up was rejected with: "Your app accesses digital content purchased outside the app, and that content is not available through in-app purchase." ([thread 811018](https://developer.apple.com/forums/thread/811018), Dec 2025).
  - One developer reports App Review told them 3.1.3(b) "only attaches if IAP is also offered in the iOS app" ([thread 825551](https://developer.apple.com/forums/thread/825551), May 2026).
  - These are developers' own reports, not Apple statements.
- Consumer AI assistants are rated more strictly than workplace tools. The big AI chat apps all offer in-app purchase (unconfirmed as a deliberate Apple rule).

**Does account creation in the app force in-app purchase?**
- **No guideline says this in words.** The only rule tied to account creation is 5.1.1(v), which requires account deletion, and ALNO has that.
- But reviewers treat "create an account here, then pay somewhere else" as steering. 3.1.3(a) allows sign-up for *free tiers* only to reader apps.
- The best-known example is the HEY email app in 2020, where Apple asked for in-app purchase or a free tier. That comes from press reports, not an Apple page (unconfirmed).
- **ALNO today:** the iPhone app has no sign-up form. But signing in with an emailed code can create an account. If the reviewer creates one, they land on the "no active plan" screen. That is a dead end with nothing to buy, which is compliant, but it makes the paywall obvious.
- **Optional extra safety:** on iPhone, have email-code sign-in refuse unknown addresses ("No ALNO account uses this email"). Then the app truly serves existing customers only.

### Option (a): pure sign-in companion with no purchase screen and no link

**Recommended for the first submission.** This is what build 5 already is: no prices, no "subscribe", no links, and the no-plan screen shows a neutral status only.

- **Pros:**
  - No commission.
  - Nothing to disclose beyond the notes.
  - Nothing that looks like steering.
- **Cons:**
  - The rejection risk under 3.1.1 or 3.1.3(b) is real. My rough, unconfirmed estimate is a coin flip for a consumer AI app.
  - New iPhone users cannot find out how to subscribe inside the app.
- **If rejected:** reply in Resolution Center first. Then ask for an App Review phone call, then appeal. If all fail, the remaining choices are in-app purchase, or a US-only app with the link (below).

### Option (b): US-only link to web checkout

**Allowed under the current court order, but it does not fix the main risk.**

- **The court order:**
  - The US injunction in *Epic v. Apple*, plus the April 30, 2025 contempt order, stops Apple from banning or taxing buttons and links to web checkout in US apps.
  - The Ninth Circuit [upheld the contempt finding on December 11, 2025](https://www.courthousenews.com/wp-content/uploads/2025/12/epic-games-vs-apple-ninth-circuit-opinion.pdf).
- **Commission:**
  - The court said Apple may *eventually* charge a commission limited to "costs that are genuinely and reasonably necessary". But "Apple should not be able to charge any commission for linked-out purchases until such time as the district court has approved an appropriate fee."
  - So **US link-out sales cost 0% today.** The fee case is back in the district court and no rate has been approved (unconfirmed: I found no approved rate).
- **Design limits:** Apple may stop developers making links "more prominent" than Apple's own buttons, but only "where both Apple and a developer offer a purchase option". Apple may also apply general content standards.
- **Supreme Court:** it agreed on June 30, 2026 to hear Apple's appeal, limited to the contempt question. Argument is **January 11, 2027** ([docket 25-1311](https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html)). A ruling is likely by mid-2027 and could change all of this.
- **Apple's rules match the order:** 3.1.1(a) and 3.1.3 both exempt the US storefront from the link ban.
- **Why it does not fix the main risk:**
  - The court order protects *links*. It does not stop Apple from requiring in-app purchase under 3.1.1.
  - Whether Apple approves a US app that has a link but **no** in-app purchase is not settled in any Apple document (unconfirmed). Spotify and Kindle do this, but they are reader apps.
- **Technical catch in the current code:**
  - The "Subscribe at alno.ai" button only shows when the app can read the App Store country.
  - That read uses the purchase library, which is deliberately left out of the iPhone build (`apps/mobile/package.json`, `autolinking.ios.exclude: ["expo-iap"]`).
  - **So the button can never appear, even with the US switch on.** This needs an engineering fix before option (b) can be used.

**Advice:** add the US link in an update after the app is approved. Do not use it to get approved.

### Option (c): reader app "External Link Account" entitlement

**Not eligible.**

- Apple's [reader apps page](https://developer.apple.com/support/reader-apps/) requires the app's *primary functionality* to be "magazines, newspapers, books, audio, music, or video".
- It also says apps that offer that content without it being the main purpose are not eligible.
- An AI assistant does not qualify. In the US the entitlement is not needed anyway.

### External purchase links in other regions

| Region | What is allowed | Commission to Apple | Fits ALNO? |
| --- | --- | --- | --- |
| **United States** | Buttons and links to web checkout, no entitlement needed | **0%** until a court approves a fee | Yes, but see option (b) |
| **European Union** (new terms from **October 1, 2026**, [Apple EU page](https://developer.apple.com/support/apps-using-alternative-payment-providers-in-the-eu/)) | Out-of-app offers with a link, using the new "External Purchases or Offers" entitlement | **15%** store services commission (10% for small businesses and for subscriptions after year one), on sales within 7 days of the tap. The old 5% "core technology" and acquisition fees are replaced, per [Apple's EU news](https://developer.apple.com/support/apps-in-the-eu/). | **No in practice.** A 3.1.3(b) app must still offer in-app purchase or an in-app alternative payment, and link-only apps must show an in-app payment choice on the same screen. |
| **Netherlands** | Link entitlement ([Apple page](https://developer.apple.com/support/storekit-external-entitlement/)) | 3% less than the normal rate | No: dating apps only |
| **Japan** (from iOS 26.2) | Links to web offers ([Apple Japan page](https://developer.apple.com/support/app-distribution-in-japan/)) | A commission on sales within 7 days of the tap; rate not confirmed here | Unclear; would need its own setup |
| **South Korea** | Alternative in-app payment for the Korean storefront (unconfirmed for links) | Reduced rate (unconfirmed) | Not worth it at launch |
| **Everywhere else** | No links, no calls to action | – | Use option (a) |

### Wording rules for text inside the iPhone app (all storefronts except the US)

**Allowed (neutral status and account management):**
- "Your ALNO account doesn't have an active plan yet."
- "Plan: Pro" or "Plan: Active" as a read-only line. This is status, not an offer. Low risk.
- Usage and limit messages such as "You've reached your plan's limit for this month."
- Help, Terms and Privacy links, but only to pages with **no** Pricing or Sign-up links, not even in the site menu.
- Account deletion and sign-out.

**Not allowed:**
- Any price ("$9.99", "/month"), plan names offered as choices, or "free trial" offers.
- Verbs that push buying: "Subscribe", "Upgrade", "Buy", "Choose a plan", "Get Pro", "Start plan", "Renew".
- Any instruction to buy elsewhere, even as plain text with no link, such as "Choose a plan on the ALNO website". This is fine on Android but **not on iPhone**.
- "Cheaper on the web" or similar.
- Links or buttons to alno.ai pages that lead to checkout, including pages whose menu shows Pricing.
- Referral offers that pay out in free plan time ("Give a friend 2 weeks free"). The app hides these today.
- The same rules apply to App Store metadata: name, subtitle, description, screenshots and promotional text (3.1.1(a)).

**US storefront only (if you turn on the link later):**
- A button such as "Subscribe at alno.ai" that opens Safari is allowed.
- Prices may be named.
- It must not be misleading.
- Tell App Review in the notes that the US build differs (rule 2.5.19 on hidden features).

### App Review notes and demo account

The draft in the repo (`docs/lumetask/app-review-notes.md`) is good. Key points:

1. **Demo account with a paid plan.** Create it on the web and buy Pro through the normal checkout. Do not grant the plan by hand. Leave one approval waiting and one routine set up. Enter the email and password **only** in App Store Connect → App Review Information. The plan must stay active and the servers must stay up for the whole review (rule 2.1).
2. **Optional second account with no plan,** so the reviewer can see the neutral no-plan screen.
3. **Notes text to paste.** Keep it short and factual:

   > ALNO is a free companion app to the ALNO web service (alno.ai), a personal AI assistant. The app sells nothing: there is no in-app purchase, no price, no plan picker, and no button or link to buy, in the app or its metadata. Existing ALNO customers sign in to use the service they already have. Accounts are created on the web. The app has no sign-up form.
   >
   > Please sign in with the demo account above (it has an active plan) to try: chat by text or voice, the assistant's live cloud computer (watch and take control), approval cards, routines and memory.
   >
   > An account without a plan sees only: "Your ALNO account doesn't have an active plan yet." with Check again, Sign out, Delete account, Help, Terms and Privacy. There is no purchase path there.
   >
   > Account deletion (5.1.1(v)): Settings → your name → Delete account, also on the no-plan screen. It is immediate and also cancels any web subscription.
   >
   > AI data (5.1.2(i)): before the first message the app asks permission and names the AI providers. Report response is available on every reply (1.2).

4. **Do not** claim ALNO is a "reader app" or a 3.1.3(f) app. Do not mention web prices in the notes.
5. Add the contact phone number, and say you are happy to take an App Review call.

### Checks before you submit to Apple

- Rename the App Store version from 1.0 to **1.0.0**, then attach build 5.
- Change the Terms and Privacy links in the App Store description from `alno.ai/legal/...` to `alno.ai/app/terms` and `alno.ai/app/privacy`. Deploy the website change that strips Pricing links from the `/app/` pages first.
- Enter the privacy policy URL and the App Privacy label.
- Test on TestFlight that nothing shows a price, "Upgrade" or "Subscribe" anywhere.

---

## Repo check: app strings (Cwhite501/lumetask, main at 60ccc4e, read only)

**Main result:** the iPhone store build (flags `EXPO_PUBLIC_IN_APP_PURCHASES_UI=off` and `EXPO_PUBLIC_US_WEB_LINK=off`) hides every purchase string I found. The billing screen, paywall, Upgrade buttons, the "Start plan now" and "Renew plan" actions, and the referral invite are all switched off. Server error messages are rewritten to neutral wording (`lib/billing/store-safe-copy.ts`).

These need attention (paths under `apps/mobile/`):

| File:line | Text | Problem | Action |
| --- | --- | --- | --- |
| `components/billing/no-active-plan.tsx:43` | "Choose a plan on the ALNO website, then sign in here." | Fine on Android (Google's FAQ allows it). It would **break 3.1.1(a)/3.1.3** on iPhone outside the US. It is Android-only today (`Platform.OS === "android"`). | Keep it Android-only. Never show it on iPhone or iPad. |
| `components/billing/no-active-plan.tsx:48` | "Subscribe at alno.ai" (button) | Allowed on the US storefront only. It never shows today, because the App Store country cannot be read without the purchase library (`lib/billing/storefront.ts:40`, `package.json` excludes expo-iap on iOS). | Leave it off for the first submission. Engineering fix needed before using option (b). |
| `app/(settings)/account.tsx:464` | "Managed at alno.ai" (US link on the Plan line) | Same as above: US only, and inactive today. | Same as above. |
| `store/listing.en-US.json:6` | Description links `https://alno.ai/legal/terms` and `/legal/privacy` | Those public pages show **Pricing** and **Sign up** in the site menu, which is a path to buying from the App Store metadata (3.1.1(a)). | Change to `alno.ai/app/terms` and `alno.ai/app/privacy`. Also set the Privacy URL field to the `/app/` page. |
| `store/play-listing.en-US.json:5, 9` | Same `/legal/` links | Lower risk on Play, but same issue. | Same change. |
| `app/(settings)/account.tsx:189, 197` | "$X left" credits and "$X of $Y left" images and video | Not a price or an offer, so low risk. Dollar amounts can still catch a reviewer's eye. | Optional: show as a percentage or "X% used". |
| `app/sign-in.tsx` (email-code sign-in) | – | Can create an account for a new email, which leads to the no-plan dead end. It is compliant, but it makes the paywall visible. | Optional: on iPhone, refuse unknown emails. |

Hidden in store builds, so **no change needed unless billing UI is switched on**:
- `app/(settings)/billing.tsx` (prices, "Upgrade now", "Start plan now", "Free trial", referral footer).
- `app/paywall.tsx:414-415` ("Subscribe", "$X / month. Cancel anytime.").
- `app/computer.tsx:496` ("Upgrade").
- `components/computers/computer-size-row.tsx:66` ("Upgrade").
- `lib/cards/run-error-presentation.ts:10, 48, 51, 53` ("Upgrade", "Start plan now", "Renew plan").
- `app/invite.tsx:58, 69, 80` ("Give a friend … weeks free", "free month when they start their trial with a new card").

Two lines that stay visible are worded neutrally but mention trials:
- `lib/cards/run-error-presentation.ts:47`: "Your trial's computer hours are used up."
- `lib/cards/run-error-presentation.ts:51`: "Cancelled trials have no computer hours."

They only show to accounts that have a trial, so this is low risk. You could reword them to "Your computer hours are used up."

---

## Sources

**Apple**
- [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Apple news on the US guideline change, May 1, 2025](https://developer.apple.com/news/?id=9txfddzf)
- [Reader apps / External Link Account Entitlement](https://developer.apple.com/support/reader-apps/)
- [StoreKit External Purchase Link (Netherlands)](https://developer.apple.com/support/storekit-external-entitlement/)
- [EU payment options and commissions](https://developer.apple.com/support/apps-using-alternative-payment-providers-in-the-eu/)
- [Changes for apps in the EU](https://developer.apple.com/support/apps-in-the-eu/)
- [Changes to iOS in Japan](https://developer.apple.com/support/app-distribution-in-japan/)
- Developer forum threads [828238](https://developer.apple.com/forums/thread/828238), [825551](https://developer.apple.com/forums/thread/825551), [811018](https://developer.apple.com/forums/thread/811018)

**Courts**
- [Ninth Circuit opinion, Epic v. Apple, No. 25-2935, Dec 11, 2025](https://www.courthousenews.com/wp-content/uploads/2025/12/epic-games-vs-apple-ninth-circuit-opinion.pdf)
- [Supreme Court docket 25-1311](https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html)

**Google**
- [Testing requirements for personal accounts](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- [Get started with Play Console](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en)
- [Required account information](https://support.google.com/googleplay/android-developer/answer/13628312?hl=en)
- [Account types](https://support.google.com/googleplay/android-developer/answer/13634885?hl=en)
- [Changing account details and type](https://support.google.com/googleplay/android-developer/answer/13634888?hl=en)
- [Device verification](https://support.google.com/googleplay/android-developer/answer/14316361?hl=en)
- [Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en)
- [Payments FAQ](https://support.google.com/googleplay/android-developer/answer/10281818?hl=en)
- [US external content links program](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en)
- [Target API](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)
- [Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756?hl=en)
- [Android developer verification](https://developer.android.com/developer-verification)

**Dun & Bradstreet**
- [Get a free D-U-N-S number](https://www.dnb.com/en-us/smb/duns/get-a-duns.html)
