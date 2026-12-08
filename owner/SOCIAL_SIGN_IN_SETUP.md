# Turn on "Continue with Google / Apple / Microsoft / Facebook" for ALNO

You don't need to sign up for a paid service. ALNO's sign-in already supports all four. Each company gives you a free "app ID" and "secret". You paste them into GitHub, and on the next deploy the buttons appear on app.alno.ai/sign-in.

**Where the IDs and secrets go:** github.com/Cwhite501/lumetask → Settings → Secrets and variables → Actions → **New repository secret**.

**Never paste them into chat.**

Do them in any order. Each one switches on by itself once its secrets are saved. When you're done, tell Claude "deploy", and Claude will deploy and test each button.

---

## 1. Google (about 10 minutes, free)

1. Go to **console.cloud.google.com** and sign in. Create a project named **ALNO**.
2. Open **APIs & Services → OAuth consent screen**:
   - User type: **External**.
   - App name: **ALNO**.
   - Support email: your email.
   - Logo: the ALNO logo.
   - App domain: `alno.ai`.
   - Privacy policy: `https://alno.ai/app/privacy/`.
   - Terms: `https://alno.ai/terms/`.
   - Authorized domain: `alno.ai`.
   - Scopes: only **email**, **profile** and **openid**.
   - Then **Publish app**. Basic scopes don't need Google's review.
3. Open **APIs & Services → Credentials → Create credentials → OAuth client ID**:
   - Type: **Web application**.
   - Authorized redirect URI: `https://app.alno.ai/api/auth/callback/google`
4. Copy the two values into GitHub secrets:
   - `GOOGLE_CLIENT_ID`
   - `GOOGLE_CLIENT_SECRET`

## 2. Apple (about 15 minutes, free with your Apple Developer account)

Apple requires "Sign in with Apple" in the iPhone app if the app offers Google or Facebook sign-in, so this one is needed for the App Store.

1. Go to **developer.apple.com → Certificates, IDs & Profiles**.
2. **Identifiers → App IDs**: open the ALNO app ID and tick **Sign in with Apple**.
3. **Identifiers → + → Services IDs**:
   - Description: **ALNO web**.
   - Identifier: `ai.alno.signin`.
   - Tick **Sign in with Apple**, click **Configure**, and set:
     - Domain: `app.alno.ai`.
     - Return URL: `https://app.alno.ai/api/auth/callback/apple`
4. **Keys → +**:
   - Name: **ALNO Sign in with Apple**.
   - Tick **Sign in with Apple** and configure it with your App ID.
   - Download the **.p8** file. Apple only lets you download it once.
5. Add four GitHub secrets:
   - `APPLE_CLIENT_ID`: the Services ID (`ai.alno.signin`).
   - `APPLE_TEAM_ID`: shown at the top right of the developer site (10 characters).
   - `APPLE_KEY_ID`: the key's ID (10 characters).
   - `APPLE_PRIVATE_KEY`: open the .p8 file in a text editor and paste **the whole contents**.

## 3. Microsoft (about 10 minutes, free)

1. Go to **entra.microsoft.com** or **portal.azure.com** → **App registrations → New registration**:
   - Name: **ALNO**.
   - Supported account types: **Accounts in any organizational directory and personal Microsoft accounts**.
   - Redirect URI: platform **Web**, `https://app.alno.ai/api/auth/callback/microsoft`
2. On the app's **Overview** page, copy the **Application (client) ID** into GitHub secret `MICROSOFT_CLIENT_ID`.
3. Go to **Certificates & secrets → New client secret** and choose 24 months. Copy the **Value** right away, because it's only shown once. Save it as GitHub secret `MICROSOFT_CLIENT_SECRET`.
4. Add a calendar reminder to renew the secret before it expires.

## 4. Facebook (about 15 minutes, free)

You already have the **ALNO** Meta developer app.

1. Go to **developers.facebook.com → My Apps → ALNO**.
2. **Use cases → Add → Authenticate and request data from users with Facebook Login**.
3. **Facebook Login → Settings → Valid OAuth Redirect URIs**: `https://app.alno.ai/api/auth/callback/facebook`
4. **App settings → Basic**:
   - Privacy policy URL: `https://alno.ai/app/privacy/`
   - Terms URL: `https://alno.ai/terms/`
   - Data deletion: `https://alno.ai/app/privacy/`
   - Category and icon.
5. Copy **App ID** into `FACEBOOK_CLIENT_ID` and **App secret** into `FACEBOOK_CLIENT_SECRET`.
6. Switch the app to **Live** mode (top of the dashboard). Basic login with email and profile doesn't need App Review.
7. While you're there, upgrade the API version (App settings → Advanced). That clears the "v21.0 Upgrade Reminder" alert.

---

## After you've saved the secrets

Tell Claude "the sign-in secrets are in". Claude will:
- deploy;
- check each button on app.alno.ai/sign-in;
- make sure a new person can sign up with each one, and that someone who already has an email account gets linked rather than duplicated;
- check the iPhone and desktop apps.
