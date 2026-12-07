# Paste this into Claude on your own computer (Claude desktop app, with Claude in Chrome)

Please set up Google and Apple sign-in for my ALNO app in my Chrome. I'm already signed in to my Google and Apple Developer accounts. Ask me before anything that costs money, and never show secret values in the chat: paste them straight into GitHub.

## Google
1. Open https://console.cloud.google.com/auth/clients. Use the ALNO project in the project selector. If an existing ALNO project has an OAuth client for the original platform, leave that client alone.
2. If asked to configure the consent screen, go to Branding:
   - app name: ALNO
   - support email: support@alno.ai
   - authorized domain: alno.ai
   - privacy link: https://alno.ai/legal/privacy
   - terms link: https://alno.ai/legal/terms
3. Under Audience, publish the app to production.
4. Under Clients, choose Create client > Web application, named "ALNO app":
   - Authorized JavaScript origin: https://app.alno.ai
   - Authorized redirect URI: https://app.alno.ai/api/auth/callback/google
5. In GitHub, open https://github.com/Cwhite501/lumetask/settings/secrets/actions and add two repository secrets:
   - GOOGLE_CLIENT_ID
   - GOOGLE_CLIENT_SECRET

## Apple (team M5UBG72VK9)
1. Open https://developer.apple.com/account/resources/identifiers/list. On App ID ai.alno.app, tick Sign in with Apple and save.
2. Click + and choose Services IDs:
   - description: "ALNO web sign-in"
   - identifier: ai.alno.signin
   - register it, open it, tick Sign in with Apple and click Configure
   - primary App ID: ai.alno.app
   - domain: app.alno.ai
   - return URL: https://app.alno.ai/api/auth/callback/apple
   - save
3. Under Keys, click + to create a key:
   - name: "ALNO Sign in with Apple"
   - tick Sign in with Apple and configure it with ai.alno.app
   - register it, download the .p8 file and note the Key ID
4. Under Services, open "Sign in with Apple for Email Communication" and register mail.alno.ai.
5. In GitHub, at the same secrets page, add:
   - APPLE_CLIENT_ID = ai.alno.signin
   - APPLE_TEAM_ID = M5UBG72VK9
   - APPLE_KEY_ID = the Key ID from step 3
   - APPLE_PRIVATE_KEY = the full contents of the .p8 file, including the BEGIN and END lines

When finished, tell me which secrets were saved. Do not tell me their values.
