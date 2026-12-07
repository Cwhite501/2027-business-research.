# ALNO: App Store and Google Play policy for web-only (Stripe) subscriptions

**Decision report. Research date: 2026-12-07.** Every source below was fetched on that date. Sections marked **[VERIFIED]** quote the fetched primary source. Sections marked **[INFERENCE]** are my reading or recommendation. They are not Apple's or Google's words. This is not legal advice.

---

## 0. Bottom line

1. **iOS: none of Apple's IAP exemptions fits ALNO.** "Reader" (3.1.3(a)) and "Free Stand-alone Apps" (3.1.3(f)) are closed lists of categories, and a consumer AI assistant is in neither list. Under 3.1.1 and 3.1.3(b) ("Multiplatform Services"), the iOS app may unlock a web-bought subscription only if "those items are also available as in-app purchases within the app." **[VERIFIED text; applying it to ALNO is INFERENCE, but the text is unambiguous.]**
2. **US storefront:** you may put buttons, links and prices for alno.ai in the app. You need no entitlement, and Apple charges **no commission today**. The Ninth Circuit said Apple may charge "some commission" once the district court approves one. That remand is pending, and the Supreme Court hears Apple's appeal on **Jan 11, 2027**. The guidelines were last updated Oct 16, 2026 and still keep the 3.1.3(b) IAP requirement. A US build with no IAP is therefore **legally arguable but a review risk**. **[VERIFIED facts / INFERENCE on risk]**
3. **EU, Japan and Brazil (Apple):** link-outs are allowed with an entitlement. They cost a **15% "store services commission"**, or **10%** for Small Business Program members and for subscriptions after their first year. They apply to sales within 7 days of a link tap. You must also show Apple IAP (or, in the EU, an in-app alternative processor) at the same time. **[VERIFIED]**
4. **Rest of world (Apple):** no in-app links or calls to action to web purchase. IAP is required for multiplatform subscriptions. **[VERIFIED]**
5. **Google Play: a "consumption-only" app is explicitly allowed for any paid service, worldwide.** That means sign in only, no purchase inside the app. Google even permits text such as "Go to our website to upgrade your subscription to Premium" as long as there is **no direct link**. Account creation in the app is fine if the sign-up flow does not lead to a payment method. **[VERIFIED]**
6. **Google US:** Play Billing is not required. Linking to Stripe through the *external content links* program costs **10% on auto-renewing subscriptions** completed within 24 hours of a link tap. Fees have been payable since Oct 1, 2026. **[VERIFIED]**
7. **Recommended plan:**
   - **Android:** consumption-only worldwide (0% fee), optionally plus a US external link (10%).
   - **iOS:** keep IAP for all three plans in every storefront (Small Business Program: 15%). On the US storefront, add a prominent "Subscribe at alno.ai" link (0% today). Only in the EU, Japan and Brazil, consider the paid link-out entitlement.
   - **macOS:** ship outside the Mac App Store (Developer ID), so App Store payment rules do not apply.
   - **[INFERENCE]**

---

## 1. Region × store × what's allowed × fee

Fees are as of 2026-12-07 and apply to a monthly auto-renewing subscription.

- **SBP** means Apple's Small Business Program. ALNO is a new developer, so it should qualify: "developers new to the App Store, can qualify".
- **GPB** means Google Play Billing.

| Region | Store | Sign-in only (no purchase UI) | Mention web purchase / link out | IAP (Apple) or GPB (Google) required? | Fee on web sales via link | Fee on in-app store billing |
|---|---|---|---|---|---|---|
| **US** | Apple | Allowed only if IAP is also offered (3.1.3(b)) | **Buttons, links and prices allowed. No entitlement, no Apple modal.** | Guideline text still requires IAP for multiplatform services. Whether Apple can enforce that against link-out-only US apps is **ambiguous** (see §2) | **0% today.** A future "necessary costs" commission is possible after court approval | 30% in year 1, then 15%. **SBP 15%** |
| **US** | Google | **Allowed ("consumption-only")** | Text: allowed. Links: allowed if enrolled in **External content links** | **No** ("Google will not require the use of Google Play Billing") | No link: 0%. **Link: 10% on subscriptions** completed within 24 h | GPB 10% + 5% billing fee. Alt in-app billing 10% |
| **EU/EEA** | Apple | Allowed only if IAP is also offered | Allowed with **StoreKit External Purchases or Offers Entitlement**, a system disclosure sheet and child-safety gates. Your choice is locked for 12 months | **Yes:** "Apps in the EU subject to Guideline 3.1.3(b) … must offer Apple In-App Purchase and/or alternative payment processing within the app" | **Store services commission 15%; 10% for SBP or subscriptions after year 1** (sales within 7 days of tap). Old CTF, Initial Acquisition Fee and Store Services Fee removed Oct 1, 2026 | IAP 26%; **SBP / after year 1: 15%**. In-app alternative PSP 20% / 10% |
| **EU/EEA** | Google | **Allowed** | Allowed if enrolled: **External offers program** or **Billing choice program** | External offers: no (GPB not allowed alongside). Billing choice: GPB must be offered alongside | **10% on subscriptions**. External offers initial acquisition fee is now 0% | GPB 10% + 5%. Alt billing 10% |
| **Japan** (MSCA; iOS 26.2+, Dec 17, 2025) | Apple | Allowed only if IAP is also offered | Allowed with **StoreKit External Purchases or Offers Entitlement** and the disclosure sheet. No out-of-app offers to users under 13; parental gate for ages 13–17 | **Yes, IAP shown at the same time and at least as prominently** | **15%; 10% for SBP or subscriptions after year 1** (7-day window) | IAP 21% commission + 5% processing. SBP 10% + 5% |
| **Japan** | Google | **Allowed** | **Billing choice program** (since Sep 30, 2026). The older external payments program stops accepting enrollments Sep 30, 2026 and is discontinued Mar 31, 2027 | GPB must be offered alongside | **10% on subscriptions** | GPB 10% + 5% (new fees since Sep 30, 2026) |
| **Brazil** (iOS 26.5, Jun 18, 2026) | Apple | Allowed only if IAP is also offered | Allowed with entitlement. Same model as Japan | Yes, IAP shown alongside | **15%; 10% for SBP or subscriptions after year 1** | IAP 21% + 5%. SBP 10% + 5% |
| **Brazil** | Google | **Allowed** | Text only. No link program listed | GPB, or user choice billing alongside it | n/a | GPB 15%. User choice billing: GPB fee minus 4% |
| **South Korea** | Apple | Allowed only if IAP is also offered | **No link-out program.** In-app third-party PSP only, in a separate Korea-only binary | IAP, or a Korean PSP instead in that separate binary | n/a | IAP 30%/15%. **Third-party PSP: 26%** |
| **South Korea** | Google | **Allowed** | Text only | GPB, or alt billing alongside it | n/a | GPB 15%. Alt billing: GPB fee minus 4%. New fee model scheduled **Dec 31, 2026** |
| **India** | Google | **Allowed** | Text only | GPB, or alt billing alongside it | n/a | GPB 15%. Alt billing: minus 4% |
| **UK, Australia** | Google | **Allowed** | **Billing choice program** (UK since Jun 30, 2026; AU since Sep 30, 2026) | GPB must be offered alongside | **10% on subscriptions** | GPB 10% + 5% |
| **Netherlands** | Apple | n/a | The ACM link entitlement is **for dating apps only**, so it does not apply to ALNO | Same as EU | Same as EU | Same as EU |
| **Taiwan** | Apple | Allowed only if IAP is also offered | Not allowed | Yes | n/a | Standard IAP commission cut from 30% to **26%** (Oct 31, 2026). Subscription and SBP rates not stated in the notice |
| **Rest of world** (incl. UK, CA, AU, IN for Apple) | Apple | Allowed only if IAP is also offered | **Not allowed.** No buttons, links or calls to action, in the app or in its metadata | **Yes** | n/a | 30% year 1, then 15%. **SBP 15%** |
| **Rest of world** | Google | **Allowed** | **Text without a direct link** is allowed for consumption-only apps | No (consumption-only) | 0% | GPB 15% on subscriptions until the new model reaches the rest of the world (Sep 30, 2027) |
| **macOS outside the Mac App Store** | Apple (Developer ID) | Anything | Anything | No | 0% | n/a |

---

## 2. Verified facts: Apple

**Source:** App Review Guidelines, https://developer.apple.com/app-store/review/guidelines/. The page reads "Last Updated: October 16, 2026". Change notes: https://developer.apple.com/news/?id=92th7e5i (Oct 16, 2026).

### 2.1 IAP and the exemptions (questions 1a–1c)

- **3.1.1:** "If you want to unlock features or functionality within your app, (by way of example: subscriptions, … access to premium content…), you must use in-app purchase."
- **3.1.3 (intro):** "The following apps may use purchase methods other than in-app purchase. Apps in this section cannot, within the app, encourage users to use a purchasing method other than in-app purchase, except for apps on the United States storefront and as set forth in 3.1.1(a) and 3.1.3(a). Developers can send communications outside of the app to their user base about purchasing methods other than in-app purchase."
- **3.1.3(a) Reader:** "Apps may allow a user to access previously purchased content or content subscriptions (specifically: magazines, newspapers, books, audio, music, and video). Reader apps may offer account creation for free tiers, and account management functionality for existing customers. Reader app developers may apply for the External Link Account Entitlement … This entitlement is not required for developers to include buttons, external links, or other calls to action in their United States storefront apps."
- **Reader entitlement page** (https://developer.apple.com/support/reader-apps/): to be eligible the app must, "As the primary functionality of your app, provide one or more of the following digital content types: magazines, newspapers, books, audio, music, or video" and must "Not offer in-app purchases on iOS, iPadOS, or tvOS while using the External Link Account Entitlement."
  - Link rules: it must "Not include, or be used with, language that includes the price of items available on the website (acceptable language includes 'go to example.com to create or manage your account')". It must "Open a new window in the default browser". It must "Be displayed only once per app page". It must "Go directly to your website without any redirect".
  - New on that page: "As of October 1, 2026, reader apps distributed in the EU may promote out-of-app offers … without an actionable link".
- **3.1.3(b) Multiplatform Services:** "Apps that operate across multiple platforms may allow users to access content, subscriptions, or features they have acquired in your app on other platforms or your web site … **provided those items are also available as in-app purchases within the app**."
- **3.1.3(f) Free Stand-alone Apps:** "Free apps acting as a stand-alone companion to a paid web-based tool for **VoIP, Cloud Storage, Email Services, or Web Hosting** do not need to use in-app purchase, provided there is no purchasing inside the app, or calls to action for purchase outside of the app."
- **3.1.3(c) Enterprise:** "Consumer, single user, or family sales must use in-app purchase."

**[INFERENCE]**
- ALNO is not a Reader app. AI chat is not one of the six listed content types, and the support page requires one of them to be "the primary functionality".
- ALNO is not a 3.1.3(f) app either. That list is closed: VoIP, cloud storage, email and web hosting.
- So **3.1.3(b) governs ALNO**, and every plan the app unlocks (Basic, Plus, Pro) must also be purchasable as IAP.
- In-app account creation is not forbidden for non-reader apps. It triggers 5.1.1(v) account deletion, and the sign-up flow must not steer users to web purchase outside the US.

### 2.2 US storefront after Epic v. Apple (question 2)

- **3.1.1(a):** "These entitlements are not required for developers to include buttons, external links, or other calls to action in their United States storefront apps. … In all other storefronts, except for the United States storefront, where this prohibition does not apply, apps and their metadata may not include buttons, external links, or other calls to action that direct customers to purchasing mechanisms other than in-app purchase."
- Apple news, May 1, 2025 (https://developer.apple.com/news/?id=9txfddzf): "The App Review Guidelines have been updated for compliance with a United States court decision regarding buttons, external links, and other calls to action in apps … reflected in updates to Guidelines 3.1.1, 3.1.1(a), 3.1.3, and 3.1.3(a)."

**Litigation, quoted from Apple's FY2026 Form 10-K** (period ended Sep 26, 2026): https://www.sec.gov/Archives/edgar/data/0000320193/000032019326000026/aapl-20260926.htm

> "On April 30, 2025, the California District Court … enjoined the Company from imposing any commission or any fee on purchases that consumers make outside an app; restricting, conditioning, limiting, or prohibiting how developers guide consumers to purchases outside an app… On December 11, 2025, the Ninth Circuit Court issued an order upholding the 2025 Injunction in part and modifying certain aspects to allow the Company to require parity in size, form and placement between the Company's in-app purchase and any links… The Ninth Circuit Court also held that the Company can charge some commission on link-out purchases, and remanded… On May 21, 2026, the Company filed a petition seeking Supreme Court review… On June 30, 2026, the Supreme Court granted the Company's petition to review the applicable legal standard for civil contempt."

**Ninth Circuit opinion, No. 25-2935** (Dec 11, 2025): https://cdn.ca9.uscourts.gov/datastore/opinions/2025/12/11/25-2935.pdf
- "where **both Apple and a developer offer a purchase option**, Apple may restrict the developer from placing its buttons, links, or other calls to action in more prominent fonts, larger sizes, larger quantities, and more prominent places than Apple uses for its own".
- "Apple should be able to charge a commission on linked-out purchases based on the costs that are genuinely and reasonably necessary for its coordination of external links…, but no more"
- "**Apple should not be able to charge any commission for linked-out purchases until such time as the district court has approved an appropriate fee**".

**Supreme Court docket No. 25-1311** (https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html):
- Jun 30, 2026: "Petition GRANTED limited to Question 1".
- Nov 2, 2026: "SET FOR ARGUMENT on Monday, January 11, 2027."
- Apple's application No. 26A194 to stay the district court remand was "denied by Justice Kagan" on Aug 13, 2026 (https://www.supremecourt.gov/docket/docketfiles/html/public/26a194.html).

**Remand status:**
- Apple filed a proffer of a proposed link-out commission on Aug 13, 2026. A status report followed on Oct 9, 2026, according to trade and court news (courthousenews.com; 9to5mac.com, Nov 2, 2026).
- **I found no order approving any commission as of 2026-12-07.**
- 9to5mac (Nov 2, 2026) reports Apple is letting US developers link out "without charging a commission".

**Answers on the US storefront:**

- **Links or buttons to web purchase with no commission? Yes, today.** **[VERIFIED]**
  - Risk: a court-approved "necessary costs" fee could start after the remand, or the Supreme Court could change the contempt basis. A decision is expected by mid-2027. **[INFERENCE]**
  - The opinion's wording ("until such time as … approved") suggests any fee would be prospective, but that is not certain. **[INFERENCE]**
- **Must you also offer IAP? Ambiguous.** Guideline 3.1.3(b) still requires IAP for multiplatform services on every storefront. The 2025 injunction bars Apple from "conditioning" how developers guide consumers out, and the Ninth Circuit's parity rule is framed as applying "where both Apple and a developer offer a purchase option". I found no Apple statement that US apps may drop IAP. **[INFERENCE: treat a no-IAP iOS build as a review risk; see §5.]**
- **Wording and design rules (US):**
  - Apple may not restrict "style, language, formatting, quantity, flow or placement" of links. Apple's general content standards (e.g., offensive language) still apply.
  - Once Apple implements the Ninth Circuit's parity rule, it may require your link to be no more prominent than its IAP button **where both are offered**.
  - The Oct 16, 2026 guidelines contain no parity text yet. No disclosure sheet or entitlement is required in the US.
  - **[VERIFIED for court text; INFERENCE that Apple has not yet implemented parity, based on the current guidelines.]**

### 2.3 Apple outside the US (question 3)

**EU** (https://developer.apple.com/support/payment-options-on-the-app-store-in-the-eu/ and https://developer.apple.com/support/apps-in-the-eu/; news Aug 18, 2026, https://developer.apple.com/news/?id=gmws0jgp):
- "The Core Technology Fee … will be replaced by the Core Technology Commission, a simple 5% commission on digital transactions in apps distributed **outside the App Store**. The new terms also eliminate the Initial Acquisition Fee and Store Services Fee." These changes took effect Oct 1, 2026.
- **Fee table:**

  | Channel | Standard | SBP / subscriptions after year 1 |
  |---|---|---|
  | Apple IAP | 26% | 15% |
  | Alternative in-app processing | 20% | 10% |
  | Store services commission ("out-of-app offer with an actionable link … Only sales made within 7 days of the link tap") | 15% | 10% |

- "Apple In-App Purchase must be presented as an option at the same time you offer any alternative payments … or when you direct users out of your app with actionable links." It "must be displayed at least as prominently as any other payment option shown."
- "Apps in the EU subject to Guideline 3.1.3(b) Multiplatform Services must offer Apple In-App Purchase and/or alternative payment processing within the app".
- "once you select a payment option or combination … you must maintain that choice across all EU storefronts for 12 months."
- Child safety: "For users under 13 years old, … out-of-app offers are not permitted. For users 13 years old to 17 years old, both alternative payment processing within the app and out-of-app purchase offers must be behind a parental gate." Some countries use 16 instead of 13.
- "Your app's App Store product page may not include information about purchasing with an alternative payment option."

**Japan (MSCA)**
- Sources: news Dec 17, 2025 (https://developer.apple.com/news/?id=074b3wzz); https://developer.apple.com/support/payment-options-on-the-app-store-in-japan/
- **Fee table:**

  | Channel | Standard | SBP / subscriptions after year 1 |
  |---|---|---|
  | App Store commission | 21% | 10% |
  | Apple payment processing fee (IAP only) | 5% | 5% |
  | Store services commission for out-of-app offers via actionable links (7-day window) | 15% | 10% |

- You must "present Apple In-App Purchase as an option at the same time when … Directing users out of your app with a link". "Apple In-App Purchase must be provided as an option on every screen where your app merchandises a digital good or service".
- Under-13 users: "cannot provide an out-of-app offer". Ages 13–17: parental gate.
- Developers had to accept the updated agreement by Mar 17, 2026.

**Brazil**
- Sources: news Jun 18, 2026 (https://developer.apple.com/news/?id=dhwadr2x); https://developer.apple.com/support/payment-options-on-the-app-store-in-brazil/
- Same structure as Japan: commission 21% / 10%, IAP processing 5%, store services commission **15% / 10%** with a 7-day window. IAP must be presented at the same time.

**South Korea** (https://developer.apple.com/support/storekit-external-entitlement-kr/)
- Developers may use a third-party in-app PSP in "a separate app binary … distributed on the App Store solely in South Korea". "Apple will charge a 26% commission on the price paid by the user".
- There is no link-out program.

**Netherlands** (https://developer.apple.com/support/storekit-external-entitlement/, now titled "Distributing dating apps in the Netherlands")
- The entitlements "are only available for dating apps on the App Store in the Netherlands". Not applicable to ALNO.

**Taiwan** (news Oct 29, 2026, https://developer.apple.com/news/?id=w9mxlhek)
- "As of October 31, 2026, the commission rate for standard Apple In-App Purchase and paid app transactions will be 26% on the Taiwan storefront".
- No link-out change.

**Rest of world:** 3.1.1(a) prohibition, quoted in §2.2.
- Standard subscription split (https://developer.apple.com/app-store/subscriptions/): "During a subscriber's first year of service, you receive 70% … After a subscriber accumulates one year of paid service, your net revenue increases to 85%".

### 2.4 Small Business Program (question 5)

Source: https://developer.apple.com/app-store/small-business-program/

> "a reduced commission rate of 15% on paid apps and Apple In-App Purchases … Existing developers who made up to 1 million USD in proceeds in the prior calendar year …, as well as developers new to the App Store, can qualify".

You must list Associated Developer Accounts. SBP also lowers the EU, Japan and Brazil link-out commission to 10% (see the tables above).

### 2.5 Approval-related rules (question 6)

- **2.1(a):** "include demo account info (and turn on your back-end service!) if your app includes a login."
- "Before You Submit": "If your app includes account-based features, provide either an active demo account or fully-featured demo mode".
- **4.2:** "Your app should include features, content, and UI that elevate it beyond a repackaged website. If your app is not particularly useful, unique, or 'app-like,' it doesn't belong on the App Store."
- **4.2.2:** apps "shouldn't primarily be marketing materials, advertisements, web clippings, content aggregators, or a collection of links."
- **5.1.1(v):** "If your app doesn't include significant account-based features, let people use it without a login. **If your app supports account creation, you must also offer account deletion within the app.**"
- **Account-deletion support page** (https://developer.apple.com/support/offering-account-deletion-in-your-app/, undated):
  - "Make the account deletion option easy to find in your app"
  - "only offering to temporarily deactivate or disable an account is insufficient"
  - "If people need to visit a website to finish deleting their account, include a link directly to the page on your website where they can complete the process."
  - "If a person has an auto-renewable subscription, notify them that billing will continue through Apple and ask them to cancel".
- **4.8 Login Services:** if you offer Google or other third-party sign-in, you must also offer an equivalent privacy-preserving login service. This is not required if "Your app exclusively uses your company's own account setup and sign-in systems."
- **5.1.2(i)** (Nov 13, 2025 change): "You must clearly disclose where personal data will be shared with third parties, including with third-party AI, and obtain explicit permission before doing so."
- **1.2** (updated Jun 8 and Oct 16, 2026): user-generated content rules cover "AI content creation apps". Required: filtering, reporting, blocking, published contact info.
- **2.5.19** (new Oct 16, 2026): "Don't include any hidden, dormant, or undocumented features in your app". Relevant if you hide purchase UI per storefront; disclose it in the review notes. **[INFERENCE]**
- **"Manage your subscription on the web":** allowed in the US (no restriction). Reader apps elsewhere may use "go to example.com to create or manage your account" with the entitlement. **For non-reader apps outside the US, Apple's guidelines give no explicit permission.** A link to a page where users can upgrade is a "call to action" to another purchasing mechanism. **[INFERENCE]**

---

## 3. Verified facts: Google Play

### 3.1 Payments policy and consumption-only

**Payments policy** (https://support.google.com/googleplay/android-developer/answer/9858738; same policy at play.google/developer-content-policy, "Monetization and Ads > Payments"):
- "Play-distributed apps requiring or accepting payment for access to in-app features or services … must use Google Play's billing system … Examples … subscription services … cloud software and services".
- "apps may not lead users to a payment method other than Google Play's billing system. This prohibition includes … An app's listing in Google Play; … In-app webviews, buttons, links, messaging … **In-app user interface flows, including account creation or sign-up flows, that lead users from an app to a payment method other than Google Play's billing system**".
- "Developers may lead users in eligible countries/regions outside the app subject to program requirements, provided they enroll in the applicable program".

**Payments policy FAQ** (https://support.google.com/googleplay/android-developer/answer/10281818):
- "**Can I offer a consumption-only (reader) app on Google Play? Yes. Google Play allows any app to be consumption-only, even if it is part of a paid service.** For example, a user could log in when the app opens and access content paid for somewhere else. Remember, consumption-only means that any product(s) or service(s), whether digital or physical, cannot be purchased from within the app."
- "For services and products that are consumption only …, developers may choose to provide additional information about purchasing options **without direct links**, including using language like: 'You can purchase this book directly on our website' **'Go to our website to upgrade your subscription to Premium'** …"
- "Developers can refer users to administrative information – like an **account management page**, privacy policy, or to a help center – **as long as the webpage does not eventually lead to an alternate payment method**".
- "Can I have different app features, prices, and experiences depending on the platform? Yes. We do not require parity across platforms."
- "Can I offer my customers refunds directly? Yes."

**Answer for ALNO:** a consumption-only Android app for an AI subscription service is allowed (the FAQ says "any app … even if it is part of a paid service"). **[VERIFIED]**
- In-app account creation is allowed. The bar is only on sign-up flows "that lead users … to a payment method other than Google Play's billing system". **[VERIFIED text; INFERENCE that free sign-up with no payment step complies]**
- In-app account creation triggers the **account deletion requirement**: "If your app enables account creation, you must: provide users with an in-app path to delete their app accounts and associated data; and provide a web link resource where users can request app account deletion" (https://support.google.com/googleplay/android-developer/answer/13327111).

### 3.2 US after Epic v. Google

Source: https://support.google.com/googleplay/android-developer/answer/15582165

> "To ensure compliance with the injunction as of October 29, 2025 … Google will not prohibit a developer from communicating with users about the availability or pricing of an app outside the Google Play Store, and will not prohibit a developer from providing a link to … transactions. Google will not require the use of Google Play Billing in apps distributed on the Google Play Store… On March 4, 2026, we entered a new settlement agreement with Epic and the parties have asked the US District Court to enter a revised Modified Injunction… Developers may continue to link users to external content or to offer alternative billing systems by complying with the following policies and programs (as launched on December 9, 2025)… developers enrolled in the external content links and alternative billing programs in the US will need to report transactions … and pay the relevant service fees starting on October 1, 2026."

**External content links (US)** (https://support.google.com/googleplay/android-developer/answer/16470497):
- "developers can offer external links to purchase in-app digital items in lieu of or alongside Google Play Billing."
- "fees apply when a user completes any transactions … within 24 hours of following an external content link". Recurring subscriptions: **10%** (first $1M, standard, and program tiers alike).
- Requirements: enroll; integrate the external content links APIs ("surface an information screen, enable parental controls"); "inform the user about the destination page and its purpose … before linking out"; offer customer support and refunds.

**Alternative billing (US)** (https://support.google.com/googleplay/android-developer/answer/16497028):
- "in lieu of or alongside Google Play Billing". Auto-renewing subscriptions: **10%**.

**Status:** these programs exist "in connection with the US District Court's order", and Google "reserves the right to modify or terminate this program". A revised Modified Injunction from the March 4, 2026 settlement is pending. **[VERIFIED; the outcome is uncertain]**

### 3.3 EEA, UK, Australia, Japan, Korea, India

**New fee model** (https://support.google.com/googleplay/android-developer/answer/16954621, announced Mar 4, 2026):
- Rollout: Jun 30, 2026 for the EEA, UK and US; Sep 30, 2026 for AU and JP; **Dec 31, 2026 for KR, TR and ZA**; Sep 30, 2027 for the rest of the world.
- Recurring transactions: **10% + billing fee, if applicable**. The billing fee is 5% for Play Billing.

**Service fees page** (https://support.google.com/googleplay/android-developer/answer/112622):
- AU, EEA, JP, UK and US: auto-renewing subscriptions "10% + 5% billing fee".
- Other markets: "15% for automatically renewing subscription products … regardless of revenue".
- Korea and India alternative billing: "equal to the service fee applicable for transactions via Google Play's billing system reduced by 4%."

**EEA external offers program** (https://support.google.com/googleplay/android-developer/answer/14372887):
- "Initial acquisition fee: 0%". Ongoing fee for "Links to purchases of auto-renewing subscriptions": **10%**.
- "Enrolled Play managed apps are only eligible to use alternative billing without user choice for in-app purchases and may not use Google Play Billing".
- "Play store listings must not include information about … purchases outside the app".

**Billing choice program** (https://support.google.com/googleplay/android-developer/answer/17161464):
- Covers the EEA (Jun 30, 2026), UK (Jun 30, 2026), Australia (Sep 30, 2026) and Japan (Sept 30, 2026).
- "You must offer users a choice of Google Play Billing alongside with either alternative billing within the app or external web links."
- External web link subscriptions: **10%**.

**Japan external payments program** (https://support.google.com/googleplay/android-developer/answer/16787536):
- "Starting September 30, 2026, … no longer accepting new enrollments and will be discontinued after March 31, 2027."

**EEA alternative billing** (https://support.google.com/googleplay/android-developer/answer/12348241):
- From Jun 30, 2026: auto-renewing subscriptions 10%.

**User choice billing** (https://support.google.com/googleplay/android-developer/answer/13821247):
- AU, EEA, JP, UK: 10%.
- Brazil, Indonesia, South Africa: GPB fee minus 4%.

**Korea** (https://support.google.com/googleplay/android-developer/answer/11222040) and **India** (https://support.google.com/googleplay/android-developer/answer/13306652):
- Alternative billing alongside GPB, "service fee will be reduced by 4%".

### 3.4 Approval-related rules (Google)

- **Sign-in details** (https://support.google.com/googleplay/android-developer/answer/9859455): "If your entire app or parts of your app are restricted based on login credentials … you must provide all required details to enable access to your app."
- **Minimum functionality** (https://support.google.com/googleplay/android-developer/answer/9898783): "Apps that crash, do not have the basic degree of adequate utility as mobile apps, lack engaging content…" are not allowed.

---

## 4. Recommended approach [INFERENCE]

### Android (Google Play): consumption-only, worldwide

- Native sign-in. Free account creation in the app is OK.
- No prices and no purchase buttons. Do not link to any page that leads to checkout.
- Allowed text without a link, per Google's own examples: "Go to our website to upgrade your subscription."
- Provide in-app and web account deletion. Fill in the Play Console "Sign-in details".
- **Fee: 0%.**
- **Optional, US only:** enroll in External content links, integrate its API, and add an "Upgrade at alno.ai" button.
  - Fee: 10% on subscriptions completed within 24 hours of the tap. Renewals that are not tied to a link tap within 24 hours appear to fall outside the fee **[INFERENCE from the 24-hour rule; confirm in the program terms]**.
  - Decide whether a direct link's conversion lift is worth 10%. Plain text without a link costs nothing.
- In the EEA, UK, AU and JP, links require Play Billing alongside (billing choice) or the EEA external offers program, at 10% either way. Consumption-only at 0% is simpler.

### iOS/iPadOS (App Store): keep IAP; link out in the US only

1. **All storefronts:** offer Basic, Plus and Pro as auto-renewable IAP subscriptions in one subscription group. Enroll in SBP for 15%.
   - You may price IAP higher than web. Apple's EU and Japan docs allow "different prices and benefits", and nothing in the US rules forbids it.
   - Web subscribers sign in and get their plan (3.1.3(b)).
2. **US storefront**, detected at runtime with StoreKit `Storefront.current?.countryCode == "USA"`:
   - Add a "Subscribe on alno.ai (save X%)" button with prices, opening Safari.
   - 0% commission today. No entitlement or modal is needed.
   - Keep the link no more prominent than your IAP button, in anticipation of Apple implementing the Ninth Circuit parity rule.
3. **EU, Japan, Brazil:** optional.
   - Adopt the StoreKit External Purchases or Offers Entitlement, implement `ExternalPurchaseCustomLink` and the disclosure sheet, and add parental gating.
   - Cost: 10% under SBP, vs 15% for IAP under SBP (EU) or 15% total for Japan/Brazil IAP under SBP.
   - The saving is about 5 points, and the EU choice is locked for 12 months. **Likely not worth it at launch.**
4. **Rest of world:** IAP paywall only.
   - For web subscribers, show plan status only, e.g., "Plan: Plus".
   - No links or text pointing to web purchase or upgrade, in the app or in its metadata.
   - Keep App Store product-page metadata free of web-purchase mentions everywhere, because one English listing often serves several storefronts.
5. **Riskier alternative: a US-only build with no IAP** (link-out only).
   - Arguably supported by the injunction ("conditioning"), but contrary to current 3.1.3(b) text.
   - Expect App Review pushback. Attempt it only with Apple's written confirmation or after the litigation settles.

### macOS

- Distribute a notarized Developer ID build from alno.ai. App Store payment rules do not apply.
- A Mac App Store listing would follow the same rules as iOS.

### Windows

- Not researched here. Microsoft Store policies were out of scope.

### Refunds, cancellations and upgrades

- Web/Stripe customers: handled entirely on the web. Both stores say they cannot help with external purchases.
- IAP customers: handled by Apple, through `showManageSubscriptions` and `beginRefundRequest`.
- Your backend must merge entitlements from Stripe and App Store Server Notifications. Prevent double subscriptions (3.1.2(b): users "should not be able to inadvertently subscribe to multiple variations of the same thing").

---

## 5. Exact in-app UI copy allowed per region [INFERENCE, built from the quoted rules]

| Region / store | Allowed copy (examples) | Not allowed |
|---|---|---|
| **Apple US** | "Subscribe at **alno.ai**: Basic $9.99/mo · Plus $19.99/mo · Pro $39.99/mo" [button → https://alno.ai/pricing]. "Save when you subscribe on the web." "Manage or cancel your plan at alno.ai/account." | Nothing specific beyond general content standards. Keep the link no more prominent than the IAP button (expected parity rule) |
| **Apple EU / JP / BR, with entitlement** | Same as US, but only on a screen that also shows IAP at least as prominently. The system disclosure sheet appears before linking. Hidden for under-13s; parental gate for minors (16 in some EU states) | A link without IAP alongside. Any mention in App Store metadata |
| **Apple EU / JP / BR, without entitlement**, and **Apple rest of world** | IAP paywall with Apple-standard subscription disclosures. For web subscribers: "Signed in as name@example.com · Plan: Plus". Sign-in screen: "Sign in to ALNO" / "Create a free account" | "Subscribe at alno.ai", "Cheaper on our website", any URL or button to the billing site, "manage your subscription at alno.ai" (risky: arguably a call to action), prices of web plans |
| **Google US** (no enrollment) | "Upgrade your plan on our website: Basic $9.99, Plus $19.99, Pro $39.99/month" as plain text. Under the injunction, Google "will not prohibit a developer from communicating … pricing". A link only to an account page that has no checkout | A tappable link to checkout unless enrolled in External content links |
| **Google US** (enrolled in External content links) | "Upgrade on alno.ai" button → Stripe checkout, after the Google information screen | Linking users outside the US |
| **Google rest of world** (consumption-only) | "Go to our website to upgrade your subscription." (Google's own example). A link to an account-management, help or privacy page that never leads to payment | Direct links to checkout, purchase buttons, in-app sign-up flows that end in Stripe, web-purchase mentions in the store listing |

**Account-deletion copy (both stores):** "Delete account: permanently deletes your ALNO account and data."
- If deletion completes on the web, the button must link straight to the deletion page (Apple).
- For web subscribers: "Your subscription is billed by ALNO. Deleting your account cancels it." Then actually cancel the Stripe subscription.
- For IAP subscribers, Apple requires: "billing will continue through Apple … ask them to cancel".

---

## 6. Risks, ranked

| # | Risk | Likelihood / impact | Mitigation |
|---|---|---|---|
| 1 | **iOS rejected under 3.1.1 / 3.1.3(b)** because the app unlocks paid plans without IAP. ALNO fits neither Reader nor 3.1.3(f) | High if no IAP (non-US: near-certain; US: substantial). Impact: blocks launch | Offer IAP for all tiers (SBP 15%) |
| 2 | **Steering outside the US:** links, prices or "manage on web" text visible on non-US storefronts, or in metadata | Medium-high; rejection or removal | Gate by StoreKit storefront; keep metadata clean; disclose regional UI in review notes (2.5.19) |
| 3 | **US link-out commission reinstated** after the remand or the Supreme Court decision (argument Jan 11, 2027; decision expected mid-2027) | Medium probability of some fee in 2027; size unknown ("necessary costs") | Keep IAP as fallback; don't build unit economics on a permanent 0% |
| 4 | **Google US programs change** under the revised Modified Injunction (Mar 4, 2026 settlement) | Medium | Consumption-only Android stays compliant whatever happens |
| 5 | **4.2 minimum functionality:** a thin WebView wrapper or login wall | Medium | Native UI, offline drafts, share extension, widgets, Siri/App Intents; a free tier usable after sign-up |
| 6 | **Missing demo account** (2.1(a), Play "Sign-in details") | High chance of rejection if omitted; trivial to fix | Give reviewers a Pro-tier test account with the backend on. Make sandbox IAP testable |
| 7 | **No in-app account deletion** (Apple 5.1.1(v); Google User Data policy) when sign-up happens in the app | Medium; rejection | In-app delete plus a web deletion URL; cancel Stripe on delete |
| 8 | **Google: account page leads to checkout** (breaks the "administrative information" carve-out) | Medium | Separate /account page with no upgrade buttons for app-originated visits |
| 9 | **AI-specific review issues:** 5.1.2(i) third-party AI consent; 1.2 UGC/NCII moderation for generated content | Medium | Explicit consent screen naming model providers; content filters, reporting and blocking |
| 10 | **Duplicate subscriptions** (Stripe + IAP); 3.1.2(b) | Low-medium; refunds and complaints | Unified entitlement service; hide the IAP paywall for active web subscribers |
| 11 | **EU / Japan link-out reporting and audit duties** if you opt in (monthly reports, invoices; "Failure to pay … could result in … removal") | Low if you don't opt in | Defer opting in |
| 12 | **4.8 login services** if you add Google sign-in | Low | Also offer Sign in with Apple, or use only ALNO's own login |

---

## 7. What is ambiguous or recently changed

- **Apple US and IAP:** the guidelines (Oct 16, 2026) still require IAP for multiplatform services, while the injunction bars "conditioning" link-outs. Unresolved. **[INFERENCE]**
- **Apple US commission:** 0% now. A court-approved fee is possible later, and the Supreme Court case is pending (argument Jan 11, 2027).
- **Apple EU:** new unified terms since **Oct 1, 2026**. The CTF, Initial Acquisition Fee and Store Services Fee are gone, and older EU articles are outdated.
- **Apple Japan (Dec 2025) and Brazil (Jun 2026):** new link-out regimes.
- **Taiwan:** 26% since Oct 31, 2026.
- **Google:** new fee model (Mar 4, 2026) is rolling out by region. Korea, Turkey and South Africa switch **Dec 31, 2026**; the rest of the world on Sep 30, 2027.
- **Google:** the Japan external payments program is being replaced by billing choice (deadline Mar 31, 2027).
- **Google:** US fee collection started Oct 1, 2026, and download-fee reporting is deferred to Feb 1, 2027.
- **Apple account-deletion page** is undated, and the Apple guidelines page carries only its "Last Updated" line.
- **Apple subscription and SBP rates in Taiwan** after Oct 31, 2026 were not stated in the notice I read.
- **Windows / Microsoft Store** was not researched.

## 8. Source list (all fetched 2026-12-07)

**Apple**
- App Review Guidelines (Last Updated Oct 16, 2026): https://developer.apple.com/app-store/review/guidelines/
- Reader apps / External Link Account Entitlement: https://developer.apple.com/support/reader-apps/
- EU payment options: https://developer.apple.com/support/payment-options-on-the-app-store-in-the-eu/
- EU overview: https://developer.apple.com/support/apps-in-the-eu/
- Japan: https://developer.apple.com/support/app-distribution-in-japan/ and https://developer.apple.com/support/payment-options-on-the-app-store-in-japan/
- Brazil: https://developer.apple.com/support/payment-options-on-the-app-store-in-brazil/
- Korea: https://developer.apple.com/support/storekit-external-entitlement-kr/
- Netherlands (dating apps): https://developer.apple.com/support/storekit-external-entitlement/
- Small Business Program: https://developer.apple.com/app-store/small-business-program/
- Subscriptions: https://developer.apple.com/app-store/subscriptions/
- Account deletion: https://developer.apple.com/support/offering-account-deletion-in-your-app/
- Developer ID: https://developer.apple.com/developer-id/
- News posts:
  - Guidelines update for the US court decision, May 1, 2025: https://developer.apple.com/news/?id=9txfddzf
  - Guidelines update, Nov 13, 2025: https://developer.apple.com/news/?id=ey6d8onl
  - Changes to iOS in Japan, Dec 17, 2025: https://developer.apple.com/news/?id=074b3wzz
  - Changes to iOS in Brazil, Jun 18, 2026: https://developer.apple.com/news/?id=dhwadr2x
  - Changes for apps in the EU, Aug 18, 2026: https://developer.apple.com/news/?id=gmws0jgp
  - Updated App Review Guidelines, Oct 16, 2026: https://developer.apple.com/news/?id=92th7e5i
  - Taiwan storefront, Oct 29, 2026: https://developer.apple.com/news/?id=w9mxlhek

**Google**
- Payments policy: https://support.google.com/googleplay/android-developer/answer/9858738 (also play.google/developer-content-policy)
- Payments policy FAQ: https://support.google.com/googleplay/android-developer/answer/10281818
- US update: https://support.google.com/googleplay/android-developer/answer/15582165
- US external content links: https://support.google.com/googleplay/android-developer/answer/16470497
- US alternative billing: https://support.google.com/googleplay/android-developer/answer/16497028
- Service fees: https://support.google.com/googleplay/android-developer/answer/112622
- Lower service fees: https://support.google.com/googleplay/android-developer/answer/16954621
- Billing choice program: https://support.google.com/googleplay/android-developer/answer/17161464
- EEA external offers: https://support.google.com/googleplay/android-developer/answer/14372887
- EEA alternative billing: https://support.google.com/googleplay/android-developer/answer/12348241
- User choice billing: https://support.google.com/googleplay/android-developer/answer/13821247
- Japan external payments: https://support.google.com/googleplay/android-developer/answer/16787536
- Korea: https://support.google.com/googleplay/android-developer/answer/11222040
- India: https://support.google.com/googleplay/android-developer/answer/13306652
- Account deletion: https://support.google.com/googleplay/android-developer/answer/13327111
- Prepare your app for review: https://support.google.com/googleplay/android-developer/answer/9859455
- Functionality policy: https://support.google.com/googleplay/android-developer/answer/9898783

**Litigation**
- Apple FY2026 10-K: https://www.sec.gov/Archives/edgar/data/0000320193/000032019326000026/aapl-20260926.htm
- Ninth Circuit opinion No. 25-2935 (Dec 11, 2025): https://cdn.ca9.uscourts.gov/datastore/opinions/2025/12/11/25-2935.pdf
- Supreme Court docket 25-1311: https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html
- Supreme Court docket 26A194: https://www.supremecourt.gov/docket/docketfiles/html/public/26a194.html
- 9to5mac, Nov 2, 2026: https://9to5mac.com/2026/11/02/scotus-sets-hearing-date-for-apples-appeal-in-epic-games-case/
- Courthouse News (remand): https://www.courthousenews.com/apples-fight-over-commissions-for-linked-out-app-store-purchases-continues-in-federal-court/ (returned 403 when fetched; used only through search snippets for dates)
