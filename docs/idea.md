# Idea

An interactive illustrated HTML5 greeting card. While customizable for any warm message, its dramaturgy and visual language are rooted in seasonal transformation and winter magic — making it especially suited for Christmas, New Year, and winter holidays.
The goal is an artistic, book-illustration-quality animated card with a custom greeting sign and configurable visual/audio options that can be shared via a single parameterized URL with an individual or a group and opened seamlessly in any modern web browser across smartphones, tablets, desktop monitors, and living-room TVs.

# Storyboard & Choreography

Botanical foliage sprouts organically from below the frame; at the peak of its growth, the living stems and leaf rims in the middle of the stage align to form the silhouette of an open-winged bird. New feather contours bud continuously out of existing parent lines, gaining fine detail before filling with rich gouache color.
With a skeletal wingbeat, the bird launches off the leaves (which recoil elastically), banks around the left wing of the stage, and sweeps from left to right — washing away the summer/autumn night forest and unveiling a tranquil winter expanse.
A contoured glass neon sign bearing the sender's custom greeting is already mounted in the winter sky; the bird turns toward the scene, alights on a snow-dusted bough of a large right-hand tree, and folds its wings. After a one-second hush, the neon tubes ignite with two realistic gas-discharge starter blinks into a steady warm champagne glow while watercolor snow drifts gently across two depth planes.

Timeline steps (`16.8 s`, `1008` frames at `60 FPS`):
1. **Botanical Growth (`0.00 – 4.06 s`):** Plants emerge unevenly from below the bottom border and scale into a lush foreground border swaying in a gentle breeze.
2. **Botanical Contour Lock (`4.06 – 4.95 s`):** White-rimmed variegated hosta blades and pointed fern fronds at center stage lock seamlessly into the `bird01` silhouette (facing left).
3. **Anchored Line Morphing (`4.95 – 7.22 s`):** Finer plumage contours sprout organically from nearest parent curves across stages `bird01 → bird06` in one continuous motion without pauses.
4. **Gouache Color Fill (`7.22 – 8.11 s`):** The vector bird fills with a curated Matisse-inspired gouache palette (*"Nordic Soul"* by default, preserving crisp snow-white illustrative contour lines).
5. **Takeoff & Leftward Climb (`8.11 – 10.44 s`):** Driven by a 7-bone skeletal rig and synchronized wingbeat foley, the bird pushes off the carrier leaves (triggering elastic foliage recoil) and climbs toward the left frame edge before banking into depth.
6. **Rightward Sweep & Winter Transition (`10.44 – 12.79 s`):** Moving onto the 3rd midground plane behind the foreground plants, the bird flies left-to-right while a smooth conical winter wave overtakes it, unveiling the winter vista and frosting the foreground foliage under three-tier snow masks and a bottom snowdrift.
7. **Perch Landing & Quiet Pause (`12.79 – 15.21 s`):** Turning back toward the scene, the bird lands on the snowy bough of the right-edge tree near the Golden Ratio focal curl `(1374.9, 689.2)` and folds its wings, followed by `1.0 s` of winter stillness.
8. **Neon Starter Ignition (`15.21 – 16.07 s`):** The glass neon sign along the upper-third line (`y = 360`) flashes twice with synchronized starter foley before catching full warm champagne-amber radiance and edge-lit glass refraction.
9. **Living Winter Finale (`16.07 s → ∞`):** The neon sign glows steadily with a soft transformer hum, children's watercolor snow clumps drift across foreground and midground planes, and the perched bird shifts its gaze naturally between the viewer, the snow-hooded foliage below, and the stage.

# Art Direction

The visual style blends picture-book illustration, serigraphy (screen printing), paper-cut diorama, and intimate puppet theatre:
- **Act I (Night Forest — Departure):** A restrained palette pairing crisp cel-shaded botanical illustration in the foreground (with plant-on-plant depth shadows rather than flat cast shadows onto the far backdrop) against monumental neo-constructivist geometric forest flats (circular tree crowns and nested L-corner trunks).
- **Foreground Botanical Pairing:** Two classic contrasting woodland textures:
  1. **Variegated Hostas (`hosta1-*`)** — broad sculptural leaves with crisp white rims that form the bird's head, breast, and leading wing contour.
  2. **Woodland Ferns (`fern2`)** — pointed pinnate fronds that form the far wing primaries, tail feathers, and rhythmic undergrowth.
- **The Bird (*"Nordic Soul"*):** Seven selectable palettes led by `nordic-soul` (deep sapphire, smoky ice, garnet, and warm champagne highlights inspired by Henri Matisse cut-outs) paired with snow-white vector outlines echoing the hosta leaf rims and winter frost.
- **Act II (Winter Expanse & Multi-Plane Depth):** A theatrical reveal from enclosed forest flats into an open frozen lake vista (`nano-side-expanse` by default). Strict five-plane depth ordering from viewer to horizon:
  1. Plane 1: Close foreground watercolor snow tufts;
  2. Plane 2: Foreground hostas and ferns muted by three-tier vector snow masks + stationary bottom snowdrift;
  3. Plane 3: Large bare right-edge winter tree with an organically integrated snow-capped perch bough and the perched bird;
  4. Plane 4: Contoured glass neon sign (`Quicksand` / `Nunito` hollow `#FFF5E4` tubes with multi-layer champagne/amber halo and contour-cut or rectangular glass backing plate) + midground snow flecks;
  5. Plane 5: Open winter lake expanse framed by a bare left-shore tree (or selectable geometric/perspective winter backdrops with frosted-ice, smoked-mirror, or float-glass optical shaders).
- **Interactive Spring Parallax:** Critically damped pointer and touch-drag depth parallax across all scene planes (farther layers shift progressively less; bottom snowdrift and UI controls remain anchored at `0 px`, springing smoothly back to center on release).

# Functional Requirements

## Core Choreography & Visual Engine (Items 1–19)
1. Continuous gentle wind animation across all foliage throughout Act I until winter settles.
2. Elastic foliage recoil when the bird launches from the central carrier leaves.
3. Natural staggered sprouting from below the bottom frame edge rather than point-scaling in place.
4. Exact geometric alignment of 6 GIMP botanical sprites (`hosta1-1` + `fern2`) into the `bird01` contour, inspectable via a dedicated **Botanical X-Ray** overlay.
5. Continuous anchored vector morphing across `bird01 → bird06` where every child curve originates on its nearest parent contour.
6. Dual-pose 2D skeletal rig: a 7-bone open-wing flight rig (`legs_back`, `wing_right`, `tail`, `legs`, `body`, `head`, `wing_left`) that pitches into an aerodynamic landing flare and transitions seamlessly into a dedicated 6-bone upright perched corvid rig (`bird07`) with convex breast, folded wing resting naturally on the back, and rear hallux talons gripping behind the snowy bough.
7. Seven selectable bird palettes (`bird_back`), defaulting to `nordic-soul`.
8. Four summer-to-winter wipe modes (`wipe`), defaulting to a single smooth conical wave anchored on the upper-third line (`cone-smooth`).
9. Four Act II winter backdrops (`winter_bg`: `nano-side-expanse`, `side-expanse`, `perspective-3rows`, `backdrop2`) plus four optical material shaders (`frost-ice`, `smoke-mirror`, `thin-glass`, `flat`) active on geometric backdrops.
10. Dynamic Full HD neon typography (`50–132 px` auto-fitted within `80 px` safe margins), vector double-tube `❤️` heart glyph support, and three glass backing options (`contour`, `rect`, `none`).
11. Unlit physical glass sign visible immediately in winter, igniting `1.0 s` after landing with two starter blinks.
12. Hand-painted children's watercolor snow clumps (`snowflake1..4.webp`) across midground and foreground planes.
13. Natural perched bird idle animation (breathing, tail sway, gaze shifts) and adjustable perched scale (`1.00× – 1.50×`, default `1.20×`) pinned at the talons.
14. Mouse and tablet-touch spring parallax with UI/snowdrift exclusion zones and smooth return to `(0, 0)`.
15. Academic composition check overlays (off by default): Rule of Thirds (`3×3`), Golden Spiral (`↙ → ↘`), Golden Triangles, Safe Margins, and Grayscale tonal check.
16. Immutable `16:9` viewport lock with zero layout shift when opening or closing the floating studio drawer.
17. Modern video-style transport controls (click/tap stage or `Space` / `Enter` to Pause/Resume, bottom timeline scrubber, `[` / `]` single-frame stepping, and 9 scene bookmarks).
18. Flicker-free platform-aware `Canvas 2D` rendering (`willReadFrequently: true` CPU-Skia on Linux desktop to prevent Wayland/NVIDIA accelerated-canvas tile glitches; native hardware-accelerated GPU Canvas 2D on Android, iOS/iPadOS, macOS, and Windows).
19. Scrubbing or pausing freezes the bird's story timeline while keeping the ambient world alive (wind in leaves, falling snow, parallax, and idle breathing).

## Autonomous Milestone Deliverables (Items 20–33)
- [x] **20.** Auto-hide bottom progress bar, transport buttons (`Play/Resume`, `Pause`, `Restart`, audio controls, `Share`, `Fullscreen`), and `☰` button when pointer leaves the stage or stays idle (`2.4 s`).
- [x] **21.** Mute foreground foliage brightness in winter using three-tier translucent white/frost vector snow masks: dense on top, softer across the middle, and merging seamlessly into the bottom snowdrift.
- [x] **22.** Time-of-day selector supporting `Day` (`day`), `Night` (`night`), and `System (Auto)` (`automatic` tracking live browser/OS `prefers-color-scheme`).
- [x] **23.** Mastered raw audio clips from `data/audio/` (`scripts/process_audio.py`) and added a synchronized audio engine with master mute, volume slider, and individual toggles for Act I summer forest night ambience (`forest-night.mp3`, `12.5%` of master volume up to bird takeoff with smooth fade to `0%` at winter transition), wingbeats (`wing-flap.mp3`), neon starter ignition & blink (`neon-ignition.mp3`), and steady neon hum (`neon-hum.mp3`).
- [x] **24.** Responsive `16:9` design across smartphones (portrait & landscape with `safe-area-inset` and `100dvh`), tablets, and living-room TVs (scaled `4K/8K` controls, TV remote `Enter`/`Escape`/`MediaPlayPause`, and `Fullscreen` button).
- [x] **25.** Native backing-store support for `1K (1920×1080)`, `2K (2560×1440)`, `4K (3840×2160)`, and `5K (5120×2880)` monitors (`Auto` mode capped at `2K` across desktop, mobile, and tablet browsers: `1K–2K, 4K+ → 2K` with zero mid-playback switching; manual `4K`/`5K` selectable in Developer tools, with `8K` TVs `≥ 6000 px` capped to `4K`).
- [x] **26.** Deterministic high-quality `21.0 s` (`630` frames @ `30 FPS`, `1920×1080`, `10 Mbps` VBR `BT.709` `yuv420p`) client-side `.mp4` (`H.264 + AAC`, `fastStart`) video export via `WebCodecs` + `Mediabunny` + `OfflineAudioContext`.
- [x] **27.** Multi-language UI across 5 locales: `eng-us`, `ru-ru`, `fr-fr`, `ch-ch`, `es-es` (with browser locale auto-detection and `?lang=`). Documentation maintained strictly in English (`docs/idea.md`, `README.md`) and Russian (`docs/idea.ru.md`); all code comments strictly in English.
- [x] **28.** Cross-browser compatibility hardening for Chrome, Firefox, and Safari on Windows 11, latest macOS, and Ubuntu 24–26 (Safari-safe lookbehind-free regexes, `roundRect` polyfill, `ctx.filter` fallback, `webkit` Fullscreen prefixes, CORS-free `HTMLAudioElement` loading). *Final joint verification with project owner.*
- [x] **29.** GitHub Pages deployment readiness (`index.html`, `.nojekyll`, relative `./data/...` paths, OpenGraph metadata, inline SVG favicon). *Final live deploy check with project owner.*
- [x] **30.** Seamless Act I first-backdrop loading screen with a centered progress bar tracking all sprites, audio clips, and fonts (`0–100%`, `3.5 s` failsafe), handing off 1:1 into Frame 0 without visual jumps.
- [x] **31.** **Share** button (on transport bar and studio drawer) copying a compact spoiler-free `?card=<base64url>` capsule URL to the clipboard with confirmation toast, while keeping manual `?text=...` URLs clean and free of default-value clutter.
- [x] **32.** Studio control panel and appearance drawer rebuilt with compiled **Tailwind CSS v3** (`tailwind.config.js` + `scripts/styles/panel.tailwind.css`, inlined with zero runtime CDN dependency).
- [x] **33.** Studio control panel, menu trigger, and toast synchronized with the same `Day / Night / System (Auto)` theme switch as the card (`html.dark` / `data-theme="day|night"`).

---

# Technology Stack

- **Zero-Dependency Static Web Runtime:** Vanilla `HTML5` + `ECMAScript 2022` running identically from local `file://` URLs and static **GitHub Pages** (`https://`) hosting without a backend server or runtime JS framework.
- **2D Rendering Pipeline:** Single-canvas `HTML5 Canvas 2D` (`willReadFrequently: true` deterministic CPU-Skia pipeline avoiding Wayland/NVIDIA accelerated-canvas DMA-BUF glitches), pre-decoded offscreen `<canvas>` sprite caches, Bezier `Path2D` anchored morphing, 7-bone skeletal bird rig, three-tier vector winter snow masks, and `1K / 2K / 4K / 5K` (`8K → 4K`) resolution scaling.
- **UI Styling:** **Tailwind CSS v3.4** (`tailwind.config.js` + `scripts/styles/panel.tailwind.css` with `darkMode: "class"`), compiled offline during build and inlined into the generated HTML with full `Day / Night / System (Auto)` theme synchronization.
- **Audio Engine:** Polyphonic `HTMLAudioElement` pool (`data/audio/forest-night.mp3`, `wing-flap.mp3`, `neon-ignition.mp3`, `neon-hum.mp3`) with first-gesture autoplay unlock and frame-accurate timeline synchronization.
- **Offline Build & Mastering Pipeline:**
  - **GIMP (`scene.xcf`)** — source botanical artwork for variegated hostas and woodland ferns.
  - **Python 3 (`scripts/build_card.py`)** — builds the self-contained `index.html` from vector/foliage manifests (`scripts/assets/*.json`) and minified Tailwind CSS.
  - **Python 3 + GStreamer (`scripts/process_audio.py`)** — trims silence, extracts the two-blink neon starter strike, builds an equal-power crossfaded neon hum loop, and encodes compact `MP3` assets.
