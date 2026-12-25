# Animated Greeting Card — Botanical Bird & Winter Neon

> 🇷🇺 **[Русская версия (`README.ru.md`)](./README.ru.md)** · **Live Demo:** [GitHub Pages](https://tterebko.github.io/winter-greeting-card/) · **Telegram Mini App:** [@winter_greeting_card_bot/card](https://t.me/winter_greeting_card_bot/card) · **Design Specification:** [English (`docs/idea.md`)](./docs/idea.md) · [Русский (`docs/idea.ru.md`)](./docs/idea.ru.md)

An interactive two-act winter-themed illustrated `HTML5 Canvas` greeting card designed for zero-backend deployment on **GitHub Pages** or direct local playback (`file://`).

Variegated hostas and woodland ferns sprout from below the frame, and an open-winged bird emerges from the silhouette of natural leaves, fills with a gouache palette, takes flight with synchronized wingbeat foley, sweeps winter across the stage, alights on a snow-dusted right-hand tree bough, and ignites a contoured glass neon sign bearing your custom greeting.

> **Privacy:** This card runs 100% statically in your browser with zero backend servers, no message storage, and no cookies, analytics, or tracking telemetry. Your greeting and settings exist exclusively inside the URL you share.

https://github.com/user-attachments/assets/d5f6be01-757a-446e-8581-e010298348a3

---

## How to Use (`?text=` & `?card=`)

### 1. Settings Panel & Spoiler-Free Sharing (`?card=`)
1. Open the greeting card and click the top-right **`☰`** button (or press `M`) to open **Settings**.
2. Type your greeting message (any UTF-8 language, `❤️` rendered as a custom double-tube neon heart, plus standard emojis) and optionally customize the theme (`System (Auto)` / `Day` / `Night`), bird palette, winter backdrop, neon glass backing, or foley channels.
3. Click **`🔗 Share`**. This copies a single compact link of the form:
   ```text
   https://<your-domain>/?card=eyJ0IjoiSGks8J-TlSfinaTvuI8ifQ
   ```
   - **No spoilers:** Neither chat link previews nor the browser address bar reveal your message in plain text — the recipient discovers the greeting only when the bird sweeps away the opening decorative backdrop.
   - **Compact & messenger-safe:** `?card=` packs a minimal `UTF-8` JSON capsule (storing only values that differ from defaults) into `RFC 4648 §5` `Base64URL` (`A-Za-z0-9-_`, without `+`, `/`, or trailing `=` padding that chat apps sometimes strip).

### 2. Composing Plain URLs Manually (`?text=`)
You can also craft human-readable links directly in the browser address bar using `?text=` and any optional flags:
```text
http://localhost:8080/?text=Hi
http://localhost:8080/?text=Joyeux+No%C3%ABl+%E2%9D%A4%EF%B8%8F!&mode=night
```
- **Clean query strings:** Built-in defaults (localized default greeting, `lang=auto`, `mode=automatic`, `bird_back=nordic-soul`, etc.) are never appended to your URL automatically, so `/?text=Hi` stays `/?text=Hi` on load, and returning to defaults strips both `?text=` and `?card=`.
- **Automatic `?card=` conversion on edit / export:** As soon as you edit controls in **Settings**, click **`🔗 Share`**, or export a video, the browser address bar switches any non-default state to `?card=<base64url>` so copying from the address bar (`Ctrl+L`, `Ctrl+C`) is spoiler-free too.
- **Override precedence:** If a URL contains both `?card=...` and explicit parameters (e.g. `?card=...&mode=night`), explicit query parameters take precedence over the corresponding fields inside `card`. Malformed `card` tokens safely fall back to defaults.

### 3. Telegram Mini App (`@winter_greeting_card_bot/card`)
Open the card natively inside Telegram via **[https://t.me/winter_greeting_card_bot/card](https://t.me/winter_greeting_card_bot/card)** — no backend required:
- **Seamless chat experience:** Opens directly over the chat with a branded `640×360` cover card, automatically syncs with Telegram's light/dark theme (`mode=automatic`), and supports native Telegram Fullscreen (`Bot API 8.0+`).
- **Zero-CDN native bridge:** Communicates directly with Telegram's WebView bridge without fetching external scripts from `telegram.org`, keeping the zero-external-requests guarantee intact even in restricted networks.
- **One-click sharing from web or Telegram:** The **Share in Telegram** button is available both inside the Mini App and in regular desktop/mobile browsers — preview and customize on desktop, then send the spoiler-free Mini App card (`?startapp=<base64url>`) straight into any chat. Inside Telegram, **Copy Web Link** copies a clean universal URL (stripping any private `#tgWebAppData` hash) for WhatsApp/X/email, and **Open in Browser (for MP4)** launches the exact same card in your system browser if mobile WebView blocks video downloads.
- **Automatic long-message fallback:** Telegram limits `startapp` to `512` characters; longer customized greetings automatically fall back to the full web URL so nothing is truncated.

### 4. Exporting an `.mp4` Video (`🎬`)
Click **`🎬`** on the bottom player bar (or **Download Video (`.mp4`)** inside **Settings**, served over `https://` or local `http://`) to render a deterministic `21.0 s` Full HD `1920×1080 @ 30 FPS` `H.264 + AAC` (`10 Mbps` VBR `BT.709` `yuv420p`, `fastStart`) video with your custom neon sign and synchronized stereo soundtrack — ready to send directly in Telegram, WhatsApp, iMessage, or social feeds.

---

## URL Query Parameters

| Parameter | Values | Default | Description |
| :--- | :--- | :--- | :--- |
| `card` | `UTF-8` JSON in `Base64URL` (no `=`) | *(generated by Share)* | Spoiler-free encoded capsule (greeting + non-default settings; also accepted via Telegram `tgWebAppStartParam` / `startapp`; short keys: `t`, `l`, `m`, `b`, `s`, `w`, `bg`, `mt`, `bk`, `r`, `snd`, `v`, `fx`) |
| `text` | Any UTF-8 string (supports `❤️` & emojis) | Localized default (`Happy Winter, World!` / `Здравствуй, зима!` / `Bonjour l'hiver !` / `你好，冬天！` / `¡Hola, invierno!`) | Custom neon greeting message (plain-text manual input) |
| `lang` | `auto`, `eng-us`, `ru-ru`, `fr-fr`, `ch-ch`, `es-es` | `auto` (browser locale, `eng-us` fallback) | Interface language & default greeting locale |
| `mode` | `automatic`, `day`, `night` | `automatic` | Day, Night, or OS/browser `prefers-color-scheme` (drives both scene and Tailwind UI) |
| `bird_back` | `nordic-soul`, `winter-hearth`, `matisse`, `amber-folk`, `bright`, `neutral`, `gift-wrap` | `nordic-soul` | Bird gouache palette |
| `bird_scale` | `1.00` .. `1.50` | `1.20` | Final perched bird scale |
| `wipe` | `cone-smooth`, `curtain`, `cone-dynamic`, `cone-static` | `cone-smooth` | Summer → Winter transition wave |
| `winter_bg` | `nano-side-expanse`, `side-expanse`, `perspective-3rows`, `backdrop2` | `nano-side-expanse` | Act II winter backdrop |
| `material` | `frost-ice`, `smoke-mirror`, `thin-glass`, `flat` | `frost-ice` | Optical shader on geometric backdrops (`perspective-3rows`, `backdrop2`) |
| `backing` | `contour`, `rect`, `none` | `contour` | Glass backing plate behind neon tubes |
| `sound` | `on`, `off` | `on` | Master audio mute state |
| `vol` | `0.00` .. `1.00` | `0.75` | Master audio volume |
| `sfx` | Comma-separated `forest,wings,flicker,hum` or `none` | `forest,wings,flicker,hum` | Enabled foley & ambience channels |
| `res` | `auto`, `1k`, `2k`, `4k`, `5k` | `auto` (`1K–2K`, `4K+ → 2K`) | Canvas render resolution (manual `4K`/`5K` in Developer tools; `8K` TVs capped at `4K`) |

---

## Keyboard & TV Remote Shortcuts

- `Space` / `Enter` / `MediaPlayPause` — Pause / Resume
- `R` — Restart from beginning
- `S` — Mute / Unmute audio
- `M` — Open / Close Settings panel
- `F` — Toggle Fullscreen
- `D` — Toggle Developer telemetry overlay
- `[` / `]` — Step `-1` / `+1` frame
- `←` / `→` — Cycle bird palettes
- `Escape` — Close Settings panel (or cancel active video export)

---

## Implemented Features

1. **Botanical growth animation** sprouting organically from below the frame.
2. **Soft foliage cast shadows** and a 5-plane depth stage with gentle parallax.
3. **Wind-driven foliage sway** with staggered phase and amplitude across leaves.
4. **Pareidolia bird emergence from natural leaves** (eye glint first, followed by outline reveal and gouache fill).
5. **Dynamic flight & landing bird scaling** with constant screen-space illustrative outlines.
6. **Skeletal bird animation** with a seamless transition between two models: an open-winged flying rig and a folded-wing perched rig.
7. **7 gouache bird palettes** with instant live switching.
8. **Multiple backdrop transition waves** (smooth cone, curtain, etc.) and **4 Act II winter scenographies**, including optical shaders (frosted ice, smoked mirror).
9. **Dynamic glass neon sign** with cold-gas flicker ignition, contoured glass backing, and grazing light reflections on both the perched bird and the snow-dusted tree.
10. **Universal letter-top snow caps** across any UTF-8 script (Latin, Cyrillic, CJK, Arabic, emojis), physically swept off by the passing bird (windward erosion + two-class snow particles and clumps with turbulent wind and gravity).
11. **Two-plane falling snow** built from hand-painted children's watercolor snowflakes.
12. **Frosted foliage transition** via a winter snow mask.
13. **Day & Night themes + OS auto-detection**, plus a quick theme-cycle button right below the menu toggle.
14. **Frame-accurate audio synchronization** (night forest ambience, wingbeats, neon ignition flicker, and seamless transformer hum) with per-channel toggles.
15. **"Alive Pause":** pausing halts timeline progression without freezing the world — foliage keeps swaying, the backdrop transition wave ripples in place, the bird keeps shifting subtly, and snow keeps falling.
16. **Spoiler-free share links (`?card=` in `Base64URL`) & 5-language localization** (`EN`, `RU`, `FR`, `ZH`, `ES`) with automatic browser locale detection and localized default greetings.
17. **Client-side Full HD `.mp4` video export** (`1920×1080 @ 30 FPS`, `H.264 + AAC`) entirely in the browser with zero servers.
18. **Zero-CDN Telegram Mini App integration** ([`@winter_greeting_card_bot/card`](https://t.me/winter_greeting_card_bot/card)): `startapp` capsule decoding, Telegram theme & header color sync, native Bot API 8 fullscreen, and one-click **Share in Telegram** from both web browsers and Telegram.

---

## Credits & Materials

1. Snowflake sprite sources are adapted from [«Снежинки». Рисование солью и акварельными красками](https://www.maam.ru/detskijsad/netradicionaja-tehnika-risovanija-solyu-i-akvarelnymi-kraskami.html) (MAAM.RU) — salt-and-watercolor paintings by Maxim G. and Ruslan S.
2. All other illustrations and backdrops were generated and stylized using Nano Banana 3.
3. Audio tracks for the night forest, wingbeats, neon ignition, and transformer hum are sourced from [Pixabay](https://pixabay.com/sound-effects/): [Night Forest Soundscape](https://pixabay.com/sound-effects/nature-night-forest-soundscape-158701/), [Dragon Wings Flapping](https://pixabay.com/sound-effects/film-special-effects-dragon-wings-flapping-478385/), [033830_FXLM neon lights flicker bathroom](https://pixabay.com/sound-effects/household-033830-fxlm-neon-lights-flicker-bathroomwav-75200/), and *Neon Noise* (`alex_jauk`).

---

## Tech Stack & Libraries

- **Rendering & animation:** native `HTML5 Canvas 2D` and `Vanilla JavaScript` (zero runtime frameworks) with platform-aware hardware acceleration (`1K–2K` in Auto mode, manual `4K`/`5K`).
- **Audio:** `Web Audio API` (frame-synced playback, gapless `AudioBuffer` looping, and `OfflineAudioContext` stereo mixdown for video export).
- **Video export (`.mp4`):** [Mediabunny](https://github.com/Vanilagy/mediabunny) + `@mediabunny/aac-encoder` and browser `WebCodecs` (`VideoEncoder`) — vendored locally in [`data/vendor/`](./data/vendor/) with no external CDNs.
- **UI & typography:** [Tailwind CSS](https://tailwindcss.com/) (compiled offline and inlined at build time) and self-hosted SIL OFL 1.1 fonts (`Quicksand`, `Nunito` in [`data/fonts/`](./data/fonts/) — zero external requests).
- **Build & offline tooling:** `Python 3.11+`, [`uv`](https://docs.astral.sh/uv/), [Pillow](https://python-pillow.org/) (vectorization and sprite preparation), [GStreamer](https://gstreamer.freedesktop.org/) (audio mastering), [Ruff](https://docs.astral.sh/ruff/) (linter and formatter).
- **CI/CD & hosting:** `GitHub Actions` + `GitHub Pages` (automated PR checks, `YY.Q.<build>` version stamping, and static bundle deployment).

---

## Local Development & Build

- **Open directly in any browser:** open `index.html`.
- **Local HTTP preview (GitHub Pages simulation & MP4 video export):**
  ```bash
  python3 -m http.server 8080
  # Open http://localhost:8080/
  ```
- **Rebuild HTML after editing `scripts/build_card.py` or `scripts/styles/panel.tailwind.css` ([`uv`](https://docs.astral.sh/uv/)):**
  ```bash
  uv run scripts/build_card.py
  ```
- **Re-master audio clips from raw recordings (requires GStreamer + `uv`):**
  ```bash
  uv run scripts/process_audio.py
  ```
- **Offline asset generators (`scripts/tools/`):**
  ```bash
  uv run scripts/tools/build_favicons.py       # Rebuild favicon.svg (add --rasterize for PNG/ICO)
  uv run scripts/tools/build_bird_bundle.py    # Re-vectorize bird01..06 & 7-bone rig into proto_bundle_v4.json
  uv run scripts/tools/build_foliage_scene.py  # Re-cut & TPS-warp 6 hosta/fern hero leaves onto bird01
  ```
- **Python linting & formatting ([Ruff](https://docs.astral.sh/ruff/) via `uv`):**
  ```bash
  uv run ruff check scripts && uv run ruff format --check scripts
  ```

---

## GitHub Pages Deployment

The repository includes an automated GitHub Actions Pages deployment workflow ([`.github/workflows/deploy-pages.yml`](./.github/workflows/deploy-pages.yml)):
1. Push `main` to GitHub.
2. In **Settings → Pages**, set **Source** to **GitHub Actions** (this automatically runs `uv run scripts/build_card.py` in CI, stamps `Version YY.Q.<github.run_number>` into the **Help** block, and publishes the static bundle).
3. `.nojekyll`, `index.html`, and relative `./data/images/...` & `./data/audio/...` assets work at any repository subpath (`https://<user>.github.io/<repo>/?card=...`).
