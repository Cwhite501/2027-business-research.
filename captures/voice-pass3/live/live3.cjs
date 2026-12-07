// Real local-stack voice test: Chromium's fake microphone plays a TTS-made WAV into the app,
// which runs the whole loop (energy VAD -> OpenRouter STT -> agent -> OpenRouter TTS -> playback).
// Usage: node live.cjs <scenario> ; scenarios: hello, task, approve, bargein
const { chromium } = require("/tmp/claude-0/s/379438715530/scratchpad/wt-voice3/node_modules/.pnpm/playwright@1.64.1/node_modules/playwright");
const fs = require("node:fs");

const BASE = process.env.BASE ?? "http://127.0.0.1:5207";
const DIR = "/tmp/claude-0/s/379438715530/scratchpad/live";
const OUT = `${DIR}/out3`;
fs.mkdirSync(OUT, { recursive: true });
const scenario = process.argv[2] ?? "hello";
const t0 = Date.now();
const log = (...args) => {
  const line = `[${((Date.now() - t0) / 1000).toFixed(1)}s] ${args.join(" ")}`;
  console.log(line);
  fs.appendFileSync(`${OUT}/${scenario}.log`, `${line}\n`);
};
fs.writeFileSync(`${OUT}/${scenario}.log`, "");

async function rpc(page, procedure, body) {
  const response = await page.request.post(`${BASE}/rpc/${procedure}`, {
    data: { json: body ?? {} },
    headers: { origin: BASE },
  });
  const parsed = await response.json().catch(() => ({}));
  if (!response.ok()) throw new Error(`${procedure} ${response.status()} ${JSON.stringify(parsed)}`);
  return parsed.json;
}

async function account(context) {
  const page = await context.newPage();
  const email = `voice-${scenario}-${Date.now()}@rakazo.test`;
  const response = await page.request.post(`${BASE}/api/auth/sign-up/email`, {
    data: { email, password: "voice-local-password-1234", name: "Voice Tester" },
    headers: { origin: BASE },
  });
  if (!response.ok()) throw new Error(`sign-up ${response.status()} ${await response.text()}`);
  await page.goto(`${BASE}/onboarding`);
  await page.waitForURL(/\/(onboarding|app)/, { timeout: 30_000 });
  // Walks the onboarding: every step has a way forward.
  const forward = page.getByRole("button", { name: /^(Skip|Continue|Next|Get started|Start|Done|Not now|Maybe later|Skip for now)$/i });
  const clicked = new Set();
  for (let i = 0; i < 40 && !page.url().includes("/app/"); i++) {
    const button = forward.last();
    if (await button.isVisible().catch(() => false)) {
      log("onboarding:", (await button.innerText().catch(() => "")).trim());
      await button.click().catch(() => {});
    } else {
      // A chat-style step offers choices as buttons: take the first real one.
      const choices = await page.getByRole("button").all();
      const ordered = [];
      for (const choice of choices) {
        const label = (await choice.innerText().catch(() => "")).trim();
        if (/this is me|looks good|that's me|finish|let's go|all set/i.test(label)) ordered.unshift(choice);
        else ordered.push(choice);
      }
      for (const choice of ordered) {
        const label = (await choice.innerText().catch(() => "")).trim();
        if (!label || /something else|back|sign out|send/i.test(label)) continue;
        // Starter tasks would run during the call; leave the first chat empty instead.
        if (/news|brief|plan|find|research|draft|write/i.test(label)) continue;
        if (clicked.has(label) && !/this is me|looks good|finish/i.test(label)) continue;
        clicked.add(label);
        if (!(await choice.isVisible().catch(() => false))) continue;
        if (!(await choice.isEnabled().catch(() => false))) continue;
        log("onboarding choice:", label);
        await choice.click().catch(() => {});
        break;
      }
    }
    await page.waitForTimeout(1200);
  }
  if (!page.url().includes("/app/")) {
    await page.screenshot({ path: `${OUT}/${scenario}-onboarding-stuck.png` });
    log("onboarding text:", (await page.locator("body").innerText()).slice(0, 400));
  }
  await page.waitForURL(/\/app\//, { timeout: 60_000 });
  log("signed up", email, page.url());
  return page;
}

async function main() {
  const wav = `${DIR}/s-${["controls", "denied"].includes(scenario) ? "hello" : scenario}.wav`;
  const browser = await chromium.launch({
    executablePath: "/opt/pw-browsers/chromium-1248/chrome-linux64/chrome",
    args: [
      "--use-fake-ui-for-media-stream",
      "--use-fake-device-for-media-stream",
      `--use-file-for-fake-audio-capture=${wav}%noloop`,
      "--autoplay-policy=no-user-gesture-required",
    ],
  });
  const context = await browser.newContext({
    baseURL: BASE,
    permissions: ["microphone"],
    viewport: { width: 1280, height: 860 },
  });
  if (scenario === "prompt") {
    // A permission prompt nobody answers: getUserMedia never settles.
    await context.addInitScript(() => {
      navigator.mediaDevices.getUserMedia = () => new Promise(() => {});
    });
  }
  if (scenario === "denied") {
    await context.addInitScript(() => {
      navigator.mediaDevices.getUserMedia = async () => {
        throw new DOMException("Permission denied", "NotAllowedError");
      };
    });
  }
  await context.addInitScript(() => {
    // Server transcription (OpenRouter STT), not the browser's cloud recognizer.
    delete window.SpeechRecognition;
    delete window.webkitSpeechRecognition;
    // Every microphone stream, so the test can tell whether one is still open.
    const streams = [];
    const gum = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);
    navigator.mediaDevices.getUserMedia = async (constraints) => {
      const stream = await gum(constraints);
      streams.push(stream);
      window.__micOpens = (window.__micOpens ?? 0) + 1;
      window.__micAt = window.__micAt ?? Date.now();
      return stream;
    };
    Object.defineProperty(window, "__liveTracks", {
      get: () => streams.flatMap((s) => s.getTracks()).filter((t) => t.readyState === "live").length,
    });
    // Every playback of ALNO's voice, as events the test reads back.
    window.__audio = [];
    const note = (type, el) =>
      window.__audio.push({ type, at: Date.now(), src: String(el.currentSrc || el.src).slice(0, 40), t: el.currentTime });
    const pause = HTMLMediaElement.prototype.pause;
    HTMLMediaElement.prototype.pause = function () {
      note("pause()", this);
      return pause.call(this);
    };
    const play = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.play = function () {
      if (!this.__watched) {
        this.__watched = true;
        for (const type of ["playing", "pause", "ended", "error"]) this.addEventListener(type, () => note(type, this));
      }
      note("play", this);
      return play.call(this);
    };
  });
  const page = await account(context);
  page.on("console", (message) => {
    if (message.type() === "error" || message.type() === "warning") log("console", message.type(), message.text().slice(0, 200));
  });
  page.on("request", (request) => {
    if (/\/api\/voice\/(speak|transcribe)/.test(request.url())) log("request", request.url().replace(BASE, ""));
  });
  page.on("response", (response) => {
    const url = response.url();
    if (response.status() >= 400 && !/threads\/get/.test(url)) {
      log("http error", response.status(), url.replace(BASE, ""));
      if (/voice/.test(url)) response.text().then((body) => log("error body", body.slice(0, 300))).catch(() => {});
    }
    else if (/\/api\/voice\/(speak|transcribe)|voice\/(startSession|endSession)|samples/.test(url))
      {
        log("http", response.status(), url.replace(BASE, ""));
        if (/transcribe/.test(url)) response.text().then((body) => log("transcript", body.slice(0, 200))).catch(() => {});
      }
  });
  const me = await rpc(page, "account/me").catch(() => null);
  const status = await rpc(page, "voice/status").catch((error) => String(error));
  log("voice status", JSON.stringify(status).slice(0, 300));
  if (scenario.startsWith("approve")) {
    // Fetching this site needs the owner's approval, so the spoken request must stop at a card.
    const rule = await rpc(page, "approvalRules/set", {
      scope: "account", effect: "require_approval", matchKind: "site", matchValue: "example.com",
    }).catch((error) => String(error));
    log("approval rule", JSON.stringify(rule));
  }
  const gallery = await rpc(page, "voice/gallery").catch((error) => String(error));
  log("gallery", JSON.stringify(gallery).slice(0, 400));
  void me;

  await page.reload();
  const callButton = page.getByTestId("call-button");
  await callButton.waitFor({ timeout: 30_000 });
  await page.screenshot({ path: `${OUT}/${scenario}-00-chat.png` });
  await callButton.click();
  // The AI data consent for deployment speech, once.
  const consent = page.getByRole("alertdialog").getByRole("button", { name: /agree|continue|allow|accept/i }).first();
  if (await consent.isVisible({ timeout: 3000 }).catch(() => false)) {
    log("consent shown");
    await page.screenshot({ path: `${OUT}/${scenario}-01-consent.png` });
    await consent.click();
  }
  const call = page.getByTestId("call-view");
  await call.waitFor({ timeout: 30_000 });
  log("call view open");
  await page.screenshot({ path: `${OUT}/${scenario}-02-call.png` });

  const seen = new Set();
  let phaseLog = "";
  const watchUntil = async (ms, stop) => {
    const end = Date.now() + ms;
    while (Date.now() < end) {
      const phase = await page.getByTestId("voice-stage").getAttribute("data-mood").catch(() => null);
      const work = await page.getByTestId("voice-stage").getAttribute("data-work").catch(() => null);
      const text = (await call.innerText().catch(() => "")).replace(/\s+/g, " ").slice(0, 300);
      const key = `${phase}|${work}|${text}`;
      if (!seen.has(key)) {
        seen.add(key);
        if (phase !== phaseLog) log("phase", phase, work ? `work=${work}` : "");
        phaseLog = phase;
        log("screen:", text);
      }
      // The one-time consent to send voice to the provider can appear at the first upload.
      const allow = page.getByRole("button", { name: "Allow", exact: true });
      if (await allow.isVisible().catch(() => false)) {
        log("voice data consent shown:", (await page.getByRole("dialog").last().innerText().catch(() => "")).replace(/\s+/g, " ").slice(0, 300));
        await page.screenshot({ path: `${OUT}/${scenario}-consent.png` });
        await allow.click();
      }
      if (Date.now() - (watchUntil.last ?? 0) > 5000) {
        watchUntil.last = Date.now();
        log("mic", JSON.stringify(await page.evaluate(() => ({ opens: window.__micOpens, live: window.__liveTracks }))));
      }
      if (await stop?.(phase, text)) return true;
      await page.waitForTimeout(250);
    }
    return false;
  };

  const audio = () => page.evaluate(() => window.__audio);
  const SPEECH_END = { hello: 8.25, bargein: 6.85, approve: 7.22, task: 10.45, controls: 8.25 };
  const latency = async () => {
    const micAt = await page.evaluate(() => window.__micAt);
    const events = await audio();
    if (!micAt) return log("latency: microphone never opened");
    const end = micAt + SPEECH_END[scenario] * 1000;
    const first = events.find((e) => e.type === "playing" && e.at > end);
    log("latency: end of speech -> first reply audio playing:", first ? `${((first.at - end) / 1000).toFixed(2)} s` : "none");
    if (scenario === "bargein") {
      const cutIn = micAt + 14.27 * 1000;
      const stop = events.find((e) => (e.type === "pause" || e.type === "ended") && e.at > cutIn - 1000);
      log("barge-in: caller starts talking over the reply at mic+14.27 s; playback stopped",
        stop ? `${((stop.at - cutIn) / 1000).toFixed(2)} s later (${stop.type})` : "never");
      const second = events.find((e) => e.type === "playing" && e.at > micAt + 17.05 * 1000);
      log("barge-in: end of the interruption -> answer audio:", second ? `${((second.at - (micAt + 17.05 * 1000)) / 1000).toFixed(2)} s` : "none");
    }
  };
  let shot = 3;
  const snap = async (name) => page.screenshot({ path: `${OUT}/${scenario}-${String(shot++).padStart(2, "0")}-${name}.png` });

  // Recording indicator while listening.
  await watchUntil(8000, (phase) => phase === "listening");
  log("recording indicator:", await page.getByTestId("voice-recording").isVisible().catch(() => false));
  await snap("listening");

  if (scenario === "prompt") {
    const asking = page.getByTestId("voice-microphone-asking");
    await asking.waitFor({ timeout: 10_000 });
    log("while ringing:", (await call.innerText()).replace(/\s+/g, " ").slice(0, 300));
    await snap("prompt-asking");
    await page.getByTestId("voice-microphone-off").waitFor({ timeout: 30_000 });
    log("after the cap:", (await call.innerText()).replace(/\s+/g, " ").slice(0, 400));
    await snap("prompt-unanswered");
  }
  if (scenario === "noplan") {
    await page.getByTestId("voice-closed").waitFor({ timeout: 30_000 });
    log("refused:", (await call.innerText()).replace(/\s+/g, " ").slice(0, 400));
    log("see plans button:", await page.getByTestId("voice-closed-upgrade").isVisible());
    await snap("noplan-refused");
  }
  if (scenario === "denied") {
    await page.waitForTimeout(4000);
    log("denied screen:", (await call.innerText().catch(() => "")).replace(/\s+/g, " ").slice(0, 300));
    await snap("mic-denied");
  }
  if (scenario === "controls") {
    await page.getByTestId("voice-mute").click();
    await page.waitForTimeout(1200);
    log("muted: phase", await page.getByTestId("voice-stage").getAttribute("data-mood"), "| recording indicator:", await page.getByTestId("voice-recording").isVisible().catch(() => false), "| live mic tracks:", await page.evaluate(() => window.__liveTracks));
    await snap("muted");
    await page.getByTestId("voice-mute").click();
    await page.waitForTimeout(1200);
    log("unmuted: phase", await page.getByTestId("voice-stage").getAttribute("data-mood"), "| recording indicator:", await page.getByTestId("voice-recording").isVisible().catch(() => false));
    await page.getByTestId("voice-settings-toggle").first().click();
    const panel = page.getByTestId("voice-settings-panel");
    await panel.waitFor({ timeout: 10_000 });
    log("settings panel:", (await panel.innerText()).replace(/\s+/g, " ").slice(0, 300));
    await snap("settings");
    const voice = panel.getByTestId("voice-setting-voice");
    await voice.click();
    const options = page.getByRole("option");
    log("voice options:", (await options.allInnerTexts()).join(", "));
    await page.getByRole("option", { name: "Atlas" }).click();
    await page.waitForTimeout(800);
    const language = panel.getByTestId("voice-setting-language");
    await language.click();
    log("language options:", (await page.getByRole("option").allInnerTexts()).slice(0, 12).join(", "));
    await page.keyboard.press("Escape");
    await page.waitForTimeout(500);
    log("settings after choosing Atlas:", (await panel.innerText().catch(() => "closed")).replace(/\s+/g, " ").slice(0, 200));
    const account = await rpc(page, "voice/gallery").catch((error) => String(error));
    log("gallery choice after:", JSON.stringify(account).slice(0, 200));
    await snap("settings-atlas");
    await page.getByTestId("voice-settings-close").first().click().catch(() => {});
    await watchUntil(20_000, async (phase) => phase === "speaking");
  }
  if (scenario === "hello" || scenario.startsWith("task") || scenario.startsWith("approve")) {
    const spoke = await watchUntil(90_000, async (phase) => phase === "speaking");
    await snap("speaking");
    log("ALNO spoke:", spoke);
    await watchUntil(60_000, async (phase) => phase === "listening");
    await snap("after-reply");
  }

  if (scenario.startsWith("approve")) {
    await watchUntil(60_000, async (_p, text) => /approve|on screen/i.test(text));
    await snap("approval-on-call");
    await page.getByTestId("voice-to-text").click();
    await page.waitForTimeout(1500);
    await snap("approval-card");
    const thread = await page.locator("main").innerText().catch(() => "");
    log("thread shows approval:", /allow|approve|deny/i.test(thread));
    fs.writeFileSync(`${OUT}/approve-card.txt`, thread);
    log("approve button in view:", await page.getByRole("button", { name: /^allow/i }).first().isVisible().catch(() => false));
    log("run still waiting (not approved by voice):", !/The title is/i.test(thread));
    await page.getByText(/return to call/i).first().click();
    await page.getByTestId("call-view").waitFor({ timeout: 10_000 });
  }

  if (scenario === "bargein") {
    await watchUntil(90_000, async (phase) => phase === "speaking");
    log("reply speaking; the caller talks over it");
    await snap("speaking-before-barge-in");
    const cut = await watchUntil(30_000, async (phase) => phase === "listening");
    log("barged in (phase back to listening while reply was playing):", cut);
    await snap("after-barge-in");
    await watchUntil(60_000, async (phase) => phase === "speaking");
    await snap("second-reply");
  }

  await latency();
  const events = await audio();
  log("audio events:", JSON.stringify(events.map((e) => [e.type, e.at - t0, Math.round(e.t * 10) / 10])));

  // Hang up and check the thread: voice turns are messages, and work keeps going.
  const callIdBefore = await page.evaluate(() => location.pathname);
  await page.getByRole("button", { name: /hang up|end call/i }).first().click();
  log("hung up");
  await page.waitForTimeout(1500);
  await snap("after-hangup");
  log("mic tracks live after hang-up:", await page.evaluate(() => window.__liveTracks ?? "n/a"));
  if (scenario.startsWith("task")) {
    const main = page.locator("main");
    const before = (await main.innerText()).length;
    let after = before;
    for (let i = 0; i < 60; i++) {
      await page.waitForTimeout(5000);
      after = (await main.innerText()).length;
      if (after > before + 400) break;
    }
    log("thread grew after hang-up by", after - before, "chars");
    await snap("task-after-hangup");
  }
  fs.writeFileSync(`${OUT}/${scenario}-thread.txt`, await page.locator("main").innerText().catch(() => ""));
  log("done", callIdBefore);
  await browser.close();
}

main().catch(async (error) => {
  log("FAILED", error.stack);
  process.exit(1);
});
