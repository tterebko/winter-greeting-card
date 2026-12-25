import json
import os
import subprocess
from datetime import UTC, datetime
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
ASSETS_DIR = SCRIPTS_DIR / "assets"
STYLES_DIR = SCRIPTS_DIR / "styles"
DEFAULT_LOCAL_VERSION = "26.4.0-local"


def resolve_app_version() -> str:
    """Resolve YY.Q.<inc_build_number> from GitHub Actions CI when stamping a release, or deterministic local version."""
    explicit = os.environ.get("APP_VERSION", "").strip()
    if explicit:
        return explicit
    if os.environ.get("CI_STAMP_VERSION") == "1" and os.environ.get("GITHUB_RUN_NUMBER"):
        now = datetime.now(UTC)
        yy = now.year % 100
        quarter = (now.month - 1) // 3 + 1
        build_num = os.environ["GITHUB_RUN_NUMBER"].strip()
        return f"{yy:02d}.{quarter}.{build_num}"
    return DEFAULT_LOCAL_VERSION


bundle = json.loads((ASSETS_DIR / "proto_bundle_v4.json").read_text(encoding="utf-8"))
real_foliage = json.loads((ASSETS_DIR / "real_foliage_manifest.json").read_text(encoding="utf-8"))
bundle["spawn"] = real_foliage["spawn"]
bundle["real_foliage"] = real_foliage
bundle_js = json.dumps(bundle, ensure_ascii=False)

html_template = r"""<!DOCTYPE html>
<html lang="en-US" data-theme="auto">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<meta name="color-scheme" content="dark light" />
<script>
(function(){try{var q=new URLSearchParams(location.search),h=new URLSearchParams((location.hash||"").replace(/^#/,"")),m=q.get("mode");var tok=q.get("card")||q.get("tgWebAppStartParam");if(!tok&&h.get("tgWebAppData")){try{tok=new URLSearchParams(h.get("tgWebAppData")).get("start_param");}catch(_){}}if(!m&&tok){var b=tok.replace(/-/g,"+").replace(/_/g,"/");while(b.length%4)b+="=";m=JSON.parse(atob(b)).m;}m=(m||"automatic").toLowerCase().trim();var tgDark=null;if(m!=="day"&&m!=="night"&&h.get("tgWebAppThemeParams")){try{var bg=(JSON.parse(h.get("tgWebAppThemeParams")).bg_color||"").replace("#","");if(bg.length===6){var r=parseInt(bg.slice(0,2),16),g=parseInt(bg.slice(2,4),16),bl=parseInt(bg.slice(4,6),16);tgDark=(0.299*r+0.587*g+0.114*bl)<128;}}catch(_){}}var n=m==="night"||(m!=="day"&&(tgDark!==null?tgDark:(window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches)));var d=document.documentElement;d.classList.toggle("dark",n);d.setAttribute("data-theme",n?"night":"day");d.style.colorScheme=n?"dark":"light";}catch(_){}})();
</script>
<meta name="google-site-verification" content="UGbk0TKtSagNl5MSyiwuHpUiWewF6q-Amz_IGFpaZ5M" />
<meta name="description" content="Interactive illustrated HTML5 winter greeting card: botanical foliage morphs into a Nordic gouache bird that awakens winter and ignites a custom glass neon sign." />
<meta property="og:type" content="website" />
<meta property="og:url" content="https://tterebko.github.io/winter-greeting-card/" />
<meta property="og:title" content="Animated Greeting Card — Botanical Bird &amp; Winter Neon" />
<meta property="og:description" content="An interactive two-act illustrated greeting card with custom neon message, synchronized sound, and winter scenography." />
<meta property="og:image" content="https://tterebko.github.io/winter-greeting-card/data/images/og-preview.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="A gouache bird taking flight from a dark botanical forest, unveiling a winter sky and frosted neon greeting." />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="Animated Greeting Card — Botanical Bird &amp; Winter Neon" />
<meta name="twitter:description" content="An interactive two-act illustrated greeting card with custom neon message, synchronized sound, and winter scenography." />
<meta name="twitter:image" content="https://tterebko.github.io/winter-greeting-card/data/images/og-preview.jpg" />
<link rel="icon" type="image/svg+xml" href="./favicon.svg" />
<link rel="icon" type="image/png" sizes="512x512" href="./icon-512.png" />
<link rel="alternate icon" sizes="16x16 32x32 48x48" href="./favicon.ico" />
<link rel="apple-touch-icon" sizes="180x180" href="./apple-touch-icon.png" />
<title>Animated Greeting Card — Botanical Bird &amp; Winter Neon</title>
<style id="local-fonts">
/* Self-hosted SIL OFL 1.1 fonts (zero external CDN requests; works offline & on file://) */
@font-face { font-family: 'Quicksand'; font-style: normal; font-weight: 500 700; font-display: swap; src: url('./data/fonts/quicksand-vietnamese.woff2') format('woff2'); unicode-range: U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB; }
@font-face { font-family: 'Quicksand'; font-style: normal; font-weight: 500 700; font-display: swap; src: url('./data/fonts/quicksand-latin-ext.woff2') format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: 'Quicksand'; font-style: normal; font-weight: 500 700; font-display: swap; src: url('./data/fonts/quicksand-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 700; font-display: swap; src: url('./data/fonts/nunito-700-cyrillic-ext.woff2') format('woff2'); unicode-range: U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F; }
@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 700; font-display: swap; src: url('./data/fonts/nunito-700-cyrillic.woff2') format('woff2'); unicode-range: U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116; }
@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 700; font-display: swap; src: url('./data/fonts/nunito-700-vietnamese.woff2') format('woff2'); unicode-range: U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB; }
@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 700; font-display: swap; src: url('./data/fonts/nunito-700-latin-ext.woff2') format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 700; font-display: swap; src: url('./data/fonts/nunito-700-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
</style>
<style id="tailwind-styles">
__TAILWIND_CSS__
</style>
</head>
<body>

<div class="viewport-lock">
  <div class="card-frame is-loading" id="card-frame" title="Click card or press Space — Pause / Resume">
    <canvas id="scene-canvas" width="1920" height="1080"></canvas>

    <!-- Act I First-Backdrop Loading Screen with Centered Circular Spinner -->
    <div class="loading-overlay" id="loading-overlay" role="progressbar" aria-label="Loading greeting card…" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
      <svg class="loading-backdrop" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid meet" aria-hidden="true">
        <rect width="1920" height="1080" fill="#06101f"/>
        <g opacity="0.96" fill="#1f4f37" stroke="#1f4f37">
          <circle cx="295" cy="295" r="186" fill="none" stroke-width="88"/>
          <circle cx="295" cy="295" r="90" stroke="none"/>
          <circle cx="1185" cy="295" r="186" fill="none" stroke-width="88"/>
          <circle cx="1185" cy="295" r="92" stroke="none"/>
          <circle cx="1645" cy="295" r="191" fill="none" stroke-width="78"/>
          <circle cx="1645" cy="295" r="87" fill="none" stroke-width="58"/>
          <circle cx="745" cy="795" r="185" fill="none" stroke-width="80"/>
          <circle cx="745" cy="795" r="83" fill="none" stroke-width="58"/>
          <circle cx="1185" cy="785" r="191.5" fill="none" stroke-width="87"/>
          <circle cx="1185" cy="785" r="94" stroke="none"/>
          <path stroke="none" d="M520 55H695V275H520ZM745 55H835V385H520V310H745ZM875 55H960V495H520V420H875ZM60 555H475V995H405V618H60ZM60 660H368V995H285V735H60ZM60 785H235V995H60ZM1425 535H1865V615H1515V995H1425ZM1555 655H1865V740H1645V995H1555ZM1690 785H1865V995H1690Z"/>
        </g>
      </svg>
      <div class="loading-spinner" aria-hidden="true">
        <svg class="loading-spinner-svg" viewBox="0 0 48 48">
          <defs>
            <linearGradient id="loading-spinner-grad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#5eead4"/>
              <stop offset="100%" stop-color="#fde68a"/>
            </linearGradient>
          </defs>
          <circle class="loading-spinner-track" cx="24" cy="24" r="18" fill="none" stroke-width="3.25"/>
          <circle class="loading-spinner-arc" cx="24" cy="24" r="18" fill="none" stroke="url(#loading-spinner-grad)" stroke-width="3.25" stroke-linecap="round" stroke-dasharray="40 74"/>
        </svg>
      </div>
      <span class="sr-only" id="loading-title">Loading greeting card…</span>
    </div>

    <!-- Deterministic MP4 Video Export Progress Modal -->
    <div class="export-overlay" id="export-overlay" role="dialog" aria-modal="true" aria-labelledby="export-title">
      <div class="export-card">
        <div class="export-head">
          <span id="export-title">Rendering MP4 video…</span>
          <span class="export-pct" id="export-pct">0%</span>
        </div>
        <div class="export-track">
          <div class="export-fill" id="export-fill"></div>
        </div>
        <div class="export-foot">
          <span class="export-detail" id="export-detail">Preparing audio &amp; encoder…</span>
          <button class="btn !px-2.5 !py-1" id="btn-export-cancel" type="button">Cancel</button>
        </div>
      </div>
    </div>

    <!-- Stories / Reels Center Play/Pause Ripple -->
    <div class="tap-indicator" id="tap-indicator">
      <svg id="tap-icon-pause" viewBox="0 0 24 24"><rect x="6" y="5" width="4" height="14" rx="1.2"/><rect x="14" y="5" width="4" height="14" rx="1.2"/></svg>
      <svg id="tap-icon-play" viewBox="0 0 24 24" style="display:none"><path d="M8 5.2v13.6c0 .8.9 1.3 1.6.8l10.2-6.8c.6-.4.6-1.2 0-1.6L9.6 4.4c-.7-.5-1.6 0-1.6.8z"/></svg>
    </div>

    <!-- Optional Developer Telemetry HUD Overlay (OFF by default, toggled in Developer Tools) -->
    <div class="telemetry-hud" id="telemetry-hud" aria-live="off">
      <div class="telemetry-row-main">
        <span id="tl-frame">F 0000/1008</span>
        <span>·</span>
        <span id="tl-sec">00.000 s (t=0.000)</span>
        <span>·</span>
        <span class="telemetry-fps-ok" id="tl-fps">60.0 FPS</span>
        <span>·</span>
        <span id="tl-ms">0.0 ms</span>
      </div>
      <div class="telemetry-row-sub" id="tl-sub">Ph 1/9 · 1920×1080 (1K · DPR 1.00) · Neon 0% · Audio ON</div>
    </div>

    <!-- Subtle Stories/Reels Bottom Hairline Progress + Quick Play/Replay -->
    <div class="card-transport" id="card-transport">
      <button class="mini-icon-btn" id="mini-play-btn" title="Pause / Resume (Space)">
        <svg id="mini-icon-pause" viewBox="0 0 24 24"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>
        <svg id="mini-icon-play" viewBox="0 0 24 24" style="display:none"><path d="M8 5v14l11-7z"/></svg>
      </button>
      <button class="mini-icon-btn" id="mini-replay-btn" title="Restart from beginning (R)">
        <svg viewBox="0 0 24 24"><path d="M12 5V2L7 6l5 4V7c3.3 0 6 2.7 6 6s-2.7 6-6 6-6-2.7-6-6H4c0 4.4 3.6 8 8 8s8-3.6 8-8-3.6-8-8-8z"/></svg>
      </button>
      <div class="progress-track-hit" id="progress-hit" title="Scrub timeline">
        <div class="progress-track">
          <div class="progress-fill" id="progress-fill"></div>
        </div>
      </div>
      <div class="mini-audio-group" id="mini-audio-group">
        <button class="mini-icon-btn" id="mini-mute-btn" title="Mute / Unmute audio (S)">
          <svg id="mini-icon-sound-on" viewBox="0 0 24 24"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.8-1-3.3-2.5-4v8c1.5-.7 2.5-2.2 2.5-4zM14 3.2v2.1c2.9.9 5 3.5 5 6.7s-2.1 5.8-5 6.7v2.1c4-.9 7-4.5 7-8.8s-3-7.9-7-8.8z"/></svg>
          <svg id="mini-icon-sound-off" viewBox="0 0 24 24" style="display:none"><path d="M16.5 12c0-1.8-1-3.3-2.5-4v2.2l2.5 2.5V12zm2.5 0c0 .9-.2 1.8-.5 2.6l1.5 1.5c.6-1.2 1-2.6 1-4.1 0-4.3-3-7.9-7-8.8v2.1c2.9.9 5 3.5 5 6.7zM4.3 3L3 4.3 7.7 9H3v6h4l5 5v-6.7l4.3 4.3c-.7.5-1.4.9-2.3 1.1v2.1c1.4-.3 2.6-.9 3.7-1.8L19.7 21 21 19.7 4.3 3zM12 4L9.9 6.1 12 8.2V4z"/></svg>
        </button>
        <div class="mini-vol-wrap">
          <input type="range" class="mini-vol-slider" id="mini-volume-slider" min="0" max="1" step="0.01" value="0.75" title="Volume" />
        </div>
      </div>
      <button class="mini-icon-btn" id="mini-share-btn" title="Share — copy full card URL">
        <svg id="mini-icon-share" viewBox="0 0 24 24"><path d="M18 16.1c-.8 0-1.4.3-2 .8l-7.1-4.2c.1-.2.1-.5.1-.7s0-.5-.1-.7L16 7.1c.5.5 1.2.8 2 .8 1.7 0 3-1.3 3-3s-1.3-3-3-3-3 1.3-3 3c0 .2 0 .5.1.7L8 9.8C7.5 9.3 6.8 9 6 9c-1.7 0-3 1.3-3 3s1.3 3 3 3c.8 0 1.5-.3 2-.8l7.1 4.2c-.1.2-.1.4-.1.6 0 1.6 1.3 2.9 2.9 2.9s2.9-1.3 2.9-2.9-1.2-2.9-2.8-2.9z"/></svg>
        <svg id="mini-icon-check" viewBox="0 0 24 24" style="display:none"><path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z"/></svg>
      </button>
      <button class="mini-icon-btn" id="mini-record-btn" title="Download MP4 video (21 s, 1080p30)">
        <svg viewBox="0 0 24 24"><path d="M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4zM10 15l-3.5-3.5h2.25V9h2.5v2.5h2.25L10 15z"/></svg>
      </button>
      <button class="mini-icon-btn" id="mini-fs-btn" title="Fullscreen (F)">
        <svg id="mini-icon-fs-enter" viewBox="0 0 24 24"><path d="M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z"/></svg>
        <svg id="mini-icon-fs-exit" viewBox="0 0 24 24" style="display:none"><path d="M5 16h3v3h2v-5H5v2zm3-8H5v2h5V5H8v3zm6 11h2v-3h3v-2h-5v5zm2-11V5h-2v5h5V8h-3z"/></svg>
      </button>
    </div>
  </div>
</div>

<!-- Floating Hamburger Button (Top-Right) -->
<button class="hamburger-btn" id="hamburger-btn" title="Settings (M)">
  <svg id="ico-burger" viewBox="0 0 24 24"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
  <svg id="ico-close" viewBox="0 0 24 24" style="display:none"><line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/></svg>
</button>

<!-- Floating Theme-Mode Cycle Button (Directly Underneath Hamburger) -->
<button class="theme-cycle-btn" id="theme-cycle-btn" type="button" title="Switch to Day" aria-label="Switch to Day">
  <svg id="ico-theme-day" viewBox="0 0 24 24" style="display:none"><circle cx="12" cy="12" r="4"/><line x1="12" y1="2.5" x2="12" y2="5"/><line x1="12" y1="19" x2="12" y2="21.5"/><line x1="4.93" y1="4.93" x2="6.7" y2="6.7"/><line x1="17.3" y1="17.3" x2="19.07" y2="19.07"/><line x1="2.5" y1="12" x2="5" y2="12"/><line x1="19" y1="12" x2="21.5" y2="12"/><line x1="4.93" y1="19.07" x2="6.7" y2="17.3"/><line x1="17.3" y1="6.7" x2="19.07" y2="4.93"/></svg>
  <svg id="ico-theme-night" viewBox="0 0 24 24" style="display:none"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
  <svg id="ico-theme-auto" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" style="fill:currentColor;stroke:none"/></svg>
</button>

<!-- Floating Right Side Drawer (Tailwind CSS + Day/Night/Auto Theme + 5-Language i18n — Tickets #27, #32, #33) -->
<aside class="studio-drawer" id="studio-drawer" aria-label="Card Settings and Studio Controls">
  <div class="drawer-head">
    <div class="flex items-center gap-2 min-w-0">
      <span class="inline-block w-2 h-2 rounded-full bg-teal-500 dark:bg-teal-400 shrink-0"></span>
      <span class="drawer-title truncate" id="lbl-drawer-title">Settings</span>
    </div>
    <span class="text-[10.5px] font-semibold px-2 py-0.5 rounded-full bg-slate-100 text-slate-600 border border-slate-200/90 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700 shrink-0" id="lbl-theme-badge">🌙 Night</span>
  </div>

  <!-- Card 1: Greeting Text, Language, Theme & Appearance -->
  <section class="drawer-card" id="sec-appearance">
    <div class="flex items-center justify-between gap-2">
      <span class="sec-label" id="lbl-sec-appearance">Greeting &amp; Appearance</span>
    </div>
    <input class="ui-input" id="text-input" type="text" placeholder="Enter neon greeting text..." />
    <div class="flex items-center justify-between gap-2">
      <span class="typo-meta" id="typo-meta">132 px · base y=360</span>
      <button class="btn shrink-0 !py-1 !px-2 !text-[11px]" id="toggle-text-pos" title="Toggle neon sign baseline vs optical center on upper-third line">On line y=360</button>
    </div>
    <div class="grid grid-cols-2 gap-2 pt-0.5">
      <div>
        <div class="field-label" id="lbl-field-lang">Language</div>
        <select class="ui-select mt-1" id="lang-select" title="Interface language">
          <option value="auto" selected>🌐 Auto (Browser)</option>
          <option value="eng-us">🇺🇸 English (US)</option>
          <option value="ru-ru">🇷🇺 Русский</option>
          <option value="fr-fr">🇫🇷 Français</option>
          <option value="ch-ch">🇨🇳 中文 (简体)</option>
          <option value="es-es">🇪🇸 Español</option>
        </select>
      </div>
      <div>
        <div class="field-label" id="lbl-field-mode">Theme</div>
        <select class="ui-select mt-1" id="mode-select" title="Day, Night, or System browser color scheme">
          <option value="automatic" selected>🖥️ System (Auto)</option>
          <option value="day">☀️ Day</option>
          <option value="night">🌙 Night</option>
        </select>
      </div>
    </div>
    <div class="grid grid-cols-1 gap-2 pt-0.5">
      <div>
        <div class="field-label" id="lbl-field-skin">Bird Palette</div>
        <select class="ui-select mt-1" id="skin-select"></select>
      </div>
      <div>
        <div class="field-label" id="lbl-field-winter-bg">Winter Scenography</div>
        <select class="ui-select mt-1" id="winter-bg-select" title="Act II winter backdrop scenography">
          <option value="nano-side-expanse">Backdrop II: Open Expanse &amp; Side Trunks (Default)</option>
          <option value="side-expanse">Backdrop II: Open Expanse &amp; Side Trunks (Vector)</option>
          <option value="perspective-3rows">Backdrop II: 3-Row Geometric Perspective</option>
          <option value="backdrop2">Backdrop II: Dense 10×6 Grid</option>
        </select>
      </div>
      <div>
        <div class="field-label" id="lbl-field-wipe">Summer → Winter Transition</div>
        <select class="ui-select mt-1" id="wipe-select">
          <option value="cone-smooth">Cone at y=360 (single smooth wave)</option>
          <option value="curtain">Classic sweeping arc curtain</option>
          <option value="cone-dynamic">Cone at y=360 (dynamic angle + ripple)</option>
          <option value="cone-static">Cone at y=360 (static 48° angle + ripple)</option>
        </select>
      </div>
      <div>
        <div class="field-label" id="lbl-field-backing">Neon Glass Backing</div>
        <select class="ui-select mt-1" id="backing-select" title="Glass mounting plate shape behind neon tubes">
          <option value="contour">Backing: Contour-cut glass + lit edge</option>
          <option value="rect">Backing: Rectangular glass + lit edge</option>
          <option value="none">Backing: No glass (suspended tubes)</option>
        </select>
      </div>
      <div>
        <div class="field-label" id="lbl-field-material">Geometric Wing Optics</div>
        <select class="ui-select mt-1" id="material-select" title="Optical material shader (active on geometric backdrops only)">
          <option value="frost-ice">Optics: A) Thick frosted glass / cast ice</option>
          <option value="smoke-mirror">Optics: B) Smoked half-mirror panels + floor</option>
          <option value="thin-glass">Optics: C) Thin float glass</option>
          <option value="flat">Optics: Flat matte translucency</option>
        </select>
      </div>
      <div class="pt-0.5">
        <div class="flex items-center justify-between">
          <span class="field-label !mt-0" id="lbl-bird-scale">Perched Bird Size</span>
          <span class="value-pill" id="bird-scale-val">1.20×</span>
        </div>
        <input type="range" class="ui-range mt-1.5" id="bird-scale-slider" min="1.00" max="1.50" step="0.01" value="1.20" />
      </div>
    </div>
    <div class="flex flex-col gap-1.5 mt-1" id="share-actions-group">
      <button class="btn btn-share-cta w-full" id="btn-share-drawer" title="Copy full greeting card URL with all active parameters">🔗 Share (Copy Full URL)</button>
      <button class="btn w-full inline-flex items-center justify-center gap-1.5" id="btn-share-tg-drawer" title="Send this animated greeting card directly to a Telegram chat">
        <svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="12" cy="12" r="10.8" fill="#229ED9" stroke="#ffffff" stroke-opacity="0.7" stroke-width="0.9"/>
          <path d="M16.9 7.6 5.8 11.9c-.8.3-.8.8-.1 1l2.8.9 6.6-4.1c.3-.2.6-.1.4.1l-5.3 4.8-.2 3c.3 0 .5-.1.7-.3l1.6-1.5 3.3 2.4c.6.3 1 .2 1.2-.6l2.1-9.9c.2-.9-.3-1.3-1-.9Z" fill="#ffffff"/>
        </svg>
        <span id="lbl-share-tg-drawer">Share in Telegram</span>
      </button>
    </div>
    <button class="btn btn-record-cta w-full" id="btn-record-drawer" title="Render and download a high-quality 21 s Full HD 30 FPS MP4 video with sound">🎬 Download Video (.mp4)</button>
    <button class="btn w-full" id="btn-open-browser-drawer" style="display:none" title="Open this card in your system browser if Telegram blocks MP4 downloads">↗ Open in Browser (for MP4)</button>
  </section>

  <!-- Card 2: Audio & Foley Channels -->
  <section class="drawer-card" id="sec-audio">
    <div class="flex items-center justify-between">
      <span class="sec-label" id="lbl-audio-sec">Sound &amp; Foley</span>
      <span class="value-pill" id="audio-vol-val">75%</span>
    </div>
    <div class="btn-row">
      <button class="btn btn-flex active" id="btn-mute-drawer">🔊 Sound On</button>
    </div>
    <input type="range" class="ui-range" id="drawer-volume-slider" min="0" max="1" step="0.01" value="0.75" />
    <div class="check-list">
      <label class="check-item"><input type="checkbox" id="chk-sfx-forest" checked /><span id="lbl-sfx-forest">Night forest soundscape</span></label>
      <label class="check-item"><input type="checkbox" id="chk-sfx-wings" checked /><span id="lbl-sfx-wings">Wingbeats</span></label>
      <label class="check-item"><input type="checkbox" id="chk-sfx-flicker" checked /><span id="lbl-sfx-flicker">Neon starter &amp; blink</span></label>
      <label class="check-item"><input type="checkbox" id="chk-sfx-hum" checked /><span id="lbl-sfx-hum">Gentle steady neon hum</span></label>
    </div>
  </section>

  <!-- Collapsible Developer Tools (collapsed by default) -->
  <details class="dev-tools-accordion" id="dev-tools-details">
    <summary class="dev-tools-summary">
      <span class="flex items-center gap-1.5">
        <svg class="w-3.5 h-3.5 stroke-current stroke-2 fill-none opacity-80" viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
        <span id="lbl-dev-tools">Developer tools</span>
      </span>
      <svg class="dev-tools-chevron" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg>
    </summary>

    <div class="dev-tools-body">
      <label class="check-item">
        <input type="checkbox" id="chk-telemetry" />
        <span id="lbl-chk-telemetry">Show telemetry overlay (D)</span>
      </label>

      <!-- Card 3: Player & Frame Scrubbing -->
      <section class="drawer-card" id="sec-player">
        <span class="sec-label" id="lbl-sec-player">Player &amp; Frame Step</span>
        <div class="status-box">
          <div class="status-row mono" id="st-timecode">#0000 · 00000 ms · t=0.000</div>
          <div class="status-row"><span id="lbl-st-phase">Phase:</span> <strong id="st-phase">1. Foliage Growth</strong></div>
          <div class="status-row"><span id="lbl-st-stage">State:</span> <strong id="st-stage">living leaves</strong></div>
          <div class="status-row"><span id="lbl-st-res">Display:</span> <strong id="st-res">1920×1080 · 1K</strong></div>
        </div>
        <div class="btn-row">
          <button class="btn btn-flex active" id="btn-play">⏸ Pause</button>
          <button class="btn" id="btn-replay" title="Restart">↺</button>
          <button class="btn" id="btn-prev-frame" title="Step back 1 frame ([)">−1f</button>
          <button class="btn" id="btn-next-frame" title="Step forward 1 frame (])">+1f</button>
          <button class="btn" id="btn-speed">1.0×</button>
        </div>
        <input type="range" class="ui-range" id="scrubber" min="0" max="1" step="0.0005" value="0" />
        <select class="ui-select" id="res-select" title="Canvas render resolution (Auto: 1K-2K, 4K+ -> 2K; manual 1K-5K)">
          <option value="auto">Resolution: Auto (1K–2K, 4K+ → 2K)</option>
          <option value="1k">Resolution: 1K · Full HD (1920×1080)</option>
          <option value="2k">Resolution: 2K · QHD (2560×1440)</option>
          <option value="4k">Resolution: 4K · UHD (3840×2160)</option>
          <option value="5k">Resolution: 5K · Studio (5120×2880)</option>
        </select>
      </section>

      <!-- Card 4: Scene Bookmarks -->
      <section class="drawer-card" id="sec-scenes">
        <span class="sec-label" id="lbl-sec-scenes">Scene Bookmarks</span>
        <div class="phase-grid">
          <button class="btn" data-jump="0.120">1. GIMP Foliage Growth (2015 ms)</button>
          <button class="btn" data-jump="0.242">2. Leaf Contour Lock = bird01 (4065 ms)</button>
          <button class="btn" data-jump="0.310">3. Anchored Morph 01→06 (5210 ms)</button>
          <button class="btn" data-jump="0.430">4. Gouache Color Fill (7225 ms)</button>
          <button class="btn" data-jump="0.483">5. Left Takeoff &amp; Leaf Recoil (8115 ms)</button>
          <button class="btn" data-jump="0.690">6. Rightward Flight → Winter (11590 ms)</button>
          <button class="btn" data-jump="0.846">7. Branch Landing — Quiet Pause (14210 ms)</button>
          <button class="btn" data-jump="0.905">8. Neon Ignition: 2 Blinks (15210 ms)</button>
          <button class="btn" data-jump="1.000">9. Finale: Glowing Neon, Snow &amp; Gaze</button>
        </div>
      </section>

      <!-- Card 5: Composition & Botanical X-Ray -->
      <section class="drawer-card" id="sec-comp">
        <span class="sec-label" id="lbl-sec-comp">Composition &amp; X-Ray</span>
        <div class="btn-row">
          <button class="btn btn-flex" id="btn-xray">🔍 Botanical X-Ray (bird01)</button>
        </div>
        <div class="check-list">
          <label class="check-item"><input type="checkbox" id="chk-thirds" /><span id="lbl-chk-thirds">Rule of Thirds (3×3)</span><span class="swatch-dot" style="background:#cbd5e1"></span></label>
          <label class="check-item"><input type="checkbox" id="chk-spiral" /><span id="lbl-chk-spiral">Golden Spiral (↙ → ↘)</span><span class="swatch-dot" style="background:#fbbf24"></span></label>
          <label class="check-item"><input type="checkbox" id="chk-triangles" /><span id="lbl-chk-triangles">Golden Triangles</span><span class="swatch-dot" style="background:#a78bfa"></span></label>
          <label class="check-item"><input type="checkbox" id="chk-safe" /><span id="lbl-chk-safe">Safe Margins</span><span class="swatch-dot" style="background:#38bdf8"></span></label>
          <label class="check-item"><input type="checkbox" id="chk-gray" /><span id="lbl-chk-gray">Grayscale Value Check</span><span class="swatch-dot" style="background:#94a3b8"></span></label>
        </div>
      </section>
    </div>
  </details>

  <!-- Collapsible Help & About Block (collapsed by default) -->
  <details class="dev-tools-accordion" id="help-details">
    <summary class="dev-tools-summary">
      <span class="flex items-center gap-1.5">
        <svg class="w-3.5 h-3.5 stroke-current stroke-2 fill-none opacity-80" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M9.4 9.3a2.7 2.7 0 1 1 3.9 2.4c-.8.4-1.3 1-1.3 1.9v.4"/><circle cx="12" cy="17.2" r="0.6" fill="currentColor"/></svg>
        <span id="lbl-help-title">Help</span>
      </span>
      <svg class="dev-tools-chevron" viewBox="0 0 24 24"><polyline points="6 9 12 15 18 9"/></svg>
    </summary>

    <div class="help-body">
      <div class="help-desc" id="lbl-help-desc">Interactive greeting card: Sign the winter.</div>
      <div class="help-privacy" id="lbl-help-privacy">No servers, no tracking — your card lives only in the link.</div>
      <hr class="help-divider" />
      <div class="help-version-row">
        <span id="lbl-help-version">Version</span>
        <span class="help-version-num" id="val-help-version">__APP_VERSION__</span>
      </div>
      <hr class="help-divider" />
      <a
        class="help-issue-link"
        id="lnk-repo-docs"
        href="https://github.com/tterebko/winter-greeting-card"
        target="_blank"
        rel="noopener noreferrer"
      >
        <span class="inline-flex items-center gap-2 min-w-0">
          <svg class="w-3.5 h-3.5 fill-current shrink-0 opacity-85" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.69-3.87-1.54-3.87-1.54-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.09-.12-.29-.52-1.47.11-3.06 0 0 .97-.31 3.18 1.18a11.08 11.08 0 0 1 5.79 0c2.21-1.49 3.18-1.18 3.18-1.18.63 1.59.23 2.77.11 3.06.74.8 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.26 5.68.41.36.78 1.06.78 2.13 0 1.54-.01 2.78-.01 3.16 0 .31.21.67.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>
          <span id="lbl-help-repo">Project documentation and sources</span>
        </span>
        <svg class="w-3.5 h-3.5 stroke-current stroke-2 fill-none shrink-0 opacity-75" viewBox="0 0 24 24"><path d="M7 17L17 7"/><polyline points="8 7 17 7 17 16"/></svg>
      </a>
      <a
        class="help-issue-link"
        id="lnk-report-issue"
        href="https://github.com/tterebko/winter-greeting-card/issues"
        target="_blank"
        rel="noopener noreferrer"
      >
        <span id="lbl-help-issue">Report an issue</span>
        <svg class="w-3.5 h-3.5 stroke-current stroke-2 fill-none shrink-0 opacity-75" viewBox="0 0 24 24"><path d="M7 17L17 7"/><polyline points="8 7 17 7 17 16"/></svg>
      </a>
    </div>
  </details>
</aside>

<div class="share-toast" id="share-toast" role="status" aria-live="polite">✓ Card link copied to clipboard</div>

<script>
// Cross-browser polyfill for CanvasRenderingContext2D.prototype.roundRect (Safari < 16 / ESR Firefox — Ticket #28)
if (typeof CanvasRenderingContext2D !== "undefined" && typeof CanvasRenderingContext2D.prototype.roundRect !== "function") {
  CanvasRenderingContext2D.prototype.roundRect = function (x, y, w, h, radii) {
    let r = typeof radii === "number" ? radii : (Array.isArray(radii) ? Number(radii[0]) || 0 : 0);
    if (w < 0) { x += w; w = -w; }
    if (h < 0) { y += h; h = -h; }
    r = Math.max(0, Math.min(r, w * 0.5, h * 0.5));
    this.moveTo(x + r, y);
    this.arcTo(x + w, y, x + w, y + h, r);
    this.arcTo(x + w, y + h, x, y + h, r);
    this.arcTo(x, y + h, x, y, r);
    this.arcTo(x, y, x + w, y, r);
    this.closePath();
    return this;
  };
}

// ============================================================================
// 1. BUNDLE & BRANDBOOK PALETTES
// ============================================================================
const BUNDLE = __BUNDLE_JSON__;
const ACT_DURATION_SEC = 14.5; // Preserves exact millisecond speed of phases 1..7 (bird lands at 14.21s)
const DURATION_SEC = 16.8;     // +1.0s quiet winter pause after landing -> 2 realistic neon blinks -> full glow!
const FPS = 60;
const TOTAL_FRAMES = Math.round(DURATION_SEC * FPS); // 1008 frames
const BONE_NAMES = ["legs_back", "wing_right", "tail", "legs", "body", "head", "wing_left"];

const SKINS = [
  { key: "nordic-soul",   label: "Nordic Soul (sapphire + ice + garnet)" },
  { key: "winter-hearth", label: "Winter Hearth (pine + terracotta)" },
  { key: "matisse",       label: "Matisse" },
  { key: "amber-folk",    label: "Warm Ochre & Fir (spruce + amber)" },
  { key: "bright",        label: "Indigo & Coral" },
  { key: "neutral",       label: "Northern Night" },
  { key: "gift-wrap",     label: "Holiday Tartan" }
];

const BRANDBOOK_PALETTES = {
  "winter-hearth": {
    neck: "#1b4d3e",
    map: {
      "#da2c1e": "#c4452b", "#e43f24": "#d65a38", "#f1aa2a": "#e6a444", "#f1c56d": "#f5cf86",
      "#c1993a": "#b57d32", "#ffffdb": "#fff5e4", "#205f69": "#1c4f3b", "#19357f": "#162d59",
      "#2a5f8a": "#2c537a", "#7f655e": "#6b4c48", "#66395f": "#4a304d"
    }
  },
  "nordic-soul": {
    neck: "#1b3a5c",
    map: {
      "#da2c1e": "#b03648", "#e43f24": "#c84b5a", "#f1aa2a": "#dfb068", "#f1c56d": "#f2d8a7",
      "#c1993a": "#9e7b4f", "#ffffdb": "#fff5e4", "#205f69": "#1d4642", "#19357f": "#15284d",
      "#2a5f8a": "#395e85", "#7f655e": "#5e5059", "#66395f": "#3d2d4c"
    }
  },
  "amber-folk": {
    neck: "#1b4a37",
    map: {
      "#da2c1e": "#b54926", "#e43f24": "#cc5e32", "#f1aa2a": "#e59f38", "#f1c56d": "#f6d28b",
      "#c1993a": "#ad792b", "#ffffdb": "#fff5e4", "#205f69": "#194a36", "#19357f": "#123329",
      "#2a5f8a": "#295e4a", "#7f655e": "#6e523f", "#66395f": "#4d352e"
    }
  }
};

// ============================================================================
// 2. PURE TIMELINE & CHOREOGRAPHY ENGINE
// ============================================================================
function clamp01(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
function smoothstep(a, b, x) {
  const t = clamp01((x - a) / (b - a));
  return t * t * (3 - 2 * t);
}
function easeOutCubic(x) { const t = clamp01(x); return 1 - Math.pow(1 - t, 3); }
function easeInOutSine(x) { const t = clamp01(x); return -(Math.cos(Math.PI * t) - 1) / 2; }
function lerp(a, b, t) { return a + (b - a) * t; }

function darkenHex(col, factor) {
  if (!col || !col.startsWith("#") || col.length !== 7) return col;
  const r = Math.round(parseInt(col.slice(1, 3), 16) * factor);
  const g = Math.round(parseInt(col.slice(3, 5), 16) * factor);
  const b = Math.round(parseInt(col.slice(5, 7), 16) * factor);
  return `rgb(${r},${g},${b})`;
}

function computePerchedGaze(wallSec) {
  const tr = getUiDict();
  const cycle = ((wallSec % 7.6) + 7.6) % 7.6;
  const beats = [
    { t0: 0.0, move: 0.42, n0:  2, n1:  1, v0: 0.35, v1: 0.90, label: tr.gazeForward },
    { t0: 2.3, move: 0.38, n0:  1, n1: 12, v0: 0.90, v1: 0.15, label: tr.gazeDown },
    { t0: 4.5, move: 0.40, n0: 12, n1:  0, v0: 0.15, v1: 0.85, label: tr.gazeForward },
    { t0: 6.4, move: 0.35, n0:  0, n1:  2, v0: 0.85, v1: 0.35, label: tr.gazeScene }
  ];
  let active = beats[0];
  for (const b of beats) if (cycle >= b.t0) active = b;
  const u = smoothstep(active.t0, active.t0 + active.move, cycle);
  const breath = Math.sin(wallSec * 2.1) * 0.5;
  return {
    nodDeg: lerp(active.n0, active.n1, u) + breath,
    viewerTurn: lerp(active.v0, active.v1, u),
    label: active.label
  };
}

// Physical two-phase gas-discharge neon ignition curve (starts 1.00s after bird lands at 14.21s -> 15.21s):
//   Phase 1 — Cold-gas stroboscopic breakdown (dt = 0.000 .. 0.375s):
//     Two sharp 120% overexposed strikes with wide optical bloom/halation and hard step cuts to 0% between strikes.
//   Phase 2 — Arc stabilization & thermal warm-up "Uuuuu" (dt = 0.375 .. 1.375s, exact 1.00s):
//     Arc catches at 70% brightness and warms smoothly from 70% to 100% over 1.00s with subtle 55 Hz ballast micro-shimmer.
function computeNeonIgnition(sec) {
  const tr = getUiDict();
  const IGNITE_START = 15.21; // Bird completes landing at 0.98 * 14.5 = 14.21s; +1.00s pause = 15.21s!
  const dt = sec - IGNITE_START;
  if (dt <= 0.0) return { core: 0.0, halo: 0.0, bloom: 0.0, stage: "off" };

  // Blink 1 (0.000 .. 0.080s): sharp cold-gas strike surging to 120% overexposure + wide bloom/halation
  if (dt < 0.080) {
    const strike = clamp01(dt / 0.008);
    // Subtle high-voltage cold-gas chatter at peak (112% -> 120%) before hard cutoff to 0%
    const jitter = dt > 0.032 && dt < 0.046 ? 0.88 : 1.0;
    return {
      core: 1.0 * strike * jitter,
      halo: 1.0 * strike * jitter,
      bloom: 0.96 * strike * jitter,
      stage: tr.neonBlink1
    };
  }
  // Hard step cut to 0% (0.080 .. 0.195s — complete dead-zero blackout between strikes!)
  if (dt < 0.195) {
    return { core: 0.0, halo: 0.0, bloom: 0.0, stage: tr.neonGap1 };
  }
  // Blink 2 (0.195 .. 0.285s): fierce 120%+ stroboscopic breakdown flash + full halation bloom
  if (dt < 0.285) {
    const strike = clamp01((dt - 0.195) / 0.008);
    return {
      core: 1.0 * strike,
      halo: 1.0 * strike,
      bloom: 1.08 * strike,
      stage: tr.neonBlink2
    };
  }
  // Hard step cut to 0% (0.285 .. 0.375s — brief dead-zero drop right before arc establishes!)
  if (dt < 0.375) {
    return { core: 0.0, halo: 0.0, bloom: 0.0, stage: tr.neonGap2 };
  }
  // Phase 2 — Thermal warm-up "Uuuuu" (0.375 .. 1.375s, exact 1.000s ramp from 70% perceived brightness -> 100%)
  // In sRGB gamma (~2.2), 70% perceived luminance maps to ~0.46-0.60 alpha so the 1-second warm-up swell is clearly visible!
  if (dt < 1.375) {
    const u = clamp01((dt - 0.375) / 1.000);
    const thermalCurve = 0.65 * u + 0.35 * easeInOutSine(u);
    // Barely perceptible high-frequency transformer micro-tremor in the first ~0.5s of stabilization
    const tremor = (1.0 - smoothstep(0.0, 0.52, u)) * Math.sin(sec * 345.0) * 0.025;
    const core = clamp01(lerp(0.60, 1.00, thermalCurve) + tremor);
    const halo = clamp01(lerp(0.45, 1.00, thermalCurve) + tremor * 0.85);
    return { core, halo, bloom: 0.0, stage: tr.neonCatch };
  }
  return { core: 1.0, halo: 1.0, bloom: 0.0, stage: tr.neonSteady };
}

function computeSceneState(rawT, wallSec) {
  const tr = getUiDict();
  const sec = rawT * DURATION_SEC;
  // Map timeline into the 14.5s choreography domain so phases 1..7 keep their exact millisecond timing!
  const t = Math.min(1.0, sec / ACT_DURATION_SEC);
  const neon = computeNeonIgnition(sec);

  // Variant 2: Direct bird06 awakening from 5 natural rooted leaves (no bird01..05 wireframe morph):
  //   Beat 1 (0.292..0.314): Delayed pareidolia dewdrop-eye spark right at the threshold of awakening
  //   Beat 2 (0.298..0.388): ~1.0s radial eye-outward reveal of final bird06 white contours
  //   Beat 3 (0.338..0.470): Overlapping head/chest-outward gouache bloom + pre-takeoff unfurl
  const EYE_START = 0.292;
  const REVEAL_START = 0.298, REVEAL_END = 0.388;
  const pareidoliaEye = smoothstep(EYE_START, 0.314, t) * (1.0 - smoothstep(0.365, 0.435, t));
  const pareidoliaSpark = Math.sin(clamp01((t - 0.294) / 0.044) * Math.PI);
  const rawReveal = clamp01((t - REVEAL_START) / (REVEAL_END - REVEAL_START));
  const outlineReveal = 0.50 * rawReveal + 0.50 * smoothstep(0.0, 1.0, rawReveal);

  // Skip bird01..bird05 intermediate wireframes completely: bind directly to final bird06!
  const mitoIdx = t >= REVEAL_START ? 4 : -1;
  const mitoU = t >= REVEAL_START ? 1.0 : 0.0;

  let phaseName = tr.ph1;
  let stageLabel = tr.stgLeaves;
  if (t >= EYE_START && t < REVEAL_START) {
    phaseName = tr.ph2;
    stageLabel = tr.stgBird01;
  } else if (t >= REVEAL_START && t < REVEAL_END) {
    phaseName = tr.ph3;
    stageLabel = `${tr.stgMorphPrefix} ${Math.round(outlineReveal * 100)}%`;
  } else if (t >= REVEAL_END && t < 0.54) {
    phaseName = tr.ph4;
    stageLabel = tr.stgColor;
  } else if (t >= 0.54 && t < 0.72) {
    phaseName = tr.ph5;
    stageLabel = tr.stgFlyLeft;
  } else if (t >= 0.72 && t < 0.852) {
    phaseName = tr.ph6;
    stageLabel = tr.stgFlyRight;
  } else if (t >= 0.852 && t < 0.996) {
    phaseName = tr.ph7Land;
    stageLabel = tr.stgFoldWings;
  } else if (sec < 15.21) {
    const gz = computePerchedGaze(wallSec);
    phaseName = tr.ph7Quiet;
    stageLabel = gz.label;
  } else if (neon.halo < 0.999) {
    phaseName = tr.ph8;
    stageLabel = neon.stage;
  } else {
    const gz = computePerchedGaze(wallSec);
    phaseName = tr.ph9;
    stageLabel = gz.label;
  }

  const growth = easeOutCubic(t / 0.265);
  // Continuous living breeze across all foliage right until winter curtain & snow settle (t = 0.73..0.85)!
  const bushWindEnv = 1 - smoothstep(0.73, 0.85, t);
  // Differential flutter between the 5 natural hero leaves locks right before the eye-spark awakening, while shared stem-cluster breeze keeps swaying!
  const heroDiffWindEnv = (1 - smoothstep(0.21, 0.285, t)) + smoothstep(0.545, 0.60, t) * bushWindEnv;
  const birdCarrierWeight = 1 - smoothstep(0.54, 0.575, t);
  const leafDim = smoothstep(0.290, 0.355, t) * (1 - smoothstep(0.56, 0.68, t));
  // Keep Botanical X-Ray rims intact while skipping the old bird01 wireframe rim glow in normal playback
  const heroRimGlow = 0.0;

  const veinShow = smoothstep(0.296, 0.310, t);
  const colorFill = smoothstep(0.338, 0.470, t);
  // Keep crisp snow-white illustrative linework on the colored bird (matching hosta1's white leaf outlines!)
  const targetVeinOp = 0.82;
  const veinFadeOut = lerp(1.0, targetVeinOp, smoothstep(0.41, 0.50, t));

  // Gentle pre-takeoff wing/head unfurl once bird06 plumage has bloomed, returning cleanly to 0 at t=0.54 takeoff
  const unfurlProgress = clamp01((t - 0.425) / (0.540 - 0.425));
  const unfurlPulse = Math.sin(unfurlProgress * Math.PI);

  let leafRecoilDeg = 0, leafRecoilY = 0;
  if (t > 0.54 && t < 0.66) {
    const dt = (t - 0.54) * 18.0;
    const env = Math.exp(-3.2 * dt);
    if (env > 0.004) {
      const sp = env * Math.sin(11.5 * dt);
      leafRecoilDeg = -sp * 10.5;
      leafRecoilY = Math.max(0, sp * 25.0);
    }
  }

  const winterSinkY = smoothstep(0.77, 0.91, t) * 58.0;
  const heroWinterFold = smoothstep(0.76, 0.90, t);
  const snowCapOpacity = smoothstep(0.79, 0.92, t);
  const plantSnowOpacity = smoothstep(0.77, 0.93, t);

  const [spawnX, spawnY] = BUNDLE.spawn;
  let bx = spawnX, by = spawnY;
  let dirScaleX = -1.0;
  let uniScale = 1.0;
  let bodyRot = 0.0;

  let wingLeftFlapDeg = -unfurlPulse * 5.2;
  let wingRightFlapDeg = unfurlPulse * 4.4;
  let wingFold = 0.0;
  let tailDeg = unfurlPulse * 2.6;
  let legsDeg = 0;
  let headDeg = -unfurlPulse * 3.4;
  let viewerTurn = 0.0;
  let perchMorph = 0.0;
  let wingLiftDeg = 0.0;
  let dorsalUnfold = 1.0;
  let perchedOpenWings = false;

  // 3D depth scale milestones:
  //   Size 1 = 1.00 in foreground Plane-2 bushes -> recedes to Size 2 = 0.52 in far Plane-4 winter sweep ->
  //   approaches smoothly from mid-screen (t=0.79) into Size 3 = perchScale on the closer Plane-3 right tree!
  //   Note: S_B7 = 0.46 matches bird07's local height 1:1 to bird06 (275 units), so 0.68 * mult gives the exact
  //   same on-screen perched size while locking talons at (1374.9, 690.3) across 1.00x..1.50x!
  const FAR_FLIGHT_SCALE = 0.44;
  const perchScale = 0.68 * finalBirdScaleMult;
  const perchX = 1374.90 - 5.0 * perchScale;
  const perchY = 690.30 - 135.3 * perchScale;
  const approachX = 1480.0 + 18.0 * (finalBirdScaleMult - 1.0);
  const approachY = 330.0 - 15.0 * (finalBirdScaleMult - 1.0);

  // Shared C1-continuous cubic Bezier control points for High Soaring Takeoff -> Broad Left Loop -> Rightward Sweep:
  //   1) Bird lifts steeply up out of the foreground foliage at full 1.00 scale so it never shrinks next to the bushes
  //   2) Once cleanly in the open upper sky, it recedes smoothly into depth across the high arch and wide left loop
  //   3) Exits level into the rightward winter sweep right along the neon sign altitude (y ~ 302)
  const evalCubicPt = (p0, p1, p2, p3, s) => {
    const m = 1.0 - s;
    const m2 = m * m, s2 = s * s;
    return [
      m2 * m * p0[0] + 3 * m2 * s * p1[0] + 3 * m * s2 * p2[0] + s2 * s * p3[0],
      m2 * m * p0[1] + 3 * m2 * s * p1[1] + 3 * m * s2 * p2[1] + s2 * s * p3[1]
    ];
  };
  const T_TAKEOFF_END = 0.675;
  const T_TURN_END = 0.735;
  const T_SWEEP_END = 0.852;
  const T_LAND_END = 0.980;
  const T_FOLD_START = 0.978;
  const T_FOLD_FLIP = 0.988;
  const T_FOLD_END = 0.996;
  const P_T0 = [spawnX, spawnY];
  const P_T1 = [775.0, 470.0];
  const P_T2 = [490.0, 98.0];
  const P_T3 = [175.0, 118.0];
  // Exact C1 velocity match across t=0.675: (T_TURN_END - T_TAKEOFF_END)/(T_TAKEOFF_END - 0.54) = 0.060/0.135
  const turnTanRatio = (T_TURN_END - T_TAKEOFF_END) / (T_TAKEOFF_END - 0.54);
  const P_U0 = P_T3;
  const P_U1 = [P_T3[0] + turnTanRatio * (P_T3[0] - P_T2[0]), P_T3[1] + turnTanRatio * (P_T3[1] - P_T2[1])];
  const P_U2 = [18.0, 304.0];
  const P_U3 = [210.0, 302.0];
  // Exact C1 velocity match across t=0.735: (T_SWEEP_END - T_TURN_END)/(T_TURN_END - T_TAKEOFF_END) = 0.117/0.060
  const sweepTanRatio = (T_SWEEP_END - T_TURN_END) / (T_TURN_END - T_TAKEOFF_END);
  const P_S0 = P_U3;
  const P_S1 = [P_U3[0] + sweepTanRatio * (P_U3[0] - P_U2[0]), P_U3[1] + sweepTanRatio * (P_U3[1] - P_U2[1])];
  const P_S2 = [1100.0, 302.0];
  const P_S3 = [approachX, approachY];
  const applyTouchdownWingFold = (tNow) => {
    const foldS = easeInOutSine(clamp01((tNow - T_FOLD_START) / (T_FOLD_END - T_FOLD_START)));
    wingLiftDeg = 90.0 * (1.0 - foldS);
    wingRightFlapDeg = 20.0 * (1.0 - foldS);
    if (tNow < T_FOLD_FLIP) {
      perchedOpenWings = true;
      const p1 = clamp01((tNow - T_FOLD_START) / (T_FOLD_FLIP - T_FOLD_START));
      wingFold = 1.0 - Math.cos(p1 * Math.PI * 0.5);
      dorsalUnfold = 0.0;
    } else {
      perchedOpenWings = false;
      wingFold = 1.0;
      const p2 = clamp01((tNow - T_FOLD_FLIP) / (T_FOLD_END - T_FOLD_FLIP));
      dorsalUnfold = Math.sin(p2 * Math.PI * 0.5);
    }
  };

  if (t >= 0.54 && t < T_TAKEOFF_END) {
    const u = (t - 0.54) / (T_TAKEOFF_END - 0.54);
    [bx, by] = evalCubicPt(P_T0, P_T1, P_T2, P_T3, u);
    dirScaleX = -1.0;
    // Stay full 1.00 scale while climbing clear above the bushes (t < 0.575), then recede smoothly in open sky through the turn
    uniScale = lerp(1.0, FAR_FLIGHT_SCALE, smoothstep(0.575, 0.740, t));
    // Proud upward climb nose-up (+14 deg) leveling smoothly toward the top-left arch crest (+2 deg)
    bodyRot = lerp(14.0, 2.0, smoothstep(0.18, 1.0, u)) * Math.sin(clamp01(u / 0.14) * Math.PI * 0.5);

    const flap = Math.sin(u * Math.PI * 2 * 2.6);
    wingLeftFlapDeg = flap * 34;
    wingRightFlapDeg = -flap * 28;
    tailDeg = -flap * 9;
    legsDeg = -20 * smoothstep(0, 0.35, u);
  } else if (t >= T_TAKEOFF_END && t < T_TURN_END) {
    const u = (t - T_TAKEOFF_END) / (T_TURN_END - T_TAKEOFF_END);
    [bx, by] = evalCubicPt(P_U0, P_U1, P_U2, P_U3, u);
    // Flip silhouette right at the geometric left apex of the descending loop (u ~ 0.49)
    const turnPhase = u < 0.49 ? (0.5 * u / 0.49) : (0.5 + 0.5 * (u - 0.49) / 0.51);
    const rawCos = -Math.cos(turnPhase * Math.PI);
    dirScaleX = Math.abs(rawCos) < 0.18 ? (rawCos < 0 ? -0.18 : 0.18) : rawCos;
    // Continue receding smoothly through the left banking loop into FAR_FLIGHT_SCALE
    uniScale = lerp(1.0, FAR_FLIGHT_SCALE, smoothstep(0.575, 0.740, t));
    // Smooth continuous banking tilt across the left loop (+2 deg -> 0 deg level without any flip jump)
    bodyRot = lerp(2.0, 0.0, easeInOutSine(u));

    const flap = Math.cos(u * Math.PI * 2 * 1.2);
    wingLeftFlapDeg = flap * 26;
    wingRightFlapDeg = -flap * 22;
    tailDeg = -flap * 7;
    legsDeg = -20;
  } else if (t >= T_TURN_END && t < T_SWEEP_END) {
    const u = (t - T_TURN_END) / (T_SWEEP_END - T_TURN_END);
    [bx, by] = evalCubicPt(P_S0, P_S1, P_S2, P_S3, u);
    dirScaleX = 1.0;
    // Finish receding into FAR_FLIGHT_SCALE right at sweep entry, then glide forward toward perchScale from mid-screen (t=0.79)
    const farFinish = lerp(1.0, FAR_FLIGHT_SCALE, smoothstep(0.575, 0.740, t));
    uniScale = t < 0.790 ? farFinish : lerp(FAR_FLIGHT_SCALE, perchScale, smoothstep(0.790, 0.970, t));
    // Level glide across the neon sign entering the clockwise right landing loop horizontally (0 deg -> +3 deg)
    bodyRot = Math.sin(u * Math.PI) * 3.0;

    const flap = Math.sin(u * Math.PI * 2 * 2.8);
    wingLeftFlapDeg = flap * 33;
    wingRightFlapDeg = -flap * 27;
    tailDeg = -flap * 8;
    legsDeg = -20;
  } else if (t >= T_SWEEP_END && t < T_LAND_END) {
    // Variant C — Extended cinematic swoop + hover-deceleration + crisp braking double-beat on branch:
    //   1) Traces the eye-locked C1-smooth clockwise loop (E_A + E_B) so bird06 -> bird07 handoff at u=U_SWAP
    //      preserves exact 0.0 px head/eye continuity and exact C1 entry velocity.
    //   2) Diving belly (u=0.34..0.62): sleek forward pitch (-18 deg) with half-tucked wings (fold=0.25, lift=42 deg)
    //      building speed behind the branch before the dramatic upward flare.
    //   3) Upward flare (u=0.62..0.92): pronounced easeOutCubic slow-in deceleration + subtle vertical float-pause
    //      above the snowy perch paired with two quick air-brake wing pulses (42 -> 95 -> 64 -> 92 deg, pitch -> +8 deg).
    //   4) Touchdown fold (t=0.978..0.996): snappy 0.26s wing fold onto the back, leaving 0.76s hush before ignition.
    const u = (t - T_SWEEP_END) / (T_LAND_END - T_SWEEP_END);
    const U_SWAP = 0.34;
    const U_FLARE = 0.62;
    const U_HOVER = 0.92;
    const EYE6_X = 120.7, EYE6_Y = -40.8;
    const EYE7_X = 42.1,  EYE7_Y = -118.2;

    const scAtSweepEnd = lerp(FAR_FLIGHT_SCALE, perchScale, smoothstep(0.790, 0.970, T_SWEEP_END));
    const eyeStart = [approachX + EYE6_X * scAtSweepEnd, approachY + EYE6_Y * scAtSweepEnd];
    const eyeEnd   = [perchX - EYE7_X * perchScale, perchY + EYE7_Y * perchScale];

    const E_A0 = eyeStart;
    const E_A1 = [eyeStart[0] + 165.0, eyeStart[1] + 6.0];
    const E_A2 = [1795.0, eyeStart[1] + 56.0];
    const E_A3 = [1776.0, 444.0];
    const rBA = (1.0 - U_SWAP) / U_SWAP;
    const E_B0 = E_A3;
    const E_B1 = [E_A3[0] + rBA * (E_A3[0] - E_A2[0]), E_A3[1] + rBA * (E_A3[1] - E_A2[1])];
    const E_B2 = [eyeEnd[0] + 150.0, eyeEnd[1] + 62.0];
    const E_B3 = eyeEnd;

    let eyeX, eyeY;
    if (u < U_SWAP) {
      [eyeX, eyeY] = evalCubicPt(E_A0, E_A1, E_A2, E_A3, u / U_SWAP);
    } else {
      const segU = (u - U_SWAP) / (1.0 - U_SWAP);
      const SEG_FLARE = (U_FLARE - U_SWAP) / (1.0 - U_SWAP);
      const S_FLARE = 0.60;
      const FLARE_LIN = 0.10;
      const V_FLARE = ((1.0 - S_FLARE) / (1.0 - SEG_FLARE)) * (3.0 * (1.0 - FLARE_LIN) + FLARE_LIN);
      let sB;
      if (segU <= SEG_FLARE) {
        // C1 Hermite from unit entry slope into fast diving belly behind the branch
        const s = segU / SEG_FLARE;
        const s2 = s * s, s3 = s2 * s;
        sB = (s3 - 2 * s2 + s) * SEG_FLARE + (-2 * s3 + 3 * s2) * S_FLARE + (s3 - s2) * (V_FLARE * SEG_FLARE);
      } else {
        // Pronounced easeOutCubic slow-in deceleration during the upward swoop onto the perch
        const w = (segU - SEG_FLARE) / (1.0 - SEG_FLARE);
        sB = S_FLARE + (1.0 - S_FLARE) * ((1.0 - FLARE_LIN) * easeOutCubic(w) + FLARE_LIN * w);
      }
      [eyeX, eyeY] = evalCubicPt(E_B0, E_B1, E_B2, E_B3, sB);
      // Subtle vertical float-pause right above the snowy branch before talons settle gently onto the snow
      if (u > 0.65 && u < 1.0) {
        const hu = (u - 0.65) / 0.35;
        const hoverBell = (Math.pow(hu, 4.5) * Math.pow(1.0 - hu, 1.8)) / 0.022943;
        eyeY -= 14.5 * hoverBell;
      }
    }

    // Align horizontal silhouette turn cleanly through edge-on right at u=U_SWAP (outermost right apex of the loop)
    const turnPhase = u < U_SWAP
      ? (0.5 * u / U_SWAP)
      : (0.5 + 0.5 * clamp01((u - U_SWAP) / 0.24));
    const rawCos = Math.cos(turnPhase * Math.PI);
    dirScaleX = u >= (U_SWAP + 0.24) ? -1.0 : (Math.abs(rawCos) < 0.16 ? (rawCos > 0 ? 0.16 : -0.16) : rawCos);

    // Smooth depth approach across the wider rightward loop, locking at perchScale right before touchdown
    uniScale = lerp(FAR_FLIGHT_SCALE, perchScale, smoothstep(0.790, 0.970, t));

    if (u < U_SWAP) {
      // Segment A (facing right -> edge-on at right apex): pure solid bird06 curving smoothly clockwise down behind tree twigs
      perchMorph = 0.0;
      perchedOpenWings = false;
      const flutter = Math.sin(u * Math.PI * 2 * 1.6);
      wingLeftFlapDeg = flutter * 24;
      wingRightFlapDeg = -flutter * 20;
      wingFold = 0.0;
      bodyRot = lerp(0.0, 10.0, easeInOutSine(u / U_SWAP));
      legsDeg = -18;
      tailDeg = -flutter * 6;
      headDeg = 3;
      viewerTurn = 0.0;
    } else {
      // Segment B (sleek tucked dive behind branch -> braking double-beat flare & hover-settle onto perch): solid bird07
      perchMorph = 1.0;

      if (t < T_FOLD_START) {
        perchedOpenWings = true;
        dorsalUnfold = 0.0;
        // Half-tucked wings during fast diving belly (u=0.34..0.62), opening wide as upward braking flare begins
        wingFold = 0.25 * (1.0 - smoothstep(0.58, 0.68, u));
        if (u <= U_FLARE) {
          wingLiftDeg = 42.0;
        } else if (u < U_HOVER) {
          // Two quick, responsive air-brake wing pulses (42 -> 95 -> 64 -> 92 deg) visibly killing forward speed
          const fU = (u - U_FLARE) / (U_HOVER - U_FLARE);
          if (fU < 0.34) {
            wingLiftDeg = lerp(42.0, 95.0, easeInOutSine(fU / 0.34));
          } else if (fU < 0.64) {
            wingLiftDeg = lerp(95.0, 64.0, easeInOutSine((fU - 0.34) / 0.30));
          } else {
            wingLiftDeg = lerp(64.0, 92.0, easeInOutSine((fU - 0.64) / 0.36));
          }
        } else {
          // Poised hover-brake right above the snowy perch until talons make contact at T_FOLD_START
          const uFoldStart = (T_FOLD_START - T_SWEEP_END) / (T_LAND_END - T_SWEEP_END);
          const settleU = clamp01((u - U_HOVER) / Math.max(0.001, uFoldStart - U_HOVER));
          wingLiftDeg = lerp(92.0, 90.0, smoothstep(0.0, 1.0, settleU));
        }
        wingRightFlapDeg = lerp(-14.0, 20.0, clamp01((wingLiftDeg - 42.0) / 48.0));
      } else {
        applyTouchdownWingFold(t);
      }

      // Sleek forward dive pitch (-18 deg) -> proud upright air-brake flare (+8 deg) -> level 0 deg at touchdown
      const diveToFlare = smoothstep(0.58, 0.84, u);
      const flareToPerch = smoothstep(0.88, 1.00, u);
      bodyRot = lerp(lerp(-18.0, 8.0, diveToFlare), 0.0, flareToPerch);
      // Talons stay tucked in the fast dive, then reach eagerly forward during the hover flare to grip the snowy bough
      legsDeg = lerp(-20.0, 0.0, smoothstep(0.56, 0.96, u)) + 9.0 * Math.sin(clamp01((u - 0.66) / 0.34) * Math.PI);
      tailDeg = lerp(-10.0, 0.0, smoothstep(0.58, 0.98, u)) + 6.0 * Math.sin(clamp01((u - 0.62) / 0.38) * Math.PI);
      headDeg = lerp(-4.0, 2.0, smoothstep(0.56, 0.96, u));
      viewerTurn = smoothstep(0.84, 1.0, u) * 0.25;
    }

    // Exact inverse rotation from world (eyeX, eyeY) to local rig origin (bx, by) -> 0.0 px jump across bird06/bird07 swap!
    const lx = perchMorph < 0.5 ? EYE6_X : EYE7_X;
    const ly = perchMorph < 0.5 ? EYE6_Y : EYE7_Y;
    const rad = bodyRot * (Math.PI / 180);
    const cosR = Math.cos(rad), sinR = Math.sin(rad);
    bx = eyeX - (cosR * dirScaleX * lx - sinR * ly) * uniScale;
    by = eyeY - (sinR * dirScaleX * lx + cosR * ly) * uniScale;
  } else if (t >= T_LAND_END) {
    // Seated right inside the Golden Spiral inner curl & lower-right third, feet locked to branch across 1.00x..1.50x!
    bx = perchX;
    by = perchY;
    dirScaleX = -1.0;
    uniScale = perchScale;
    perchMorph = 1.0;
    legsDeg = 0.0;
    bodyRot = 0.0;
    wingLeftFlapDeg = 0.0;

    // Complete the crisp 0.26s wing fold onto the back right on the snowy perch (t=0.978..0.996)
    const gz = computePerchedGaze(wallSec);
    if (t < T_FOLD_END) {
      applyTouchdownWingFold(t);
      const foldP = clamp01((t - T_LAND_END) / (T_FOLD_END - T_LAND_END));
      headDeg = lerp(2.0, gz.nodDeg, foldP);
      viewerTurn = lerp(0.25, gz.viewerTurn, foldP);
      tailDeg = Math.sin(wallSec * 1.3) * 1.4 * foldP;
    } else {
      perchedOpenWings = false;
      wingFold = 1.0;
      dorsalUnfold = 1.0;
      headDeg = gz.nodDeg;
      viewerTurn = gz.viewerTurn;
      tailDeg = Math.sin(wallSec * 1.3) * 1.4;
      // Use real elapsed seconds since fold completion so settle bounce decays cleanly to exact 0.0 deg!
      const settleSec = Math.max(0.0, wallSec - T_FOLD_END * ACT_DURATION_SEC);
      wingLiftDeg = settleSec < 0.35 ? Math.max(0.0, Math.exp(-14.0 * settleSec) * Math.sin(24.0 * settleSec) * 1.0) : 0.0;
    }
  }

  // Winter transition progress wu in [0..1]: starts AFTER bird begins flying right (t=0.732, bird already at x~160)
  // and rapidly accelerates ahead to overtake the bird around screen center (t~0.79)!
  const wipeU = t >= 0.732 ? smoothstep(0.732, 0.882, t) : 0.0;

  return {
    actT: t,
    phaseName, stageLabel, growth, bushWindEnv, heroDiffWindEnv, birdCarrierWeight,
    leafDim, heroRimGlow,
    pareidoliaEye, pareidoliaSpark, outlineReveal,
    mitoIdx, mitoU, veinShow, colorFill, veinFadeOut,
    leafRecoilDeg, leafRecoilY, winterSinkY, heroWinterFold, snowCapOpacity, plantSnowOpacity,
    bx, by, dirScaleX, uniScale, bodyRot, perchMorph, wingLiftDeg, dorsalUnfold, perchedOpenWings,
    wingLeftFlapDeg, wingRightFlapDeg, wingFold, tailDeg, legsDeg, headDeg, viewerTurn,
    wipeU, neonCore: neon.core, neonHalo: neon.halo, neonBloom: neon.bloom
  };
}

// ============================================================================
// 3. PRE-BAKED OFFSCREEN CANVASES & PLATFORM-OPTIMIZED 2D PIPELINE
//    - On Linux Desktop (Wayland + NVIDIA): use { willReadFrequently: true } to stay on deterministic
//      SIMD CPU-Skia and avoid Chromium Accelerated-2D-Canvas XRGB8888 DMA-BUF tile glitches.
//    - On Android phones/tablets (including >10" tablets spoofing "X11; Linux x86_64" in Desktop-site mode),
//      iPhone/iPad, macOS, and Windows: omit willReadFrequently so native GPU Canvas 2D (Metal/Vulkan/GLES/D2D)
//      accelerates all sprite & additive neon-bloom blits at full framerate!
// ============================================================================
function detectMobileGpuArchitecture() {
  try {
    const probe = document.createElement("canvas");
    probe.width = 1;
    probe.height = 1;
    const gl = probe.getContext("webgl") || probe.getContext("experimental-webgl");
    if (!gl) return false;
    const ext = gl.getExtension("WEBGL_debug_renderer_info");
    const renderer = String(ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : (gl.getParameter(gl.RENDERER) || ""));
    const lose = gl.getExtension("WEBGL_lose_context");
    if (lose) lose.loseContext();
    return /Adreno|Mali|Immortalis|PowerVR|Maleoon|Xclipse|Tegra|Apple GPU/i.test(renderer);
  } catch (_) {
    return false;
  }
}
const HAS_MOBILE_SOC_GPU = detectMobileGpuArchitecture();

function detectMobileOrTabletBrowser() {
  if (HAS_MOBILE_SOC_GPU) return true;
  if (navigator.userAgentData && typeof navigator.userAgentData.mobile === "boolean" && navigator.userAgentData.mobile) {
    return true;
  }
  if (navigator.userAgentData && /Android|iOS|iPadOS/i.test(navigator.userAgentData.platform || "")) {
    return true;
  }
  const ua = navigator.userAgent || "";
  const coarsePointer = typeof window.matchMedia === "function" && window.matchMedia("(pointer: coarse)").matches;
  const finePointer = typeof window.matchMedia === "function" && window.matchMedia("(any-pointer: fine)").matches;
  if (/iPhone|iPad|iPod|webOS|BlackBerry|IEMobile|Opera Mini|Mobile/i.test(ua)) {
    return true;
  }
  // Android phones & tablets (excluding non-touch 4K Android TVs)
  if (/Android/i.test(ua) && ((navigator.maxTouchPoints || 0) > 0 || coarsePointer)) {
    return true;
  }
  // Android tablets (>10") & iPadOS 13+ in "Desktop site" mode spoof "X11; Linux x86_64" or "Macintosh"
  // while having multi-touch coarse-only input without a fine mouse pointer
  if (coarsePointer && !finePointer && (navigator.maxTouchPoints || 0) > 1) {
    return true;
  }
  return false;
}

function shouldUseLinuxDesktopCpuCanvas() {
  if (detectMobileOrTabletBrowser()) return false;
  const uaPlat = (navigator.userAgentData && navigator.userAgentData.platform) ? navigator.userAgentData.platform : "";
  if (uaPlat) {
    return /^Linux$/i.test(uaPlat);
  }
  const ua = navigator.userAgent || "";
  if (/Windows|Macintosh|Mac OS X|CrOS|Android|iPhone|iPad|iPod/i.test(ua)) {
    return false;
  }
  return /Linux|X11/i.test(ua);
}

const USE_CPU_CANVAS_2D = shouldUseLinuxDesktopCpuCanvas();
const CTX_2D_OPTS = USE_CPU_CANVAS_2D ? { willReadFrequently: true } : undefined;

const canvas = document.getElementById("scene-canvas");
const ctx = CTX_2D_OPTS ? canvas.getContext("2d", CTX_2D_OPTS) : canvas.getContext("2d");

function makeOffscreen(w, h) {
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  return c;
}
function get2d(c) {
  return CTX_2D_OPTS ? c.getContext("2d", CTX_2D_OPTS) : c.getContext("2d");
}

const NIGHT_BG_CANVAS = (function bakeNightBackdrop() {
  const c = makeOffscreen(1920, 1080);
  const g = get2d(c);
  g.fillStyle = "#06101f";
  g.fillRect(0, 0, 1920, 1080);
  g.globalAlpha = 0.96;
  g.fillStyle = "#1f4f37";
  g.strokeStyle = "#1f4f37";
  const rings = [
    { cx: 295, cy: 295, rs: [[230, 142], [90, 0]] },
    { cx: 1185, cy: 295, rs: [[230, 142], [92, 0]] },
    { cx: 1645, cy: 295, rs: [[230, 152], [116, 58]] },
    { cx: 745, cy: 795, rs: [[225, 145], [112, 54]] },
    { cx: 1185, cy: 785, rs: [[235, 148], [94, 0]] }
  ];
  for (const r of rings) {
    for (const [rOut, rIn] of r.rs) {
      g.beginPath();
      if (rIn === 0) { g.arc(r.cx, r.cy, rOut, 0, Math.PI * 2); g.fill(); }
      else { g.arc(r.cx, r.cy, (rOut + rIn) * 0.5, 0, Math.PI * 2); g.lineWidth = rOut - rIn; g.stroke(); }
    }
  }
  const bars = [
    "M 520 55 H 695 V 275 H 520 Z",
    "M 745 55 H 835 V 385 H 520 V 310 H 745 Z",
    "M 875 55 H 960 V 495 H 520 V 420 H 875 Z",
    "M 60 555 H 475 V 995 H 405 V 618 H 60 Z",
    "M 60 660 H 368 V 995 H 285 V 735 H 60 Z",
    "M 60 785 H 235 V 995 H 60 Z",
    "M 1425 535 H 1865 V 615 H 1515 V 995 H 1425 Z",
    "M 1555 655 H 1865 V 740 H 1645 V 995 H 1555 Z",
    "M 1690 785 H 1865 V 995 H 1690 Z"
  ];
  for (const d of bars) g.fill(new Path2D(d));
  return c;
})();

const VALID_WINTER_BGS = ["nano-side-expanse", "side-expanse", "perspective-3rows", "backdrop2"];
const USER_GEOM_BGS = ["perspective-3rows", "backdrop2"];
const VALID_MATERIALS = ["frost-ice", "smoke-mirror", "thin-glass", "flat"];
let currentMaterial = "frost-ice";

// Modular 4x2 Bauhaus tile renderer reproducing Act I's exact rings and nested L-corners
// so we can rearrange them into wide stitched variants (3840x1080, 5760x1080) and stack 3 receding perspective rows!
function drawAct1ModularCell(g, cx, cy, kind) {
  if (kind === "R_SOLID") {
    g.beginPath(); g.arc(cx, cy, (230 + 142) * 0.5, 0, Math.PI * 2); g.lineWidth = 230 - 142; g.stroke();
    g.beginPath(); g.arc(cx, cy, 91, 0, Math.PI * 2); g.fill();
    return;
  }
  if (kind === "R_HOLLOW") {
    g.beginPath(); g.arc(cx, cy, (228 + 148) * 0.5, 0, Math.PI * 2); g.lineWidth = 228 - 148; g.stroke();
    g.beginPath(); g.arc(cx, cy, (114 + 56) * 0.5, 0, Math.PI * 2); g.lineWidth = 114 - 56; g.stroke();
    return;
  }
  // Exact 440x440 nested L-corner from Act I (solid block 175x220 + middle L-band + outer L-band),
  // rotated cleanly into any of the 4 corner orientations: L_BR, L_TR, L_TL, L_BL!
  g.save();
  g.translate(cx, cy);
  if (kind === "L_TR") g.scale(1, -1);
  else if (kind === "L_BL") g.scale(-1, 1);
  else if (kind === "L_TL") g.scale(-1, -1);
  // Canonical L_BR in local [-220..+220, -220..+220] (matches Act I M 520 55 .. 960 495 centered at 740, 275!)
  g.fillRect(-220, -220, 175, 220);
  // Middle L-band
  g.beginPath();
  g.moveTo(5, -220); g.lineTo(95, -220); g.lineTo(95, 110); g.lineTo(-220, 110); g.lineTo(-220, 35); g.lineTo(5, 35);
  g.closePath(); g.fill();
  // Outer L-band
  g.beginPath();
  g.moveTo(135, -220); g.lineTo(220, -220); g.lineTo(220, 220); g.lineTo(-220, 220); g.lineTo(-220, 145); g.lineTo(135, 145);
  g.closePath(); g.fill();
  g.restore();
}

// 4 distinct 4x2 (1920x1080) variants of Act I's geometric forest:
// Variant 0 reproduces Act I's exact coordinates; Variants 1..3 rearrange the exact same rings & L-corners!
const ACT1_VARIANTS = [
  // V0: Exact Act I layout
  {
    exactAct1: true,
    top: ["R_SOLID",  "L_BR",     "R_SOLID",  "R_HOLLOW"],
    bot: ["L_TR",     "R_HOLLOW", "R_SOLID",  "L_TL"]
  },
  // V1: Permuted winter row variant A
  {
    top: ["L_BL",     "R_HOLLOW", "R_SOLID",  "L_BR"],
    bot: ["R_SOLID",  "L_TL",     "R_HOLLOW", "R_SOLID"]
  },
  // V2: Permuted winter row variant B
  {
    top: ["R_HOLLOW", "R_SOLID",  "L_BL",     "R_HOLLOW"],
    bot: ["L_TR",     "R_SOLID",  "R_HOLLOW", "L_TL"]
  },
  // V3: Permuted winter row variant C
  {
    top: ["R_SOLID",  "L_BR",     "R_HOLLOW", "R_SOLID"],
    bot: ["R_HOLLOW", "L_TR",     "L_TL",     "R_SOLID"]
  }
];

function bakeStitchedAct1Panorama(variantIndices, colorHex) {
  const numPanels = variantIndices.length;
  const c = makeOffscreen(1920 * numPanels, 1080);
  const g = get2d(c);
  g.fillStyle = colorHex;
  g.strokeStyle = colorHex;

  const colOffsets = [268, 738, 1196, 1656]; // Balanced 462px modular pitch across each 1920px panel
  variantIndices.forEach((vIdx, pIdx) => {
    const ox = pIdx * 1920;
    const v = ACT1_VARIANTS[vIdx];
    if (v.exactAct1) {
      // Pixel-identical Act I coordinates inside panel `ox` so Row 1 locks 1:1 onto Act I even inside wide [V3|V0|V1] panoramas!
      const rings = [
        { cx: ox + 295,  cy: 295, rs: [[230, 142], [90, 0]] },
        { cx: ox + 1185, cy: 295, rs: [[230, 142], [92, 0]] },
        { cx: ox + 1645, cy: 295, rs: [[230, 152], [116, 58]] },
        { cx: ox + 745,  cy: 795, rs: [[225, 145], [112, 54]] },
        { cx: ox + 1185, cy: 785, rs: [[235, 148], [94, 0]] }
      ];
      for (const r of rings) {
        for (const [rOut, rIn] of r.rs) {
          g.beginPath();
          if (rIn === 0) { g.arc(r.cx, r.cy, rOut, 0, Math.PI * 2); g.fill(); }
          else { g.arc(r.cx, r.cy, (rOut + rIn) * 0.5, 0, Math.PI * 2); g.lineWidth = rOut - rIn; g.stroke(); }
        }
      }
      const bars = [
        [520, 55, 695, 275, null],
        "L1_MID", "L1_OUT", "L2_OUT", "L2_MID",
        [60, 785, 235, 995, null],
        "L3_OUT", "L3_MID",
        [1690, 785, 1865, 995, null]
      ];
      g.save();
      g.translate(ox, 0);
      for (const d of [
        "M 520 55 H 695 V 275 H 520 Z",
        "M 745 55 H 835 V 385 H 520 V 310 H 745 Z",
        "M 875 55 H 960 V 495 H 520 V 420 H 875 Z",
        "M 60 555 H 475 V 995 H 405 V 618 H 60 Z",
        "M 60 660 H 368 V 995 H 285 V 735 H 60 Z",
        "M 60 785 H 235 V 995 H 60 Z",
        "M 1425 535 H 1865 V 615 H 1515 V 995 H 1425 Z",
        "M 1555 655 H 1865 V 740 H 1645 V 995 H 1555 Z",
        "M 1690 785 H 1865 V 995 H 1690 Z"
      ]) g.fill(new Path2D(d));
      g.restore();
    } else {
      for (let col = 0; col < 4; col++) {
        drawAct1ModularCell(g, ox + colOffsets[col], 285, v.top[col]);
        drawAct1ModularCell(g, ox + colOffsets[col], 775, v.bot[col]);
      }
    }
  });
  return c;
}

// ============================================================================
// PRE-BAKED OVERSCANNED PARALLAX & OPTICAL MATERIAL BUFFERS (0ms RUNTIME COST!)
//   PAD_X = 80, PAD_Y = 30 -> 2080x1140 buffers guarantee 0px uncovered edges at max parallax!
// ============================================================================
const OPTIC_PAD_X = 80;
const OPTIC_PAD_Y = 30;
const OPTIC_W = 1920 + OPTIC_PAD_X * 2; // 2080
const OPTIC_H = 1080 + OPTIC_PAD_Y * 2; // 1140
const PERSP_Y_HORIZON = 738.0;

// Overscanned Act I backdrop ([V3 | V0 | V1] centered on V0) so Act I parallax locks 1:1 with Row 1!
const NIGHT_BG_OVERSCAN = (function bakeNightBgOverscan() {
  const c = makeOffscreen(OPTIC_W, OPTIC_H);
  const g = get2d(c);
  g.fillStyle = "#06101f";
  g.fillRect(0, 0, OPTIC_W, OPTIC_H);
  const wide = bakeStitchedAct1Panorama([3, 0, 1], "#1f4f37");
  g.globalAlpha = 0.96;
  g.drawImage(wide, OPTIC_PAD_X - 1920, OPTIC_PAD_Y);
  return c;
})();

function bakeBevelRimFromMask(maskCanvas, bevelPx, hiCol, loCol, glowPx = 0, glowCol = "") {
  const w = maskCanvas.width, h = maskCanvas.height;
  const out = makeOffscreen(w, h);
  const gOut = get2d(out);

  // Optional soft inner frost/glass rim glow (with Safari Canvas filter fallback — Ticket #28)
  if (glowPx > 0.1 && glowCol) {
    const gl = makeOffscreen(w, h);
    const gGl = get2d(gl);
    gGl.drawImage(maskCanvas, 0, 0);
    gGl.globalCompositeOperation = "source-in";
    gGl.fillStyle = glowCol;
    gGl.fillRect(0, 0, w, h);
    gGl.globalCompositeOperation = "destination-out";
    let usedNativeFilter = false;
    try {
      if ("filter" in gGl) {
        gGl.filter = `blur(${glowPx}px)`;
        usedNativeFilter = gGl.filter && gGl.filter !== "none";
      }
    } catch (_) {}
    if (usedNativeFilter) {
      gGl.drawImage(maskCanvas, bevelPx * 0.8, bevelPx * 0.8);
      try { gGl.filter = "none"; } catch (_) {}
    } else {
      gGl.globalAlpha = 0.55;
      gGl.drawImage(maskCanvas, bevelPx * 0.8 + glowPx * 0.45, bevelPx * 0.8 + glowPx * 0.45);
      gGl.globalAlpha = 0.75;
      gGl.drawImage(maskCanvas, bevelPx * 0.8, bevelPx * 0.8);
      gGl.globalAlpha = 1.0;
    }
    gOut.drawImage(gl, 0, 0);
  }

  // Top-left lit cut-glass bevel edge (via offset destination-out difference -> zero getImageData!)
  const hi = makeOffscreen(w, h);
  const gHi = get2d(hi);
  gHi.drawImage(maskCanvas, 0, 0);
  gHi.globalCompositeOperation = "source-in";
  gHi.fillStyle = hiCol;
  gHi.fillRect(0, 0, w, h);
  gHi.globalCompositeOperation = "destination-out";
  gHi.drawImage(maskCanvas, bevelPx, bevelPx);
  gOut.drawImage(hi, 0, 0);

  // Bottom-right refractive thickness bevel edge
  const lo = makeOffscreen(w, h);
  const gLo = get2d(lo);
  gLo.drawImage(maskCanvas, 0, 0);
  gLo.globalCompositeOperation = "source-in";
  gLo.fillStyle = loCol;
  gLo.fillRect(0, 0, w, h);
  gLo.globalCompositeOperation = "destination-out";
  gLo.drawImage(maskCanvas, -bevelPx * 0.9, -bevelPx * 0.9);
  gOut.drawImage(lo, 0, 0);

  // Clip strictly inside the panel mask so bevels never bleed outside crisp edges
  gOut.globalCompositeOperation = "destination-in";
  gOut.drawImage(maskCanvas, 0, 0);
  return out;
}

function bakeWarmAmberRim(rimCanvas) {
  const w = rimCanvas.width, h = rimCanvas.height;
  const out = makeOffscreen(w, h);
  const g = get2d(out);
  g.drawImage(rimCanvas, 0, 0);
  g.globalCompositeOperation = "source-in";
  const rg = g.createRadialGradient(OPTIC_PAD_X + 960, OPTIC_PAD_Y + 325, 60, OPTIC_PAD_X + 960, OPTIC_PAD_Y + 335, 790);
  rg.addColorStop(0.00, "rgba(255, 218, 148, 1.0)");
  rg.addColorStop(0.55, "rgba(255, 183, 77, 0.58)");
  rg.addColorStop(1.00, "rgba(255, 160, 40, 0.0)");
  g.fillStyle = rg;
  g.fillRect(0, 0, w, h);
  return out;
}

const LOW_SCALE = 0.5;
const OPTIC_LOW_W = Math.round(OPTIC_W * LOW_SCALE); // 1040
const OPTIC_LOW_H = Math.round(OPTIC_H * LOW_SCALE); // 570

function bakePerspectiveRowOptics(variantIndices, sc, shiftX) {
  const pano = bakeStitchedAct1Panorama(variantIndices, "#ffffff");
  const mask = makeOffscreen(OPTIC_W, OPTIC_H);
  const gm = get2d(mask);
  const dstW = pano.width * sc;
  const dstH = pano.height * sc;
  const dstX = OPTIC_PAD_X + 960.0 - dstW * 0.5 + shiftX;
  const dstY = OPTIC_PAD_Y + (PERSP_Y_HORIZON - PERSP_Y_HORIZON * sc);
  gm.drawImage(pano, dstX, dstY, dstW, dstH);

  // Half-res mask for ultra-fast SIMD refraction & sliding sheen compositing (~4x fewer pixels!)
  const maskLow = makeOffscreen(OPTIC_LOW_W, OPTIC_LOW_H);
  get2d(maskLow).drawImage(mask, 0, 0, OPTIC_LOW_W, OPTIC_LOW_H);

  const bev = Math.max(1.25, 2.35 * Math.pow(sc, 0.35));
  const thinBev = Math.max(0.95, 1.30 * Math.pow(sc, 0.25));
  const iceRimDay    = bakeBevelRimFromMask(mask, bev,     "rgba(255, 255, 255, 0.94)", "rgba(38, 84, 132, 0.62)", 3.5, "rgba(255, 255, 255, 0.30)");
  const iceRimNight  = bakeBevelRimFromMask(mask, bev,     "rgba(214, 240, 255, 0.88)", "rgba(6, 18, 38, 0.78)",   3.5, "rgba(135, 205, 255, 0.24)");
  const thinRimDay   = bakeBevelRimFromMask(mask, thinBev, "rgba(255, 255, 255, 0.96)", "rgba(52, 110, 152, 0.56)", 0, "");
  const thinRimNight = bakeBevelRimFromMask(mask, thinBev, "rgba(226, 244, 255, 0.92)", "rgba(34, 96, 136, 0.62)",  0, "");
  const warmIceRim  = bakeWarmAmberRim(iceRimDay);
  const warmThinRim = bakeWarmAmberRim(thinRimDay);

  function combineSteadyRim(baseRim, baseAlpha, warmRim, warmAlpha) {
    const c = makeOffscreen(OPTIC_W, OPTIC_H);
    const g = get2d(c);
    g.globalAlpha = baseAlpha;
    g.drawImage(baseRim, 0, 0);
    g.globalAlpha = warmAlpha;
    g.drawImage(warmRim, 0, 0);
    return c;
  }

  return {
    sc,
    mask,
    maskLow,
    iceRimDay,
    iceRimNight,
    thinRimDay,
    thinRimNight,
    warmIceRim,
    warmThinRim,
    litIceRimDay:    combineSteadyRim(iceRimDay,   0.84, warmIceRim,  0.88),
    litIceRimNight:  combineSteadyRim(iceRimNight, 0.76, warmIceRim,  0.88),
    litThinRimDay:   combineSteadyRim(thinRimDay,  0.90, warmThinRim, 0.92),
    litThinRimNight: combineSteadyRim(thinRimNight,0.80, warmThinRim, 0.92)
  };
}

const PERSP_ROW_OPTICS = {
  row3: bakePerspectiveRowOptics([2, 3, 1, 0], 0.34, -68.0), // 4 panels (7680px * 0.34 = 2611px -> full overscan!)
  row2: bakePerspectiveRowOptics([1, 2, 3],    0.58, +126.0),// 3 panels (5760px * 0.58 = 3340px -> full overscan!)
  row1: bakePerspectiveRowOptics([3, 0, 1],    1.00, 0.0)    // 3 panels (5760px * 1.00, V0 exact Act I centered!)
};

const PERSP_BASE_SKY = { day: makeOffscreen(1920, 1080), night: makeOffscreen(1920, 1080) };
const PERSP_MIRROR_SKY = { day: makeOffscreen(1920, 1080), night: makeOffscreen(1920, 1080) };
(function bakePerspectiveBaseSkies() {
  for (const mode of ["day", "night"]) {
    const isDay = mode === "day";
    for (const [target, isMirrorFloor] of [[PERSP_BASE_SKY[mode], false], [PERSP_MIRROR_SKY[mode], true]]) {
      const g = get2d(target);
      const grad = g.createLinearGradient(0, 0, 0, PERSP_Y_HORIZON);
      if (isDay) {
        grad.addColorStop(0.00, isMirrorFloor ? "#7eb4f2" : "#86bcfb");
        grad.addColorStop(0.58, isMirrorFloor ? "#c0dcfb" : "#c8e1fe");
        grad.addColorStop(1.00, isMirrorFloor ? "#e3f0fd" : "#eaf3ff");
      } else {
        grad.addColorStop(0.00, "#030917");
        grad.addColorStop(0.55, "#081733");
        grad.addColorStop(1.00, "#122b52");
      }
      g.fillStyle = grad;
      g.fillRect(0, 0, 1920, PERSP_Y_HORIZON + 2);

      const floorGrad = g.createLinearGradient(0, PERSP_Y_HORIZON, 0, 1080);
      if (isDay) {
        if (isMirrorFloor) {
          floorGrad.addColorStop(0.00, "#b8d4ef");
          floorGrad.addColorStop(0.45, "#d2e6f9");
          floorGrad.addColorStop(1.00, "#eef6ff");
        } else {
          floorGrad.addColorStop(0.00, "#eaf3fe");
          floorGrad.addColorStop(0.45, "#f4f9ff");
          floorGrad.addColorStop(1.00, "#fcfdff");
        }
      } else {
        if (isMirrorFloor) {
          floorGrad.addColorStop(0.00, "#08162c");
          floorGrad.addColorStop(0.50, "#0b1e3a");
          floorGrad.addColorStop(1.00, "#061020");
        } else {
          floorGrad.addColorStop(0.00, "#153159");
          floorGrad.addColorStop(0.50, "#102749");
          floorGrad.addColorStop(1.00, "#0b1b35");
        }
      }
      g.fillStyle = floorGrad;
      g.fillRect(0, PERSP_Y_HORIZON, 1920, 1080 - PERSP_Y_HORIZON);
    }
  }
})();

const OPTIC_STAGE_LOW = makeOffscreen(960, 540);
const OPTIC_WORK_LOW  = makeOffscreen(960, 540);

// Pre-baked diagonal specular sheen sprites (eliminates per-frame createLinearGradient & scalar "screen" blend -> 20x faster!)
function bakeSheenSprite(doubleStreak) {
  const c = makeOffscreen(960, 540);
  const g = get2d(c);
  const grd = g.createLinearGradient(200, 110, 760, 430);
  grd.addColorStop(0.00, "rgba(255, 255, 255, 0.0)");
  if (doubleStreak) {
    grd.addColorStop(0.28, "rgba(255, 255, 255, 0.42)");
    grd.addColorStop(0.38, "rgba(255, 255, 255, 0.03)");
    grd.addColorStop(0.50, "rgba(255, 255, 255, 1.0)");
    grd.addColorStop(0.64, "rgba(255, 255, 255, 0.26)");
  } else {
    grd.addColorStop(0.34, "rgba(255, 255, 255, 0.36)");
    grd.addColorStop(0.50, "rgba(255, 255, 255, 1.0)");
    grd.addColorStop(0.66, "rgba(255, 255, 255, 0.36)");
  }
  grd.addColorStop(1.00, "rgba(255, 255, 255, 0.0)");
  g.fillStyle = grd;
  g.fillRect(0, 0, 960, 540);
  return c;
}
const SHEEN_SINGLE_LOW = bakeSheenSprite(false);
const SHEEN_DOUBLE_LOW = bakeSheenSprite(true);

function bakeWinterBackdrop(mode, variant) {
  const c = makeOffscreen(1920, 1080);
  const g = get2d(c);
  const isDay = mode === "day";

  // 1) PURE, VAST, UNINTERRUPTED SKY (upper two-thirds completely open for London-cyclorama scale & glass neon!)
  const grad = g.createLinearGradient(0, 0, 0, 1080);
  if (isDay) {
    grad.addColorStop(0.00, "#86bcfb");
    grad.addColorStop(0.50, "#c8e1fe");
    grad.addColorStop(0.78, "#eaf3ff");
    grad.addColorStop(1.00, "#f8fbff");
  } else {
    grad.addColorStop(0.00, "#030917");
    grad.addColorStop(0.48, "#081733");
    grad.addColorStop(0.78, "#11294f");
    grad.addColorStop(1.00, "#193863");
  }
  g.fillStyle = grad;
  g.fillRect(0, 0, 1920, 1080);

  // Subtle horizon atmospheric glow band low near y=760 (adds immense depth without any shapes in the upper sky)
  const hGlow = g.createLinearGradient(0, 620, 0, 880);
  if (isDay) {
    hGlow.addColorStop(0.0, "rgba(255, 255, 255, 0.0)");
    hGlow.addColorStop(0.65, "rgba(255, 255, 255, 0.48)");
    hGlow.addColorStop(1.0, "rgba(255, 255, 255, 0.0)");
  } else {
    hGlow.addColorStop(0.0, "rgba(56, 118, 196, 0.0)");
    hGlow.addColorStop(0.68, "rgba(56, 118, 196, 0.16)");
    hGlow.addColorStop(1.0, "rgba(56, 118, 196, 0.0)");
  }
  g.fillStyle = hGlow;
  g.fillRect(0, 620, 1920, 260);

  if (variant === "perspective-3rows") {
    // -----------------------------------------------------------------------
    // EXPERIMENT ("perspective-3rows"):
    //   In winter leafless forest, visibility expands ~3x (15-40m -> 50-150m):
    //   3 receding semi-transparent geometric tree rows anchored in 1-point perspective
    //   to the snowy forest horizon (y_H = 738):
    //     - Row 3 (Farthest, ~3x away, scale 0.34x): 3 stitched 1920px variants (5760x1080, 12x2 tiles)
    //     - Row 2 (Middle, ~1.72x away, scale 0.58x): 2 stitched 1920px variants (3840x1080, 8x2 tiles)
    //     - Row 1 (Front, 1.00x, exact Act I layout!): 1920x1080 winter-frosted semi-transparent scrim
    // -----------------------------------------------------------------------
    const Y_HORIZON = 738.0;

    // 1) Snowy forest floor plane below horizon (y = 738 .. 1080)
    const floorGrad = g.createLinearGradient(0, Y_HORIZON, 0, 1080);
    if (isDay) {
      floorGrad.addColorStop(0.00, "#eaf3fe");
      floorGrad.addColorStop(0.45, "#f4f9ff");
      floorGrad.addColorStop(1.00, "#fcfdff");
    } else {
      floorGrad.addColorStop(0.00, "#153159");
      floorGrad.addColorStop(0.50, "#102749");
      floorGrad.addColorStop(1.00, "#0b1b35");
    }
    g.fillStyle = floorGrad;
    g.fillRect(0, Y_HORIZON, 1920, 1080 - Y_HORIZON);

    // Helper to project a stitched panorama row at perspective scale `sc` around (960, Y_HORIZON)
    function blitPerspectiveRow(panoCanvas, sc, shiftX, alphaVal) {
      const dstW = panoCanvas.width * sc;
      const dstH = panoCanvas.height * sc;
      const dstX = 960.0 - dstW * 0.5 + shiftX;
      const dstY = Y_HORIZON - Y_HORIZON * sc; // locks y = Y_HORIZON invariant across all 3 rows!
      g.save();
      g.globalAlpha = alphaVal;
      g.drawImage(panoCanvas, dstX, dstY, dstW, dstH);
      g.restore();
    }

    // Row 3 (Farthest, 0.34x, 5760px stitched [V2 | V3 | V1] -> grown wide on both sides!)
    const col3 = isDay ? "#6791b8" : "#3a7391";
    const row3Pano = bakeStitchedAct1Panorama([2, 3, 1], col3);
    blitPerspectiveRow(row3Pano, 0.34, -68.0, isDay ? 0.20 : 0.18);

    // Subtle aerial-perspective winter mist between Row 3 and Row 2
    const mist32 = g.createLinearGradient(0, 460, 0, 860);
    if (isDay) {
      mist32.addColorStop(0.0, "rgba(232, 244, 255, 0.0)");
      mist32.addColorStop(0.65, "rgba(238, 247, 255, 0.18)");
      mist32.addColorStop(1.0, "rgba(246, 251, 255, 0.0)");
    } else {
      mist32.addColorStop(0.0, "rgba(14, 34, 64, 0.0)");
      mist32.addColorStop(0.65, "rgba(18, 42, 78, 0.18)");
      mist32.addColorStop(1.0, "rgba(12, 28, 54, 0.0)");
    }
    g.fillStyle = mist32;
    g.fillRect(0, 460, 1920, 400);

    // Row 2 (Middle, 0.58x, 3840px stitched [V1 | V2] -> grown on both sides, staggered between Row 1!)
    const col2 = isDay ? "#4d7ba6" : "#2f6a7d";
    const row2Pano = bakeStitchedAct1Panorama([1, 2], col2);
    blitPerspectiveRow(row2Pano, 0.58, +126.0, isDay ? 0.24 : 0.24);

    // Subtle winter mist veil between Row 2 and Row 1
    g.fillStyle = mist32;
    g.fillRect(0, 310, 1920, 560);

    // Row 1 (Nearest, 1.00x, exact Act I V0 layout — winter-frosted & semi-transparent so Rows 2 & 3 shine through!)
    const col1 = isDay ? "#3a6994" : "#255e6a";
    const row1Pano = bakeStitchedAct1Panorama([0], col1);
    blitPerspectiveRow(row1Pano, 1.00, 0.0, isDay ? 0.24 : 0.27);

    return c;
  }

  if (variant === "side-expanse") {
    // -----------------------------------------------------------------------
    // DEFAULT VARIANT ("side-expanse"):
    //   - 80%+ completely open winter sky & calm frozen/mirror lake expanse
    //   - Distant layered alpine-blue ridge + bare snow islands (ZERO pines, ZERO birches, ZERO green!)
    //   - Asymmetric bare winter trunks & graceful branches hugged tight to Left & Right frame walls:
    //       * Left wall (x = 0..195): taller bare winter tree framing the left wing
    //       * Right wall (x = 1745..1920): noticeably lower bare winter tree (tops out ~y=405, well below
    //         y=360 neon sign, balancing the right-side perch branch without crowding the bird!)
    // -----------------------------------------------------------------------
    // 1) Far layered alpine/shoreline ridge on low horizon (y = 708..744)
    g.fillStyle = isDay ? "rgba(146, 182, 218, 0.36)" : "rgba(24, 52, 92, 0.46)";
    g.fill(new Path2D("M 0 744 L 0 726 C 180 718, 360 731, 560 722 C 740 713, 880 704, 1030 712 C 1190 720, 1340 707, 1510 716 C 1680 725, 1810 718, 1920 724 L 1920 744 Z"));

    g.fillStyle = isDay ? "rgba(166, 198, 229, 0.54)" : "rgba(19, 43, 78, 0.66)";
    g.fill(new Path2D("M 0 744 L 0 734 C 240 726, 490 738, 790 735 C 1080 732, 1380 723, 1660 730 C 1790 733, 1865 729, 1920 732 L 1920 744 Z"));

    // 2) Wide calm frozen/mirror lake plane (y = 742 .. 1080)
    const lakeGrad = g.createLinearGradient(0, 742, 0, 960);
    if (isDay) {
      lakeGrad.addColorStop(0.00, "#d4e6fa");
      lakeGrad.addColorStop(0.38, "#e6f1fd");
      lakeGrad.addColorStop(1.00, "#f9fcff");
    } else {
      lakeGrad.addColorStop(0.00, "#0d203d");
      lakeGrad.addColorStop(0.45, "#132c52");
      lakeGrad.addColorStop(1.00, "#193864");
    }
    g.fillStyle = lakeGrad;
    g.fillRect(0, 742, 1920, 338);

    // Soft inverted water reflection of the distant ridge (adds tranquil depth like user's lake photo)
    g.fillStyle = isDay ? "rgba(150, 186, 222, 0.20)" : "rgba(10, 24, 46, 0.34)";
    g.fill(new Path2D("M 0 744 L 1920 744 L 1920 760 C 1810 765, 1680 758, 1510 767 C 1340 776, 1190 762, 1030 770 C 880 778, 740 769, 560 761 C 360 753, 180 764, 0 758 Z"));

    // 3) Clean, bare snow spits / low snow islands on the frozen water (ZERO pines, ZERO birches!)
    const islandSnow = isDay ? "#ffffff" : "#9ec2e6";
    const islandEdge = isDay ? "#bfd7ef" : "#254a78";
    // Left-center low snow island (bare!)
    g.fillStyle = islandEdge;
    g.fill(new Path2D("M 230 758 C 325 745, 515 745, 665 758 L 665 761 L 230 761 Z"));
    g.fillStyle = islandSnow;
    g.fill(new Path2D("M 230 758 C 325 744, 515 744, 665 758 Z"));

    // Center-right low snow spit (bare!)
    g.fillStyle = islandEdge;
    g.fill(new Path2D("M 935 756 C 1015 745, 1155 746, 1245 756 L 1245 759 L 935 759 Z"));
    g.fillStyle = islandSnow;
    g.fill(new Path2D("M 935 756 C 1015 744, 1155 745, 1245 756 Z"));

    // Side snowbanks grounding the left and right wall trees
    g.fillStyle = islandSnow;
    g.fill(new Path2D("M 0 772 C 95 764, 185 772, 265 784 L 0 788 Z"));
    g.fill(new Path2D("M 1920 768 C 1825 762, 1735 770, 1655 782 L 1920 786 Z"));

    // Delicate horizontal ice-sheen lines across the open water
    g.fillStyle = isDay ? "rgba(255, 255, 255, 0.78)" : "rgba(186, 220, 255, 0.13)";
    for (const [rx, ry, rw, rh] of [
      [0, 744, 1920, 1.6], [215, 762, 470, 1.8], [920, 760, 345, 1.8],
      [420, 788, 790, 2.2], [160, 824, 1580, 2.5]
    ]) {
      g.fillRect(rx, ry, rw, rh);
    }

    // 4) Sculpted two-tone bare winter limbs (quiet dark silhouette at night; slender snow ribbons in daylight)
    const barkDark   = isDay ? "#1c2d42" : "#07101f";
    const barkLit    = isDay ? "#395472" : "#183152";
    const snowBody   = "#ffffff";
    const snowShadow = "#c9def4";

    function drawTaperedWinterLimb(x0, y0, r0, cx, cy, x1, y1, r1, litDirX, withSnow = true) {
      const N = 16;
      const leftPts = [];
      const rightPts = [];
      const midPts = [];
      const snowTop = [];
      const snowMid = [];
      const snowInner = [];

      for (let i = 0; i <= N; i++) {
        const t = i / N;
        const mt = 1 - t;
        const px = mt * mt * x0 + 2 * mt * t * cx + t * t * x1;
        const py = mt * mt * y0 + 2 * mt * t * cy + t * t * y1;
        const tx = 2 * mt * (cx - x0) + 2 * t * (x1 - cx);
        const ty = 2 * mt * (cy - y0) + 2 * t * (y1 - cy);
        const len = Math.hypot(tx, ty) || 1;
        // Normal pointing toward +X when limb goes upward (ty < 0)
        let nx = -ty / len;
        let ny =  tx / len;
        // Orient normal consistently so +normal points toward litDirX (center of lake!)
        if (nx * litDirX < 0) { nx = -nx; ny = -ny; }

        const flare = i === 0 ? 1.14 : (i === 1 ? 1.05 : 1.0);
        const r = Math.max(0.55, lerp(r0, r1, Math.pow(t, 0.88)) * flare);

        midPts.push([px + nx * r * 0.06, py + ny * r * 0.06]);
        rightPts.push([px + nx * r, py + ny * r]); // Inner (lake-facing) lit edge
        leftPts.push([px - nx * r, py - ny * r]);  // Outer (wall-facing) shadow edge

        // Daylight-only slender natural snow ribbon along inclined upper bough surfaces
        if (isDay && withSnow && r >= 1.35) {
          const ux = ty < 0 ? (-ty / len) : (ty / len);
          let uy = ty < 0 ? (tx / len) : (-tx / len);
          let snx = ux, sny = uy;
          if (sny > 0) { snx = -snx; sny = -sny; } // Always point UP (negative Y)
          const slopeHorizontal = Math.abs(tx) / len; // 0 = vertical trunk, 1 = horizontal bough
          if (slopeHorizontal > 0.22) {
            const taper = Math.sin(Math.PI * Math.min(1, Math.max(0, t * 1.05))) * 0.28 + 0.72;
            const sr = Math.max(0.9, r * 0.58 * taper * smoothstep(0.22, 0.62, slopeHorizontal) * (1 - 0.52 * t));
            snowTop.push([px + snx * (r + sr * 0.78), py + sny * (r + sr * 0.78)]);
            snowMid.push([px + snx * (r + sr * 0.24), py + sny * (r + sr * 0.24)]);
            snowInner.push([px + snx * (r * 0.44), py + sny * (r * 0.44)]);
          }
        }
      }

      // Full bark shadow silhouette
      g.fillStyle = barkDark;
      g.beginPath();
      g.moveTo(leftPts[0][0], leftPts[0][1]);
      for (let i = 1; i <= N; i++) g.lineTo(leftPts[i][0], leftPts[i][1]);
      for (let i = N; i >= 0; i--) g.lineTo(rightPts[i][0], rightPts[i][1]);
      g.closePath();
      g.fill();

      // Inner lake-facing frosted bark facet (Eyvind-Earle two-tone)
      g.fillStyle = barkLit;
      g.beginPath();
      g.moveTo(midPts[0][0], midPts[0][1]);
      for (let i = 1; i <= N; i++) g.lineTo(midPts[i][0], midPts[i][1]);
      for (let i = N; i >= 0; i--) g.lineTo(rightPts[i][0], rightPts[i][1]);
      g.closePath();
      g.fill();

      // Daylight-only snow ribbon along inclined upper bough surface
      if (snowTop.length >= 4) {
        g.fillStyle = snowShadow;
        g.beginPath();
        g.moveTo(snowTop[0][0], snowTop[0][1]);
        for (let i = 1; i < snowTop.length; i++) g.lineTo(snowTop[i][0], snowTop[i][1]);
        for (let i = snowInner.length - 1; i >= 0; i--) g.lineTo(snowInner[i][0], snowInner[i][1]);
        g.closePath();
        g.fill();

        g.fillStyle = snowBody;
        g.beginPath();
        g.moveTo(snowTop[0][0], snowTop[0][1]);
        for (let i = 1; i < snowTop.length; i++) g.lineTo(snowTop[i][0], snowTop[i][1]);
        for (let i = snowMid.length - 1; i >= 0; i--) g.lineTo(snowMid[i][0], snowMid[i][1]);
        g.closePath();
        g.fill();
      }
    }

    // --- LEFT WALL: TALL Y-FORKING BARE WINTER TREE HUGGED TO LEFT BORDER (x = 0 .. 225, crown up to y = 88) ---
    // Natural curved trunk with organic Y-fork & graceful secondary twigs (zero straight pole, zero green!)
    drawTaperedWinterLimb( 32, 825, 25.0,  36, 680,  44, 545, 14.5, +1, false);
    // Left-ward outer fork hugging left frame edge up to y = 88
    drawTaperedWinterLimb( 42, 558, 11.0,  22, 420,  16, 275,  5.6, +1, false);
    drawTaperedWinterLimb( 16, 275,  5.6,  24, 178,  46,  88,  1.2, +1, true);
    drawTaperedWinterLimb( 21, 212,  2.6,   8, 162,  -4, 118,  0.9, +1, false);
    drawTaperedWinterLimb( 28, 156,  2.0,  56, 124,  84,  96,  0.8, +1, true);
    // Main curving inner leader rising to y = 104 (stays left of x=165 in neon band y=250..375!)
    drawTaperedWinterLimb( 44, 548, 11.5,  64, 415,  88, 282,  5.4, +1, true);
    drawTaperedWinterLimb( 88, 282,  5.4, 104, 192, 118, 104,  1.1, +1, true);
    drawTaperedWinterLimb( 98, 224,  2.8,  76, 172,  64, 122,  0.9, +1, false);
    drawTaperedWinterLimb(104, 186,  2.4, 138, 152, 172, 120,  0.8, +1, true);
    drawTaperedWinterLimb(138, 152,  1.5, 156, 132, 168, 106,  0.7, +1, false);
    // Mid-crown arching branch (rises above/left of "J" at x>=235)
    drawTaperedWinterLimb( 74, 355,  4.2, 118, 298, 162, 238,  1.0, +1, true);
    drawTaperedWinterLimb(118, 298,  2.0, 146, 284, 174, 268,  0.8, +1, true);
    // Lower-right graceful winter bough below the neon sign (y = 430..535, reaching x ~ 218)
    drawTaperedWinterLimb( 52, 512,  6.4, 118, 464, 198, 424,  1.1, +1, true);
    drawTaperedWinterLimb(118, 466,  2.8, 152, 434, 178, 398,  0.8, +1, true);
    drawTaperedWinterLimb(148, 446,  2.0, 186, 452, 218, 444,  0.7, +1, true);
    // Low left-wall root fork
    drawTaperedWinterLimb( 36, 618,  4.8,  14, 558,  -6, 498,  1.2, +1, false);

    // (Right side of far backdrop intentionally stays pure open sky & lake shore —
    //  the large close right-edge winter tree with the bird's perch bough lives on the 3rd midground plane!)
    return c;
  }

  return c;
}

const WINTER_BG_CACHE = {};
for (const v of ["perspective-3rows", "side-expanse"]) {
  WINTER_BG_CACHE[v] = {
    night: bakeWinterBackdrop("night", v),
    day:   bakeWinterBackdrop("day", v)
  };
}
// Placeholders until WebPs finish async load below IMG_CACHE
WINTER_BG_CACHE["backdrop2"]         = { night: WINTER_BG_CACHE["side-expanse"].night, day: WINTER_BG_CACHE["side-expanse"].day };
WINTER_BG_CACHE["nano-side-expanse"] = { night: WINTER_BG_CACHE["side-expanse"].night, day: WINTER_BG_CACHE["side-expanse"].day };

const NEON_HEART_OUTER = new Path2D("M 18 30.2 C 18 30.2, 3.5 21.0, 3.5 11.2 C 3.5 6.1, 7.6 2.5, 12.3 2.5 C 15.3 2.5, 17.2 4.1, 18 6.2 C 18.8 4.1, 20.7 2.5, 23.7 2.5 C 28.4 2.5, 32.5 6.1, 32.5 11.2 C 32.5 21.0, 18 30.2, 18 30.2 Z");
const NEON_HEART_INNER = new Path2D("M 18 25.4 C 18 25.4, 7.2 18.2, 7.2 11.3 C 7.2 8.1, 9.7 5.9, 12.5 5.9 C 14.8 5.9, 16.4 7.3, 18 9.7 C 19.6 7.3, 21.2 5.9, 23.5 5.9 C 26.3 5.9, 28.8 8.1, 28.8 11.3 C 28.8 18.2, 18 25.4, 18 25.4 Z");
const NEON_HEART_RING = new Path2D();
NEON_HEART_RING.addPath(NEON_HEART_OUTER);
NEON_HEART_RING.addPath(NEON_HEART_INNER);
let NEON_UNLIT_CANVAS = makeOffscreen(1920, 420); // Physical unlit bent-glass neon tubes + glass backing plate
let NEON_SIGN_CANVAS  = makeOffscreen(1920, 420); // Full steady 100% warm glow + core + lit glass edge refraction
let NEON_CORE_CANVAS  = makeOffscreen(1920, 420); // Crisp lit plasma tube strike + lit acrylic cut-edge refraction
let NEON_HALO_CANVAS  = makeOffscreen(1920, 420); // Wide warm champagne/amber atmospheric halo + warm plate sheen
let NEON_BLOOM_CANVAS = makeOffscreen(1920, 420); // 120% stroboscopic overexposure bloom & warm diffused halation veil
let NEON_PLATE_SCRATCH_A = makeOffscreen(1920, 420);
let NEON_PLATE_SCRATCH_B = makeOffscreen(1920, 420);
let NEON_GLYPH_MASK_HALF = makeOffscreen(960, 210);
let NEON_SNOW_STRIP_CANVAS = makeOffscreen(2048, 64);
let NEON_SNOW_CAPS = [];
let neonSnowTimingKey = "";
let neonSnowMaxTEnd = 0.0;

// Pre-baked Class A (clean pure-white fine flakes/powder), Class B (pure-white irregular clumps + fading thin neutral-grey underside),
// and windward fray mist sprites (0 gradient/shadow calls inside renderScene!)
const NEON_SNOW_SPRITES = (function bakeNeonSnowSprites() {
  const buildSet = (isDay) => {
    // --- Class A: 3 tiny crisp pure-white fine-flake / snow-powder sprites (12..18 px) ---
    const fines = [];
    // Fine 0: crisp bright pure-white micro-flake (1.0..2.4 px bright core)
    {
      const c = makeOffscreen(12, 12);
      const g = get2d(c);
      const grad = g.createRadialGradient(6, 6, 0.8, 6, 6, 5.2);
      if (isDay) {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 1.0)");
        grad.addColorStop(0.55, "rgba(255, 255, 255, 0.94)");
        grad.addColorStop(0.82, "rgba(168, 176, 188, 0.28)");
        grad.addColorStop(1.0, "rgba(168, 176, 188, 0.0)");
      } else {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 1.0)");
        grad.addColorStop(0.52, "rgba(252, 254, 255, 0.88)");
        grad.addColorStop(1.0, "rgba(255, 255, 255, 0.0)");
      }
      g.fillStyle = grad;
      g.fillRect(0, 0, 12, 12);
      fines.push(c);
    }
    // Fine 1: airy pure-white powder mote (soft snow mist)
    {
      const c = makeOffscreen(14, 14);
      const g = get2d(c);
      const grad = g.createRadialGradient(7, 7, 1.0, 7, 7, 6.2);
      if (isDay) {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.98)");
        grad.addColorStop(0.58, "rgba(252, 253, 255, 0.84)");
        grad.addColorStop(0.84, "rgba(170, 178, 190, 0.22)");
        grad.addColorStop(1.0, "rgba(170, 178, 190, 0.0)");
      } else {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.94)");
        grad.addColorStop(0.54, "rgba(248, 251, 255, 0.66)");
        grad.addColorStop(1.0, "rgba(255, 255, 255, 0.0)");
      }
      g.fillStyle = grad;
      g.fillRect(0, 0, 14, 14);
      fines.push(c);
    }
    // Fine 2: wind-streaked pure-white micro-crystal
    {
      const c = makeOffscreen(18, 10);
      const g = get2d(c);
      g.save();
      g.translate(9, 5);
      g.scale(1.65, 0.72);
      const grad = g.createRadialGradient(0, 0, 0.8, 0, 0, 5.2);
      if (isDay) {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.98)");
        grad.addColorStop(0.56, "rgba(254, 255, 255, 0.86)");
        grad.addColorStop(0.84, "rgba(168, 176, 188, 0.22)");
        grad.addColorStop(1.0, "rgba(168, 176, 188, 0.0)");
      } else {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.96)");
        grad.addColorStop(0.55, "rgba(250, 252, 255, 0.68)");
        grad.addColorStop(1.0, "rgba(255, 255, 255, 0.0)");
      }
      g.fillStyle = grad;
      g.beginPath();
      g.arc(0, 0, 5.2, 0, Math.PI * 2);
      g.fill();
      g.restore();
      fines.push(c);
    }

    // --- Class B: 4 distinct irregular amorphous snow-clump sprites split into pure-white body + fading thin grey underside ---
    const clumpShapes = [
      [[7, 13], [11, 6], [18, 8], [24, 9], [27, 16], [23, 24], [14, 25], [6, 21]],
      [[5, 16], [9, 8], [17, 6], [26, 12], [25, 20], [18, 25], [10, 23]],
      [[6, 14], [10, 7], [16, 10], [22, 6], [27, 14], [24, 22], [17, 26], [9, 24]],
      [[4, 15], [10, 9], [19, 8], [28, 13], [26, 21], [19, 23], [11, 24], [5, 20]]
    ];
    const clumpWhites = [];
    const clumpGreys = [];
    for (const pts of clumpShapes) {
      const p = new Path2D();
      const n = pts.length;
      const startMx = 0.5 * (pts[n - 1][0] + pts[0][0]);
      const startMy = 0.5 * (pts[n - 1][1] + pts[0][1]);
      p.moveTo(startMx, startMy);
      for (let i = 0; i < n; i++) {
        const next = pts[(i + 1) % n];
        const mx = 0.5 * (pts[i][0] + next[0]);
        const my = 0.5 * (pts[i][1] + next[1]);
        p.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
      }
      p.closePath();

      // Layer 1: Pure clean soft snow-white clump (stays bright & clean as clump shrinks!)
      const cw = makeOffscreen(32, 32);
      const gw = get2d(cw);
      const wGrad = gw.createLinearGradient(0, 6, 0, 26);
      wGrad.addColorStop(0.0, "#ffffff");
      wGrad.addColorStop(0.75, "#fdfeff");
      wGrad.addColorStop(1.0, "#f5f7fa");
      gw.fillStyle = wGrad;
      gw.fill(p);
      if (isDay) {
        gw.strokeStyle = "rgba(164, 172, 184, 0.24)";
        gw.lineWidth = 0.75;
        gw.lineJoin = "round";
        gw.stroke(p);
      }
      clumpWhites.push(cw);

      // Layer 2: Thin delicate neutral-grey bottom shadow (fades rapidly to 0 right after detach!)
      const cg = makeOffscreen(32, 32);
      const gg = get2d(cg);
      gg.save();
      gg.clip(p);
      gg.fillStyle = isDay ? "rgba(146, 154, 166, 0.46)" : "rgba(136, 145, 160, 0.42)";
      gg.beginPath();
      gg.ellipse(16.5, 27.2, 15.0, 5.2, -0.06, 0, Math.PI * 2);
      gg.fill();
      gg.restore();
      clumpGreys.push(cg);
    }

    // --- Windward erosion fray mist tuft (clean soft pure-white powder mist) ---
    const fray = makeOffscreen(24, 24);
    {
      const g = get2d(fray);
      const grad = g.createRadialGradient(12, 12, 1.5, 12, 12, 11.0);
      if (isDay) {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.94)");
        grad.addColorStop(0.58, "rgba(252, 253, 255, 0.68)");
        grad.addColorStop(0.86, "rgba(168, 176, 188, 0.18)");
        grad.addColorStop(1.0, "rgba(168, 176, 188, 0.0)");
      } else {
        grad.addColorStop(0.0, "rgba(255, 255, 255, 0.92)");
        grad.addColorStop(0.52, "rgba(248, 251, 255, 0.56)");
        grad.addColorStop(1.0, "rgba(255, 255, 255, 0.0)");
      }
      g.fillStyle = grad;
      g.fillRect(0, 0, 24, 24);
    }

    return { fines, clumpWhites, clumpGreys, fray };
  };
  return { night: buildSet(false), day: buildSet(true) };
})();

function evalWinterWipeEdgeX(wu, yWorld, wipeType) {
  if (wu <= 0.0) return -120.0;
  if (wu >= 1.0) return 2600.0;
  if (wipeType === "curtain") {
    const wx = lerp(-20, 2140, wu);
    // Exact quadratic Bezier y(s) = 1020*s + 60*s^2 -> solve for s in [0..1]
    const yClamped = Math.max(0.0, Math.min(1080.0, yWorld));
    const s = (-1020.0 + Math.sqrt(1020.0 * 1020.0 + 240.0 * yClamped)) / 120.0;
    const omt = 1.0 - s;
    return omt * omt * (wx - 45.0) + 2.0 * omt * s * (wx + 135.0) + s * s * (wx - 110.0);
  }
  const APEX_Y = 360.0;
  const dy = yWorld - APEX_Y;
  const ady = Math.abs(dy);
  if (wipeType === "cone-smooth") {
    const NOSE_R = 72.0;
    const halfAngleDeg = lerp(38.0, 66.0, smoothstep(0.16, 0.92, wu));
    const cotTheta = 1.0 / Math.tan(halfAngleDeg * (Math.PI / 180));
    const apexX = lerp(-36.0, 2490.0, wu);
    const coneLag = (Math.sqrt(NOSE_R * NOSE_R + ady * ady) - NOSE_R) * cotTheta;
    const uFlank = dy < 0 ? (-dy / 360.0) : (dy / 720.0);
    const swellAmp = dy < 0 ? 24.0 : 42.0;
    const swellEnv = smoothstep(0.06, 0.36, uFlank);
    const singleBend = swellEnv * swellAmp * Math.sin(uFlank * Math.PI * 1.22 - wu * 1.65 + (dy < 0 ? -0.25 : 0.20));
    return apexX - coneLag + singleBend;
  }
  // Mean deterministic boundary for "cone-dynamic" and "cone-static"
  const isDynamic = wipeType === "cone-dynamic";
  const NOSE_R = 28.0;
  const halfAngleDeg = isDynamic ? lerp(34.0, 64.0, smoothstep(0.18, 0.92, wu)) : 48.0;
  const cotTheta = 1.0 / Math.tan(halfAngleDeg * (Math.PI / 180));
  const apexX = lerp(-36.0, isDynamic ? 2520.0 : 2650.0, wu);
  const coneLag = (Math.sqrt(NOSE_R * NOSE_R + ady * ady) - NOSE_R) * cotTheta;
  return apexX - coneLag;
}

function computeWipeRevealActT(xWorld, yWorld, wipeType) {
  let lo = 0.0;
  let hi = 1.0;
  for (let i = 0; i < 12; i++) {
    const mid = 0.5 * (lo + hi);
    if (evalWinterWipeEdgeX(mid, yWorld, wipeType) < xWorld) lo = mid;
    else hi = mid;
  }
  const wu = clamp01(0.5 * (lo + hi));
  // Exact inverse of smoothstep(0, 1, s) = 3s^2 - 2s^3
  const s = 0.5 - Math.sin(Math.asin(Math.max(-1.0, Math.min(1.0, 1.0 - 2.0 * wu))) / 3.0);
  return 0.732 + s * 0.150;
}

function computeBirdPassActT(xWorld) {
  const approachX = 1480.0 + 18.0 * (finalBirdScaleMult - 1.0);
  // Exact inverse of the C1 rightward sweep cubic Bezier x(u) over actT in [0.735, 0.852]
  const x0 = 210.0;
  const x1 = 210.0 + (0.117 / 0.060) * (210.0 - 18.0);
  const x2 = 1100.0;
  const x3 = approachX;
  if (xWorld <= x0) {
    // Letters near the far-left margin catch the wake right as the bird exits the high left loop
    return 0.722 + clamp01((xWorld - 65.0) / Math.max(1.0, x0 - 65.0)) * 0.013;
  }
  if (xWorld <= x3) {
    let lo = 0.0, hi = 1.0;
    for (let i = 0; i < 14; i++) {
      const mid = 0.5 * (lo + hi);
      const m = 1.0 - mid;
      const xMid = m * m * m * x0 + 3 * m * m * mid * x1 + 3 * m * mid * mid * x2 + mid * mid * mid * x3;
      if (xMid < xWorld) lo = mid; else hi = mid;
    }
    return 0.735 + 0.5 * (lo + hi) * 0.117;
  }
  // Smooth gust continuation past approachX for very wide greetings reaching the right margin
  return 0.852 + Math.min(0.016, (xWorld - approachX) / 14000.0);
}

function syncNeonSnowCapTimings(force = false) {
  const key = `${currentWipeType}|${finalBirdScaleMult.toFixed(3)}`;
  if (!force && key === neonSnowTimingKey) return;
  neonSnowTimingKey = key;
  let maxEnd = 0.0;
  const invActDur = 1.0 / ACT_DURATION_SEC;
  for (const cap of NEON_SNOW_CAPS) {
    const yWorld = NEON_BLIT_Y + cap.cy;
    const tBird = computeBirdPassActT(cap.cx);
    const tWipe = computeWipeRevealActT(cap.cx, yWorld, currentWipeType);
    // ~0.17s wake lag behind bird, and >= ~0.13s after winter wipe uncovers the letter so leftmost caps are visibly seated first
    cap.tBlow = Math.max(tBird + 0.012, tWipe + 0.009);
    let capMaxDurSec = cap.erodeDurSec + 0.04;
    for (let j = 0; j < cap.fines.length; j++) {
      const p = cap.fines[j];
      p.spawnT = cap.tBlow + p.spawnOffsetSec * invActDur;
      const d = p.spawnOffsetSec + p.lifeSec;
      if (d > capMaxDurSec) capMaxDurSec = d;
    }
    for (let j = 0; j < cap.clumps.length; j++) {
      const p = cap.clumps[j];
      p.spawnT = cap.tBlow + p.spawnOffsetSec * invActDur;
      const d = p.spawnOffsetSec + p.lifeSec;
      if (d > capMaxDurSec) capMaxDurSec = d;
    }
    cap.maxDurSec = capMaxDurSec;
    const endT = cap.tBlow + (capMaxDurSec + 0.02) * invActDur;
    if (endT > maxEnd) maxEnd = endT;
  }
  neonSnowMaxTEnd = maxEnd;
}

function makeSnowCapRng(seedInt) {
  let s = (seedInt >>> 0) || 1;
  return () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

function bakeNeonLetterSnowCaps(fontPx, tubeScale, baseY, mode, drawMaskGlyphsFn) {
  const maskCanvas = NEON_GLYPH_MASK_HALF;
  const W = maskCanvas.width;  // 960
  const H = maskCanvas.height; // 210
  const gm = get2d(maskCanvas);
  gm.save();
  gm.setTransform(1, 0, 0, 1, 0, 0);
  gm.clearRect(0, 0, W, H);
  gm.setTransform(0.5, 0, 0, 0.5, 0, 0);
  drawMaskGlyphsFn(gm);
  gm.restore();

  // Single bake-time alpha read on half-res glyph mask (NEVER called inside renderScene!)
  const data = gm.getImageData(0, 0, W, H).data;
  const topY = new Int16Array(W);
  topY.fill(-1);
  for (let x = 0; x < W; x++) {
    let idx = x * 4 + 3;
    const stride = W * 4;
    for (let y = 0; y < H; y++, idx += stride) {
      if (data[idx] >= 88) {
        topY[x] = y;
        break;
      }
    }
  }

  // Physical snow-settling pass:
  //   1) Concave-bowl pooling (U, V, Y, Cyrillic u, W, H, Arabic cups/bowls) inside contiguous same-glyph spans
  //   2) Open-sky ledge/crown settling (including baseline horizontals _, -, Arabic baseline connectors, and upright stem tips!)
  const yMaxHalf = Math.min(H - 2, (baseY + fontPx * 0.30) * 0.5);
  const maxJumpHalf = Math.max(3, fontPx * 0.048);
  const maxPoolHalf = Math.max(4.5, Math.min(8.5, fontPx * 0.088));
  const maxBowlWidthHalf = Math.max(24, Math.round(fontPx * 0.44));

  // Build gentle 3-tap smoothed topY within each contiguous non-empty glyph span (never crosses empty sky!)
  const smoothTopY = new Float32Array(W);
  smoothTopY.fill(-1);
  const glyphSpans = [];
  let spanStart = -1;
  for (let x = 0; x <= W; x++) {
    const ok = x < W && topY[x] >= 0 && topY[x] <= yMaxHalf;
    if (ok) {
      if (spanStart < 0) spanStart = x;
    } else if (spanStart >= 0) {
      glyphSpans.push([spanStart, x - 1]);
      spanStart = -1;
    }
  }
  for (const [sL, sR] of glyphSpans) {
    for (let x = sL; x <= sR; x++) {
      const yl = x > sL ? topY[x - 1] : topY[x];
      const yr = x < sR ? topY[x + 1] : topY[x];
      smoothTopY[x] = (yl + 2 * topY[x] + yr) * 0.25;
    }
  }

  // Pass 1: Detect concave bowls/valleys within each contiguous glyph span and pool snow cleanly inside the inner walls
  const pooledMask = new Uint8Array(W);
  const bowlRuns = [];
  for (const [sL, sR] of glyphSpans) {
    if (sR - sL < 4) continue;
    let x = sL + 1;
    while (x <= sR - 1) {
      const yc = smoothTopY[x];
      if (yc >= smoothTopY[x - 1] - 0.15) {
        let vR = x;
        while (vR + 1 <= sR - 1 && Math.abs(smoothTopY[vR + 1] - yc) <= 0.45) vR++;
        const vL = x;
        const isValley = (smoothTopY[vL - 1] < yc - 0.1) && (smoothTopY[vR + 1] < smoothTopY[vR] - 0.1);
        x = vR + 1;
        if (!isValley) continue;

        let yV = topY[vL];
        for (let k = vL + 1; k <= vR; k++) {
          if (topY[k] > yV) yV = topY[k];
        }

        // Climb left & right inner walls within this same contiguous glyph to measure bowl rim height
        let bestRimL = yV;
        for (let k = vL - 1; k >= sL; k--) {
          if (smoothTopY[k] < bestRimL) bestRimL = smoothTopY[k];
          else if (smoothTopY[k] > bestRimL + 2.2) break;
        }
        let bestRimR = yV;
        for (let k = vR + 1; k <= sR; k++) {
          if (smoothTopY[k] < bestRimR) bestRimR = smoothTopY[k];
          else if (smoothTopY[k] > bestRimR + 2.2) break;
        }
        const yRim = Math.max(bestRimL, bestRimR);
        const localDepth = yV - yRim;
        if (localDepth < 3.5) continue;

        const fillH = Math.min(localDepth * 0.58, maxPoolHalf);
        const yFill = yV - fillH;

        let pL = vL;
        while (pL > sL && topY[pL - 1] >= yFill - 0.5) pL--;
        let pR = vR;
        while (pR < sR && topY[pR + 1] >= yFill - 0.5) pR++;
        const poolW = pR - pL + 1;
        if (poolW < 3 || poolW > maxBowlWidthHalf) continue;

        let overlaps = false;
        for (let k = pL; k <= pR; k++) {
          if (pooledMask[k]) { overlaps = true; break; }
        }
        if (overlaps) continue;

        const pts = [];
        for (let k = pL; k <= pR; k++) {
          pooledMask[k] = 1;
          pts.push({ x: k, y: topY[k] });
        }
        bowlRuns.push({ isBowl: true, yFill, pts });
      } else {
        x++;
      }
    }
  }

  // Pass 2: Open-sky upward-facing ledges, crowns, baseline horizontals (_, -), and upright stem tips
  const valid = new Uint8Array(W);
  for (let x = 1; x < W - 1; x++) {
    if (pooledMask[x]) continue;
    const yc = topY[x];
    if (yc < 0 || yc > yMaxHalf) continue;
    const yl = topY[x - 1];
    const yr = topY[x + 1];
    const hasL = yl >= 0 && Math.abs(yl - yc) <= maxJumpHalf;
    const hasR = yr >= 0 && Math.abs(yr - yc) <= maxJumpHalf;
    if (!hasL && !hasR) continue;
    const slope1 = (hasL && hasR)
      ? Math.abs(yr - yl) * 0.5
      : (hasL ? Math.abs(yc - yl) : Math.abs(yr - yc));
    if (slope1 > 1.48) continue;

    // 2-px slope guard keeps snow from clinging to steep vertical/diagonal walls while keeping rounded stem caps
    const yl2 = x >= 2 ? topY[x - 2] : -1;
    const yr2 = x < W - 2 ? topY[x + 2] : -1;
    const hasL2 = yl2 >= 0 && Math.abs(yl2 - yc) <= maxJumpHalf * 1.6;
    const hasR2 = yr2 >= 0 && Math.abs(yr2 - yc) <= maxJumpHalf * 1.6;
    if (hasL2 && hasR2 && Math.abs(yr2 - yl2) * 0.25 > 1.38) continue;

    valid[x] = 1;
  }

  // Group contiguous valid columns into discrete runs (bridging 1-px aliased pinholes if nearly level)
  const rawRuns = [];
  let curRun = null;
  for (let x = 0; x < W; x++) {
    if (!valid[x]) continue;
    if (curRun) {
      const prev = curRun[curRun.length - 1];
      const dx = x - prev.x;
      const dy = Math.abs(topY[x] - prev.y);
      if ((dx === 1 && dy <= maxJumpHalf) || (dx === 2 && dy <= 2 && !pooledMask[x - 1])) {
        if (dx === 2) {
          curRun.push({ x: x - 1, y: 0.5 * (prev.y + topY[x]) });
        }
        curRun.push({ x, y: topY[x] });
        continue;
      }
      rawRuns.push(curRun);
    }
    curRun = [{ x, y: topY[x] }];
  }
  if (curRun) rawRuns.push(curRun);

  // Split extra-wide connected spans (e.g. Arabic ligatures) so the blow-off wave sweeps smoothly left-to-right
  const minRunHalf = Math.max(2, Math.round(fontPx * 0.016));
  const maxSpanHalf = Math.max(22, Math.round(fontPx * 0.42));
  const allRuns = [];
  for (const r of rawRuns) {
    if (r.length < minRunHalf) continue;
    if (r.length <= maxSpanHalf) {
      allRuns.push({ isBowl: false, yFill: 0, pts: r });
      continue;
    }
    const chunks = Math.ceil(r.length / (maxSpanHalf * 0.72));
    let startIdx = 0;
    for (let ci = 0; ci < chunks; ci++) {
      if (ci === chunks - 1) {
        const tail = r.slice(startIdx);
        if (tail.length >= minRunHalf) allRuns.push({ isBowl: false, yFill: 0, pts: tail });
        break;
      }
      const target = Math.round(((ci + 1) / chunks) * r.length);
      const winLo = Math.max(startIdx + minRunHalf, target - 6);
      const winHi = Math.min(r.length - minRunHalf, target + 6);
      let splitAt = target;
      let bestDip = -1e9;
      for (let k = winLo; k <= winHi; k++) {
        // Prefer local low points (larger y) as natural letter/ligature seams
        if (r[k].y > bestDip) {
          bestDip = r[k].y;
          splitAt = k;
        }
      }
      const seg = r.slice(startIdx, splitAt);
      if (seg.length >= minRunHalf) allRuns.push({ isBowl: false, yFill: 0, pts: seg });
      startIdx = splitAt;
    }
  }
  for (const b of bowlRuns) allRuns.push(b);
  allRuns.sort((a, b) => a.pts[0].x - b.pts[0].x);

  const caps = [];
  const basePeakH = Math.max(7.6, Math.min(16.8, fontPx * 0.122));
  const puffSizeScale = lerp(0.80, 1.16, clamp01(fontPx / 120.0));
  const scaleBoost = lerp(0.88, 1.12, clamp01((tubeScale - 0.78) / 0.44));
  const isDay = mode === "day";
  // Pure soft white snow with only a delicate, thin neutral-grey underside shadow (no thick blue band!)
  const underCol = isDay ? "rgba(148, 156, 168, 0.46)" : "rgba(135, 145, 160, 0.42)";
  const dayStrokeCol = "rgba(154, 162, 174, 0.34)";
  const bottomShadowCol = isDay ? "rgba(128, 136, 148, 0.22)" : "rgba(6, 14, 28, 0.36)";
  const nightCrestCol = "rgba(255, 255, 255, 0.96)";

  // Pre-build each cap's organic irregular silhouette and tight bounds, then pack into NEON_SNOW_STRIP_CANVAS once!
  const pending = [];
  let stripTotalW = 4;
  let stripMaxH = 36;

  for (let ci = 0; ci < allRuns.length; ci++) {
    const runObj = allRuns[ci];
    const run = runObj.pts;
    const isBowl = runObj.isBowl;
    const n = run.length;
    // Gentle smoothing (1 pass on bowls to hug tight inner V/U walls accurately; 2 passes on crowns)
    let ys = new Float32Array(n);
    for (let i = 0; i < n; i++) ys[i] = run[i].y;
    const smoothPasses = isBowl ? 1 : 2;
    for (let pass = 0; pass < smoothPasses; pass++) {
      const next = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        const y0 = ys[Math.max(0, i - 2)];
        const y1 = ys[Math.max(0, i - 1)];
        const y2 = ys[i];
        const y3 = ys[Math.min(n - 1, i + 1)];
        const y4 = ys[Math.min(n - 1, i + 2)];
        next[i] = (y0 + 2 * y1 + 3 * y2 + 2 * y3 + y4) / 9.0;
      }
      ys = next;
    }

    const x0 = run[0].x * 2.0;
    const x1 = run[n - 1].x * 2.0 + 2.0;
    const width = Math.max(4.0, x1 - x0);
    let sumY = 0;
    for (let i = 0; i < n; i++) sumY += ys[i] * 2.0;
    const cx = 0.5 * (x0 + x1);
    const cy = sumY / n;

    const rng = makeSnowCapRng(((ci + 1) * 2654435761) ^ (Math.round(cx * 7) * 97) ^ (Math.round(cy * 13) * 31));
    const seedPhase = rng() * Math.PI * 2;
    const widthFactor = lerp(0.54, 1.18, smoothstep(6.0, fontPx * 0.42, width));
    const peakH = basePeakH * widthFactor * lerp(0.86, 1.18, rng());
    const maxOver = Math.min(3.8, width * 0.24);
    const overhangL = isBowl ? 0.4 : lerp(1.3, maxOver, rng());
    const overhangR = isBowl ? 0.4 : lerp(1.3, maxOver, rng());
    const skewDir = lerp(-0.26, 0.26, rng());

    // Randomized soft pillowy snowdrift lobes (plush rounded crests with gentle organic variation)
    const nLobes = width < 20.0 ? 2 : (width < 46.0 ? 3 : 4);
    const lobes = [];
    for (let li = 0; li < nLobes; li++) {
      lobes.push({
        c: (li + 0.24 + rng() * 0.52) / nLobes,
        w: lerp(0.24, 0.38, rng()),
        a: lerp(0.55, 1.05, rng())
      });
    }
    const evalDriftThickness = (u) => {
      const arch = Math.pow(Math.max(0.0, Math.sin(Math.PI * u)), 0.38);
      let lSum = 0.36;
      for (let li = 0; li < lobes.length; li++) {
        const d = (u - lobes[li].c) / lobes[li].w;
        lSum += lobes[li].a * Math.exp(-d * d);
      }
      const lobeFactor = Math.max(0.74, Math.min(1.24, lSum / (0.72 + nLobes * 0.22)));
      const asym = 1.0 + skewDir * (u - 0.5);
      const microBump = 1.0 + 0.08 * Math.sin(u * Math.PI * (nLobes + 1.0) + seedPhase);
      return peakH * arch * asym * lobeFactor * microBump;
    };

    const yFillLocal = runObj.yFill * 2.0 - cy;
    const bowlMoundH = Math.max(2.0, Math.min(4.8, width * 0.10)) * lerp(0.85, 1.15, rng());
    const evalBowlTopAndThickness = (u, syBase) => {
      // Soft pillowy snow surface pooling cleanly inside the concave inner walls (tapers neatly into walls at u=0,1!)
      const wallTaper = Math.pow(Math.max(0.0, Math.sin(Math.PI * u)), 0.55);
      const drift = 1.0 + 0.18 * Math.sin(u * Math.PI * 2.2 + seedPhase);
      const tyRaw = yFillLocal - bowlMoundH * wallTaper * drift;
      const ty = Math.min(syBase - 0.8, tyRaw);
      return { ty, h: Math.max(1.0, syBase - ty) };
    };

    // High-resolution organic vertex strip (7..22 points) for bumpy pillowy mounds & concave bowl pools
    const sampleCount = Math.max(7, Math.min(22, Math.round(width / 3.6) + 1));
    const topPts = [];
    const botPts = [];
    const underTopPts = [];
    const crestPts = [];
    const sinkPx = isBowl ? 1.5 : 1.9;
    let minLX = 1e9, maxLX = -1e9, minLY = 1e9, maxLY = -1e9;
    let maxPoolThickness = 0.0;

    for (let k = 0; k < sampleCount; k++) {
      const u = k / (sampleCount - 1);
      const fi = u * (n - 1);
      const i0 = Math.floor(fi);
      const i1 = Math.min(n - 1, i0 + 1);
      const frac = fi - i0;
      const sx = lerp(x0 - overhangL, x1 + overhangR, u) - cx;
      const syBase = lerp(ys[i0], ys[i1], frac) * 2.0 - cy + sinkPx;
      let ty, by, h;
      if (isBowl) {
        const res = evalBowlTopAndThickness(u, syBase);
        ty = res.ty;
        h = res.h;
        by = syBase + 0.4;
        if (h > maxPoolThickness) maxPoolThickness = h;
      } else {
        h = evalDriftThickness(u);
        const cornerDrape = Math.sin(Math.PI * u);
        const botOffset = 0.4 + 1.3 * Math.max(0.0, Math.sin(u * Math.PI * (nLobes + 0.5) + seedPhase * 0.7)) * cornerDrape;
        ty = syBase - h;
        by = syBase + botOffset;
      }
      if (sx < minLX) minLX = sx;
      if (sx > maxLX) maxLX = sx;
      if (ty < minLY) minLY = ty;
      if (by > maxLY) maxLY = by;

      topPts.push([sx, ty]);
      botPts.push([sx, by]);
      // Delicate thin underside lip (~18-20% of pillow thickness) for soft neutral-grey contact shading
      underTopPts.push([sx, by - h * (isBowl ? 0.22 : 0.18)]);
      if (u >= 0.12 && u <= 0.88) {
        crestPts.push([sx, ty + h * 0.18]);
      }
    }
    const effPeakH = isBowl ? Math.max(5.0, maxPoolThickness) : peakH;

    const buildRibbonPath = (upper, lower) => {
      const p = new Path2D();
      p.moveTo(upper[0][0], upper[0][1]);
      for (let i = 1; i < upper.length - 1; i++) {
        const mx = 0.5 * (upper[i][0] + upper[i + 1][0]);
        const my = 0.5 * (upper[i][1] + upper[i + 1][1]);
        p.quadraticCurveTo(upper[i][0], upper[i][1], mx, my);
      }
      const uLast = upper[upper.length - 1];
      p.lineTo(uLast[0], uLast[1]);
      p.lineTo(lower[lower.length - 1][0], lower[lower.length - 1][1]);
      for (let i = lower.length - 2; i >= 1; i--) {
        const mx = 0.5 * (lower[i][0] + lower[i - 1][0]);
        const my = 0.5 * (lower[i][1] + lower[i - 1][1]);
        p.quadraticCurveTo(lower[i][0], lower[i][1], mx, my);
      }
      p.lineTo(lower[0][0], lower[0][1]);
      p.closePath();
      return p;
    };

    const bodyPath = buildRibbonPath(topPts, botPts);
    const underPath = buildRibbonPath(underTopPts, botPts);
    const crestPath = new Path2D();
    if (crestPts.length >= 2) {
      crestPath.moveTo(crestPts[0][0], crestPts[0][1]);
      for (let i = 1; i < crestPts.length - 1; i++) {
        const mx = 0.5 * (crestPts[i][0] + crestPts[i + 1][0]);
        const my = 0.5 * (crestPts[i][1] + crestPts[i + 1][1]);
        crestPath.quadraticCurveTo(crestPts[i][0], crestPts[i][1], mx, my);
      }
      const cLast = crestPts[crestPts.length - 1];
      crestPath.lineTo(cLast[0], cLast[1]);
    }

    // Progressive left-to-right windward erosion duration (0.16..0.24s)
    const erodeDurSec = lerp(0.16, 0.24, smoothstep(10.0, fontPx * 0.48, width));
    // Scale particle budget proportionally with cap mass & total cap count so 50-cap strings stay < 1.4ms peak!
    const densityScale = allRuns.length > 32 ? Math.max(0.62, 32.0 / allRuns.length) : 1.0;

    // --- Class A: fine lightweight snow powder / tiny flakes scaled to cap snow mass (~380..580 total) ---
    const rawFine = Math.round(lerp(8.5, 22.0, smoothstep(6.0, fontPx * 0.46, width)) * densityScale);
    const nFine = Math.max(6, Math.min(22, rawFine));
    const fines = [];
    for (let pi = 0; pi < nFine; pi++) {
      const relX = clamp01((pi + 0.12 + rng() * 0.76) / nFine);
      const fi = relX * (n - 1);
      const i0 = Math.floor(fi);
      const i1 = Math.min(n - 1, i0 + 1);
      const syBase = lerp(ys[i0], ys[i1], fi - i0) * 2.0 - cy + sinkPx;
      const hHere = isBowl ? evalBowlTopAndThickness(relX, syBase).h : evalDriftThickness(relX);
      const ox = lerp(x0 - overhangL * 0.4, x1 + overhangR * 0.4, relX) - cx;
      const oy = syBase - hHere * (0.15 + rng() * 0.85);
      const kx = lerp(1.45, 2.55, rng());
      const ky = lerp(1.85, 3.10, rng());
      const rKind = rng();
      const spriteIdx = rKind < 0.46 ? 0 : (rKind < 0.78 ? 1 : 2);
      fines.push({
        ox,
        oy,
        spawnOffsetSec: Math.max(0.0, relX * erodeDurSec + lerp(-0.008, 0.024, rng())),
        spawnT: 0.80,
        vx0: lerp(190.0, 440.0, rng()) * scaleBoost,
        kx,
        invKx: 1.0 / kx,
        windX: lerp(55.0, 138.0, rng()),
        vy0: lerp(-132.0, 18.0, rng()),
        ky,
        invKy: 1.0 / ky,
        g: lerp(18.0, 55.0, rng()),
        turbAx: lerp(5.0, 16.0, rng()),
        turbFx: lerp(5.5, 11.4, rng()),
        turbPx: rng() * Math.PI * 2,
        turbAy: lerp(7.0, 22.0, rng()),
        turbFy: lerp(5.2, 10.8, rng()),
        turbPy: rng() * Math.PI * 2,
        lifeSec: lerp(0.86, 1.30, rng()),
        size: lerp(3.4, 7.6, rng()) * puffSizeScale,
        alpha: lerp(0.66, 1.00, rng()),
        sparklePhase: rng() * Math.PI * 2,
        spriteIdx
      });
    }

    // --- Class B: larger irregular tumbling snow clumps scaled to cap width (1..4 per cap) ---
    const rawClumps = width < 14.0 ? 1 : (width < 26.0 ? 2 : (width < 48.0 ? 3 : 4));
    const nClumps = Math.max(1, Math.round(rawClumps * Math.sqrt(densityScale)));
    const clumps = [];
    for (let ki = 0; ki < nClumps; ki++) {
      const relX = clamp01((ki + 0.16 + rng() * 0.68) / nClumps);
      const fi = relX * (n - 1);
      const i0 = Math.floor(fi);
      const i1 = Math.min(n - 1, i0 + 1);
      const syBase = lerp(ys[i0], ys[i1], fi - i0) * 2.0 - cy + sinkPx;
      const hHere = isBowl ? evalBowlTopAndThickness(relX, syBase).h : evalDriftThickness(relX);
      const ox = lerp(x0, x1, relX) - cx;
      const oy = syBase - hHere * (0.35 + rng() * 0.45);
      const kx = lerp(0.42, 0.90, rng());
      const ky = lerp(0.22, 0.45, rng());
      clumps.push({
        ox,
        oy,
        spawnOffsetSec: Math.max(0.0, relX * erodeDurSec + lerp(0.0, 0.020, rng())),
        spawnT: 0.80,
        vx0: lerp(85.0, 185.0, rng()) * scaleBoost,
        kx,
        invKx: 1.0 / kx,
        windX: lerp(10.0, 28.0, rng()),
        vy0: lerp(-56.0, 14.0, rng()),
        ky,
        invKy: 1.0 / ky,
        g: lerp(280.0, 480.0, rng()),
        swayAx: lerp(3.0, 8.5, rng()),
        swayFx: lerp(3.0, 5.4, rng()),
        swayPhase: rng() * Math.PI * 2,
        rot0: rng() * Math.PI * 2,
        rotSpeed: lerp(2.4, 6.2, rng()) * (rng() < 0.5 ? 1.0 : -1.0),
        lifeSec: lerp(1.05, 1.36, rng()),
        size: lerp(9.5, 17.5, rng()) * puffSizeScale,
        alpha: lerp(0.90, 1.00, rng()),
        spriteIdx: Math.floor(rng() * 4)
      });
    }

    const pad = 4;
    const lx0 = Math.floor(minLX - pad);
    const ly0 = Math.floor(minLY - pad);
    const sw = Math.max(8, Math.ceil(maxLX + pad) - lx0);
    const sh = Math.max(8, Math.ceil(maxLY + pad + 2) - ly0);
    const ax = stripTotalW;
    stripTotalW += sw + 4;
    if (sh + 4 > stripMaxH) stripMaxH = sh + 4;

    pending.push({
      cx, cy, width, peakH: effPeakH, erodeDurSec, lx0, ly0, ax, sw, sh, minLY, maxLY, isBowl,
      bodyPath, underPath, crestPath, fines, clumps
    });
  }

  // Bake all organic snow-cap pillows ONCE into NEON_SNOW_STRIP_CANVAS (single fast drawImage per cap during animation!)
  const stripW = Math.max(64, stripTotalW);
  const stripH = Math.max(36, stripMaxH);
  if (NEON_SNOW_STRIP_CANVAS.width < stripW || NEON_SNOW_STRIP_CANVAS.height < stripH) {
    NEON_SNOW_STRIP_CANVAS = makeOffscreen(Math.max(2048, stripW), Math.max(64, stripH));
  }
  const gs = get2d(NEON_SNOW_STRIP_CANVAS);
  gs.setTransform(1, 0, 0, 1, 0, 0);
  gs.clearRect(0, 0, NEON_SNOW_STRIP_CANVAS.width, NEON_SNOW_STRIP_CANVAS.height);

  for (const item of pending) {
    gs.save();
    gs.translate(item.ax - item.lx0, 2 - item.ly0);
    // Subtle soft contact shadow right under the pillow lip
    gs.save();
    gs.translate(0, 1.2);
    gs.fillStyle = bottomShadowCol;
    gs.fill(item.underPath);
    gs.restore();
    // Clean, plush pure soft-white snow pillow body (no blue tint!)
    const capGrad = gs.createLinearGradient(0, item.minLY, 0, item.maxLY);
    capGrad.addColorStop(0.0, "#ffffff");
    capGrad.addColorStop(0.76, "#fcfdff");
    capGrad.addColorStop(1.0, "#f2f4f7");
    gs.fillStyle = capGrad;
    gs.fill(item.bodyPath);
    // Thin delicate neutral-grey underside lip
    gs.fillStyle = underCol;
    gs.fill(item.underPath);
    if (isDay) {
      gs.strokeStyle = dayStrokeCol;
      gs.lineWidth = 0.9;
      gs.lineJoin = "round";
      gs.stroke(item.bodyPath);
    } else {
      gs.strokeStyle = nightCrestCol;
      gs.lineWidth = 1.4;
      gs.lineCap = "round";
      gs.stroke(item.crestPath);
    }
    gs.restore();

    caps.push({
      cx: item.cx,
      cy: item.cy,
      width: item.width,
      peakH: item.peakH,
      isBowl: item.isBowl,
      erodeDurSec: item.erodeDurSec,
      maxDurSec: 1.5,
      tBlow: 0.80,
      ax: item.ax,
      ay: 2,
      sw: item.sw,
      sh: item.sh,
      lx0: item.lx0,
      ly0: item.ly0,
      fines: item.fines,
      clumps: item.clumps
    });
  }

  NEON_SNOW_CAPS = caps;
  syncNeonSnowCapTimings(true);
}

function drawNeonLetterSnowCaps(unclampedActT, neonDx, neonDy) {
  syncNeonSnowCapTimings(false);
  if (!NEON_SNOW_CAPS.length || unclampedActT > neonSnowMaxTEnd) return;

  const spriteSet = currentMode === "day" ? NEON_SNOW_SPRITES.day : NEON_SNOW_SPRITES.night;
  const fineSprites = spriteSet.fines;
  const clumpWhites = spriteSet.clumpWhites;
  const clumpGreys = spriteSet.clumpGreys;
  const fraySprite = spriteSet.fray;
  const strip = NEON_SNOW_STRIP_CANVAS;

  ctx.save();
  ctx.translate(neonDx, NEON_BLIT_Y + neonDy);
  const baseAlpha = ctx.globalAlpha;

  for (let i = 0; i < NEON_SNOW_CAPS.length; i++) {
    const cap = NEON_SNOW_CAPS[i];
    const dt = (unclampedActT - cap.tBlow) * ACT_DURATION_SEC;
    if (dt > cap.maxDurSec) continue;

    if (dt < 0.0) {
      // Resting organic snow pillow seated snugly on top of the letter (subtle aerodynamic tremor right before erosion)
      const preU = dt > -0.08 ? (1.0 + dt / 0.08) : 0.0;
      const shudderX = preU > 0.0 ? preU * preU * 1.3 : 0.0;
      ctx.globalAlpha = baseAlpha;
      ctx.drawImage(strip, cap.ax, cap.ay, cap.sw, cap.sh, cap.cx + cap.lx0 + shudderX, cap.cy + cap.ly0, cap.sw, cap.sh);
      continue;
    }

    // 1) Progressive windward erosion: strip cap from left edge -> right while gently compressing remaining height
    const erodeU = dt / cap.erodeDurSec;
    if (erodeU < 1.0) {
      const cutFrac = erodeU * (0.86 + 0.14 * erodeU);
      const cutPx = Math.floor(cutFrac * cap.sw);
      const remW = cap.sw - cutPx;
      if (remW >= 2) {
        const scY = 1.0 - 0.38 * erodeU * erodeU;
        const dstH = cap.sh * scY;
        const baseBottomY = cap.cy + cap.ly0 + cap.sh;
        const nudgeX = erodeU * 3.2;
        const capAlpha = baseAlpha * (1.0 - smoothstep(0.76, 1.0, erodeU));
        if (capAlpha > 0.015) {
          ctx.globalAlpha = capAlpha;
          ctx.drawImage(
            strip,
            cap.ax + cutPx, cap.ay, remW, cap.sh,
            cap.cx + cap.lx0 + cutPx + nudgeX, baseBottomY - dstH, remW, dstH
          );
          // Soft fraying snow-mist puff right at the active windward stripping edge
          if (erodeU > 0.04 && erodeU < 0.92) {
            const fraySz = Math.max(10.0, cap.peakH * 1.55) * (1.0 - 0.35 * erodeU);
            ctx.globalAlpha = capAlpha * 0.72;
            ctx.drawImage(
              fraySprite,
              cap.cx + cap.lx0 + cutPx + nudgeX - fraySz * 0.42,
              baseBottomY - dstH * 0.56 - fraySz * 0.5,
              fraySz,
              fraySz
            );
          }
        }
      }
    }

    // 2) Class A: hundreds of lightweight fine snow flakes / powder spraying far right with drag & Math.sin turbulence
    const fines = cap.fines;
    for (let j = 0; j < fines.length; j++) {
      const p = fines[j];
      const pt = (unclampedActT - p.spawnT) * ACT_DURATION_SEC;
      if (pt <= 0.0 || pt >= p.lifeSec) continue;
      const lifeU = pt / p.lifeSec;
      const fadeIn = pt < 0.032 ? (pt / 0.032) : 1.0;
      const fadeOut = 1.0 - smoothstep(0.56, 1.0, lifeU);
      const sparkle = 0.84 + 0.16 * Math.sin(pt * 15.0 + p.sparklePhase);
      const a = baseAlpha * p.alpha * fadeIn * fadeOut * sparkle;
      if (a <= 0.014) continue;

      const oneMinusExpX = 1.0 - Math.exp(-p.kx * pt);
      const dx = p.vx0 * oneMinusExpX * p.invKx + p.windX * pt;
      const oneMinusExpY = 1.0 - Math.exp(-p.ky * pt);
      const dy = p.vy0 * oneMinusExpY * p.invKy + p.g * p.invKy * (pt - oneMinusExpY * p.invKy);
      const turbEnv = (pt < 0.32 ? (pt / 0.32) : 1.0) / (1.0 + 0.45 * pt);
      const tx = p.turbAx * Math.sin(pt * p.turbFx + p.turbPx) * turbEnv;
      const ty = p.turbAy * Math.sin(pt * p.turbFy + p.turbPy) * turbEnv;

      const px = cap.cx + p.ox + dx + tx;
      const py = cap.cy + p.oy + dy + ty;
      const spr = fineSprites[p.spriteIdx];
      ctx.globalAlpha = a;
      if (p.spriteIdx === 2) {
        const sw = p.size * (1.15 + lifeU * 0.25);
        const sh = sw * (10.0 / 18.0);
        ctx.drawImage(spr, px - sw * 0.5, py - sh * 0.5, sw, sh);
      } else {
        const sz = p.size * (1.0 - lifeU * 0.22);
        ctx.drawImage(spr, px - sz * 0.5, py - sz * 0.5, sz, sz);
      }
    }

    // 3) Class B: larger irregular tumbling snow clumps arcing rightward & DOWNWARD under real gravity;
    //    clumps shrink progressively (1.0 -> 0.32) as they fly and their thin neutral-grey underside fades to 0 quickly!
    const clumps = cap.clumps;
    for (let j = 0; j < clumps.length; j++) {
      const p = clumps[j];
      const pt = (unclampedActT - p.spawnT) * ACT_DURATION_SEC;
      if (pt <= 0.0 || pt >= p.lifeSec) continue;
      const lifeU = pt / p.lifeSec;
      const fadeIn = pt < 0.035 ? (pt / 0.035) : 1.0;
      const fadeOut = 1.0 - smoothstep(0.66, 1.0, lifeU);
      const a = baseAlpha * p.alpha * fadeIn * fadeOut;
      if (a <= 0.015) continue;

      const oneMinusExpX = 1.0 - Math.exp(-p.kx * pt);
      const dx = p.vx0 * oneMinusExpX * p.invKx + p.windX * pt;
      const oneMinusExpY = 1.0 - Math.exp(-p.ky * pt);
      const dy = p.vy0 * oneMinusExpY * p.invKy + p.g * p.invKy * (pt - oneMinusExpY * p.invKy);
      const swayX = p.swayAx * Math.sin(pt * p.swayFx + p.swayPhase) * (1.0 - Math.exp(-pt * 3.5));

      const px = cap.cx + p.ox + dx + swayX;
      const py = cap.cy + p.oy + dy;
      const shrinkScale = lerp(1.0, 0.32, Math.pow(lifeU, 0.85));
      const sz = p.size * shrinkScale;
      const half = sz * 0.5;
      const greyEnv = 1.0 - smoothstep(0.0, 0.28, lifeU);

      ctx.save();
      ctx.globalAlpha = a;
      ctx.translate(px, py);
      ctx.rotate(p.rot0 + p.rotSpeed * pt);
      ctx.drawImage(clumpWhites[p.spriteIdx], -half, -half, sz, sz);
      if (greyEnv > 0.02) {
        ctx.globalAlpha = a * greyEnv;
        ctx.drawImage(clumpGreys[p.spriteIdx], -half, -half, sz, sz);
      }
      ctx.restore();
    }
  }

  ctx.restore();
}
const NEON_BLIT_Y = 150; // NEON_BLIT_Y (150) + local y (210) = 360.0 (exact Upper-Third horizontal line!)
let neonAlignMode = "on-line"; // "on-line" (baseline sits ON y=360) | "mid-line" (optical center on y=360)
const VALID_BACKINGS = ["contour", "rect", "none"];
let neonBackingMode = "contour";

function measureNeonSegments(g, parts, fontPx) {
  const heartW = fontPx * 0.90;
  const gapPx = fontPx * 0.06;
  const segs = [];
  let totalW = 0;
  for (const part of parts) {
    if (part === "❤️" || part === "❤" || part === "♥" || part === "♡") {
      const w = heartW + gapPx * 2;
      segs.push({ isHeart: true, w });
      totalW += w;
    } else {
      const mw = g.measureText(part).width;
      segs.push({ isHeart: false, text: part, w: mw });
      totalW += mw;
    }
  }
  return { segs, totalW, heartW, gapPx };
}

const DEFAULT_GREETING_BY_LANG = {
  "eng-us": "Happy Winter, World!",
  "ru-ru":  "Здравствуй, зима!",
  "fr-fr":  "Bonjour l'hiver !",
  "ch-ch":  "你好，冬天！",
  "es-es":  "¡Hola, invierno!"
};
const ALL_DEFAULT_GREETINGS = Object.values(DEFAULT_GREETING_BY_LANG);
const DEFAULT_GREETING_TEXT = DEFAULT_GREETING_BY_LANG["eng-us"];

function getDefaultGreetingForLang(langCode) {
  return DEFAULT_GREETING_BY_LANG[langCode] || DEFAULT_GREETING_TEXT;
}

function isAnyDefaultGreeting(rawText) {
  const trimmed = (rawText || "").trim();
  return !trimmed || ALL_DEFAULT_GREETINGS.includes(trimmed);
}

function bakeNeonSignCanvas(rawText, mode) {
  const c = NEON_SIGN_CANVAS;
  const g = get2d(c);
  g.clearRect(0, 0, c.width, c.height);

  // Strip stray U+FE0F variation selectors except immediately after heart glyphs (lookbehind-free for Safari — Ticket #28)
  const cleanedText = (rawText || "").replace(/([❤♥♡])?\uFE0F/g, (_, heartGlyph) => heartGlyph ? heartGlyph + "\uFE0F" : "");
  const fallbackText = typeof currentLang === "string" ? getDefaultGreetingForLang(currentLang) : DEFAULT_GREETING_TEXT;
  const safeText = cleanedText.trim() ? cleanedText : fallbackText;
  const parts = safeText.split(/(❤️|❤|♥|♡)/g).filter(Boolean);

  // Full HD 1920x1080 dynamic typography sizing:
  //   Safe side margins = 80px left & right -> 1760px working width (1716px core + 44px warm neon glow halo)
  //   Clamped to [50 .. 132] px so short greetings don't overpower the scene and long greetings never wrap or clip!
  const SAFE_MARGIN_X = 80;
  const MAX_WORKING_W = 1920 - SAFE_MARGIN_X * 2; // 1760 px
  const MAX_CORE_TEXT_W = MAX_WORKING_W - 44;     // 1716 px
  const MAX_FONT_PX = 132;
  const MIN_FONT_PX = 50;

  const NEON_FONT_TAIL = "ui-rounded, 'SF Pro Rounded', 'PingFang SC', 'Hiragino Sans GB', 'Noto Sans CJK SC', 'Microsoft YaHei', system-ui, sans-serif";
  g.font = `600 100px 'Quicksand', 'Nunito', ${NEON_FONT_TAIL}`;
  const refMeas = measureNeonSegments(g, parts, 100);
  const fittedPx = Math.floor(100 * (MAX_CORE_TEXT_W / Math.max(1, refMeas.totalW)));
  const fontPx = Math.max(MIN_FONT_PX, Math.min(MAX_FONT_PX, fittedPx));
  const useNunito = fontPx < 82;

  g.font = useNunito
    ? `700 ${fontPx}px 'Nunito', 'Quicksand', ${NEON_FONT_TAIL}`
    : `600 ${fontPx}px 'Quicksand', 'Nunito', ${NEON_FONT_TAIL}`;
  g.textBaseline = "alphabetic";
  g.lineJoin = "round";
  g.lineCap = "round";

  const { segs, totalW, heartW, gapPx } = measureNeonSegments(g, parts, fontPx);

  // Centered horizontally (x = 960); by default baseline rests ON the Upper-Third line (y = 360 -> local y = 210) so it never presses down on the bird!
  const startX = Math.max(SAFE_MARGIN_X, 960 - totalW * 0.5);
  const baseY = neonAlignMode === "on-line" ? 210 : (210 + fontPx * 0.355);
  const tubeScale = Math.max(0.78, Math.min(1.22, fontPx / 106));

  const elMeta = document.getElementById("typo-meta");
  if (elMeta) {
    const tr = getUiDict();
    const familyName = useNunito ? "Nunito 700" : "Quicksand 600";
    const posLabel = neonAlignMode === "on-line" ? tr.baseY360 : tr.centerY360;
    elMeta.textContent = `${familyName} · ${fontPx} px · ${tr.widthWord} ${Math.round(totalW)} / ${MAX_WORKING_W} px · ${posLabel}`;
  }

  function strokeAllGlyphsOn(targetCtx, lineW, strokeCol) {
    const scaledW = lineW * tubeScale;
    targetCtx.strokeStyle = strokeCol;
    let curX = startX;
    for (const sg of segs) {
      if (sg.isHeart) {
        const sc = heartW / 36.0;
        targetCtx.save();
        targetCtx.translate(curX + gapPx, baseY - fontPx * 0.77);
        targetCtx.scale(sc, sc);
        targetCtx.lineWidth = scaledW / sc;
        targetCtx.stroke(NEON_HEART_OUTER);
        targetCtx.lineWidth = (scaledW * 0.82) / sc;
        targetCtx.stroke(NEON_HEART_INNER);
        targetCtx.restore();
      } else {
        targetCtx.lineWidth = scaledW;
        targetCtx.strokeText(sg.text, curX, baseY);
      }
      curX += sg.w;
    }
  }

  function fillAllGlyphsOn(targetCtx, fillCol) {
    targetCtx.fillStyle = fillCol;
    let curX = startX;
    for (const sg of segs) {
      if (sg.isHeart) {
        const sc = heartW / 36.0;
        targetCtx.save();
        targetCtx.translate(curX + gapPx, baseY - fontPx * 0.77);
        targetCtx.scale(sc, sc);
        targetCtx.fill(NEON_HEART_RING, "evenodd");
        targetCtx.restore();
      } else {
        targetCtx.fillText(sg.text, curX, baseY);
      }
      curX += sg.w;
    }
  }

  const gUnlit = get2d(NEON_UNLIT_CANVAS);
  const gCore  = get2d(NEON_CORE_CANVAS);
  const gHalo  = get2d(NEON_HALO_CANVAS);
  const gBloom = get2d(NEON_BLOOM_CANVAS);
  for (const sub of [gUnlit, gCore, gHalo, gBloom]) {
    sub.clearRect(0, 0, c.width, c.height);
    sub.font = g.font;
    sub.textBaseline = "alphabetic";
    sub.lineJoin = "round";
    sub.lineCap = "round";
    sub.miterLimit = 2;
  }

  // -------------------------------------------------------------------------
  // OPTIONAL ACRYLIC / GLASS BACKING PLATE ("contour" | "rect") + CUT-EDGE REFRACTION
  //   - Unlit state: cool translucent beveled glass plate adding physical convexity & weight
  //   - Lit state: total-internal-reflection warm champagne rim lights up along the cut glass edge!
  // -------------------------------------------------------------------------
  if (neonBackingMode !== "none") {
    const padR = Math.round(fontPx * 0.30); // ~40px contour margin at 132px
    const plateFillMask = NEON_PLATE_SCRATCH_A;
    const plateEdgeMask = NEON_PLATE_SCRATCH_B;
    const gf = get2d(plateFillMask);
    const ge = get2d(plateEdgeMask);
    gf.clearRect(0, 0, c.width, c.height);
    ge.clearRect(0, 0, c.width, c.height);

    const drawUnifiedSkeleton = (ctxTarget, extraExpandPx) => {
      ctxTarget.font = g.font;
      ctxTarget.textBaseline = "alphabetic";
      ctxTarget.lineJoin = "round";
      ctxTarget.lineCap = "round";
      ctxTarget.miterLimit = 1.6;
      ctxTarget.fillStyle = "#ffffff";
      ctxTarget.strokeStyle = "#ffffff";

      if (neonBackingMode === "rect") {
        const rx = startX - padR * 1.15 - extraExpandPx;
        const ry = baseY - fontPx * 0.86 - padR * 0.72 - extraExpandPx;
        const rw = totalW + padR * 2.30 + extraExpandPx * 2;
        const rh = fontPx * 1.06 + padR * 1.44 + extraExpandPx * 2;
        ctxTarget.beginPath();
        ctxTarget.roundRect(rx, ry, rw, rh, Math.max(12, 24 + extraExpandPx));
        ctxTarget.fill();
        return;
      }

      // "contour": True Euclidean round CNC-routed acrylic silhouette (8-angle disk dilation -> zero miter flats on N/M/x!)
      const dilateW = Math.max(12, padR * 2 + extraExpandPx * 2 - 12);
      const diskR = 6.0;
      const offsets = [[0,0]];
      for (let k = 0; k < 8; k++) {
        const a = (k * Math.PI) / 4;
        offsets.push([Math.cos(a) * diskR, Math.sin(a) * diskR]);
      }
      for (const [ox, oy] of offsets) {
        let curX = startX + ox;
        const by = baseY + oy;
        for (const sg of segs) {
          if (sg.isHeart) {
            const sc = heartW / 36.0;
            ctxTarget.save();
            ctxTarget.translate(curX + gapPx, by - fontPx * 0.77);
            ctxTarget.scale(sc, sc);
            ctxTarget.lineWidth = dilateW / sc;
            ctxTarget.stroke(NEON_HEART_OUTER);
            ctxTarget.fill(NEON_HEART_OUTER);
            ctxTarget.restore();
          } else {
            ctxTarget.lineWidth = dilateW;
            ctxTarget.strokeText(sg.text, curX, by);
            ctxTarget.fillText(sg.text, curX, by);
          }
          curX += sg.w;
        }
      }
      // Smooth x-height bridge connecting words & punctuation into a single continuous acrylic plate
      const bridgeY = baseY - fontPx * 0.30;
      ctxTarget.beginPath();
      ctxTarget.moveTo(startX + fontPx * 0.14, bridgeY);
      ctxTarget.lineTo(startX + totalW - fontPx * 0.14, bridgeY);
      ctxTarget.lineWidth = fontPx * 0.44 + (padR * 2 + extraExpandPx * 2) * 0.76;
      ctxTarget.stroke();
    };

    // 1) Solid unified acrylic plate mask in plateFillMask
    drawUnifiedSkeleton(gf, 0);

    // 2) Exact 1.8px outer beveled cut-edge shell via Minkowski difference (0 internal letter seams!)
    drawUnifiedSkeleton(ge, 0);
    ge.save();
    ge.globalCompositeOperation = "destination-out";
    drawUnifiedSkeleton(ge, -1.8);
    ge.restore();

    const tintMask = (maskCanvas, col) => {
      const tmp = makeOffscreen(c.width, c.height);
      const gt = get2d(tmp);
      gt.drawImage(maskCanvas, 0, 0);
      gt.globalCompositeOperation = "source-in";
      gt.fillStyle = col;
      gt.fillRect(0, 0, c.width, c.height);
      return tmp;
    };

    // Build an optical 1/r tube-proximity light field so the acrylic cut-edge glows strongest right near the lit neon bends
    // and fades naturally in empty word gaps & far rectangle corners (real light-pipe physics, never a uniform sticker border!)
    const lightField = makeOffscreen(c.width, c.height);
    const glf = get2d(lightField);
    glf.font = g.font;
    glf.textBaseline = "alphabetic";
    glf.lineJoin = "round";
    glf.lineCap = "round";
    // Base 22% ambient glass rim everywhere + strong 100% proximity bloom near actual neon tubes
    glf.fillStyle = "rgba(255, 255, 255, 0.20)";
    glf.fillRect(0, 0, c.width, c.height);
    for (const [bPx, lwPx, alphaVal] of [[34, 18, 0.85], [18, 10, 0.95]]) {
      glf.save();
      glf.shadowColor = `rgba(255, 255, 255, ${alphaVal})`;
      glf.shadowBlur = bPx;
      strokeAllGlyphsOn(glf, lwPx, `rgba(255, 255, 255, ${alphaVal * 0.55})`);
      glf.restore();
    }

    // A) BAKE UNLIT CRYSTAL-CLEAR GLASS PLATE INTO gUnlit (ultra-transparent, airy frost sheen — zero muddy grey!):
    const unlitBodyCol  = mode === "day" ? "rgba(255, 255, 255, 0.18)" : "rgba(235, 238, 245, 0.055)";
    const unlitSheenCol = mode === "day" ? "rgba(240, 249, 255, 0.10)" : "rgba(255, 250, 242, 0.03)";
    const unlitEdgeCol  = mode === "day" ? "rgba(255, 255, 255, 0.62)" : "rgba(236, 238, 244, 0.28)";
    const tintedUnlitBody  = tintMask(plateFillMask, unlitBodyCol);
    const tintedUnlitSheen = tintMask(plateFillMask, unlitSheenCol);
    const tintedUnlitEdge  = tintMask(plateEdgeMask, unlitEdgeCol);

    gUnlit.save();
    gUnlit.shadowColor = mode === "day" ? "rgba(30, 64, 110, 0.075)" : "rgba(2, 6, 20, 0.28)";
    gUnlit.shadowBlur = 14;
    gUnlit.shadowOffsetY = 5;
    gUnlit.drawImage(tintedUnlitBody, 0, 0);
    gUnlit.restore();
    gUnlit.drawImage(tintedUnlitSheen, 0, 0);
    gUnlit.drawImage(tintedUnlitEdge, 0, 0);

    // B) BAKE LIT CRYSTAL GLASS INTO gHalo & PROXIMITY-MODULATED CUT-EDGE REFRACTION INTO gCore!
    const litPlateBodyCol = mode === "day" ? "rgba(255, 253, 248, 0.20)" : "rgba(255, 214, 148, 0.042)";
    const litPlateWarmCol = mode === "day" ? "rgba(255, 232, 185, 0.12)" : "rgba(255, 168, 48, 0.045)";
    const litEdgeCoreCol  = mode === "day" ? "rgba(255, 252, 240, 0.95)" : "rgba(255, 242, 206, 0.96)";
    const tintedLitBody = tintMask(plateFillMask, litPlateBodyCol);
    const tintedLitWarm = tintMask(plateFillMask, litPlateWarmCol);
    const tintedLitEdge = tintMask(plateEdgeMask, litEdgeCoreCol);
    // Modulate lit edge by real tube-proximity light field!
    const gte = get2d(tintedLitEdge);
    gte.globalCompositeOperation = "destination-in";
    gte.drawImage(lightField, 0, 0);
    // Keep delicate ambient bevel underneath (warm champagne in Night so zero cold blue creeps onto the lit plate!)
    const litBaseBevel = mode === "day"
      ? tintedUnlitEdge
      : tintMask(plateEdgeMask, "rgba(255, 222, 166, 0.30)");
    gCore.drawImage(litBaseBevel, 0, 0);

    gHalo.save();
    gHalo.shadowColor = mode === "day" ? "rgba(30, 64, 110, 0.08)" : "rgba(2, 6, 20, 0.30)";
    gHalo.shadowBlur = 14;
    gHalo.shadowOffsetY = 5;
    gHalo.drawImage(tintedLitBody, 0, 0);
    gHalo.restore();
    gHalo.drawImage(tintedLitWarm, 0, 0);

    // Glowing beveled edge (lights up & blinks synchronously with the plasma tube via gCore!)
    gCore.save();
    gCore.shadowColor = mode === "day" ? "rgba(251, 191, 36, 0.50)" : "rgba(255, 174, 42, 0.78)";
    gCore.shadowBlur = 7;
    gCore.drawImage(tintedLitEdge, 0, 0);
    gCore.restore();

    // C) BAKE 120% OVEREXPOSURE GLASS-PLATE INTERNAL SCATTER & EDGE FLARE INTO gBloom!
    const bloomPlateCol = mode === "day" ? "rgba(245, 166, 35, 0.16)" : "rgba(255, 210, 135, 0.16)";
    const bloomEdgeCol  = mode === "day" ? "rgba(255, 250, 232, 0.92)" : "rgba(255, 253, 244, 0.95)";
    const tintedBloomPlate = tintMask(plateFillMask, bloomPlateCol);
    const tintedBloomEdge  = tintMask(plateEdgeMask, bloomEdgeCol);
    gBloom.save();
    gBloom.shadowColor = mode === "day" ? "rgba(234, 138, 12, 0.48)" : "rgba(255, 170, 48, 0.58)";
    gBloom.shadowBlur = 32;
    gBloom.drawImage(tintedBloomPlate, 0, 0);
    gBloom.shadowColor = mode === "day" ? "rgba(245, 172, 38, 0.85)" : "rgba(255, 236, 188, 0.85)";
    gBloom.shadowBlur = 14;
    gBloom.drawImage(tintedBloomEdge, 0, 0);
    gBloom.restore();
  }

  // Physical unlit bent-glass tubes (neutral warm-frosted phosphor glass, avoiding pale cold blue in Night mode)
  const unlitPasses = mode === "day"
    ? [
        { blur: 9, col: "rgba(30, 58, 95, 0.24)",  ox: 0, oy: 4, lw: 2.8, tube: "rgba(51, 78, 112, 0.22)" },
        { blur: 0, col: "transparent",             ox: 0, oy: 0, lw: 2.6, tube: "rgba(68, 96, 130, 0.44)" },
        { blur: 0, col: "transparent",             ox: 0, oy: 0, lw: 1.4, tube: "rgba(248, 251, 255, 0.68)" }
      ]
    : [
        { blur: 9, col: "rgba(2, 6, 23, 0.62)",    ox: 0, oy: 4, lw: 2.8, tube: "rgba(18, 24, 38, 0.32)" },
        { blur: 0, col: "transparent",             ox: 0, oy: 0, lw: 2.4, tube: "rgba(222, 224, 230, 0.54)" },
        { blur: 0, col: "transparent",             ox: 0, oy: 0, lw: 1.25, tube: "rgba(252, 249, 242, 0.52)" }
      ];

  for (const p of unlitPasses) {
    gUnlit.save();
    gUnlit.shadowColor = p.col; gUnlit.shadowBlur = p.blur; gUnlit.shadowOffsetX = p.ox; gUnlit.shadowOffsetY = p.oy;
    strokeAllGlyphsOn(gUnlit, p.lw, p.tube);
    gUnlit.restore();
  }

  // In Night mode, block the dark blue night sky inside the hollow glyph channels with warm amber-gold
  // plasma scatter (~72% warm opacity) while keeping the #FFFDF7 outer/inner double-tube walls crisp & distinct!
  if (mode !== "day") {
    gHalo.save();
    gHalo.shadowColor = "rgba(255, 132, 0, 0.86)";
    gHalo.shadowBlur = 26;
    fillAllGlyphsOn(gHalo, "rgba(244, 146, 16, 0.56)");
    gHalo.restore();

    gCore.save();
    gCore.shadowColor = "rgba(255, 184, 68, 0.85)";
    gCore.shadowBlur = 5;
    fillAllGlyphsOn(gCore, "rgba(255, 204, 118, 0.34)");
    gCore.restore();

    gBloom.save();
    gBloom.shadowColor = "rgba(255, 156, 20, 0.95)";
    gBloom.shadowBlur = 36;
    fillAllGlyphsOn(gBloom, "rgba(255, 234, 186, 0.72)");
    gBloom.restore();
  }

  const haloPasses = mode === "day"
    ? [
        { blur: 14, col: "rgba(37, 78, 130, 0.16)",  ox: 0, oy: 4, lw: 2.8, tube: "rgba(255, 248, 235, 0.25)" },
        { blur: 42, col: "rgba(245, 158, 11, 0.65)", ox: 0, oy: 0, lw: 3.5, tube: "rgba(255, 198, 105, 0.50)" },
        { blur: 18, col: "rgba(251, 191, 36, 0.88)", ox: 0, oy: 0, lw: 3.0, tube: "rgba(255, 232, 188, 0.72)" }
      ]
    : [
        { blur: 56, col: "rgba(255, 124, 0, 0.76)",  ox: 0, oy: 0, lw: 4.4, tube: "rgba(255, 152, 24, 0.74)" },
        { blur: 28, col: "rgba(255, 166, 34, 0.92)", ox: 0, oy: 0, lw: 3.5, tube: "rgba(255, 196, 88, 0.88)" },
        { blur: 12, col: "rgba(255, 208, 112, 0.98)",ox: 0, oy: 0, lw: 2.9, tube: "rgba(255, 236, 184, 0.95)" }
      ];

  const corePasses = mode === "day"
    ? [
        { blur:  7, col: "rgba(255, 220, 160, 0.98)",ox: 0, oy: 0, lw: 2.6, tube: "#FFF9F0" },
        { blur:  0, col: "transparent",              ox: 0, oy: 0, lw: 2.2, tube: "#FFFDF8" }
      ]
    : [
        { blur:  7, col: "rgba(255, 194, 90, 1.00)", ox: 0, oy: 0, lw: 2.7, tube: "#FFE8BE" },
        { blur:  0, col: "transparent",              ox: 0, oy: 0, lw: 2.2, tube: "#FFFDF7" }
      ];

  for (const p of haloPasses) {
    gHalo.save();
    gHalo.shadowColor = p.col; gHalo.shadowBlur = p.blur; gHalo.shadowOffsetX = p.ox; gHalo.shadowOffsetY = p.oy;
    strokeAllGlyphsOn(gHalo, p.lw, p.tube);
    gHalo.restore();
  }
  for (const p of corePasses) {
    gCore.save();
    gCore.shadowColor = p.col; gCore.shadowBlur = p.blur; gCore.shadowOffsetX = p.ox; gCore.shadowOffsetY = p.oy;
    strokeAllGlyphsOn(gCore, p.lw, p.tube);
    gCore.restore();
  }

  // Pre-bake 120% stroboscopic overexposure bloom & wide diffused halation veil into NEON_BLOOM_CANVAS
  const bloomPasses = mode === "day"
    ? [
        { blur: 78, col: "rgba(234, 128, 8, 0.72)",   lw: 4.8, tube: "rgba(255, 190, 76, 0.42)" },
        { blur: 32, col: "rgba(245, 168, 28, 0.88)",  lw: 3.6, tube: "rgba(255, 232, 176, 0.72)" },
        { blur: 12, col: "rgba(255, 244, 214, 0.98)", lw: 3.0, tube: "#FFFFFF" }
      ]
    : [
        { blur: 86, col: "rgba(255, 145, 16, 0.86)",  lw: 5.8, tube: "rgba(255, 180, 68, 0.44)" },
        { blur: 40, col: "rgba(255, 212, 128, 0.95)", lw: 4.2, tube: "rgba(255, 238, 195, 0.75)" },
        { blur: 15, col: "rgba(255, 252, 240, 1.00)", lw: 3.3, tube: "#FFFFFF" }
      ];
  for (const p of bloomPasses) {
    gBloom.save();
    gBloom.shadowColor = p.col;
    gBloom.shadowBlur = p.blur;
    strokeAllGlyphsOn(gBloom, p.lw, p.tube);
    gBloom.restore();
  }

  // Combined steady-state 100% canvas for single-blit rendering once fully lit!
  g.drawImage(NEON_HALO_CANVAS, 0, 0);
  g.drawImage(NEON_CORE_CANVAS, 0, 0);

  // Tight non-empty bounding box inside 1920x420 NEON_*_CANVAS (including 86px bloom + glass plate pad)
  // so multi-layer neon ignition blinks skip blending 50-75% empty transparent sky pixels!
  const padHaloX = Math.ceil(fontPx * 0.48 + 132);
  const padHaloY = Math.ceil(fontPx * 0.36 + 124);
  const bx0 = Math.max(0, Math.floor(startX - padHaloX));
  const bx1 = Math.min(c.width, Math.ceil(startX + totalW + padHaloX));
  const by0 = Math.max(0, Math.floor(baseY - fontPx * 0.92 - padHaloY));
  const by1 = Math.min(c.height, Math.ceil(baseY + fontPx * 0.30 + padHaloY));
  neonBlitBox = { x: bx0, y: by0, w: Math.max(1, bx1 - bx0), h: Math.max(1, by1 - by0) };

  // Bake universal letter-top snow caps from half-res glyph alpha mask (works for ANY script, heart, or emoji!)
  bakeNeonLetterSnowCaps(fontPx, tubeScale, baseY, mode, (gm) => {
    gm.font = g.font;
    gm.textBaseline = "alphabetic";
    gm.lineJoin = "round";
    gm.lineCap = "round";
    gm.miterLimit = 2;
    fillAllGlyphsOn(gm, "#ffffff");
    strokeAllGlyphsOn(gm, 2.8, "#ffffff");
  });
}
let neonBlitBox = { x: 0, y: 0, w: 1920, h: 420 };

function blitCroppedNeonCanvas(srcCanvas, dstOffX, dstOffY) {
  const nb = neonBlitBox;
  ctx.drawImage(srcCanvas, nb.x, nb.y, nb.w, nb.h, dstOffX + nb.x, dstOffY + nb.y, nb.w, nb.h);
}

const SNOW_CAP_PATH = new Path2D("M -40 1085 L -40 965 C 140 925, 310 985, 510 950 C 710 915, 890 975, 1110 945 C 1320 915, 1540 975, 1730 940 C 1840 920, 1910 945, 1960 955 L 1960 1085 Z");

// ============================================================================
// 3RD-PLANE LARGE RIGHT-EDGE WINTER TREE & INTEGRATED PERCH BOUGH
//   - Independent offscreen sprite layer (easy to scale/reposition around the bird's perch!)
//   - Hugged tight to the right wall (x = 1840..1940), behind foreground ferns, same plane as bird!
//   - The bird's perch bough grows organically out of a flared bark collar on this trunk and passes
//     through the exact talon grip point (1374.9, 689.2 top snow / 699.8 centerline) WITHOUT moving the bird!
//   - Graceful bare winter branches arch into the upper-right sky above the glass neon sign.
// ============================================================================
const RIGHT_TREE_PAD_X = 20;
const RIGHT_TREE_PAD_Y = 40;
const RIGHT_TREE_ANCHOR = { x: 1374.9, y: 699.8, scaleX: 1.0, scaleY: 1.0 };

function bakeRightPerchTree(mode) {
  const c = makeOffscreen(1920 + RIGHT_TREE_PAD_X + 60, 1080 + RIGHT_TREE_PAD_Y * 2); // 2000 x 1160 overscanned for parallax!
  const g = get2d(c);
  g.save();
  g.translate(RIGHT_TREE_PAD_X, RIGHT_TREE_PAD_Y);
  const isDay = mode === "day";

  // Multi-faceted Eyvind-Earle winter slate-bark palette matching the distant left tree (slightly richer for 3rd-plane proximity; 0% green!)
  const barkShadow = isDay ? "#273749" : "#050c19";
  const barkMid    = isDay ? "#3c5168" : "#0e1f38";
  const barkLit    = isDay ? "#56708c" : "#1c385e";
  const snowTopCol = isDay ? "#f8fcff" : "#a8caec";
  const snowRimCol = isDay ? "#c7dcf0" : "#4b73a3";

  // Sample multi-point cubic centerline with smooth radius, organic crotch flare, & faceted gouache bark ribbons
  // trunkLeftEdgeFn(y) prevents snow caps from ever poking inside the vertical trunk silhouette!
  function trunkLeftEdgeAt(y) {
    // Approximate left bark contour of the massive right-edge trunk
    return 1842 + 22 * clamp01((900 - y) / 900);
  }

  function evalCubicLimb(p0, p1, p2, p3, r0, r1, flare0, snowScale, drawLit = true) {
    const N = 36;
    const pts = [];
    for (let i = 0; i <= N; i++) {
      const t = i / N;
      const mt = 1 - t;
      const x = mt*mt*mt*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t*t*t*p3[0];
      const y = mt*mt*mt*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t*t*t*p3[1];
      const dx = 3*mt*mt*(p1[0]-p0[0]) + 6*mt*t*(p2[0]-p1[0]) + 3*t*t*(p3[0]-p2[0]);
      const dy = 3*mt*mt*(p1[1]-p0[1]) + 6*mt*t*(p2[1]-p1[1]) + 3*t*t*(p3[1]-p2[1]);
      const len = Math.hypot(dx, dy) || 1;
      let nx = -dy / len, ny = dx / len;
      if (nx * (-0.75) + ny * (-0.66) < 0) { nx = -nx; ny = -ny; }

      let unx = -dy / len, uny = dx / len;
      if (uny > 0) { unx = -unx; uny = -uny; }
      const horizness = Math.abs(dx) / len;

      const collar = 1.0 + flare0 * Math.pow(1 - t, 3.6);
      const r = Math.max(0.55, lerp(r0, r1, Math.pow(t, 0.86)) * collar);
      pts.push({ t, x, y, nx, ny, unx, uny, horizness, r });
    }

    // 1) Full shadow bark silhouette
    g.fillStyle = barkShadow;
    g.beginPath();
    g.moveTo(pts[0].x - pts[0].nx * pts[0].r, pts[0].y - pts[0].ny * pts[0].r);
    for (let i = 1; i <= N; i++) g.lineTo(pts[i].x - pts[i].nx * pts[i].r, pts[i].y - pts[i].ny * pts[i].r);
    for (let i = N; i >= 0; i--) g.lineTo(pts[i].x + pts[i].nx * pts[i].r, pts[i].y + pts[i].ny * pts[i].r);
    g.closePath();
    g.fill();

    // 2) Mid-tone sculpted bark band
    g.fillStyle = barkMid;
    g.beginPath();
    g.moveTo(pts[0].x - pts[0].nx * pts[0].r * 0.18, pts[0].y - pts[0].ny * pts[0].r * 0.18);
    for (let i = 1; i <= N; i++) g.lineTo(pts[i].x - pts[i].nx * pts[i].r * 0.18, pts[i].y - pts[i].ny * pts[i].r * 0.18);
    for (let i = N; i >= 0; i--) g.lineTo(pts[i].x + pts[i].nx * pts[i].r * 0.96, pts[i].y + pts[i].ny * pts[i].r * 0.96);
    g.closePath();
    g.fill();

    // 3) Crisp inner frost-lit longitudinal bark facet
    if (drawLit && r0 >= 3.2) {
      g.fillStyle = barkLit;
      g.beginPath();
      g.moveTo(pts[0].x + pts[0].nx * pts[0].r * 0.40, pts[0].y + pts[0].ny * pts[0].r * 0.40);
      for (let i = 1; i <= N; i++) g.lineTo(pts[i].x + pts[i].nx * pts[i].r * 0.40, pts[i].y + pts[i].ny * pts[i].r * 0.40);
      for (let i = N; i >= 0; i--) g.lineTo(pts[i].x + pts[i].nx * pts[i].r * 0.92, pts[i].y + pts[i].ny * pts[i].r * 0.92);
      g.closePath();
      g.fill();
    }

    // 4) Settled winter snow crust along inclined upper bough surfaces (tapers cleanly to 0 right at trunk bark edge!)
    if (snowScale > 0.01) {
      const sTop = [], sBot = [];
      for (let i = 0; i <= N; i++) {
        const p = pts[i];
        const tEdge = trunkLeftEdgeAt(p.y);
        // Smoothly taper snow to zero right where the branch emerges from the vertical trunk wall!
        const outsideTrunk = smoothstep(tEdge + 3.0, tEdge - 14.0, p.x);
        if (outsideTrunk > 0.02 && p.horizness > 0.24 && p.r >= 1.05) {
          const env = outsideTrunk * smoothstep(0.24, 0.60, p.horizness) * (1.0 - 0.38 * Math.pow(p.t, 2.0));
          const sh = Math.max(0.75, Math.min(5.2, p.r * 0.46 * snowScale)) * env;
          if (sh >= 0.45) {
            sTop.push([p.x + p.unx * (p.r + sh * 0.50), p.y + p.uny * (p.r + sh * 0.50)]);
            sBot.push([p.x + p.unx * (p.r * 0.36),      p.y + p.uny * (p.r * 0.36)]);
          }
        }
      }
      if (sTop.length >= 4) {
        g.fillStyle = snowRimCol;
        g.beginPath();
        g.moveTo(sTop[0][0], sTop[0][1] + 1.0);
        for (let i = 1; i < sTop.length; i++) g.lineTo(sTop[i][0], sTop[i][1] + 1.0);
        for (let i = sBot.length - 1; i >= 0; i--) g.lineTo(sBot[i][0], sBot[i][1] + 1.2);
        g.closePath();
        g.fill();

        g.fillStyle = snowTopCol;
        g.beginPath();
        g.moveTo(sTop[0][0], sTop[0][1]);
        for (let i = 1; i < sTop.length; i++) g.lineTo(sTop[i][0], sTop[i][1]);
        for (let i = sBot.length - 1; i >= 0; i--) g.lineTo(sBot[i][0], sBot[i][1]);
        g.closePath();
        g.fill();
      }
    }
  }

  // -------------------------------------------------------------------------
  // A. MASSIVE RIGHT-EDGE TRUNK (hugged tight to right wall x = 1842..1945, slight organic curve!)
  // -------------------------------------------------------------------------
  evalCubicLimb([1906, 960], [1895, 760], [1890, 520], [1896, 250], 64.0, 35.0, 0.22, 0.0);
  evalCubicLimb([1896, 260], [1900, 165], [1907,  75], [1916, -25], 35.0, 19.0, 0.04, 0.0);

  // -------------------------------------------------------------------------
  // B. INTEGRATED PERCH BOUGH GROWING SEAMLESSLY OUT OF THE MASSIVE TRUNK!
  //    - Tangent Bezier bark fillet welds trunk & bough into one organic tree silhouette
  //    - Passes through EXACT bird talon coordinates: at x = 1374.9, y_center = 699.8 -> top snow = 689.3!
  // -------------------------------------------------------------------------
  g.fillStyle = barkMid;
  g.fill(new Path2D("M 1858 618 C 1853 654, 1838 666, 1796 668 L 1796 696 C 1836 700, 1846 720, 1848 762 L 1882 762 L 1882 618 Z"));
  g.fillStyle = barkLit;
  g.fill(new Path2D("M 1857 620 C 1853 654, 1838 666, 1798 668 L 1798 677 C 1832 675, 1850 664, 1860 634 Z"));

  // Segment 1: from inside trunk (1882, 676) -> mid-bough (1560, 684)
  evalCubicLimb([1882, 676], [1775, 673], [1668, 677], [1560, 684], 19.5, 11.4, 0.16, 1.05);
  // Segment 2: from (1560, 684) -> passes under bird's talons (1374.9, 699.8) -> forks at (1278, 709.5)
  evalCubicLimb([1562, 683.9], [1492, 689.4], [1408, 696.9], [1278, 709.5], 11.4, 5.1, 0.0, 1.22);

  // Gracefully curved winter twig tips extending beyond the perched bird
  evalCubicLimb([1282, 709.2], [1254, 712.5], [1226, 713.0], [1198, 708.5], 5.0, 0.90, 0.0, 0.85);
  evalCubicLimb([1262, 710.8], [1245, 704.0], [1228, 694.0], [1212, 682.0], 2.4, 0.72, 0.0, 0.60);
  evalCubicLimb([1298, 708.0], [1280, 718.5], [1262, 725.5], [1242, 729.5], 2.3, 0.72, 0.0, 0.0);

  // Organically curved upward bare winter shoots off the perch bough (soft botanical bow, zero straight sticks!)
  evalCubicLimb([1630, 681.0], [1598, 666.0], [1564, 646.0], [1528, 622.0], 4.4, 0.90, 0.22, 0.75);
  evalCubicLimb([1578, 653.0], [1568, 637.0], [1558, 621.0], [1548, 603.0], 2.0, 0.68, 0.08, 0.45);
  evalCubicLimb([1778, 673.5], [1756, 654.0], [1734, 630.0], [1714, 602.0], 3.5, 0.82, 0.20, 0.65);
  evalCubicLimb([1746, 642.0], [1742, 625.0], [1738, 608.0], [1736, 590.0], 1.7, 0.65, 0.05, 0.0);

  // Subtle mid-trunk bare winter shoot with gentle upward botanical curve (between neon sign and perch bough)
  evalCubicLimb([1876, 514.0], [1834, 496.0], [1790, 470.0], [1748, 438.0], 5.2, 0.90, 0.35, 0.80);
  evalCubicLimb([1804, 478.0], [1792, 460.0], [1782, 440.0], [1774, 418.0], 2.1, 0.70, 0.08, 0.45);

  // -------------------------------------------------------------------------
  // C. UPPER CROWN BRANCHES
  //    Smooth organic arch into upper-right sky ABOVE the glass neon sign (y = 4..228, x = 1545..1905)!
  // -------------------------------------------------------------------------
  // Tangent bark collar fillet into upper bough (tucked cleanly inside branch width -> zero protruding notch!)
  g.fillStyle = barkMid;
  g.fill(new Path2D("M 1868 186 C 1866 206, 1858 214, 1840 206 L 1838 222 C 1856 232, 1863 246, 1865 268 L 1888 268 L 1888 186 Z"));

  // Primary arching upper-right winter bough (natural S-arch matching the left tree's grace!)
  evalCubicLimb([1886, 228.0], [1822, 198.0], [1742, 146.0], [1652,  98.0], 13.2, 3.6, 0.25, 0.95);
  evalCubicLimb([1654,  99.0], [1618,  80.0], [1580,  62.0], [1544,  42.0],  3.6, 0.85, 0.0, 0.70);

  // Organic curved 2nd & 3rd-order winter twigs fanning in upper-right sky
  evalCubicLimb([1788, 174.0], [1742, 175.0], [1692, 172.0], [1642, 162.0], 4.0, 0.82, 0.16, 0.78);
  evalCubicLimb([1710, 173.0], [1690, 162.0], [1670, 148.0], [1652, 132.0], 1.8, 0.65, 0.05, 0.50);
  evalCubicLimb([1736, 144.0], [1718, 110.0], [1702,  72.0], [1690,  30.0], 3.3, 0.82, 0.14, 0.55);
  evalCubicLimb([1708,  90.0], [1686,  74.0], [1664,  56.0], [1644,  36.0], 1.6, 0.65, 0.05, 0.40);
  evalCubicLimb([1650,  98.0], [1618, 106.0], [1588, 112.0], [1558, 114.0], 2.0, 0.68, 0.06, 0.55);

  // Highest corner branch reaching toward top-right sky
  evalCubicLimb([1894, 118.0], [1848,  86.0], [1798,  48.0], [1748,   8.0], 8.2, 1.00, 0.28, 0.80);
  evalCubicLimb([1824,  66.0], [1812,  44.0], [1802,  22.0], [1794,  -2.0], 2.4, 0.72, 0.08, 0.40);

  // Re-lay sculpted trunk bark grain ribbons OVER internal branch roots so every limb merges into the trunk seamlessly!
  g.fillStyle = barkShadow;
  g.fill(new Path2D("M 1884 940 C 1880 790, 1885 620, 1890 420 C 1896 585, 1896 780, 1902 940 Z"));
  g.fill(new Path2D("M 1898 380 C 1896 260, 1900 130, 1908  10 C 1914 130, 1910 260, 1908 380 Z"));
  g.fillStyle = barkLit;
  g.fill(new Path2D("M 1844 890 C 1849 795, 1851 735, 1847 695 C 1855 725, 1860 795, 1856 890 Z"));
  g.fill(new Path2D("M 1856 626 C 1859 565, 1860 540, 1859 522 C 1866 542, 1866 575, 1864 626 Z"));
  g.fill(new Path2D("M 1861 495 C 1863 405, 1865 320, 1867 254 C 1874 325, 1873 410, 1869 495 Z"));

  // Soft nestled snow pockets resting naturally in the outer upper crotches
  g.fillStyle = snowTopCol;
  g.fill(new Path2D("M 1853 648 C 1849 662, 1836 667, 1806 668 C 1830 671, 1848 668, 1855 658 Z"));
  g.fill(new Path2D("M 1865 198 C 1861 208, 1851 211, 1836 205 C 1849 213, 1860 212, 1866 205 Z"));

  // Extend right bark slab cleanly to x = 1975 so leftward parallax never exposes a gap on the right border!
  g.fillStyle = barkShadow;
  g.fillRect(1912, -38, 66, 1020);

  g.restore();
  return c;
}

const RIGHT_PERCH_TREE_CANVAS = {
  day:   bakeRightPerchTree("day"),
  night: bakeRightPerchTree("night")
};

// Pre-baked overhead-left neon grazing light & 120% flash rim on the 3rd-plane right perch tree
// (snowy perch bough top, left-facing trunk bark edge, and undersides of the two upper branches).
// Strictly clipped to the tree silhouette via destination-in so zero glow bleeds into the sky!
const RIGHT_TREE_NEON_BOX = { ox: 1180, oy: -40, w: 800, h: 1040 };

function bakeRightPerchTreeNeon(treeMaskCanvas) {
  const { ox, oy, w, h } = RIGHT_TREE_NEON_BOX;

  function sampleCubic(p0, p1, p2, p3, r0, r1, flare0, N = 36) {
    const pts = [];
    for (let i = 0; i <= N; i++) {
      const t = i / N;
      const mt = 1 - t;
      const x = mt*mt*mt*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t*t*t*p3[0];
      const y = mt*mt*mt*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t*t*t*p3[1];
      const dx = 3*mt*mt*(p1[0]-p0[0]) + 6*mt*t*(p2[0]-p1[0]) + 3*t*t*(p3[0]-p2[0]);
      const dy = 3*mt*mt*(p1[1]-p0[1]) + 6*mt*t*(p2[1]-p1[1]) + 3*t*t*(p3[1]-p2[1]);
      const len = Math.hypot(dx, dy) || 1;
      let unx = -dy / len, uny = dx / len;
      if (uny > 0) { unx = -unx; uny = -uny; } // upward normal
      let lnx = -dy / len, lny = dx / len;
      if (lnx > 0) { lnx = -lnx; lny = -lny; } // leftward normal (toward neon sign)
      const collar = 1.0 + flare0 * Math.pow(1 - t, 3.6);
      const r = Math.max(0.55, lerp(r0, r1, Math.pow(t, 0.86)) * collar);
      pts.push({ t, x, y, unx, uny, lnx, lny, r });
    }
    return pts;
  }

  function strokeEdgePath(g, pts, offsetFn, color, lineWidth, blurPx) {
    g.save();
    g.strokeStyle = color;
    g.lineWidth = lineWidth;
    g.lineCap = "round";
    g.lineJoin = "round";
    if (blurPx > 0.2) g.filter = `blur(${blurPx.toFixed(1)}px)`;
    g.beginPath();
    for (let i = 0; i < pts.length; i++) {
      const [px, py] = offsetFn(pts[i]);
      if (i === 0) g.moveTo(px, py);
      else g.lineTo(px, py);
    }
    g.stroke();
    g.restore();
  }

  // Paint all 3 physically lit zones on a single layer, then apply distance falloff masks and clip to tree silhouette
  function buildRimLayer(isFlash) {
    const out = makeOffscreen(w, h);
    const go = get2d(out);

    const glowCol = isFlash ? "rgba(255, 190, 78, 0.56)" : "rgba(255, 194, 96, 0.34)";
    const rimCol  = isFlash ? "rgba(255, 250, 232, 0.92)" : "rgba(255, 234, 186, 0.72)";

    // Helper: paint a zone on a scratch buffer, apply optional gradient falloff, and composite onto `out`
    function paintZone(drawFn, maskFn, zoneAlpha) {
      const buf = makeOffscreen(w, h);
      const gb = get2d(buf);
      gb.save();
      gb.translate(-ox, -oy);
      drawFn(gb);
      gb.restore();
      if (maskFn) {
        gb.save();
        gb.globalCompositeOperation = "destination-in";
        gb.translate(-ox, -oy);
        maskFn(gb);
        gb.restore();
      }
      go.save();
      go.globalAlpha = zoneAlpha;
      go.drawImage(buf, 0, 0);
      go.restore();
    }

    // 1) SNOWY PERCH BOUGH TOP & UPWARD SHOOTS (high-albedo winter snow facing up toward the overhead neon sign)
    const boughSeg1 = sampleCubic([1882, 676], [1775, 673], [1668, 677], [1560, 684], 19.5, 11.4, 0.16);
    const boughSeg2 = sampleCubic([1562, 683.9], [1492, 689.4], [1408, 696.9], [1278, 709.5], 11.4, 5.1, 0.0);
    const twigMain  = sampleCubic([1282, 709.2], [1254, 712.5], [1226, 713.0], [1198, 708.5], 5.0, 0.90, 0.0, 18);
    const twigUp    = sampleCubic([1262, 710.8], [1245, 704.0], [1228, 694.0], [1212, 682.0], 2.4, 0.72, 0.0, 14);
    const shoot1    = sampleCubic([1630, 681.0], [1598, 666.0], [1564, 646.0], [1528, 622.0], 4.4, 0.90, 0.22, 18);
    const shoot2    = sampleCubic([1778, 673.5], [1756, 654.0], [1734, 630.0], [1714, 602.0], 3.5, 0.82, 0.20, 18);
    const midShoot  = sampleCubic([1876, 514.0], [1834, 496.0], [1790, 470.0], [1748, 438.0], 5.2, 0.90, 0.35, 20);
    const midSub    = sampleCubic([1804, 478.0], [1792, 460.0], [1782, 440.0], [1774, 418.0], 2.1, 0.70, 0.08, 12);

    const topSnowOff = (p) => [p.x + p.unx * (p.r + 1.2), p.y + p.uny * (p.r + 1.2)];
    paintZone(
      (gb) => {
        for (const seg of [boughSeg1, boughSeg2]) {
          strokeEdgePath(gb, seg, topSnowOff, glowCol, isFlash ? 7.5 : 5.2, isFlash ? 4.2 : 2.8);
          strokeEdgePath(gb, seg, topSnowOff, rimCol,  isFlash ? 2.2 : 1.6, 0.6);
        }
        for (const seg of [twigMain, twigUp, shoot1, shoot2, midShoot, midSub]) {
          strokeEdgePath(gb, seg, topSnowOff, glowCol, isFlash ? 4.6 : 3.2, isFlash ? 2.6 : 1.8);
          strokeEdgePath(gb, seg, topSnowOff, rimCol,  isFlash ? 1.6 : 1.1, 0.45);
        }
      },
      (gb) => {
        // Horizontal falloff: warmest directly beneath the neon sign (x=1220..1620), fading to 0 cleanly at the trunk wall
        const gHoriz = gb.createLinearGradient(1200, 0, 1860, 0);
        gHoriz.addColorStop(0.00, "rgba(255,255,255,0.55)");
        gHoriz.addColorStop(0.30, "rgba(255,255,255,1.00)");
        gHoriz.addColorStop(0.72, "rgba(255,255,255,0.78)");
        gHoriz.addColorStop(0.95, "rgba(255,255,255,0.34)");
        gHoriz.addColorStop(1.00, "rgba(255,255,255,0.00)");
        gb.fillStyle = gHoriz;
        gb.fillRect(1180, 390, 700, 370);
      },
      isFlash ? 0.78 : 0.56
    );

    // 2) LEFT-FACING TRUNK BARK EDGE (crisp distant backlit rim facing the far neon sign)
    const trunkLow  = sampleCubic([1906, 960], [1895, 760], [1890, 520], [1896, 250], 64.0, 35.0, 0.22, 40);
    const trunkHigh = sampleCubic([1896, 260], [1900, 165], [1907,  75], [1916, -25], 35.0, 19.0, 0.04, 24);
    const leftBarkOff = (p) => [p.x + p.lnx * p.r, p.y + p.lny * p.r];
    paintZone(
      (gb) => {
        for (const seg of [trunkLow, trunkHigh]) {
          strokeEdgePath(gb, seg, leftBarkOff, glowCol, isFlash ? 13.0 : 9.0, isFlash ? 6.5 : 4.5);
          strokeEdgePath(gb, seg, leftBarkOff, rimCol,  isFlash ?  2.6 : 1.8, 0.7);
        }
      },
      (gb) => {
        // Vertical falloff centered right across from the glowing sign (y ~ 340), fading toward crown and base
        const gVert = gb.createLinearGradient(0, 40, 0, 820);
        gVert.addColorStop(0.00, "rgba(255,255,255,0.00)");
        gVert.addColorStop(0.18, "rgba(255,255,255,0.45)");
        gVert.addColorStop(0.40, "rgba(255,255,255,1.00)");
        gVert.addColorStop(0.62, "rgba(255,255,255,0.72)");
        gVert.addColorStop(0.86, "rgba(255,255,255,0.22)");
        gVert.addColorStop(1.00, "rgba(255,255,255,0.00)");
        gb.fillStyle = gVert;
        gb.fillRect(1810, 40, 160, 780);

        // Erase the vertical trunk rim across all 4 front-facing branch-collar junctions (turned toward viewer, not light!)
        gb.globalCompositeOperation = "destination-out";
        const collarCutouts = [
          [92, 102, 122, 134],   // 1) Highest corner branch root
          [196, 206, 246, 260],  // 2) Primary upper bough collar
          [496, 504, 520, 528],  // 3) Mid-trunk winter shoot root
          [644, 656, 718, 734]   // 4) Perch bough collar
        ];
        for (const [y0, y1, y2, y3] of collarCutouts) {
          const gc = gb.createLinearGradient(0, y0, 0, y3);
          const span = Math.max(1, y3 - y0);
          gc.addColorStop(0.0, "rgba(0,0,0,0.0)");
          gc.addColorStop((y1 - y0) / span, "rgba(0,0,0,1.0)");
          gc.addColorStop((y2 - y0) / span, "rgba(0,0,0,1.0)");
          gc.addColorStop(1.0, "rgba(0,0,0,0.0)");
          gb.fillStyle = gc;
          gb.fillRect(1810, y0, 160, span);
        }
        gb.globalCompositeOperation = "source-over";
      },
      isFlash ? 0.62 : 0.42
    );

    // 3) LOWER (UNDERSIDE) EDGES OF THE TWO UPPER BRANCHES (tight distant underside contour rim)
    const upMain1 = sampleCubic([1886, 228.0], [1822, 198.0], [1742, 146.0], [1652,  98.0], 13.2, 3.6, 0.25, 32);
    const upMain2 = sampleCubic([1654,  99.0], [1618,  80.0], [1580,  62.0], [1544,  42.0],  3.6, 0.85, 0.0, 18);
    const upTwig1 = sampleCubic([1788, 174.0], [1742, 175.0], [1692, 172.0], [1642, 162.0],  4.0, 0.82, 0.16, 18);
    const upTwig2 = sampleCubic([1650,  98.0], [1618, 106.0], [1588, 112.0], [1558, 114.0],  2.0, 0.68, 0.06, 12);
    const upHigh  = sampleCubic([1894, 118.0], [1848,  86.0], [1798,  48.0], [1748,   8.0],  8.2, 1.00, 0.28, 26);

    // Downward normal (-unx, -uny) places the grazing rim strictly along the underside edge facing the sign below!
    const undersideOff = (p) => [p.x - p.unx * p.r, p.y - p.uny * p.r];
    paintZone(
      (gb) => {
        for (const seg of [upMain1, upMain2]) {
          strokeEdgePath(gb, seg, undersideOff, glowCol, isFlash ? 6.0 : 4.2, isFlash ? 3.2 : 2.2);
          strokeEdgePath(gb, seg, undersideOff, rimCol,  isFlash ? 1.8 : 1.3, 0.5);
        }
        for (const seg of [upTwig1, upTwig2]) {
          strokeEdgePath(gb, seg, undersideOff, glowCol, isFlash ? 4.0 : 2.8, isFlash ? 2.2 : 1.5);
          strokeEdgePath(gb, seg, undersideOff, rimCol,  isFlash ? 1.4 : 1.0, 0.4);
        }
      },
      (gb) => {
        // Vertical inverse-distance attenuation, fading cleanly to 0 where the bough enters the trunk wall (x >= 1866)
        const gUp = gb.createLinearGradient(0, 240, 0, 20);
        gUp.addColorStop(0.00, "rgba(255,255,255,1.00)");
        gUp.addColorStop(0.55, "rgba(255,255,255,0.68)");
        gUp.addColorStop(1.00, "rgba(255,255,255,0.22)");
        gb.fillStyle = gUp;
        gb.fillRect(1520, 10, 355, 240);
        gb.globalCompositeOperation = "destination-out";
        const gCut = gb.createLinearGradient(1852, 0, 1872, 0);
        gCut.addColorStop(0.00, "rgba(0,0,0,0.00)");
        gCut.addColorStop(1.00, "rgba(0,0,0,1.00)");
        gb.fillStyle = gCut;
        gb.fillRect(1850, 10, 80, 250);
        gb.globalCompositeOperation = "source-over";
      },
      isFlash ? 0.56 : 0.38
    );

    // Highest corner branch (farther from the neon sign -> even subtler underside grazing highlight!)
    paintZone(
      (gb) => {
        strokeEdgePath(gb, upHigh, undersideOff, glowCol, isFlash ? 4.8 : 3.4, isFlash ? 2.6 : 1.8);
        strokeEdgePath(gb, upHigh, undersideOff, rimCol,  isFlash ? 1.5 : 1.1, 0.45);
      },
      (gb) => {
        const gHi = gb.createLinearGradient(0, 130, 0, 0);
        gHi.addColorStop(0.00, "rgba(255,255,255,0.95)");
        gHi.addColorStop(0.65, "rgba(255,255,255,0.45)");
        gHi.addColorStop(1.00, "rgba(255,255,255,0.12)");
        gb.fillStyle = gHi;
        gb.fillRect(1730, -10, 150, 150);
        gb.globalCompositeOperation = "destination-out";
        const gCutHi = gb.createLinearGradient(1858, 0, 1876, 0);
        gCutHi.addColorStop(0.00, "rgba(0,0,0,0.00)");
        gCutHi.addColorStop(1.00, "rgba(0,0,0,1.00)");
        gb.fillStyle = gCutHi;
        gb.fillRect(1856, -10, 80, 160);
        gb.globalCompositeOperation = "source-over";
      },
      isFlash ? 0.44 : 0.34
    );

    // Clip strictly to the right perch tree alpha silhouette so zero warm light ever spills into the sky!
    go.save();
    go.globalCompositeOperation = "destination-in";
    go.drawImage(treeMaskCanvas, -RIGHT_TREE_PAD_X - ox, -RIGHT_TREE_PAD_Y - oy);
    go.restore();
    return out;
  }

  return {
    steady: buildRimLayer(false),
    flash:  buildRimLayer(true),
    ox, oy, w, h
  };
}

const RIGHT_PERCH_TREE_NEON = bakeRightPerchTreeNeon(RIGHT_PERCH_TREE_CANVAS.night);

// 4 children's hand-painted amorphous watercolor snow clumps (from largest snowflake1 to smallest snowflake4)
const SNOWFLAKE_URLS = [
  "./data/images/snowflakes-opt/snowflake1.webp",
  "./data/images/snowflakes-opt/snowflake2.webp",
  "./data/images/snowflakes-opt/snowflake3.webp",
  "./data/images/snowflakes-opt/snowflake4.webp"
];
const SNOW_LIGHTEN_RATIO = 0.95; // Locked to slider maximum white (95%)
const SNOW_SIZE_MULT = 0.60;     // Locked to slider minimum scale (0.60x)
const SNOW_TINTED_SPRITES = [null, null, null, null];

function rebakeSnowflakeSprites() {
  SNOWFLAKE_URLS.forEach((href, idx) => {
    const raw = GPU_SPRITE_CACHE[href];
    if (!raw) return;
    const tinted = makeOffscreen(raw.width, raw.height);
    const gt = get2d(tinted);
    gt.drawImage(raw, 0, 0);
    gt.globalCompositeOperation = "source-atop";
    gt.fillStyle = `rgba(252, 254, 255, ${SNOW_LIGHTEN_RATIO})`;
    gt.fillRect(0, 0, raw.width, raw.height);
    if (currentMode === "day") {
      const sc = makeOffscreen(raw.width, raw.height);
      const g = get2d(sc);
      g.save();
      g.shadowColor = "rgba(38, 78, 132, 0.34)";
      g.shadowBlur = 4.0;
      g.shadowOffsetY = 1.0;
      g.drawImage(tinted, 0, 0);
      g.restore();
      SNOW_TINTED_SPRITES[idx] = sc;
    } else {
      SNOW_TINTED_SPRITES[idx] = tinted;
    }
  });
}

// Midground & far tiny watercolor snow clumps (behind 3rd-plane bird & foreground plants)
const SNOW_MID_LIST = [];
for (let i = 0; i < 48; i++) {
  const depthU = (i % 6) / 5.0; // 0 = farthest tiny flecks, 1 = mid flurries
  // Smaller clumps (snowflake4=3, snowflake3=2) dominate far distance; fluffier clumps (1, 0) in mid-distance
  const spriteIdx = depthU < 0.45 ? (i % 2 === 0 ? 3 : 2) : [3, 2, 1, 0][i % 4];
  SNOW_MID_LIST.push({
    spriteIdx,
    x: (i * 139.7 + 25) % 1980 - 30,
    y: (i * 89.3) % 1160,
    size: lerp(8.5, 18.5, depthU), // Tiny organic cottony flecks & clumps!
    dotR: lerp(1.4, 3.0, depthU),
    alpha: lerp(0.54, 0.86, depthU),
    speed: lerp(18, 34, depthU),
    drift: lerp(11, 22, depthU),
    phase: i * 0.73,
    rot0: (i * 1.17) % (Math.PI * 2),
    rotSpeed: (i % 2 === 0 ? 1 : -1) * (0.18 + (i % 4) * 0.08)
  });
}

// Close foreground watercolor snow clumps (drifting softly in front of foreground GIMP ferns)
const SNOW_FG_LIST = [];
for (let i = 0; i < 15; i++) {
  const sizeTier = (i % 4) / 3.0;
  const spriteIdx = [0, 2, 1, 3, 0, 1, 2][i % 7];
  SNOW_FG_LIST.push({
    spriteIdx,
    x: (i * 179.3 + 65) % 1960 - 20,
    y: (i * 131.9 + 40) % 1180,
    size: lerp(19.0, 30.0, sizeTier), // Delicate foreground snow tufts (never huge flying saucers!)
    dotR: lerp(3.2, 5.0, sizeTier),
    alpha: lerp(0.80, 0.62, sizeTier),
    speed: lerp(38, 54, sizeTier),
    drift: lerp(20, 32, sizeTier),
    phase: i * 1.15 + 0.4,
    rot0: (i * 0.93) % (Math.PI * 2),
    rotSpeed: (i % 2 === 0 ? -1 : 1) * (0.20 + (i % 3) * 0.08)
  });
}

// Convert every loaded WebP HTMLImageElement ONCE into a pre-decoded GPU <canvas> bitmap so rotated drawImage never hits WebP decode cache!
const IMG_CACHE = {};
const GPU_SPRITE_CACHE = {};
const PLANT_SNOW_CACHE = {}; // href -> { dayOverlay, nightOverlay, dayFull, nightFull }

// Build three-tier vector snow mask for foreground foliage (Ticket #21):
//   - Top zone (0..36%): dense white snow caps & undulating vector snow hood
//   - Mid zone (36..72%): softer translucent vector frost patches & powder veil
//   - Bottom zone (72..100%): fades to 0, merging seamlessly with SNOW_CAP_PATH
function bakePlantWinterSnowVariants(href, rawCanvas, seedIdx, isFern2) {
  const w = rawCanvas.width, h = rawCanvas.height;
  if (w < 4 || h < 4) return;
  const isHeroLeaf = seedIdx >= 20; // Hero leaves sit high in the upper-middle canopy (y = 680..910), so frost extends across their full blade!

  function buildForMode(isDay) {
    const ov = makeOffscreen(w, h);
    const g = get2d(ov);
    const reachY = isHeroLeaf ? 1.0 : 0.80;

    // 1) Cool winter brightness/saturation damper across upper & middle foliage (calms vivid summer lime/emerald)
    const dampGrad = g.createLinearGradient(0, 0, 0, h * reachY);
    if (isDay) {
      dampGrad.addColorStop(0.00, "rgba(214, 230, 246, 0.58)");
      dampGrad.addColorStop(0.42, "rgba(198, 218, 238, 0.40)");
      dampGrad.addColorStop(0.75, isHeroLeaf ? "rgba(198, 218, 238, 0.32)" : "rgba(186, 208, 230, 0.14)");
      dampGrad.addColorStop(1.00, isHeroLeaf ? "rgba(192, 214, 236, 0.22)" : "rgba(186, 208, 230, 0.0)");
    } else {
      dampGrad.addColorStop(0.00, "rgba(32, 62, 98, 0.54)");
      dampGrad.addColorStop(0.45, "rgba(22, 46, 78, 0.40)");
      dampGrad.addColorStop(0.78, isHeroLeaf ? "rgba(22, 46, 78, 0.32)" : "rgba(16, 34, 60, 0.16)");
      dampGrad.addColorStop(1.00, isHeroLeaf ? "rgba(18, 38, 66, 0.22)" : "rgba(16, 34, 60, 0.0)");
    }
    g.fillStyle = dampGrad;
    g.fillRect(0, 0, w, h * Math.min(1.0, reachY + 0.04));

    // 2) Multi-lobe vector snow-drape mask: DENSE on top (0..36%), SOFTER drifts in middle (36..70%), ZERO at bottom!
    const hoodPath = new Path2D();
    hoodPath.moveTo(-10, -10);
    hoodPath.lineTo(w + 10, -10);
    const lobes = 5 + (seedIdx % 3);
    const baseTopH = h * (isHeroLeaf ? 0.58 : (isFern2 ? 0.37 : 0.40));
    hoodPath.lineTo(w + 10, baseTopH);
    for (let i = lobes; i >= 0; i--) {
      const u1 = i / lobes;
      const u0 = (i - 0.5) / lobes;
      const x1 = u1 * w;
      const xMid = u0 * w;
      const wave1 = Math.sin(i * 2.1 + seedIdx * 1.3) * h * 0.055;
      const wave2 = Math.cos(i * 1.7 + seedIdx * 0.9) * h * 0.065;
      if (i < lobes) {
        hoodPath.quadraticCurveTo(xMid + (w / lobes) * 0.5, baseTopH + wave2, x1, baseTopH + wave1);
      }
    }
    hoodPath.closePath();

    const hoodGrad = g.createLinearGradient(0, 0, 0, h * (isHeroLeaf ? 0.85 : 0.48));
    if (isDay) {
      hoodGrad.addColorStop(0.00, "rgba(248, 252, 255, 0.84)");
      hoodGrad.addColorStop(0.55, "rgba(242, 248, 255, 0.58)");
      hoodGrad.addColorStop(1.00, isHeroLeaf ? "rgba(236, 245, 254, 0.34)" : "rgba(236, 245, 254, 0.14)");
    } else {
      hoodGrad.addColorStop(0.00, "rgba(212, 230, 248, 0.72)");
      hoodGrad.addColorStop(0.55, "rgba(186, 212, 238, 0.46)");
      hoodGrad.addColorStop(1.00, isHeroLeaf ? "rgba(164, 196, 228, 0.28)" : "rgba(164, 196, 228, 0.10)");
    }
    g.fillStyle = hoodGrad;
    g.fill(hoodPath);

    // Middle zone vector snow patches (softer organic oblique snow pillows on mid-height blades)
    const patchCount = 6 + (seedIdx % 3);
    g.fillStyle = isDay ? "rgba(244, 249, 255, 0.30)" : "rgba(192, 216, 242, 0.23)";
    for (let p = 0; p < patchCount; p++) {
      const cx = ((p + 0.5) / patchCount) * w + Math.sin(p * 2.7 + seedIdx) * (w * 0.05);
      const cy = h * (0.40 + (isHeroLeaf ? 0.42 : 0.24) * ((p * 37 + seedIdx * 13) % 10) / 10.0);
      const rx = w * (0.09 + 0.04 * ((p + seedIdx) % 3));
      const ry = h * (0.045 + 0.02 * (p % 2));
      const tilt = ((p % 2 === 0 ? 1 : -1) * (10 + (p * 5) % 14)) * (Math.PI / 180);
      g.beginPath();
      g.ellipse(cx, cy, rx, ry, tilt, 0, Math.PI * 2);
      g.fill();
    }

    // Continuous three-tier vertical powder veil tying top -> middle -> untouched bottom smoothly
    const veilH = h * (isHeroLeaf ? 1.0 : 0.76);
    const veilGrad = g.createLinearGradient(0, 0, 0, veilH);
    if (isDay) {
      veilGrad.addColorStop(0.00, "rgba(250, 253, 255, 0.38)");
      veilGrad.addColorStop(0.50, "rgba(238, 246, 254, 0.26)");
      veilGrad.addColorStop(0.84, isHeroLeaf ? "rgba(236, 245, 254, 0.22)" : "rgba(232, 242, 252, 0.07)");
      veilGrad.addColorStop(1.00, isHeroLeaf ? "rgba(234, 244, 253, 0.16)" : "rgba(232, 242, 252, 0.0)");
    } else {
      veilGrad.addColorStop(0.00, "rgba(218, 234, 250, 0.30)");
      veilGrad.addColorStop(0.50, "rgba(182, 208, 236, 0.20)");
      veilGrad.addColorStop(0.84, isHeroLeaf ? "rgba(176, 204, 234, 0.18)" : "rgba(156, 188, 222, 0.05)");
      veilGrad.addColorStop(1.00, isHeroLeaf ? "rgba(166, 196, 228, 0.12)" : "rgba(156, 188, 222, 0.0)");
    }
    g.fillStyle = veilGrad;
    g.fillRect(0, 0, w, Math.min(h, veilH + 4));

    // 3) Crisp anatomical upper-rim snow crust settling on every upward-facing leaf blade & fern pinna!
    const capScratch = makeOffscreen(w, h);
    const gc = get2d(capScratch);
    gc.drawImage(rawCanvas, 0, 0);
    gc.globalCompositeOperation = "source-in";
    const capVert = gc.createLinearGradient(0, 0, 0, h * 0.74);
    if (isDay) {
      capVert.addColorStop(0.00, "rgba(252, 254, 255, 0.95)");
      capVert.addColorStop(0.42, "rgba(246, 251, 255, 0.74)");
      capVert.addColorStop(0.78, "rgba(240, 247, 255, 0.26)");
      capVert.addColorStop(1.00, "rgba(240, 247, 255, 0.0)");
    } else {
      capVert.addColorStop(0.00, "rgba(222, 238, 252, 0.88)");
      capVert.addColorStop(0.42, "rgba(196, 220, 244, 0.62)");
      capVert.addColorStop(0.78, "rgba(170, 200, 232, 0.20)");
      capVert.addColorStop(1.00, "rgba(170, 200, 232, 0.0)");
    }
    gc.fillStyle = capVert;
    gc.fillRect(0, 0, w, h);
    gc.globalCompositeOperation = "destination-out";
    const rimDropPx = Math.max(5.0, h * (isFern2 ? 0.019 : 0.030));
    const rimDriftX = (seedIdx % 2 === 0 ? 1.5 : -1.5);
    gc.drawImage(rawCanvas, rimDriftX, rimDropPx);

    g.drawImage(capScratch, 0, 0);

    // Clip entire 3-tier snow overlay 100% strictly to the botanical alpha mask of this plant!
    g.globalCompositeOperation = "destination-in";
    g.drawImage(rawCanvas, 0, 0);

    // Pre-composite full winter sprite for 0.00ms single-drawImage steady-state rendering once frost >= 0.998!
    const full = makeOffscreen(w, h);
    const gf = get2d(full);
    gf.drawImage(rawCanvas, 0, 0);
    gf.drawImage(ov, 0, 0);
    return { overlay: ov, full };
  }

  const dayPack = buildForMode(true);
  const nightPack = buildForMode(false);
  PLANT_SNOW_CACHE[href] = {
    dayOverlay:   dayPack.overlay,
    nightOverlay: nightPack.overlay,
    dayFull:      dayPack.full,
    nightFull:    nightPack.full
  };
}

// ============================================================================
// ASSET LOADING PROGRESS TRACKER (Ticket #30)
//   Tracks all WebP sprites, audio clips, and web fonts with a smooth progress bar
//   and automatic timeout failsafe so offline/slow networks degrade gracefully.
// ============================================================================
const ASSET_LOADER = {
  total: 0,
  loaded: 0,
  ready: false,
  items: new Map(),
  onReadyCallbacks: []
};
window.__ASSET_LOADER = ASSET_LOADER;

function updateLoadingOverlayDom() {
  const elOverlay = document.getElementById("loading-overlay");
  if (!elOverlay) return;
  const tot = Math.max(1, ASSET_LOADER.total);
  const done = Math.min(tot, ASSET_LOADER.loaded);
  const pct = Math.round((done / tot) * 100);
  elOverlay.setAttribute("aria-valuenow", String(pct));
  if (done >= tot && !ASSET_LOADER.ready) {
    finalizeAssetLoading();
  }
}

function finalizeAssetLoading() {
  if (ASSET_LOADER.ready) return;
  ASSET_LOADER.ready = true;
  const elOverlay = document.getElementById("loading-overlay");
  const elFrame = document.getElementById("card-frame");
  if (elOverlay) {
    elOverlay.setAttribute("aria-valuenow", "100");
    elOverlay.classList.add("done");
  }
  if (elFrame) elFrame.classList.remove("is-loading");
  for (const cb of ASSET_LOADER.onReadyCallbacks) cb();
  ASSET_LOADER.onReadyCallbacks.length = 0;
}

function registerTrackedAsset(key, _label) {
  if (ASSET_LOADER.items.has(key)) return;
  ASSET_LOADER.items.set(key, false);
  ASSET_LOADER.total++;
  updateLoadingOverlayDom();
}

function markTrackedAssetDone(key, _label) {
  if (!ASSET_LOADER.items.has(key) || ASSET_LOADER.items.get(key)) return;
  ASSET_LOADER.items.set(key, true);
  ASSET_LOADER.loaded++;
  updateLoadingOverlayDom();
}

// Failsafe: never block playback beyond 3.5s even if a slow external font/asset hangs
setTimeout(() => {
  if (!ASSET_LOADER.ready) finalizeAssetLoading();
}, 3500);

function loadSprite(href, onReady) {
  if (IMG_CACHE[href]) return IMG_CACHE[href];
  const shortName = href.split("/").pop() || href;
  registerTrackedAsset("img:" + href, shortName);
  const img = new Image();
  img.decoding = "async";
  img.src = href;
  img.onload = () => {
    const sc = makeOffscreen(img.naturalWidth, img.naturalHeight);
    get2d(sc).drawImage(img, 0, 0);
    GPU_SPRITE_CACHE[href] = sc;
    if (onReady) onReady(img);
    markTrackedAssetDone("img:" + href, shortName);
    if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  };
  img.onerror = () => {
    markTrackedAssetDone("img:" + href, shortName);
  };
  IMG_CACHE[href] = img;
  return img;
}

const WRAP_IMG = loadSprite("./data/images/birds-coloring/wrap-512.webp", () => {
  if (SKINS[currentSkinIdx]?.key === "gift-wrap") bakeBirdBoneSprites("gift-wrap");
});
SNOWFLAKE_URLS.forEach(href => loadSprite(href, () => rebakeSnowflakeSprites()));
loadSprite("./data/images/winter-bg-backdrop2-day.webp", (img) => {
  const c = makeOffscreen(1920, 1080); get2d(c).drawImage(img, 0, 0, 1920, 1080);
  WINTER_BG_CACHE["backdrop2"].day = c;
});
loadSprite("./data/images/winter-bg-backdrop2-night.webp", (img) => {
  const c = makeOffscreen(1920, 1080); get2d(c).drawImage(img, 0, 0, 1920, 1080);
  WINTER_BG_CACHE["backdrop2"].night = c;
});
loadSprite("./data/images/winter-bg-side-expanse-day.webp", (img) => {
  const c = makeOffscreen(1920, 1080); get2d(c).drawImage(img, 0, 0, 1920, 1080);
  WINTER_BG_CACHE["nano-side-expanse"].day = c;
});
loadSprite("./data/images/winter-bg-side-expanse-night.webp", (img) => {
  const c = makeOffscreen(1920, 1080); get2d(c).drawImage(img, 0, 0, 1920, 1080);
  WINTER_BG_CACHE["nano-side-expanse"].night = c;
});

// Uneven, organic sub-frame sprouting schedule (central cradle bushes rise first so hero leaves sprout out of them naturally!)
const BUSH_SPROUT_WINDOWS = [
  [0.000, 0.210, -10.5], // bush_00 fern2_back_left
  [0.012, 0.226,   9.5], // bush_01 fern2_back_center (Right Golden Section back)
  [0.026, 0.240,  11.0], // bush_02 fern2_back_right
  [0.016, 0.236,  -8.5], // bush_03 hosta1-2_left
  [0.006, 0.198,  -8.0], // bush_04 hosta1-3_center_left (cradle parent for left-center hero leaves)
  [0.014, 0.210,   8.5], // bush_05 hosta1-1_center_right (cradle parent for tail/right hero leaves)
  [0.044, 0.258,  10.0], // bush_06 hosta1-2_right
  [0.022, 0.222,  -9.0], // bush_07 hosta1-1_front_left
  [0.018, 0.242,  11.5], // bush_08 fern2_front_center (Accented Right Golden Section fern2!)
  [0.042, 0.258,   8.5], // bush_09 hosta1-3_front_right
  [0.028, 0.232,  -6.5]  // bush_10 hosta1-1_front_center (low foreground hosta tucking hero stem roots)
];

const BUSH_ITEMS = BUNDLE.real_foliage.bushes.map((b, idx) => {
  const [t0, t1, tilt] = BUSH_SPROUT_WINDOWS[idx] || [0.02, 0.25, 8.0];
  const isFern2 = [0, 1, 2, 8].includes(idx);
  loadSprite(b.href, () => {
    if (GPU_SPRITE_CACHE[b.href]) bakePlantWinterSnowVariants(b.href, GPU_SPRITE_CACHE[b.href], idx, isFern2);
  });
  return {
    ...b,
    idx,
    isFern2,
    rx: b.root[0],
    ry: b.root[1],
    t0,
    t1,
    initTilt: tilt,
    fullRiseY: (b.root[1] - b.y) * 0.62 + 34,
    windFreq: (isFern2 ? 1.72 : 1.44) + (idx % 3) * 0.11,
    windAmp: isFern2 ? 2.15 : 1.65,
    phase: b.root[0] * 0.009 + idx * 1.05,
    isClearingNeighbor: Math.abs(b.root[0] - 815) < 340
  };
});

const CARRIER_RX = 815.0;
const CARRIER_RY = 1080.0;

// True botanical stem-base pivots, lower stem extensions & telescopic sprout schedule for the 5 stylized natural hero leaves
const HERO_STEM_SPECS = {
  hero_01_far_wing_frond: {
    sx: 770, sy: 896, t0: 0.105, t1: 0.258, extraRise: 165, scX0: 0.76, scY0: 0.34, ang: -12,
    stemKind: "fern", attach: [770, 888], root: [776, 1108], cp1: [772, 960], cp2: [774, 1034],
    wTop: 5.0, wBot: 6.0, lightSide: 1
  },
  hero_04_tail_leaf: {
    sx: 848, sy: 762, t0: 0.052, t1: 0.240, extraRise: 135, scX0: 0.78, scY0: 0.48, ang: 14,
    stemKind: null, attach: null, root: null, cp1: null, cp2: null,
    wTop: 0, wBot: 0, lightSide: 1
  },
  hero_05_head_beak_leaf: {
    sx: 794, sy: 869, t0: 0.072, t1: 0.248, extraRise: 145, scX0: 0.76, scY0: 0.42, ang: -12,
    stemKind: "hosta", attach: [793, 860], root: [802, 1108], cp1: [797, 940], cp2: [800, 1028],
    wTop: 13.0, wBot: 14.5, lightSide: 1
  },
  hero_03_near_wing_leaf: {
    sx: 814, sy: 1020, t0: 0.076, t1: 0.252, extraRise: 160, scX0: 0.76, scY0: 0.40, ang: 11,
    stemKind: "hosta", attach: [814, 1008], root: [812, 1114], cp1: [813, 1044], cp2: [812, 1080],
    wTop: 22.0, wBot: 23.0, lightSide: -1
  },
  hero_06_chest_leaf: {
    sx: 931, sy: 1030, t0: 0.045, t1: 0.234, extraRise: 135, scX0: 0.78, scY0: 0.46, ang: -9,
    stemKind: "hosta", attach: [926, 1016], root: [964, 1114], cp1: [939, 1050], cp2: [952, 1084],
    wTop: 19.0, wBot: 20.5, lightSide: -1
  }
};
const HERO_ORDER = [
  "hero_01_far_wing_frond",
  "hero_04_tail_leaf",
  "hero_05_head_beak_leaf",
  "hero_03_near_wing_leaf",
  "hero_06_chest_leaf"
];
const heroById = Object.fromEntries(BUNDLE.real_foliage.heroes.map(h => [h.id, h]));
const HERO_ITEMS = HERO_ORDER.map((hid, hIdx) => {
  const h = heroById[hid];
  const sp = HERO_STEM_SPECS[hid];
  const isFern2 = hid.includes("frond") || hid.includes("tail");
  loadSprite(h.href, () => {
    if (GPU_SPRITE_CACHE[h.href]) bakePlantWinterSnowVariants(h.href, GPU_SPRITE_CACHE[h.href], 20 + hIdx, isFern2);
  });
  return {
    ...h,
    rx: sp.sx,
    ry: sp.sy,
    t0: sp.t0,
    t1: sp.t1,
    extraRise: sp.extraRise,
    scX0: sp.scX0,
    scY0: sp.scY0,
    initAngle: sp.ang,
    stemKind: sp.stemKind,
    stemAttach: sp.attach,
    stemRoot: sp.root,
    stemCp1: sp.cp1,
    stemCp2: sp.cp2,
    stemWTop: sp.wTop,
    stemWBot: sp.wBot,
    stemLightSide: sp.lightSide
  };
});

function polyToPath2D(pts) {
  const p = new Path2D();
  if (!pts || pts.length < 2) return p;
  p.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length - 1; i++) {
    const mx = 0.5 * (pts[i][0] + pts[i + 1][0]);
    const my = 0.5 * (pts[i][1] + pts[i + 1][1]);
    p.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
  }
  p.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
  return p;
}

const RIM_CANVAS_SPECS = [
  { path: polyToPath2D(BUNDLE.real_foliage.rims.wing),     xrayColor: "#f43f5e", heroId: "hero_03_near_wing_leaf" },
  { path: polyToPath2D(BUNDLE.real_foliage.rims.crown),    xrayColor: "#f59e0b", heroId: "hero_05_head_beak_leaf" },
  { path: polyToPath2D(BUNDLE.real_foliage.rims.chest),    xrayColor: "#f59e0b", heroId: "hero_06_chest_leaf" },
  { path: polyToPath2D(BUNDLE.real_foliage.rims.far_wing), xrayColor: "#38bdf8", heroId: "hero_01_far_wing_frond" },
  { path: polyToPath2D(BUNDLE.real_foliage.rims.tail),     xrayColor: "#a855f7", heroId: "hero_04_tail_leaf" }
];

function computeCarrierSwayRad(nowSec, st) {
  if (st.bushWindEnv <= 0.001) return 0;
  const deg = Math.sin(nowSec * 1.48 + 0.45) * 1.85 * st.bushWindEnv;
  return deg * (Math.PI / 180);
}

function blitPlantWithWinterSnow(href, dx, dy, dw, dh, frostAmt) {
  const baseSpr = GPU_SPRITE_CACHE[href];
  if (!baseSpr) return;
  const pack = PLANT_SNOW_CACHE[href];
  if (!pack || frostAmt <= 0.003) {
    ctx.drawImage(baseSpr, dx, dy, dw, dh);
    return;
  }
  const isDay = currentMode === "day";
  if (frostAmt >= 0.997) {
    ctx.drawImage(isDay ? pack.dayFull : pack.nightFull, dx, dy, dw, dh);
    return;
  }
  ctx.drawImage(baseSpr, dx, dy, dw, dh);
  ctx.save();
  ctx.globalAlpha *= frostAmt;
  ctx.drawImage(isDay ? pack.dayOverlay : pack.nightOverlay, dx, dy, dw, dh);
  ctx.restore();
}

function drawBushItem(b, t, nowSec, st, sinkY) {
  const spr = GPU_SPRITE_CACHE[b.href];
  if (!spr) return;
  const rawU = clamp01((t - b.t0) / (b.t1 - b.t0));
  if (rawU <= 0.0005) return; // Still below the bottom frame edge!
  const localG = t >= 0.265 ? 1.0 : easeOutCubic(rawU);

  // Organic subterranean emergence from below y=1080 (natural shoot width, zero pinpoint zoom!)
  const riseY = localG >= 0.9999 ? 0 : Math.pow(1 - localG, 1.32) * b.fullRiseY;
  const scX = 0.88 + 0.12 * localG;
  const scY = 0.60 + 0.40 * localG;
  const unfoldDeg = b.initTilt * Math.pow(1 - localG, 1.28);

  const sway = st.bushWindEnv > 0.001
    ? Math.sin(nowSec * b.windFreq + b.phase) * b.windAmp * st.bushWindEnv
    : 0;
  const recoil = b.isClearingNeighbor ? st.leafRecoilDeg * 0.42 : 0;
  const angDeg = unfoldDeg + sway + recoil;

  if (localG >= 0.9999 && Math.abs(angDeg) < 0.02 && Math.abs(riseY) < 0.05) {
    blitPlantWithWinterSnow(b.href, b.x, b.y + sinkY, b.w, b.h, st.plantSnowOpacity);
    return;
  }

  ctx.save();
  ctx.translate(b.rx, b.ry + sinkY + riseY);
  ctx.rotate(angDeg * (Math.PI / 180));
  ctx.scale(scX, scY);
  ctx.translate(-b.rx, -b.ry);
  blitPlantWithWinterSnow(b.href, b.x, b.y, b.w, b.h, st.plantSnowOpacity);
  ctx.restore();
}

function computeHeroPose(h, t, nowSec, st, sinkY) {
  const rawU = clamp01((t - h.t0) / (h.t1 - h.t0));
  const visible = rawU > 0.0005;
  const localG = t >= 0.265 ? 1.0 : easeOutCubic(rawU);

  // Ride parent cradle bush_04's vertical emergence + telescope upward out from inside the bush crown!
  const cradleU = clamp01((t - 0.006) / (0.198 - 0.006));
  const cradleG = t >= 0.200 ? 1.0 : easeOutCubic(cradleU);
  const cradleRiseY = cradleG >= 0.9999 ? 0 : Math.pow(1 - cradleG, 1.32) * 295;
  const shootRiseY = localG >= 0.9999 ? 0 : Math.pow(1 - localG, 1.25) * h.extraRise;
  const riseY = cradleRiseY + shootRiseY;

  const winterSquash = 1 - st.heroWinterFold * 0.42;
  const scX = (h.scX0 + (1 - h.scX0) * localG) * (1 - st.heroWinterFold * 0.12);
  const scY = (h.scY0 + (1 - h.scY0) * localG) * winterSquash;
  const unfoldDeg = h.initAngle * Math.pow(1 - localG, 1.25);
  const winterDroopDeg = st.heroWinterFold * (h.rx < 830 ? -16 : 16);
  const indivSway = st.heroDiffWindEnv > 0.001
    ? Math.sin(nowSec * 1.85 + h.rx * 0.025) * 2.1 * st.heroDiffWindEnv
    : 0;
  const angDeg = unfoldDeg + indivSway + st.leafRecoilDeg * 0.85 + winterDroopDeg;
  const leafMidY = h.y + h.h * 0.42;
  const winterTuckY = st.heroWinterFold * Math.max(0, 960 - leafMidY) * 0.42;
  const ty = h.ry + sinkY + riseY + winterTuckY + st.leafRecoilY * 0.75;
  return { visible, scX, scY, angDeg, angRad: angDeg * (Math.PI / 180), ty, riseY };
}

// Seamless lower botanical stem extension anchoring natural hosta petioles / fern rachises past the bottom border
function drawHeroStem(h, pose, sinkY, frostAmt) {
  if (!h.stemKind || !h.stemAttach || !h.stemRoot) return;
  const cosA = Math.cos(pose.angRad);
  const sinA = Math.sin(pose.angRad);
  const relAx = (h.stemAttach[0] - h.rx) * pose.scX;
  const relAy = (h.stemAttach[1] - h.ry) * pose.scY;
  const topX = h.rx + relAx * cosA - relAy * sinA;
  const topY = pose.ty + relAx * sinA + relAy * cosA;
  const botX = h.stemRoot[0];
  const botY = h.stemRoot[1] + sinkY + pose.riseY * 0.45;
  if (topY >= botY - 10) return;

  const restSpan = Math.max(40, h.stemRoot[1] - h.stemAttach[1]);
  const curSpan = botY - topY;
  const spanRatio = clamp01(curSpan / restSpan);
  const rotC = pose.angRad * 0.62;
  const cosC = Math.cos(rotC);
  const sinC = Math.sin(rotC);
  const t1x = (h.stemCp1[0] - h.stemAttach[0]) * pose.scX;
  const t1y = (h.stemCp1[1] - h.stemAttach[1]) * Math.max(0.35, spanRatio);
  const c1x = topX + t1x * cosC - t1y * sinC;
  const c1y = topY + t1x * sinC + t1y * cosC;
  const c2x = botX + (h.stemCp2[0] - h.stemRoot[0]) + Math.sin(pose.angRad) * 16.0;
  const c2y = botY + (h.stemCp2[1] - h.stemRoot[1]) * Math.max(0.35, spanRatio);

  const STEPS = 10;
  const leftPts = [];
  const rightPts = [];
  const spinePts = [];
  const wScale = 0.84 + 0.16 * pose.scX;
  for (let i = 0; i <= STEPS; i++) {
    const u = i / STEPS;
    const inv = 1 - u;
    const inv2 = inv * inv;
    const u2 = u * u;
    const x = inv2 * inv * topX + 3 * inv2 * u * c1x + 3 * inv * u2 * c2x + u2 * u * botX;
    const y = inv2 * inv * topY + 3 * inv2 * u * c1y + 3 * inv * u2 * c2y + u2 * u * botY;
    const tx = 3 * inv2 * (c1x - topX) + 6 * inv * u * (c2x - c1x) + 3 * u2 * (botX - c2x);
    const ty = 3 * inv2 * (c1y - topY) + 6 * inv * u * (c2y - c1y) + 3 * u2 * (botY - c2y);
    const len = Math.hypot(tx, ty) || 1;
    const nx = -ty / len;
    const ny = tx / len;
    const halfW = lerp(h.stemWTop, h.stemWBot, u) * 0.5 * wScale;
    leftPts.push([x + nx * halfW, y + ny * halfW]);
    rightPts.push([x - nx * halfW, y - ny * halfW]);
    spinePts.push([x, y, nx, ny, halfW]);
  }

  const isHosta = h.stemKind === "hosta";
  const isDay = currentMode === "day";
  ctx.save();
  ctx.lineCap = "round";
  ctx.lineJoin = "round";

  // 1) Tapered silhouette body matching GIMP cel-shaded hosta petioles / fern rachises
  ctx.beginPath();
  ctx.moveTo(leftPts[0][0], leftPts[0][1]);
  for (let i = 1; i <= STEPS; i++) ctx.lineTo(leftPts[i][0], leftPts[i][1]);
  for (let i = STEPS; i >= 0; i--) ctx.lineTo(rightPts[i][0], rightPts[i][1]);
  ctx.closePath();

  const bodyGrad = ctx.createLinearGradient(topX, topY, botX, botY);
  if (isHosta) {
    bodyGrad.addColorStop(0.0, "#14572d");
    bodyGrad.addColorStop(0.55, "#0d4222");
    bodyGrad.addColorStop(1.0, "#082919");
  } else {
    bodyGrad.addColorStop(0.0, "#5c391a");
    bodyGrad.addColorStop(0.55, "#422712");
    bodyGrad.addColorStop(1.0, "#24160b");
  }
  ctx.fillStyle = bodyGrad;
  ctx.fill();

  // Crisp flat-gouache botanical outline matching stylized hostas & ferns
  ctx.strokeStyle = isHosta ? "rgba(7, 34, 18, 0.90)" : "rgba(10, 20, 11, 0.92)";
  ctx.lineWidth = isHosta ? 1.5 : 1.3;
  ctx.stroke();

  // 2) Inner highlight groove matching stylized hosta petiole / fern rachis
  const sgn = h.stemLightSide || -1;
  ctx.beginPath();
  for (let i = 0; i <= STEPS; i++) {
    const [sx, sy, nx, ny, hw] = spinePts[i];
    const rx = sx + nx * hw * 0.20 * sgn;
    const ry = sy + ny * hw * 0.20 * sgn;
    if (i === 0) ctx.moveTo(rx, ry);
    else ctx.lineTo(rx, ry);
  }
  ctx.strokeStyle = isHosta ? "rgba(235, 248, 228, 0.78)" : "rgba(154, 116, 62, 0.62)";
  ctx.lineWidth = isHosta ? 2.0 * wScale : 1.3 * wScale;
  ctx.stroke();

  // 3) Crisp white illustrative outer edge matching stylized hosta contour
  if (isHosta) {
    ctx.beginPath();
    for (let i = 0; i <= STEPS; i++) {
      const [sx, sy, nx, ny, hw] = spinePts[i];
      const ex = sx + nx * hw * 0.90 * sgn;
      const ey = sy + ny * hw * 0.90 * sgn;
      if (i === 0) ctx.moveTo(ex, ey);
      else ctx.lineTo(ex, ey);
    }
    ctx.strokeStyle = "rgba(248, 252, 245, 0.90)";
    ctx.lineWidth = 1.5;
    ctx.stroke();
  }

  // 4) Winter frost veil harmonizing with Act II snow-muted bushes
  if (frostAmt > 0.005) {
    ctx.beginPath();
    ctx.moveTo(leftPts[0][0], leftPts[0][1]);
    for (let i = 1; i <= STEPS; i++) ctx.lineTo(leftPts[i][0], leftPts[i][1]);
    for (let i = STEPS; i >= 0; i--) ctx.lineTo(rightPts[i][0], rightPts[i][1]);
    ctx.closePath();
    ctx.fillStyle = isDay
      ? `rgba(226, 238, 248, ${(frostAmt * 0.56).toFixed(3)})`
      : `rgba(176, 202, 224, ${(frostAmt * 0.44).toFixed(3)})`;
    ctx.fill();
  }
  ctx.restore();
}

function drawHeroItem(h, pose, carrierSwayRad, sinkY, frostAmt = 0, part = "both") {
  if (!pose.visible) return;
  const spr = GPU_SPRITE_CACHE[h.href];
  if (!spr) return;
  ctx.save();
  if (Math.abs(carrierSwayRad) > 0.0001) {
    ctx.translate(CARRIER_RX, CARRIER_RY + sinkY);
    ctx.rotate(carrierSwayRad);
    ctx.translate(-CARRIER_RX, -(CARRIER_RY + sinkY));
  }
  if (part === "both" || part === "stem") {
    drawHeroStem(h, pose, sinkY, frostAmt);
  }
  if (part === "both" || part === "leaf") {
    if (Math.abs(pose.scX - 1) < 0.001 && Math.abs(pose.scY - 1) < 0.001 && Math.abs(pose.angDeg) < 0.02) {
      blitPlantWithWinterSnow(h.href, h.x, h.y + (pose.ty - h.ry), h.w, h.h, frostAmt);
    } else {
      ctx.translate(h.rx, pose.ty);
      ctx.rotate(pose.angRad);
      ctx.scale(pose.scX, pose.scY);
      ctx.translate(-h.rx, -h.ry);
      blitPlantWithWinterSnow(h.href, h.x, h.y, h.w, h.h, frostAmt);
    }
  }
  ctx.restore();
}

// ============================================================================
// 4. 2x HIDPI OFFSCREEN BIRD BONES + DIRECT CANVAS LINE MORPHING
// ============================================================================
let BAKED_BONES = {};
let PERCHED_BAKED_BONES = {};
const PERCHED_BONE_NAMES = ["legs_back", "tail", "legs", "body", "head", "wing_left"];
const BONE_BLOOM_DIST = {
  head_face: 0.00,
  head_cranium: 0.08,
  body: 0.12,
  head_beak: 0.16,
  wing_left: 0.30,
  wing_right: 0.34,
  legs: 0.38,
  legs_back: 0.40,
  tail: 0.48
};

function parsePathBounds(dStr) {
  const nums = dStr.match(/-?\d+\.?\d*/g);
  if (!nums || nums.length < 2) return null;
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  for (let i = 0; i < nums.length; i += 2) {
    const x = parseFloat(nums[i]);
    const y = parseFloat(nums[i + 1]);
    if (x < minX) minX = x;
    if (x > maxX) maxX = x;
    if (y < minY) minY = y;
    if (y > maxY) maxY = y;
  }
  return { minX, minY, maxX, maxY };
}

function resolveCanvasFill(g, fillStr, bounds) {
  if (fillStr === "url(#goldFoilGrad)") {
    const gr = g.createLinearGradient(bounds.minX, bounds.minY, bounds.maxX, bounds.maxY);
    gr.addColorStop(0.00, "#e5cd8b"); gr.addColorStop(0.48, "#cbb06a"); gr.addColorStop(1.00, "#a98d47");
    return gr;
  }
  if (fillStr === "url(#crimsonPrintGrad)") {
    const gr = g.createLinearGradient(bounds.minX, bounds.minY, bounds.maxX, bounds.maxY);
    gr.addColorStop(0.00, "#e3262e"); gr.addColorStop(0.60, "#cc1b22"); gr.addColorStop(1.00, "#a6131a");
    return gr;
  }
  const wrapSpr = GPU_SPRITE_CACHE["./data/images/birds-coloring/wrap-512.webp"];
  if (fillStr === "url(#tartanWrapPattern)" && wrapSpr) {
    const pat = g.createPattern(wrapSpr, "repeat");
    if (pat && pat.setTransform) {
      const m = new DOMMatrix().rotate(-16).scale(560 / wrapSpr.width, 653 / wrapSpr.height);
      pat.setTransform(m);
    }
    return pat || "#7f1d1d";
  }
  return fillStr;
}

function bakeShapeListToSprite(items) {
  if (!items || items.length === 0) return null;
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  for (const it of items) {
    if (it.circle) {
      minX = Math.min(minX, it.cx - it.r); maxX = Math.max(maxX, it.cx + it.r);
      minY = Math.min(minY, it.cy - it.r); maxY = Math.max(maxY, it.cy + it.r);
    } else {
      const b = parsePathBounds(it.d);
      if (b) {
        minX = Math.min(minX, b.minX); maxX = Math.max(maxX, b.maxX);
        minY = Math.min(minY, b.minY); maxY = Math.max(maxY, b.maxY);
      }
    }
  }
  if (!isFinite(minX)) return null;

  const PAD = 5;
  const ox = Math.floor(minX - PAD);
  const oy = Math.floor(minY - PAD);
  const wLog = Math.ceil(maxX + PAD) - ox;
  const hLog = Math.ceil(maxY + PAD) - oy;
  const SCALE = 2.0;
  const c = makeOffscreen(Math.max(1, Math.round(wLog * SCALE)), Math.max(1, Math.round(hLog * SCALE)));
  const g = get2d(c);
  g.scale(SCALE, SCALE);
  g.translate(-ox, -oy);

  const fullBounds = { minX: ox, minY: oy, maxX: ox + wLog, maxY: oy + hLog };
  for (const it of items) {
    g.save();
    if (it.alpha !== undefined) g.globalAlpha = it.alpha;
    g.fillStyle = resolveCanvasFill(g, it.fill, fullBounds);
    if (it.circle) {
      g.beginPath(); g.arc(it.cx, it.cy, it.r, 0, Math.PI * 2); g.fill();
    } else {
      const p2d = new Path2D(it.d);
      g.fill(p2d);
      if (it.stroke) {
        g.strokeStyle = it.stroke;
        g.lineWidth = it.strokeWidth || 1.1;
        g.stroke(p2d);
      }
    }
    g.restore();
  }
  return { canvas: c, ox, oy, wLog, hLog };
}

function bakeBirdBoneSprites(skinKey) {
  const brandPal = BRANDBOOK_PALETTES[skinKey];
  const neckFill = brandPal ? brandPal.neck
    : skinKey === "gift-wrap" ? "url(#tartanWrapPattern)"
    : skinKey === "foil" ? "url(#goldFoilGrad)"
    : skinKey === "matisse" ? "#1b6e4d"
    : skinKey === "bright" ? "#284094" : "#293d8e";

  const dorsalFill = brandPal ? (brandPal.map["#205f69"] || neckFill)
    : skinKey === "gift-wrap" ? "url(#tartanWrapPattern)"
    : skinKey === "foil" ? "url(#goldFoilGrad)"
    : skinKey === "matisse" ? "#205f69"
    : skinKey === "bright" ? "#283f84" : "#2d337a";

  const lists = {
    legs_back: [], wing_right: [], tail: [], legs: [],
    // Rounded C1 dorsal mantle bridge (hidden under open wing in flight; fills the perched dorsal spine cleanly up to the white outline!)
    body: [{ d: "M 70 -73.5 C 44 -71.5, 10 -66, -24 -45 C -50 -29, -68 -5, -82 28 L -46 10 L 20 -38 L 70 -54 Z", fill: dorsalFill }],
    wing_left: [],
    head_cranium: [{ circle: true, cx: 78, cy: -38, r: 23, fill: neckFill }],
    head_beak: [], head_face: []
  };

  if (skinKey === "gift-wrap") {
    const baseData = BUNDLE.skins["gift-wrap"];
    for (const b of BONE_NAMES) {
      const undercoats = (baseData[b] || []).filter(sh => sh.undercoat);
      for (const sh of undercoats) {
        const fillVal = (b === "legs" || b === "legs_back") ? "#991b1b" : "url(#tartanWrapPattern)";
        const targetKey = b === "head" ? "head_cranium" : b;
        lists[targetKey].push({ d: sh.d, fill: fillVal, stroke: "rgba(254, 240, 138, 0.28)", strokeWidth: 1.1 });
        if (b === "wing_right") lists.wing_right.push({ d: sh.d, fill: "#040a18", alpha: 0.34 });
      }
    }
    lists.head_beak.push({ d: "M 140 -24 L 183 -4 L 138 -2 Z", fill: "url(#goldFoilGrad)" });
    lists.head_face.push(
      { circle: true, cx: 123, cy: -36, r: 6.5, fill: "#fef3c7" },
      { circle: true, cx: 123.5, cy: -36, r: 4.3, fill: "#1e1b4b" },
      { circle: true, cx: 125, cy: -37.5, r: 1.5, fill: "#ffffff" }
    );
  } else {
    const bundleKey = (brandPal || skinKey === "matisse") ? "bird1" : (skinKey === "foil" ? "gift-wrap" : skinKey);
    const skinData = BUNDLE.skins[bundleKey];
    for (const b of BONE_NAMES) {
      for (const sh of (skinData[b] || [])) {
        let fillCol = (brandPal && brandPal.map[sh.fill]) ? brandPal.map[sh.fill] : sh.fill;
        if (b === "wing_right" && fillCol.startsWith("#")) fillCol = darkenHex(fillCol, 0.72);
        let targetKey = b;
        if (b === "head") {
          targetKey = sh.part === "beak" ? "head_beak" : (sh.part === "face" ? "head_face" : "head_cranium");
        }
        if (sh.circle) {
          lists[targetKey].push({ circle: true, cx: sh.cx, cy: sh.cy, r: sh.r, fill: fillCol });
        } else {
          lists[targetKey].push({ d: sh.d, fill: fillCol });
          if (b === "wing_right" && !fillCol.startsWith("#") && !fillCol.startsWith("rgb") && sh.undercoat) {
            lists.wing_right.push({ d: sh.d, fill: "#040a18", alpha: 0.32 });
          }
        }
      }
    }
  }

  BAKED_BONES = {};
  for (const [k, arr] of Object.entries(lists)) {
    BAKED_BONES[k] = bakeShapeListToSprite(arr);
  }

  // Bake soft, silhouette-clipped cast shadows from wing_left onto body (destination-in clipped -> 0.0px sky bleed!)
  if (BAKED_BONES.body) {
    const bSp = BAKED_BONES.body;
    const bakeClippedBodyShadow = (pathStr, fillCol, blurCol, blurPx) => {
      const sc = makeOffscreen(bSp.canvas.width, bSp.canvas.height);
      const sg = get2d(sc);
      sg.save();
      sg.scale(2.0, 2.0);
      sg.translate(-bSp.ox, -bSp.oy);
      sg.fillStyle = fillCol;
      sg.shadowColor = blurCol;
      sg.shadowBlur = blurPx;
      sg.fill(new Path2D(pathStr));
      sg.restore();
      sg.globalCompositeOperation = "destination-in";
      sg.drawImage(bSp.canvas, 0, 0);
      return { canvas: sc, ox: bSp.ox, oy: bSp.oy, wLog: bSp.wLog, hLog: bSp.hLog };
    };
    // Cast shadow hugging right beneath the folded wing onto the rounded chest, flank, and hip
    BAKED_BONES.wing_shadow_folded = bakeClippedBodyShadow(
      "M 22 -42 C 2 -16, -24 14, -58 50 L -38 68 C -4 32, 22 0, 40 -24 Z",
      "rgba(4, 10, 24, 0.44)",
      "rgba(4, 10, 24, 0.52)",
      9
    );
    // Subtle ambient under-wingpit shadow during open-wing flight
    BAKED_BONES.wing_shadow_flight = bakeClippedBodyShadow(
      "M 26 -52 C 2 -30, -28 -2, -62 28 L -76 12 C -42 -24, -8 -48, 18 -60 Z",
      "rgba(4, 10, 24, 0.28)",
      "rgba(4, 10, 24, 0.38)",
      10
    );
  }

  // Bake delicate, 100% silhouette-clipped warm neon grazing rims & 120% flash speculars
  // directly along the true exterior sky-facing contours (zero internal joint-seam artifacts, 0.0px sky bleed!)
  function bakeBoneContourNeonPair(baseSp, contourPathStr, glowWidthLog, rimWidthLog, paintZoneMaskFn) {
    if (!baseSp) return null;
    const w = baseSp.canvas.width, h = baseSp.canvas.height;
    const p2d = new Path2D(contourPathStr);

    const zoneMask = makeOffscreen(w, h);
    const gz = get2d(zoneMask);
    gz.save();
    gz.scale(2.0, 2.0);
    gz.translate(-baseSp.ox, -baseSp.oy);
    paintZoneMaskFn(gz, baseSp);
    gz.restore();
    // Strict intersection with the bone's exact alpha silhouette -> 0.0px sky bleed!
    gz.globalCompositeOperation = "destination-in";
    gz.drawImage(baseSp.canvas, 0, 0);

    function paintContourRibbon(strokeCol, widthLog, blurDevPx) {
      const layer = makeOffscreen(w, h);
      const gl = get2d(layer);
      gl.save();
      let usedFilter = false;
      if (blurDevPx > 0.25) {
        try {
          if ("filter" in gl) {
            gl.filter = `blur(${blurDevPx.toFixed(1)}px)`;
            usedFilter = Boolean(gl.filter && gl.filter !== "none");
          }
        } catch (_) {}
      }
      gl.scale(2.0, 2.0);
      gl.translate(-baseSp.ox, -baseSp.oy);
      gl.lineCap = "round";
      gl.lineJoin = "round";
      gl.strokeStyle = strokeCol;
      if (usedFilter || blurDevPx <= 0.25) {
        gl.lineWidth = widthLog;
        gl.stroke(p2d);
      } else {
        // Multi-pass soft feather fallback when Canvas2D filter is unavailable
        gl.globalAlpha = 0.35;
        gl.lineWidth = widthLog * 1.65;
        gl.stroke(p2d);
        gl.globalAlpha = 0.65;
        gl.lineWidth = widthLog;
        gl.stroke(p2d);
      }
      gl.restore();
      gl.globalCompositeOperation = "destination-in";
      gl.drawImage(zoneMask, 0, 0);
      return layer;
    }

    // 1) Steady distant backlit rim (70% -> 100%): tight contour light without a broad overhead softbox spill
    const steady = makeOffscreen(w, h);
    const gs = get2d(steady);
    gs.drawImage(paintContourRibbon("rgba(255, 194, 98, 0.26)",  glowWidthLog, glowWidthLog * 0.65), 0, 0);
    gs.drawImage(paintContourRibbon("rgba(255, 245, 216, 0.78)", rimWidthLog,  0.8), 0, 0);

    // 2) 120% cold-gas breakdown flash glint: responsive golden edge + crisp ivory specular hairline
    const flash = makeOffscreen(w, h);
    const gf = get2d(flash);
    gf.drawImage(paintContourRibbon("rgba(255, 182, 68, 0.46)",  glowWidthLog * 1.25, glowWidthLog * 0.85), 0, 0);
    gf.drawImage(paintContourRibbon("rgba(255, 252, 242, 0.94)", rimWidthLog * 1.05,  0.7), 0, 0);

    return {
      steady: { canvas: steady, ox: baseSp.ox, oy: baseSp.oy, wLog: baseSp.wLog, hLog: baseSp.hLog },
      flash:  { canvas: flash,  ox: baseSp.ox, oy: baseSp.oy, wLog: baseSp.wLog, hLog: baseSp.hLog }
    };
  }

  // 1) Top of head / crown & forehead arch (y = -80 .. -62, feathering smoothly into nape & beak)
  BAKED_BONES.neon_crown = bakeBoneContourNeonPair(
    BAKED_BONES.head_cranium,
    "M 73.0 -73.8 C 88.5 -80.2, 110.5 -80.0, 130.5 -67.0",
    11.5, 3.2,
    (gz) => {
      const vg = gz.createLinearGradient(104, -81, 98, -46);
      vg.addColorStop(0.00, "rgba(255,255,255,1.00)");
      vg.addColorStop(0.62, "rgba(255,255,255,0.55)");
      vg.addColorStop(1.00, "rgba(255,255,255,0.00)");
      gz.fillStyle = vg;
      gz.fillRect(68, -90, 72, 52);
      gz.globalCompositeOperation = "destination-out";
      const hg = gz.createLinearGradient(126, 0, 136, 0);
      hg.addColorStop(0.00, "rgba(0,0,0,0.00)");
      hg.addColorStop(1.00, "rgba(0,0,0,1.00)");
      gz.fillStyle = hg;
      gz.fillRect(125, -92, 68, 96);
      gz.globalCompositeOperation = "source-over";
    }
  );

  // 2) Upper beak culmen ridge (catches grazing overhead-left neon light cleanly on ochre, coral, indigo, and gold!)
  BAKED_BONES.neon_beak = bakeBoneContourNeonPair(
    BAKED_BONES.head_beak,
    "M 129.0 -67.5 C 143.5 -53.0, 160.0 -30.5, 183.5 -3.2",
    9.2, 3.0,
    (gz) => {
      const bg = gz.createLinearGradient(164, -44, 146, -18);
      bg.addColorStop(0.00, "rgba(255,255,255,1.00)");
      bg.addColorStop(0.60, "rgba(255,255,255,0.50)");
      bg.addColorStop(1.00, "rgba(255,255,255,0.00)");
      gz.fillStyle = bg;
      gz.fillRect(124, -76, 72, 88);
    }
  );

  // 3) Upper nape & withers along the rounded dorsal spine ridge (fades gently down the upper back)
  BAKED_BONES.neon_withers = bakeBoneContourNeonPair(
    BAKED_BONES.body,
    "M 71.0 -73.5 C 45.0 -71.5, 12.0 -66.0, -22.0 -46.0",
    12.5, 3.2,
    (gz) => {
      const rg = gz.createRadialGradient(48, -74, 6, 30, -68, 76);
      rg.addColorStop(0.00, "rgba(255,255,255,0.96)");
      rg.addColorStop(0.55, "rgba(255,255,255,0.50)");
      rg.addColorStop(1.00, "rgba(255,255,255,0.00)");
      gz.fillStyle = rg;
      gz.fillRect(-45, -86, 130, 68);
    }
  );

  // 4) Folded wing upper shoulder cap right beneath the withers
  BAKED_BONES.neon_wing_shoulder = bakeBoneContourNeonPair(
    BAKED_BONES.wing_left,
    "M 32.5 -46.5 C 23.0 -59.5, 12.5 -69.5, -5.0 -75.4",
    11.0, 3.4,
    (gz) => {
      const rg = gz.createRadialGradient(22, -59, 4, 18, -59, 36);
      rg.addColorStop(0.00, "rgba(255,255,255,0.92)");
      rg.addColorStop(0.58, "rgba(255,255,255,0.44)");
      rg.addColorStop(1.00, "rgba(255,255,255,0.00)");
      gz.fillStyle = rg;
      gz.fillRect(-28, -104, 72, 86);
    }
  );

  // ==========================================================================
  // BAKE DEDICATED 6-BONE UPRIGHT PERCHED CORVID RIG (bird07)
  //   Eliminates flying-pose hunch & mid-body wing joint: upright ~53 deg
  //   posture, convex breast, and folded wing resting naturally on the back!
  // ==========================================================================
  PERCHED_BAKED_BONES = {};
  if (BUNDLE.perched && BUNDLE.perched.skins) {
    const flankFill = brandPal ? (brandPal.map["#f1aa2a"] || dorsalFill)
      : skinKey === "gift-wrap" ? "url(#tartanWrapPattern)"
      : skinKey === "foil" ? "url(#goldFoilGrad)"
      : skinKey === "matisse" ? "#f1aa2a"
      : skinKey === "bright" ? "#2a4494" : "#2e4ba0";

    const rumpFill = brandPal ? (brandPal.map["#da2c1e"] || dorsalFill)
      : skinKey === "gift-wrap" ? "url(#tartanWrapPattern)"
      : skinKey === "foil" ? "url(#goldFoilGrad)"
      : skinKey === "matisse" ? "#da2c1e"
      : skinKey === "bright" ? "#5c2356" : "#261f54";

    const pHeadPivot = BUNDLE.perched.pivots.head || [20.5, -78.1];
    const tartanStroke = skinKey === "gift-wrap" ? "rgba(254, 240, 138, 0.28)" : undefined;
    const pLists = {
      legs_back: [], tail: [], legs: [],
      // Anatomical under-wing ribcage, dorsal spine mantle, and rump bridge (100% hidden under folded wing when perched;
      // seamlessly fills the bird's back and flank when open braking wings lift upward during landing!)
      body: [
        {
          d: "M -32.0 -71.0 C -54.5 -40.0, -66.0 18.0, -74.0 82.0 L -32.0 74.0 L 14.0 24.0 L 32.0 -36.0 L 18.0 -66.0 Z",
          fill: flankFill,
          stroke: tartanStroke,
          strokeWidth: 1.1
        },
        {
          d: "M -32.0 -71.0 C -54.5 -40.0, -66.0 18.0, -74.0 82.0 L -57.0 75.0 C -44.0 15.0, -32.0 -36.0, -12.0 -64.0 Z",
          fill: dorsalFill
        },
        {
          d: "M -68.5 46.0 C -70.8 58.0, -72.5 70.0, -74.0 82.0 L -34.0 74.0 L -22.0 44.0 Z",
          fill: rumpFill
        },
        { circle: true, cx: pHeadPivot[0], cy: pHeadPivot[1] + 4.2, r: 16.2, fill: neckFill }
      ],
      wing_left: [],
      head_cranium: [{ circle: true, cx: pHeadPivot[0], cy: pHeadPivot[1] - 2.5, r: 15.0, fill: neckFill }],
      head_beak: [], head_face: []
    };

    if (skinKey === "gift-wrap") {
      const pBase = BUNDLE.perched.skins["bird1"];
      for (const b of PERCHED_BONE_NAMES) {
        for (const sh of (pBase[b] || [])) {
          if (b === "head") {
            if (sh.part === "face") {
              pLists.head_face.push(sh);
            } else if (sh.undercoat && sh.part === "beak") {
              pLists.head_beak.push({ d: sh.d, fill: "url(#goldFoilGrad)" });
            } else if (sh.undercoat) {
              pLists.head_cranium.push({
                d: sh.d,
                fill: "url(#tartanWrapPattern)",
                stroke: "rgba(254, 240, 138, 0.28)",
                strokeWidth: 1.1
              });
            }
          } else if (sh.undercoat) {
            const fillVal = (b === "legs" || b === "legs_back") ? "#991b1b" : "url(#tartanWrapPattern)";
            pLists[b].push({ d: sh.d, fill: fillVal, stroke: "rgba(254, 240, 138, 0.28)", strokeWidth: 1.1 });
          }
        }
      }
    } else {
      const pBundleKey = (brandPal || skinKey === "matisse" || skinKey === "foil") ? "bird1" : skinKey;
      const pSkinData = BUNDLE.perched.skins[pBundleKey] || BUNDLE.perched.skins["bird1"];
      for (const b of PERCHED_BONE_NAMES) {
        for (const sh of (pSkinData[b] || [])) {
          let fillCol = sh.fill;
          if (skinKey === "foil") {
            fillCol = sh.part === "face" ? sh.fill : "url(#goldFoilGrad)";
          } else if (brandPal && brandPal.map[fillCol]) {
            fillCol = brandPal.map[fillCol];
          }
          let targetKey = b;
          if (b === "head") {
            targetKey = sh.part === "beak" ? "head_beak" : (sh.part === "face" ? "head_face" : "head_cranium");
          }
          if (sh.circle) {
            pLists[targetKey].push({ circle: true, cx: sh.cx, cy: sh.cy, r: sh.r, fill: fillCol });
          } else {
            pLists[targetKey].push({ d: sh.d, fill: fillCol });
          }
        }
      }
    }

    for (const [k, arr] of Object.entries(pLists)) {
      PERCHED_BAKED_BONES[k] = bakeShapeListToSprite(arr);
    }

    // Soft cast shadow from the folded wing onto the upright chest & flank (100% clipped to body!)
    if (PERCHED_BAKED_BONES.body) {
      const pbSp = PERCHED_BAKED_BONES.body;
      const sc = makeOffscreen(pbSp.canvas.width, pbSp.canvas.height);
      const sg = get2d(sc);
      sg.save();
      sg.scale(2.0, 2.0);
      sg.translate(-pbSp.ox, -pbSp.oy);
      sg.fillStyle = "rgba(4, 10, 24, 0.36)";
      sg.shadowColor = "rgba(4, 10, 24, 0.46)";
      sg.shadowBlur = 7;
      sg.fill(new Path2D(
        "M 21.4 -46.5 C 23.0 -24.0, 5.0 12.0, -29.6 47.0 L -67.3 71.8 L -56.0 80.5 C -19.0 55.0, 15.0 19.0, 30.5 -20.5 C 32.0 -33.0, 29.0 -41.5, 21.4 -46.5 Z"
      ));
      sg.restore();
      sg.globalCompositeOperation = "destination-in";
      sg.drawImage(pbSp.canvas, 0, 0);
      PERCHED_BAKED_BONES.wing_shadow_folded = {
        canvas: sc, ox: pbSp.ox, oy: pbSp.oy, wLog: pbSp.wLog, hLog: pbSp.hLog
      };
    }

    // Crisp distant backlit neon rim & ignition flash speculars on perched crown, beak, & upper dorsal spine
    // (lateral folded-wing shoulder stays in shadow — distant backlighting behind the bird cannot reach it)
    PERCHED_BAKED_BONES.neon_crown = bakeBoneContourNeonPair(
      PERCHED_BAKED_BONES.head_cranium,
      "M -1.5 -125.0 C 17.0 -140.2, 48.0 -141.0, 68.2 -127.6",
      4.2, 1.9,
      (gz) => {
        const vg = gz.createLinearGradient(34, -142, 32, -124);
        vg.addColorStop(0.00, "rgba(255,255,255,1.00)");
        vg.addColorStop(0.55, "rgba(255,255,255,0.45)");
        vg.addColorStop(1.00, "rgba(255,255,255,0.00)");
        gz.fillStyle = vg;
        gz.fillRect(-12, -148, 88, 28);
      }
    );

    PERCHED_BAKED_BONES.neon_beak = bakeBoneContourNeonPair(
      PERCHED_BAKED_BONES.head_beak,
      "M 67.8 -127.8 C 88.0 -123.0, 106.5 -113.5, 119.5 -101.0",
      3.8, 1.8,
      (gz) => {
        const bg = gz.createLinearGradient(98, -125, 91, -112);
        bg.addColorStop(0.00, "rgba(255,255,255,1.00)");
        bg.addColorStop(0.55, "rgba(255,255,255,0.45)");
        bg.addColorStop(1.00, "rgba(255,255,255,0.00)");
        gz.fillStyle = bg;
        gz.fillRect(60, -135, 68, 36);
      }
    );

    PERCHED_BAKED_BONES.neon_withers = bakeBoneContourNeonPair(
      PERCHED_BAKED_BONES.body,
      "M -26.8 -77.2 C -41.5 -64.5, -60.0 -44.0, -75.6 -17.4",
      4.4, 1.9,
      (gz) => {
        const rg = gz.createRadialGradient(-34, -71, 2, -44, -60, 34);
        rg.addColorStop(0.00, "rgba(255,255,255,0.92)");
        rg.addColorStop(0.55, "rgba(255,255,255,0.40)");
        rg.addColorStop(1.00, "rgba(255,255,255,0.00)");
        gz.fillStyle = rg;
        gz.fillRect(-88, -90, 74, 66);
      }
    );
  }
}

const TRANSITION_CURVES_BY_BONE = BUNDLE.mitosis_transitions.map(tr => {
  const byBone = {};
  for (const b of BONE_NAMES) byBone[b] = [];
  for (const c of tr.curves) {
    const bk = byBone[c.bone] ? c.bone : "body";
    byBone[bk].push(c);
  }
  return byBone;
});

// Exact bird06 eye center in local bird coordinates (mirrors onto hero_05_head_beak_leaf at world ~(658.9, 692.7))
const BIRD06_EYE_LX = 120.7;
const BIRD06_EYE_LY = -40.8;

// Joint-accurate persistent white illustration outlines for bird06 + precomputed eye-outward reveal segments:
//   Splits cross-joint throat/beak curves cleanly across head_beak, head_face, head_cranium, and body,
//   and orders each segment away from the eye so Beat 2 radiates organically from head/eye -> body -> wings & tail!
const { FINAL_OUTLINE_PATHS, FINAL_OUTLINE_REVEAL_SEGS } = (function buildJointCleanOutlinePaths() {
  const buckets = {
    legs_back: [], wing_right: [], tail: [], legs: [],
    body: [], head_cranium: [], head_face: [], head_beak: [], wing_left: []
  };

  function classifyOutlinePoint(bk, x, y) {
    if (bk === "wing_left" || bk === "wing_right" || bk === "tail" || bk === "legs" || bk === "legs_back") {
      return bk;
    }
    // Separate head/throat/beak points from body along the anatomical neck seam (x >= 70 + max(0, y+70)*0.30)
    const neckX = 70.0 + Math.max(0, y + 70.0) * 0.30;
    if (x >= neckX && y <= 24.0) {
      if (x >= 134.5) return "head_beak";
      if (x >= 110.0 && x <= 131.0 && y >= -50.0 && y <= -28.0) return "head_face";
      return "head_cranium";
    }
    return "body";
  }

  const finalCurves = BUNDLE.mitosis_transitions[4].curves;
  for (const c of finalCurves) {
    const pts = c.p1;
    let curKey = classifyOutlinePoint(c.bone, pts[0][0], pts[0][1]);
    let seg = [pts[0]];
    for (let i = 1; i < pts.length; i++) {
      const k = classifyOutlinePoint(c.bone, pts[i][0], pts[i][1]);
      if (k === curKey) {
        seg.push(pts[i]);
      } else {
        const mid = [0.5 * (pts[i - 1][0] + pts[i][0]), 0.5 * (pts[i - 1][1] + pts[i][1])];
        seg.push(mid);
        if (seg.length >= 2) buckets[curKey].push(seg);
        curKey = k;
        seg = [mid, pts[i]];
      }
    }
    if (seg.length >= 2) buckets[curKey].push(seg);
  }

  const out = {};
  const revealSegs = {};
  for (const [k, segList] of Object.entries(buckets)) {
    const p = new Path2D();
    const rList = [];
    for (const pts of segList) {
      p.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < pts.length - 1; i++) {
        p.quadraticCurveTo(pts[i][0], pts[i][1], 0.5 * (pts[i][0] + pts[i + 1][0]), 0.5 * (pts[i][1] + pts[i + 1][1]));
      }
      p.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);

      // Orient segment outward from the eye so progressive drawing sweeps smoothly from head -> body -> wingtips/tail
      const d0 = Math.hypot(pts[0][0] - BIRD06_EYE_LX, pts[0][1] - BIRD06_EYE_LY);
      const d1 = Math.hypot(pts[pts.length - 1][0] - BIRD06_EYE_LX, pts[pts.length - 1][1] - BIRD06_EYE_LY);
      const ordered = d1 < d0 ? pts.slice().reverse() : pts;
      const cumLen = [0];
      let totalLen = 0;
      for (let i = 1; i < ordered.length; i++) {
        totalLen += Math.hypot(ordered[i][0] - ordered[i - 1][0], ordered[i][1] - ordered[i - 1][1]);
        cumLen.push(totalLen);
      }
      if (totalLen > 0.25) {
        const dNear = Math.min(d0, d1);
        const radialNorm = clamp01((dNear - 6.0) / 415.0);
        // Anatomical flow bias so contours sweep cohesively: eye -> beak/crown -> throat/chest -> wings -> legs/tail
        const boneMinStart = {
          head_face: 0.00,
          head_beak: 0.03,
          head_cranium: 0.05,
          body: 0.13,
          wing_left: 0.26,
          wing_right: 0.28,
          legs: 0.38,
          legs_back: 0.40,
          tail: 0.46
        };
        const minD = boneMinStart[k] ?? 0.22;
        const dStart = k === "head_face" ? 0.0 : clamp01(Math.max(minD, radialNorm * 0.78));
        const span = k === "head_face" ? 0.10 : 0.20;
        rList.push({ pts: ordered, cumLen, totalLen, dStart, span });
      }
    }
    if (k === "body") {
      // Smooth snow-white rim along the rounded C1 Hermite dorsal spine (hidden under wing at rest, revealed when perched!)
      p.addPath(new Path2D("M 70 -73.5 C 44 -71.5, 10 -66, -24 -45 C -50 -29, -68 -5, -82 28"));
    }
    out[k] = p;
    revealSegs[k] = rList;
  }
  return { FINAL_OUTLINE_PATHS: out, FINAL_OUTLINE_REVEAL_SEGS: revealSegs };
})();

const PERCHED_OPEN_SPINE_PATH = new Path2D("M -43.5 -50.0 C -56.0 -16.0, -66.0 28.0, -73.5 80.0");
const PERCHED_OUTLINE_PATHS = (function buildPerchedOutlinePaths() {
  const out = {};
  const src = (BUNDLE.perched && BUNDLE.perched.outlines) || {};
  for (const [k, dStr] of Object.entries(src)) {
    out[k] = dStr ? new Path2D(dStr) : null;
  }
  return out;
})();

function strokeFinalOutlinePart(g, partKey, lineWidth, alpha, outlineMap = FINAL_OUTLINE_PATHS) {
  const path = outlineMap[partKey];
  if (!path || alpha <= 0.004) return;
  g.save();
  g.strokeStyle = "#f8fafc";
  g.lineWidth = lineWidth;
  g.lineCap = "round";
  g.lineJoin = "round";
  g.globalAlpha *= alpha;
  g.stroke(path);
  g.restore();
}

// Radial eye-outward progressive reveal of final bird06 contours with a delicate frost/moonlight rim wave
function strokeProgressiveOutlinePart(g, partKey, lineWidth, alpha, revealU) {
  if (revealU >= 0.999) {
    strokeFinalOutlinePart(g, partKey, lineWidth, alpha, FINAL_OUTLINE_PATHS);
    return;
  }
  if (alpha <= 0.004 || revealU <= 0.001) return;
  const segs = FINAL_OUTLINE_REVEAL_SEGS[partKey];
  if (!segs || segs.length === 0) return;

  g.save();
  g.lineCap = "round";
  g.lineJoin = "round";
  const baseAlpha = g.globalAlpha * alpha;
  const waveTips = [];

  // Pass 1: Crisp snow-white bird06 contours drawing outward from the eye
  g.beginPath();
  for (const seg of segs) {
    const u = clamp01((revealU - seg.dStart) / seg.span);
    if (u <= 0.002) continue;
    const pts = seg.pts;
    const n = pts.length;
    if (u >= 0.998) {
      g.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < n - 1; i++) {
        g.quadraticCurveTo(pts[i][0], pts[i][1], 0.5 * (pts[i][0] + pts[i + 1][0]), 0.5 * (pts[i][1] + pts[i + 1][1]));
      }
      g.lineTo(pts[n - 1][0], pts[n - 1][1]);
    } else {
      const targetLen = seg.totalLen * u;
      g.moveTo(pts[0][0], pts[0][1]);
      let tipX = pts[0][0], tipY = pts[0][1];
      let prevX = pts[0][0], prevY = pts[0][1];
      for (let i = 1; i < n; i++) {
        const cl = seg.cumLen[i];
        if (cl <= targetLen) {
          g.lineTo(pts[i][0], pts[i][1]);
          prevX = tipX = pts[i][0];
          prevY = tipY = pts[i][1];
        } else {
          const pl = seg.cumLen[i - 1];
          const frac = (targetLen - pl) / Math.max(0.0001, cl - pl);
          tipX = pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * frac;
          tipY = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * frac;
          g.lineTo(tipX, tipY);
          prevX = pts[i - 1][0];
          prevY = pts[i - 1][1];
          break;
        }
      }
      if (u > 0.08 && u < 0.94) {
        waveTips.push([prevX, prevY, tipX, tipY, Math.sin(u * Math.PI)]);
      }
    }
  }
  g.strokeStyle = "#f8fafc";
  g.lineWidth = lineWidth;
  g.globalAlpha = baseAlpha;
  g.stroke();

  // Pass 2: Subtle frost/moonlight rim shimmer along the actively advancing contour wave front (no isolated dots)
  if (waveTips.length > 0) {
    g.strokeStyle = "#bae6fd";
    g.lineWidth = lineWidth * 2.4;
    g.globalAlpha = baseAlpha * 0.30;
    g.beginPath();
    for (const [px, py, tx, ty] of waveTips) {
      g.moveTo(px, py);
      g.lineTo(tx, ty);
    }
    g.stroke();

    g.strokeStyle = "#ffffff";
    g.lineWidth = lineWidth * 1.25;
    g.globalAlpha = baseAlpha * 0.55;
    g.beginPath();
    for (const [px, py, tx, ty] of waveTips) {
      g.moveTo(px, py);
      g.lineTo(tx, ty);
    }
    g.stroke();
  }
  g.restore();
}

// Beat 1 Pareidolia Dewdrop-Eye: awakens on hero_05_head_beak_leaf at the exact bird06 eye before contours bloom
function drawPareidoliaEye(g, eyeAlpha, sparkAlpha) {
  if (eyeAlpha <= 0.003) return;
  const ex = BIRD06_EYE_LX;
  const ey = BIRD06_EYE_LY;
  const rScale = lerp(0.56, 1.0, clamp01(eyeAlpha * 1.18));

  g.save();
  // Soft cool-moonlight pareidolia aura pulse during Beat 1
  if (sparkAlpha > 0.005) {
    const auraR = 13.5 * lerp(0.80, 1.12, sparkAlpha);
    const gr = g.createRadialGradient(ex, ey, 2.0, ex, ey, auraR);
    gr.addColorStop(0.0, `rgba(224, 242, 254, ${(0.28 * sparkAlpha).toFixed(3)})`);
    gr.addColorStop(0.55, `rgba(186, 230, 253, ${(0.11 * sparkAlpha).toFixed(3)})`);
    gr.addColorStop(1.0, "rgba(186, 230, 253, 0.0)");
    g.fillStyle = gr;
    g.beginPath();
    g.arc(ex, ey, auraR, 0, Math.PI * 2);
    g.fill();
  }

  // Organic dark leaf-hollow rim so the dewdrop eye sits naturally inside the variegated hosta leaf
  g.globalAlpha = eyeAlpha * 0.42;
  g.fillStyle = "#04100e";
  g.beginPath();
  g.arc(ex, ey, 7.6 * rScale, 0, Math.PI * 2);
  g.fill();

  // Glossy obsidian-indigo dewdrop iris
  g.globalAlpha = eyeAlpha * 0.98;
  g.fillStyle = "#07101f";
  g.beginPath();
  g.arc(ex, ey, 6.0 * rScale, 0, Math.PI * 2);
  g.fill();

  // Subtle deep-sapphire lower iris sheen for living depth
  g.globalAlpha = eyeAlpha * 0.45;
  g.fillStyle = "#2b5d7a";
  g.beginPath();
  g.arc(ex - 1.2 * rScale, ey + 1.5 * rScale, 2.6 * rScale, 0, Math.PI * 2);
  g.fill();

  // Delicate ivory-frost eye ring anticipating bird06's exact white eye contour
  g.globalAlpha = eyeAlpha * 0.78;
  g.strokeStyle = "#f8fafc";
  g.lineWidth = 1.45;
  g.beginPath();
  g.arc(ex, ey, 6.3 * rScale, 0, Math.PI * 2);
  g.stroke();

  // Crisp ivory pinpoint catchlight (offset +x/-y in local space -> upper-left on screen because dirScaleX = -1)
  const gx = ex + 2.1 * rScale;
  const gy = ey - 2.1 * rScale;
  g.globalAlpha = eyeAlpha;
  g.fillStyle = "#fffef5";
  g.beginPath();
  g.arc(gx, gy, 2.15 * rScale, 0, Math.PI * 2);
  g.fill();

  // Secondary micro specular dot opposite catchlight
  g.globalAlpha = eyeAlpha * 0.72;
  g.fillStyle = "#e0f2fe";
  g.beginPath();
  g.arc(ex - 1.9 * rScale, ey + 1.9 * rScale, 0.8 * rScale, 0, Math.PI * 2);
  g.fill();
  g.restore();
}

function strokeInterpolatedCurvesOnCanvas(g, curves, u, lineWidth, alpha) {
  if (!curves || curves.length === 0 || alpha <= 0.004) return;
  g.save();
  g.strokeStyle = "#f8fafc";
  g.lineWidth = lineWidth;
  g.lineCap = "round";
  g.lineJoin = "round";
  g.globalAlpha *= alpha;
  g.beginPath();
  for (const c of curves) {
    const p0 = c.p0, p1 = c.p1;
    const n = p0.length;
    g.moveTo(p0[0][0] + (p1[0][0] - p0[0][0]) * u, p0[0][1] + (p1[0][1] - p0[0][1]) * u);
    for (let i = 1; i < n - 1; i++) {
      const xi = p0[i][0] + (p1[i][0] - p0[i][0]) * u;
      const yi = p0[i][1] + (p1[i][1] - p0[i][1]) * u;
      const xn = p0[i + 1][0] + (p1[i + 1][0] - p0[i + 1][0]) * u;
      const yn = p0[i + 1][1] + (p1[i + 1][1] - p0[i + 1][1]) * u;
      g.quadraticCurveTo(xi, yi, 0.5 * (xi + xn), 0.5 * (yi + yn));
    }
    g.lineTo(
      p0[n - 1][0] + (p1[n - 1][0] - p0[n - 1][0]) * u,
      p0[n - 1][1] + (p1[n - 1][1] - p0[n - 1][1]) * u
    );
  }
  g.stroke();
  g.restore();
}

function boneColorAlpha(partKey, colorFill) {
  if (colorFill <= 0.001) return 0.0;
  if (colorFill >= 0.999) return 1.0;
  const d = BONE_BLOOM_DIST[partKey] ?? 0.3;
  return clamp01((colorFill - d * 0.48) / 0.52);
}

function blitBonePart(g, partKey, colorFill, boneStore = BAKED_BONES) {
  const sp = boneStore[partKey];
  if (!sp) return;
  const a = boneColorAlpha(partKey, colorFill);
  if (a <= 0.002) return;
  if (a >= 0.999) {
    g.drawImage(sp.canvas, sp.ox, sp.oy, sp.wLog, sp.hLog);
  } else {
    g.save();
    g.globalAlpha *= a;
    g.drawImage(sp.canvas, sp.ox, sp.oy, sp.wLog, sp.hLog);
    g.restore();
  }
}

// ============================================================================
// 5. MULTI-LANGUAGE I18N (eng-us, ru-ru, fr-fr, ch-ch, es-es — Ticket #27),
//    URL PARAMETERS & DRAWER CONTROLS SYNC
// ============================================================================
const VALID_LANGS = ["eng-us", "ru-ru", "fr-fr", "ch-ch", "es-es"];

const I18N = {
  "eng-us": {
    htmlLang: "en-US",
    docTitle: "Animated Greeting Card — Botanical Bird & Winter Neon",
    stageTip: "Click card or press Space — Pause / Resume",
    loadingTitle: "Loading greeting card…",
    miniPlayTip: "Pause / Resume (Space)",
    miniReplayTip: "Restart from beginning (R)",
    scrubTip: "Scrub timeline",
    miniMuteTip: "Mute / Unmute audio (S)",
    miniVolTip: "Volume",
    miniShareTip: "Share — copy full card URL",
    miniRecordTip: "Download MP4 video (21 s, 1080p · 30 FPS)",
    miniFsTip: "Fullscreen (F)",
    burgerTip: "Settings (M)",
    themeCycleNextTips: {
      day: "Switch to Day",
      night: "Switch to Night",
      automatic: "Switch to System (Auto)"
    },
    drawerAria: "Card Settings",
    drawerTitle: "Settings",
    themeDay: "☀️ Day",
    themeNight: "🌙 Night",
    secAppearance: "Greeting & Appearance",
    textPlaceholder: "Enter neon greeting text...",
    onLineY: "On line y=360",
    midLineY: "Centered y=360",
    togglePosTip: "Compare neon baseline vs optical center on upper-third line",
    baseY360: "base y=360",
    centerY360: "center y=360",
    widthWord: "width",
    fieldLang: "Language",
    langAutoOpt: "🌐 Auto (Browser)",
    fieldMode: "Theme",
    modeTip: "Day, Night, or System browser color scheme",
    modeOpts: {
      automatic: "🖥️ System (Auto)",
      day: "☀️ Day",
      night: "🌙 Night"
    },
    fieldSkin: "Bird Palette",
    skins: {
      "nordic-soul": "Nordic Soul (sapphire + ice + garnet)",
      "winter-hearth": "Winter Hearth (pine + terracotta)",
      "matisse": "Matisse",
      "amber-folk": "Warm Ochre & Fir (spruce + amber)",
      "bright": "Indigo & Coral",
      "neutral": "Northern Night",
      "gift-wrap": "Holiday Tartan"
    },
    fieldWinterBg: "Winter Scenography",
    winterBgOpts: {
      "nano-side-expanse": "Backdrop II: Open Expanse & Side Trunks (Default)",
      "side-expanse": "Backdrop II: Open Expanse & Side Trunks (Vector)",
      "perspective-3rows": "Backdrop II: 3-Row Geometric Perspective",
      "backdrop2": "Backdrop II: Dense 10×6 Grid"
    },
    fieldWipe: "Summer → Winter Transition",
    wipeOpts: {
      "cone-smooth": "Cone at y=360 (single smooth wave)",
      "curtain": "Classic sweeping arc curtain",
      "cone-dynamic": "Cone at y=360 (dynamic angle + ripple)",
      "cone-static": "Cone at y=360 (static 48° angle + ripple)"
    },
    fieldBacking: "Neon Glass Backing",
    backingOpts: {
      "contour": "Backing: Contour-cut glass + lit edge",
      "rect": "Backing: Rectangular glass + lit edge",
      "none": "Backing: No glass (suspended tubes)"
    },
    fieldMaterial: "Geometric Wing Optics",
    materialOpts: {
      "frost-ice": "Optics: A) Thick frosted glass / cast ice",
      "smoke-mirror": "Optics: B) Smoked half-mirror panels + floor",
      "thin-glass": "Optics: C) Thin float glass",
      "flat": "Optics: Flat matte translucency"
    },
    birdScale: "Perched Bird Size",
    shareBtn: "🔗 Share (Copy Full URL)",
    shareBtnTip: "Copy full greeting card URL with all active parameters",
    shareTgBtn: "Share in Telegram",
    shareTgBtnTip: "Send this animated greeting card directly to a Telegram chat",
    shareWebBtn: "🌐 Copy Web Link",
    shareWebBtnTip: "Copy universal web URL for WhatsApp, X, email, or any browser",
    shareToast: "✓ Card link copied to clipboard",
    recordBtn: "🎬 Download Video (.mp4)",
    recordBtnTip: "Render and download a high-quality 21 s Full HD 30 FPS MP4 video with sound",
    openBrowserBtn: "↗ Open in Browser (for MP4)",
    openBrowserBtnTip: "Open this card in your system browser if Telegram blocks MP4 downloads",
    exportTitle: "🎬 Rendering MP4 video…",
    exportPrep: "Mixing 48 kHz audio & starting encoder…",
    exportFrame: "Frame",
    exportFinalizing: "Finalizing MP4 container (fastStart)…",
    exportCancelBtn: "Cancel",
    exportDoneToast: "✓ MP4 video saved",
    exportCanceledToast: "Video export canceled",
    exportErrorToast: "Video export failed: ",
    secAudio: "Sound & Foley",
    soundOn: "🔊 Sound On",
    soundOff: "🔇 Sound Muted",
    sfxForest: "Night forest soundscape",
    sfxWings: "Wingbeats",
    sfxFlicker: "Neon starter & blink",
    sfxHum: "Gentle steady neon hum",
    devToolsTitle: "Developer tools",
    chkTelemetry: "Show telemetry overlay (D)",
    helpTitle: "Help",
    helpDesc: "Interactive greeting card: Sign the winter.",
    helpPrivacy: "No servers, no tracking — your card lives only in the link.",
    helpVersion: "Version",
    helpRepo: "Project documentation and sources",
    helpReportIssue: "Report an issue",
    secPlayer: "Player & Frame Step",
    stPhase: "Phase:",
    stStage: "State:",
    stRes: "Display:",
    msUnit: "ms",
    playBtn: "▶ Play",
    pauseBtn: "⏸ Pause",
    replayTip: "Restart",
    prevFrameBtn: "−1f",
    nextFrameBtn: "+1f",
    prevFrameTip: "Step back 1 frame ([)",
    nextFrameTip: "Step forward 1 frame (])",
    resOpts: {
      "auto": "Resolution: Auto (1K–2K, 4K+ → 2K)",
      "1k": "Resolution: 1K · Full HD (1920×1080)",
      "2k": "Resolution: 2K · QHD (2560×1440)",
      "4k": "Resolution: 4K · UHD (3840×2160)",
      "5k": "Resolution: 5K · Studio (5120×2880)"
    },
    secScenes: "Scene Bookmarks",
    jumps: {
      "0.120": "1. GIMP Foliage Growth (2015 ms)",
      "0.242": "2. Leaf Contour Lock = bird01 (4065 ms)",
      "0.310": "3. Anchored Morph 01→06 (5210 ms)",
      "0.430": "4. Gouache Color Fill (7225 ms)",
      "0.483": "5. Left Takeoff & Leaf Recoil (8115 ms)",
      "0.690": "6. Rightward Flight → Winter (11590 ms)",
      "0.846": "7. Branch Landing — Quiet Pause (14210 ms)",
      "0.905": "8. Neon Ignition: 2 Blinks (15210 ms)",
      "1.000": "9. Finale: Glowing Neon, Snow & Gaze"
    },
    secComp: "Composition & X-Ray",
    xrayBtn: "🔍 Botanical X-Ray (bird01)",
    chkThirds: "Rule of Thirds (3×3)",
    chkSpiral: "Golden Spiral (↙ → ↘)",
    chkTriangles: "Golden Triangles",
    chkSafe: "Safe Margins",
    chkGray: "Grayscale Value Check",
    xrayTitle: "X-Ray: Authentic GIMP Botanicals (hosta1 + fern2) = bird01",
    xrayRows: [
      "Near wing: white rim of hosta1-1 leaf + sharp fern2 fronds",
      "Head, beak & breast: two natural white-rimmed hosta1-1 leaves",
      "Far wing: curved pointed frond of fern2",
      "Tail & back: curved pointed frond of fern2"
    ],
    ph1: "1. Foliage Growth",
    ph2: "2. Pareidolia Eye Spark",
    ph3: "3. Direct bird06 Reveal",
    ph4: "4. Gouache Color Fill",
    ph5: "5. Left Takeoff & Bank",
    ph6: "6. Right Flight → Winter",
    ph7Land: "7. Turn & Branch Landing",
    ph7Quiet: "7. Perched (1 s Quiet)",
    ph8: "8. Neon Starter Ignition",
    ph9: "9. Winter Finale",
    stgLeaves: "living leaves",
    stgBird01: "eye awakens in leaves",
    stgMorphPrefix: "bird06 contour",
    stgColor: "Nordic gouache fill",
    stgFlyLeft: "flying left ↺",
    stgFlyRight: "flying right →",
    stgFoldWings: "folding wings ↙",
    gazeForward: "looking ahead (toward viewer)",
    gazeDown: "looking down at snow-covered grass",
    gazeScene: "looking across winter stage",
    neonBlink1: "neon flash 1/2",
    neonGap1: "starter pause 1",
    neonBlink2: "neon flash 2/2",
    neonGap2: "starter catch 2",
    neonCatch: "igniting full glow",
    neonSteady: "steady warm glow"
  },
  "ru-ru": {
    htmlLang: "ru-RU",
    docTitle: "Анимированная открытка — Живые растения, птица «Северная душа» и зимний неон",
    stageTip: "Клик по открытке или Пробел — Пауза / Продолжить",
    loadingTitle: "Загрузка открытки…",
    miniPlayTip: "Пауза / Продолжить (Пробел)",
    miniReplayTip: "С самого начала (R)",
    scrubTip: "Перемотка по истории",
    miniMuteTip: "Включить / выключить звук (S)",
    miniVolTip: "Громкость звука",
    miniShareTip: "Поделиться — скопировать полный URL открытки",
    miniRecordTip: "Скачать видео MP4 (21 с, 1080p · 30 FPS)",
    miniFsTip: "На весь экран (F)",
    burgerTip: "Настройки (M)",
    themeCycleNextTips: {
      day: "Переключить на День",
      night: "Переключить на Ночь",
      automatic: "Переключить на Авто (система)"
    },
    drawerAria: "Панель настроек и оформления открытки",
    drawerTitle: "Настройки",
    themeDay: "☀️ День",
    themeNight: "🌙 Ночь",
    secAppearance: "Поздравление и вид",
    textPlaceholder: "Текст неоновой вывески...",
    onLineY: "На линии y=360",
    midLineY: "По центру y=360",
    togglePosTip: "Сравнить посадку текста на линию трети и по середине линии",
    baseY360: "база y=360",
    centerY360: "центр y=360",
    widthWord: "ширина",
    fieldLang: "Язык",
    langAutoOpt: "🌐 Авто (браузер)",
    fieldMode: "Тема",
    modeTip: "Режим времени суток: День, Ночь или цветовая схема системы",
    modeOpts: {
      automatic: "🖥️ Система (авто)",
      day: "☀️ День",
      night: "🌙 Ночь"
    },
    fieldSkin: "Палитра птицы",
    skins: {
      "nordic-soul": "Северная душа (сапфир + лёд + гранат)",
      "winter-hearth": "Огонь в зимнем лесу (хвоя + терракота)",
      "matisse": "Матисс",
      "amber-folk": "Тёплая охра и хвоя (пихта + янтарь)",
      "bright": "Индиго и коралл",
      "neutral": "Северная ночь",
      "gift-wrap": "Подарочная шотландка"
    },
    fieldWinterBg: "Зимняя сценография",
    winterBgOpts: {
      "nano-side-expanse": "Задник II: Простор и голые стволы у краёв (по умолч.)",
      "side-expanse": "Задник II: Простор и голые стволы у краёв (вектор)",
      "perspective-3rows": "Задник II: Эксперимент — 3 ряда с перспективой",
      "backdrop2": "Задник II: Плотная сетка 10×6"
    },
    fieldWipe: "Переход лето → зима",
    wipeOpts: {
      "cone-smooth": "Конус на y=360 (один длинный мягкий изгиб)",
      "curtain": "Классическая дуга-занавес",
      "cone-dynamic": "Конус на y=360 (динам. угол + мелкая волна)",
      "cone-static": "Конус на y=360 (статич. угол 48° + мелкая волна)"
    },
    fieldBacking: "Стеклянная подложка неона",
    backingOpts: {
      "contour": "Подложка: Огибающее стекло + засвет торца",
      "rect": "Подложка: Прямоугольное стекло + засвет торца",
      "none": "Подложка: Без стекла (трубки в воздухе)"
    },
    fieldMaterial: "Оптика геометрических кулис",
    materialOpts: {
      "frost-ice": "Оптика: А) Толстое морозное стекло / литой лёд",
      "smoke-mirror": "Оптика: Б) Дымчатые полузеркальные панели + пол",
      "thin-glass": "Оптика: В) Тонкое прозрачное стекло",
      "flat": "Оптика: Без оптики (плоская прозрачность)"
    },
    birdScale: "Финальный размер птицы",
    shareBtn: "🔗 Поделиться (скопировать URL)",
    shareBtnTip: "Скопировать полный URL открытки со всеми текущими параметрами",
    shareTgBtn: "Отправить в Telegram",
    shareTgBtnTip: "Выбрать чат в Telegram и отправить анимированную открытку",
    shareWebBtn: "🌐 Скопировать веб-ссылку",
    shareWebBtnTip: "Скопировать универсальную веб-ссылку для WhatsApp, X, почты или любого браузера",
    shareToast: "✓ Ссылка на открытку скопирована",
    recordBtn: "🎬 Скачать видео (.mp4)",
    recordBtnTip: "Отрендерить и скачать видео открытки MP4 в высоком качестве (21 с, Full HD 30 FPS со звуком)",
    openBrowserBtn: "↗ Открыть в браузере (для MP4)",
    openBrowserBtnTip: "Открыть открытку в системном браузере, если Telegram блокирует скачивание MP4",
    exportTitle: "🎬 Запись видео MP4…",
    exportPrep: "Сведение звука 48 кГц и запуск кодера…",
    exportFrame: "Кадр",
    exportFinalizing: "Сборка MP4-контейнера (fastStart)…",
    exportCancelBtn: "Отмена",
    exportDoneToast: "✓ Видео MP4 сохранено",
    exportCanceledToast: "Запись видео отменена",
    exportErrorToast: "Ошибка экспорта видео: ",
    secAudio: "Звук и эффекты",
    soundOn: "🔊 Звук включён",
    soundOff: "🔇 Звук выключен",
    sfxForest: "Звуки ночного леса",
    sfxWings: "Взмахи крыльев",
    sfxFlicker: "Включение и прерывание неона",
    sfxHum: "Равномерный лёгкий гул неона",
    devToolsTitle: "Developer tools",
    chkTelemetry: "Показ телеметрии на сцене (D)",
    helpTitle: "Справка",
    helpDesc: "Интерактивная поздравительная открытка: отправьте зиму.",
    helpPrivacy: "Без серверов и метрик — открытка хранится только в ссылке.",
    helpVersion: "Версия",
    helpRepo: "Документация и исходные коды",
    helpReportIssue: "Сообщить о проблеме",
    secPlayer: "Плеер и покадровый шаг",
    stPhase: "Фаза:",
    stStage: "Состояние:",
    stRes: "Экран:",
    msUnit: "мс",
    playBtn: "▶ Пуск",
    pauseBtn: "⏸ Пауза",
    replayTip: "Сначала",
    prevFrameBtn: "−1к",
    nextFrameBtn: "+1к",
    prevFrameTip: "Назад на 1 кадр ([)",
    nextFrameTip: "Вперёд на 1 кадр (])",
    resOpts: {
      "auto": "Разрешение: Авто (1K–2K, 4K+ → 2K)",
      "1k": "Разрешение: 1K · Full HD (1920×1080)",
      "2k": "Разрешение: 2K · QHD (2560×1440)",
      "4k": "Разрешение: 4K · UHD (3840×2160)",
      "5k": "Разрешение: 5K · Studio (5120×2880)"
    },
    secScenes: "Переход по сценам",
    jumps: {
      "0.120": "1. Рост кустов из GIMP (2015 мс)",
      "0.242": "2. Замок листьев = bird01 (4065 мс)",
      "0.310": "3. Якорный морфинг 01→06 (5210 мс)",
      "0.430": "4. Наполнение цветом (7225 мс)",
      "0.483": "5. Вылет влево и отдача (8115 мс)",
      "0.690": "6. Пролёт вправо → Зима (11590 мс)",
      "0.846": "7. Посадка на ветку — тишина (14210 мс)",
      "0.905": "8. Включение неона: 2 вспышки (15210 мс)",
      "1.000": "9. Финал: неон горит, снег и взгляд"
    },
    secComp: "Проверка композиции",
    xrayBtn: "🔍 Рентген листьев (bird01)",
    chkThirds: "Сетка третей (3×3)",
    chkSpiral: "Золотая спираль (↙ → ↘)",
    chkTriangles: "Золотой треугольник (диагонали)",
    chkSafe: "Безопасные поля (Safe Area)",
    chkGray: "Тональный Ч/Б тест (контраст)",
    xrayTitle: "Рентген: настоящие растения из GIMP (hosta1 + fern2) = bird01",
    xrayRows: [
      "Ближнее крыло: белая обводка листа хосты hosta1-1 + острые перья fern2",
      "Голова, клюв и грудь: два листа хосты hosta1-1 с белым кантом",
      "Дальнее крыло: изогнутое острое перо папоротника fern2",
      "Хвост и спина: изогнутое перо папоротника fern2"
    ],
    ph1: "1. Рост кустов",
    ph2: "2. Искра глаза в листве",
    ph3: "3. Проявление bird06",
    ph4: "4. Наполнение цветом",
    ph5: "5. Вылет влево и разворот",
    ph6: "6. Пролёт вправо → зима",
    ph7Land: "7. Разворот и посадка",
    ph7Quiet: "7. На ветке (пауза 1 с)",
    ph8: "8. Зажигание неона",
    ph9: "9. Финал на ветке",
    stgLeaves: "живые листья",
    stgBird01: "глаз просыпается в листьях",
    stgMorphPrefix: "контур bird06",
    stgColor: "окрас гуашью",
    stgFlyLeft: "полёт влево ↺",
    stgFlyRight: "полёт вправо →",
    stgFoldWings: "складывает крылья ↙",
    gazeForward: "смотрит прямо (чуть к зрителю)",
    gazeDown: "смотрит вниз на траву в снегу",
    gazeScene: "смотрит в сцену",
    neonBlink1: "вспышка неона 1/2",
    neonGap1: "пауза стартера 1",
    neonBlink2: "вспышка неона 2/2",
    neonGap2: "подхват стартера 2",
    neonCatch: "загорается полностью",
    neonSteady: "горит ровно"
  },
  "fr-fr": {
    htmlLang: "fr-FR",
    docTitle: "Carte de Vœux Animée — Oiseau Botanique & Néon d’Hiver",
    stageTip: "Cliquez sur la carte ou Espace — Pause / Reprendre",
    loadingTitle: "Chargement de la carte…",
    miniPlayTip: "Pause / Reprendre (Espace)",
    miniReplayTip: "Recommencer au début (R)",
    scrubTip: "Parcourir la chronologie",
    miniMuteTip: "Activer / couper le son (S)",
    miniVolTip: "Volume sonore",
    miniShareTip: "Partager — copier l’URL complète",
    miniRecordTip: "Télécharger la vidéo MP4 (21 s, 1080p · 30 FPS)",
    miniFsTip: "Plein écran (F)",
    burgerTip: "Réglages (M)",
    themeCycleNextTips: {
      day: "Passer en mode Jour",
      night: "Passer en mode Nuit",
      automatic: "Passer en mode Auto (système)"
    },
    drawerAria: "Panneau de configuration de la carte",
    drawerTitle: "Réglages",
    themeDay: "☀️ Jour",
    themeNight: "🌙 Nuit",
    secAppearance: "Message & Apparence",
    textPlaceholder: "Texte de l’enseigne néon...",
    onLineY: "Sur ligne y=360",
    midLineY: "Centré y=360",
    togglePosTip: "Basculer entre base et centre optique sur la ligne du tiers supérieur",
    baseY360: "base y=360",
    centerY360: "centre y=360",
    widthWord: "largeur",
    fieldLang: "Langue",
    langAutoOpt: "🌐 Auto (navigateur)",
    fieldMode: "Thème",
    modeTip: "Jour, Nuit ou thème automatique du système",
    modeOpts: {
      automatic: "🖥️ Système (Auto)",
      day: "☀️ Jour",
      night: "🌙 Nuit"
    },
    fieldSkin: "Palette de l’oiseau",
    skins: {
      "nordic-soul": "Âme Nordique (saphir + glace + grenat)",
      "winter-hearth": "Foyer d’Hiver (sapin + terre cuite)",
      "matisse": "Matisse",
      "amber-folk": "Ocre Chaud & Sapin (ambre + pin)",
      "bright": "Indigo & Corail",
      "neutral": "Nuit Boréale",
      "gift-wrap": "Tartan de Fête"
    },
    fieldWinterBg: "Scénographie d’hiver",
    winterBgOpts: {
      "nano-side-expanse": "Décor II : Horizon ouvert & troncs latéraux (défaut)",
      "side-expanse": "Décor II : Horizon ouvert & troncs latéraux (vecteur)",
      "perspective-3rows": "Décor II : Perspective géométrique à 3 rangs",
      "backdrop2": "Décor II : Grille dense 10×6"
    },
    fieldWipe: "Transition été → hiver",
    wipeOpts: {
      "cone-smooth": "Cône à y=360 (onde douce unique)",
      "curtain": "Rideau classique en arc",
      "cone-dynamic": "Cône à y=360 (angle dynamique + onde)",
      "cone-static": "Cône à y=360 (angle fixe 48° + onde)"
    },
    fieldBacking: "Plaque de verre du néon",
    backingOpts: {
      "contour": "Support : Verre chantourné + tranche illuminée",
      "rect": "Support : Verre rectangulaire + tranche illuminée",
      "none": "Support : Sans verre (tubes suspendus)"
    },
    fieldMaterial: "Optique des coulisses géométriques",
    materialOpts: {
      "frost-ice": "Optique : A) Verre givré épais / glace coulée",
      "smoke-mirror": "Optique : B) Panneaux semi-miroir fumés + sol",
      "thin-glass": "Optique : C) Verre clair fin",
      "flat": "Optique : Transparence mate simple"
    },
    birdScale: "Taille de l’oiseau perché",
    shareBtn: "🔗 Partager (copier l’URL)",
    shareBtnTip: "Copier l’URL complète de la carte avec tous les paramètres",
    shareTgBtn: "Envoyer sur Telegram",
    shareTgBtnTip: "Choisir une discussion Telegram pour envoyer cette carte animée",
    shareWebBtn: "🌐 Copier le lien web",
    shareWebBtnTip: "Copier le lien web universel pour WhatsApp, X, e-mail ou tout navigateur",
    shareToast: "✓ Lien de la carte copié dans le presse-papiers",
    recordBtn: "🎬 Télécharger la vidéo (.mp4)",
    recordBtnTip: "Générer et télécharger la vidéo MP4 haute qualité (21 s, Full HD 30 FPS avec son)",
    openBrowserBtn: "↗ Ouvrir dans le navigateur (MP4)",
    openBrowserBtnTip: "Ouvrir cette carte dans le navigateur système si Telegram bloque le téléchargement MP4",
    exportTitle: "🎬 Rendu de la vidéo MP4…",
    exportPrep: "Mixage audio 48 kHz & initialisation…",
    exportFrame: "Image",
    exportFinalizing: "Finalisation du conteneur MP4…",
    exportCancelBtn: "Annuler",
    exportDoneToast: "✓ Vidéo MP4 enregistrée",
    exportCanceledToast: "Export vidéo annulé",
    exportErrorToast: "Échec de l’export vidéo : ",
    secAudio: "Son & Bruitages",
    soundOn: "🔊 Son activé",
    soundOff: "🔇 Son coupé",
    sfxForest: "Ambiance de forêt nocturne",
    sfxWings: "Battements d’ailes",
    sfxFlicker: "Allumage & clignotement du néon",
    sfxHum: "Léger bourdonnement continu du néon",
    devToolsTitle: "Developer tools",
    chkTelemetry: "Afficher la télémétrie (D)",
    helpTitle: "Aide",
    helpDesc: "Carte de vœux interactive : offrez l'hiver.",
    helpPrivacy: "Aucun serveur, aucun suivi — votre carte existe uniquement dans le lien.",
    helpVersion: "Version",
    helpRepo: "Documentation et code source",
    helpReportIssue: "Signaler un problème",
    secPlayer: "Lecteur & Pas par image",
    stPhase: "Phase :",
    stStage: "État :",
    stRes: "Écran :",
    msUnit: "ms",
    playBtn: "▶ Lire",
    pauseBtn: "⏸ Pause",
    replayTip: "Recommencer",
    prevFrameBtn: "−1i",
    nextFrameBtn: "+1i",
    prevFrameTip: "Reculer d’une image ([)",
    nextFrameTip: "Avancer d’une image (])",
    resOpts: {
      "auto": "Résolution : Auto (1K–2K, 4K+ → 2K)",
      "1k": "Résolution : 1K · Full HD (1920×1080)",
      "2k": "Résolution : 2K · QHD (2560×1440)",
      "4k": "Résolution : 4K · UHD (3840×2160)",
      "5k": "Résolution : 5K · Studio (5120×2880)"
    },
    secScenes: "Accès aux scènes",
    jumps: {
      "0.120": "1. Pousse du feuillage GIMP (2015 ms)",
      "0.242": "2. Contour des feuilles = bird01 (4065 ms)",
      "0.310": "3. Morphing ancré 01→06 (5210 ms)",
      "0.430": "4. Remplissage gouache (7225 ms)",
      "0.483": "5. Envol à gauche & rebond (8115 ms)",
      "0.690": "6. Traversée à droite → Hiver (11590 ms)",
      "0.846": "7. Perchage sur la branche — silence (14210 ms)",
      "0.905": "8. Allumage du néon : 2 éclats (15210 ms)",
      "1.000": "9. Final : néon chaud, neige & regard"
    },
    secComp: "Composition & Rayons X",
    xrayBtn: "🔍 Rayons X botaniques (bird01)",
    chkThirds: "Règle des tiers (3×3)",
    chkSpiral: "Spirale d’or (↙ → ↘)",
    chkTriangles: "Triangles d’or",
    chkSafe: "Marges de sécurité",
    chkGray: "Test de valeurs N&B",
    xrayTitle: "Rayons X : Plantes GIMP authentiques (hosta1 + fern2) = bird01",
    xrayRows: [
      "Aile proche : liseré blanc hosta1-1 + frondes aiguës fern2",
      "Tête, bec & poitrine : deux feuilles d’hosta hosta1-1 bordées de blanc",
      "Aile arrière : fronde arquée de fougère fern2",
      "Queue & dos : fronde arquée de fougère fern2"
    ],
    ph1: "1. Pousse du feuillage",
    ph2: "2. Éclat de l’œil (paréidolie)",
    ph3: "3. Révélation directe bird06",
    ph4: "4. Couleur gouache",
    ph5: "5. Envol à gauche",
    ph6: "6. Vol à droite → hiver",
    ph7Land: "7. Virage & perchage",
    ph7Quiet: "7. Sur la branche (pause 1 s)",
    ph8: "8. Allumage du néon",
    ph9: "9. Final hivernal",
    stgLeaves: "feuilles vivantes",
    stgBird01: "l’œil s’éveille dans la feuille",
    stgMorphPrefix: "contour bird06",
    stgColor: "gouache nordique",
    stgFlyLeft: "vol à gauche ↺",
    stgFlyRight: "vol à droite →",
    stgFoldWings: "repli des ailes ↙",
    gazeForward: "regarde devant (vers le spectateur)",
    gazeDown: "regarde l’herbe enneigée en bas",
    gazeScene: "contemple la scène",
    neonBlink1: "éclat néon 1/2",
    neonGap1: "pause starter 1",
    neonBlink2: "éclat néon 2/2",
    neonGap2: "reprise starter 2",
    neonCatch: "allumage complet",
    neonSteady: "lueur chaude stable"
  },
  "ch-ch": {
    htmlLang: "zh-CN",
    docTitle: "动态贺卡 — 叶片化鸟与冬日霓虹",
    stageTip: "点击贺卡或按空格键 — 暂停 / 继续",
    loadingTitle: "正在加载贺卡资源…",
    miniPlayTip: "暂停 / 继续 (空格)",
    miniReplayTip: "从头重新播放 (R)",
    scrubTip: "拖动时间轴",
    miniMuteTip: "开启 / 关闭声音 (S)",
    miniVolTip: "音量调节",
    miniShareTip: "分享 — 复制包含全部参数的贺卡链接",
    miniRecordTip: "下载 MP4 视频 (21 秒, 1080p · 30 FPS)",
    miniFsTip: "全屏显示 (F)",
    burgerTip: "设置 (M)",
    themeCycleNextTips: {
      day: "切换到日间模式",
      night: "切换到夜间模式",
      automatic: "切换到自动（跟随系统）"
    },
    drawerAria: "贺卡外观与播放控制面板",
    drawerTitle: "设置",
    themeDay: "☀️ 白昼",
    themeNight: "🌙 夜晚",
    secAppearance: "祝福语与外观",
    textPlaceholder: "输入霓虹祝福语...",
    onLineY: "位于 y=360 线上",
    midLineY: "居中于 y=360",
    togglePosTip: "切换霓虹灯文字在三分线上的基线对齐或居中对齐",
    baseY360: "基线 y=360",
    centerY360: "中心 y=360",
    widthWord: "宽度",
    fieldLang: "界面语言",
    langAutoOpt: "🌐 自动 (跟随浏览器)",
    fieldMode: "主题模式",
    modeTip: "白昼、夜晚或跟随浏览器/系统配色方案",
    modeOpts: {
      automatic: "🖥️ 跟随系统 (自动)",
      day: "☀️ 白昼",
      night: "🌙 夜晚"
    },
    fieldSkin: "飞鸟配色方案",
    skins: {
      "nordic-soul": "北欧之魂 (蓝宝石 + 冰蓝 + 石榴红)",
      "winter-hearth": "冬林炉火 (松针绿 + 陶土红)",
      "matisse": "马蒂斯",
      "amber-folk": "暖赭冷杉 (云杉绿 + 琥珀金)",
      "bright": "靛蓝与珊瑚",
      "neutral": "北境夜色",
      "gift-wrap": "节日格纹礼纸"
    },
    fieldWinterBg: "冬日舞台背景",
    winterBgOpts: {
      "nano-side-expanse": "背景 II：开阔冰湖与两侧枯树 (默认)",
      "side-expanse": "背景 II：开阔冰湖与两侧枯树 (矢量)",
      "perspective-3rows": "背景 II：三排透视几何森林",
      "backdrop2": "背景 II：10×6 密集网格"
    },
    fieldWipe: "夏 → 冬转场动画",
    wipeOpts: {
      "cone-smooth": "y=360 锥形波 (单段柔和长曲线)",
      "curtain": "经典弧形帷幕",
      "cone-dynamic": "y=360 锥形波 (动态张角 + 细波纹)",
      "cone-static": "y=360 锥形波 (固定 48° + 细波纹)"
    },
    fieldBacking: "霓虹玻璃背板",
    backingOpts: {
      "contour": "背板：轮廓切割玻璃 + 边缘透光",
      "rect": "背板：矩形玻璃板 + 边缘透光",
      "none": "背板：无玻璃 (悬空灯管)"
    },
    fieldMaterial: "几何背景光学材质",
    materialOpts: {
      "frost-ice": "光学：A) 厚磨砂玻璃 / 铸冰折射",
      "smoke-mirror": "光学：B) 烟熏半镜面屏风 + 镜面舞台",
      "thin-glass": "光学：C) 薄透明浮法玻璃",
      "flat": "光学：纯平面半透明"
    },
    birdScale: "栖枝飞鸟尺寸",
    shareBtn: "🔗 分享 (复制完整链接)",
    shareBtnTip: "复制带有所有当前自定义参数的完整 URL",
    shareTgBtn: "发送到 Telegram",
    shareTgBtnTip: "选择一个 Telegram 聊天发送这张动态贺卡",
    shareWebBtn: "🌐 复制网页链接",
    shareWebBtnTip: "复制通用网页链接，适用于 WhatsApp、X、邮件或任意浏览器",
    shareToast: "✓ 贺卡完整链接已复制到剪贴板",
    recordBtn: "🎬 下载视频 (.mp4)",
    recordBtnTip: "渲染并下载高画质 21 秒 Full HD 30 FPS 有声 MP4 视频",
    openBrowserBtn: "↗ 在浏览器中打开（下载 MP4）",
    openBrowserBtnTip: "如果 Telegram 阻止下载 MP4，可在系统浏览器中打开此贺卡",
    exportTitle: "🎬 正在渲染 MP4 视频…",
    exportPrep: "正在混音 48 kHz 音轨并启动编码器…",
    exportFrame: "帧",
    exportFinalizing: "正在封装 MP4 文件 (fastStart)…",
    exportCancelBtn: "取消",
    exportDoneToast: "✓ MP4 视频已保存",
    exportCanceledToast: "已取消视频导出",
    exportErrorToast: "视频导出失败：",
    secAudio: "音效与环境声",
    soundOn: "🔊 声音已开启",
    soundOff: "🔇 声音已静音",
    sfxForest: "夜晚森林环境音",
    sfxWings: "振翅音效",
    sfxFlicker: "霓虹启动闪烁声",
    sfxHum: "轻柔平稳的霓虹电流声",
    devToolsTitle: "开发者工具",
    chkTelemetry: "显示画面遥测信息 (D)",
    helpTitle: "帮助",
    helpDesc: "互动贺卡：寄出冬日心意。",
    helpPrivacy: "无服务器、无追踪统计 — 贺卡内容仅保存在链接中。",
    helpVersion: "版本",
    helpRepo: "项目文档与源代码",
    helpReportIssue: "反馈问题",
    secPlayer: "播放与逐帧控制",
    stPhase: "阶段：",
    stStage: "状态：",
    stRes: "画布：",
    msUnit: "毫秒",
    playBtn: "▶ 播放",
    pauseBtn: "⏸ 暂停",
    replayTip: "从头开始",
    prevFrameBtn: "−1帧",
    nextFrameBtn: "+1帧",
    prevFrameTip: "后退 1 帧 ([)",
    nextFrameTip: "前进 1 帧 (])",
    resOpts: {
      "auto": "分辨率：自动 (1K–2K，4K+ → 2K)",
      "1k": "分辨率：1K · Full HD (1920×1080)",
      "2k": "分辨率：2K · QHD (2560×1440)",
      "4k": "分辨率：4K · UHD (3840×2160)",
      "5k": "分辨率：5K · Studio (5120×2880)"
    },
    secScenes: "场景书签跳转",
    jumps: {
      "0.120": "1. GIMP 植物破土生长 (2015 ms)",
      "0.242": "2. 叶片轮廓合拢 = bird01 (4065 ms)",
      "0.310": "3. 锚点线条演化 01→06 (5210 ms)",
      "0.430": "4. 水粉色彩填充 (7225 ms)",
      "0.483": "5. 向左起飞与叶片回弹 (8115 ms)",
      "0.690": "6. 向右飞掠 → 唤醒冬日 (11590 ms)",
      "0.846": "7. 栖落枝头 — 静谧停顿 (14210 ms)",
      "0.905": "8. 霓虹点亮：两次闪烁 (15210 ms)",
      "1.000": "9. 终幕：温暖霓虹、飘雪与凝望"
    },
    secComp: "构图辅助与透视",
    xrayBtn: "🔍 叶片成鸟透视 (bird01)",
    chkThirds: "三分法网格 (3×3)",
    chkSpiral: "黄金螺旋 (↙ → ↘)",
    chkTriangles: "黄金三角形对角线",
    chkSafe: "安全边距框 (Safe Area)",
    chkGray: "黑白明度对比测试",
    xrayTitle: "透视：真实 GIMP 植物叶片 (玉簪 hosta1 + 蕨类 fern2) = bird01",
    xrayRows: [
      "近侧翅膀：hosta1-1 白色叶缘 + fern2 尖羽叶",
      "头部、鸟喙与胸口：两片带白边的玉簪 hosta1-1 叶片",
      "远侧翅膀：弯曲的 fern2 蕨叶尖",
      "尾羽与背部：弯曲的 fern2 蕨叶"
    ],
    ph1: "1. 植物生长",
    ph2: "2. 叶间点睛苏醒",
    ph3: "3. 直接显现 bird06",
    ph4: "4. 色彩填充",
    ph5: "5. 向左起飞与回转",
    ph6: "6. 向右掠过 → 入冬",
    ph7Land: "7. 转身与落枝",
    ph7Quiet: "7. 枝头静候 (1秒)",
    ph8: "8. 霓虹灯点亮",
    ph9: "9. 冬日终幕",
    stgLeaves: "风中叶片",
    stgBird01: "眼眸在叶间亮起",
    stgMorphPrefix: "bird06 轮廓",
    stgColor: "北欧水粉着色",
    stgFlyLeft: "向左振翅 ↺",
    stgFlyRight: "向右滑翔 →",
    stgFoldWings: "收拢双翼 ↙",
    gazeForward: "平视前方 (微向观众)",
    gazeDown: "低头凝望雪中叶片",
    gazeScene: "眺望冬日舞台",
    neonBlink1: "霓虹闪烁 1/2",
    neonGap1: "启辉停顿 1",
    neonBlink2: "霓虹闪烁 2/2",
    neonGap2: "启辉衔接 2",
    neonCatch: "全面点亮中",
    neonSteady: "温暖常亮"
  },
  "es-es": {
    htmlLang: "es-ES",
    docTitle: "Tarjeta Animada — Ave Botánica y Neón de Invierno",
    stageTip: "Clic en la tarjeta o Espacio — Pausar / Continuar",
    loadingTitle: "Cargando tarjeta…",
    miniPlayTip: "Pausar / Continuar (Espacio)",
    miniReplayTip: "Reiniciar desde el principio (R)",
    scrubTip: "Desplazar línea de tiempo",
    miniMuteTip: "Activar / silenciar sonido (S)",
    miniVolTip: "Volumen",
    miniShareTip: "Compartir — copiar URL completa de la tarjeta",
    miniRecordTip: "Descargar vídeo MP4 (21 s, 1080p · 30 FPS)",
    miniFsTip: "Pantalla completa (F)",
    burgerTip: "Ajustes (M)",
    themeCycleNextTips: {
      day: "Cambiar a Día",
      night: "Cambiar a Noche",
      automatic: "Cambiar a Auto (sistema)"
    },
    drawerAria: "Panel de ajustes y apariencia de la tarjeta",
    drawerTitle: "Ajustes",
    themeDay: "☀️ Día",
    themeNight: "🌙 Noche",
    secAppearance: "Saludo y Apariencia",
    textPlaceholder: "Texto del letrero de neón...",
    onLineY: "En línea y=360",
    midLineY: "Centrado y=360",
    togglePosTip: "Alternar base o centro óptico del texto en la línea del tercio superior",
    baseY360: "base y=360",
    centerY360: "centro y=360",
    widthWord: "ancho",
    fieldLang: "Idioma",
    langAutoOpt: "🌐 Auto (navegador)",
    fieldMode: "Tema",
    modeTip: "Día, Noche o esquema de color automático del sistema",
    modeOpts: {
      automatic: "🖥️ Sistema (Auto)",
      day: "☀️ Día",
      night: "🌙 Noche"
    },
    fieldSkin: "Paleta del ave",
    skins: {
      "nordic-soul": "Alma Nórdica (zafiro + hielo + granate)",
      "winter-hearth": "Hogar Invernal (pino + terracota)",
      "matisse": "Matisse",
      "amber-folk": "Ocre Cálido y Abeto (abeto + ámbar)",
      "bright": "Índigo y Coral",
      "neutral": "Noche Boreal",
      "gift-wrap": "Tartán Festivo"
    },
    fieldWinterBg: "Escenografía de invierno",
    winterBgOpts: {
      "nano-side-expanse": "Fondo II: Horizonte abierto y troncos laterales (predet.)",
      "side-expanse": "Fondo II: Horizonte abierto y troncos laterales (vector)",
      "perspective-3rows": "Fondo II: Perspectiva geométrica de 3 filas",
      "backdrop2": "Fondo II: Cuadrícula densa 10×6"
    },
    fieldWipe: "Transición verano → invierno",
    wipeOpts: {
      "cone-smooth": "Cono en y=360 (una curva suave)",
      "curtain": "Cortina clásica en arco",
      "cone-dynamic": "Cono en y=360 (ángulo dinámico + onda)",
      "cone-static": "Cono en y=360 (ángulo fijo 48° + onda)"
    },
    fieldBacking: "Placa de cristal del neón",
    backingOpts: {
      "contour": "Soporte: Cristal contorneado + borde iluminado",
      "rect": "Soporte: Cristal rectangular + borde iluminado",
      "none": "Soporte: Sin cristal (tubos en el aire)"
    },
    fieldMaterial: "Óptica de bastidores geométricos",
    materialOpts: {
      "frost-ice": "Óptica: A) Cristal esmerilado grueso / hielo",
      "smoke-mirror": "Óptica: B) Paneles semiespejo ahumados + suelo",
      "thin-glass": "Óptica: C) Cristal transparente fino",
      "flat": "Óptica: Transparencia mate plana"
    },
    birdScale: "Tamaño final del ave",
    shareBtn: "🔗 Compartir (copiar URL)",
    shareBtnTip: "Copiar URL completa de la tarjeta con todos los parámetros activos",
    shareTgBtn: "Enviar en Telegram",
    shareTgBtnTip: "Elige un chat de Telegram para enviar esta tarjeta animada",
    shareWebBtn: "🌐 Copiar enlace web",
    shareWebBtnTip: "Copiar enlace web universal para WhatsApp, X, correo o cualquier navegador",
    shareToast: "✓ Enlace de la tarjeta copiado al portapapeles",
    recordBtn: "🎬 Descargar vídeo (.mp4)",
    recordBtnTip: "Renderizar y descargar vídeo MP4 de alta calidad (21 s, Full HD 30 FPS con sonido)",
    openBrowserBtn: "↗ Abrir en el navegador (MP4)",
    openBrowserBtnTip: "Abre esta tarjeta en el navegador del sistema si Telegram bloquea la descarga de MP4",
    exportTitle: "🎬 Renderizando vídeo MP4…",
    exportPrep: "Mezclando audio 48 kHz e iniciando codificador…",
    exportFrame: "Fotograma",
    exportFinalizing: "Finalizando contenedor MP4 (fastStart)…",
    exportCancelBtn: "Cancelar",
    exportDoneToast: "✓ Vídeo MP4 guardado",
    exportCanceledToast: "Exportación de vídeo cancelada",
    exportErrorToast: "Error al exportar vídeo: ",
    secAudio: "Sonido y Efectos",
    soundOn: "🔊 Sonido activado",
    soundOff: "🔇 Sonido silenciado",
    sfxForest: "Ambiente de bosque nocturno",
    sfxWings: "Aleteo de alas",
    sfxFlicker: "Encendido y parpadeo del neón",
    sfxHum: "Zumbido suave y continuo del neón",
    devToolsTitle: "Developer tools",
    chkTelemetry: "Mostrar telemetría en escena (D)",
    helpTitle: "Ayuda",
    helpDesc: "Tarjeta de felicitación interactiva: envía el invierno.",
    helpPrivacy: "Sin servidores ni rastreo — tu tarjeta vive solo en el enlace.",
    helpVersion: "Versión",
    helpRepo: "Documentación y código fuente",
    helpReportIssue: "Informar de un problema",
    secPlayer: "Reproductor y Paso por fotograma",
    stPhase: "Fase:",
    stStage: "Estado:",
    stRes: "Pantalla:",
    msUnit: "ms",
    playBtn: "▶ Reproducir",
    pauseBtn: "⏸ Pausa",
    replayTip: "Reiniciar",
    prevFrameBtn: "−1f",
    nextFrameBtn: "+1f",
    prevFrameTip: "Retroceder 1 fotograma ([)",
    nextFrameTip: "Avanzar 1 fotograma (])",
    resOpts: {
      "auto": "Resolución: Auto (1K–2K, 4K+ → 2K)",
      "1k": "Resolución: 1K · Full HD (1920×1080)",
      "2k": "Resolución: 2K · QHD (2560×1440)",
      "4k": "Resolución: 4K · UHD (3840×2160)",
      "5k": "Resolución: 5K · Studio (5120×2880)"
    },
    secScenes: "Marcadores de escena",
    jumps: {
      "0.120": "1. Brote de plantas GIMP (2015 ms)",
      "0.242": "2. Silueta de hojas = bird01 (4065 ms)",
      "0.310": "3. Morfosis anclada 01→06 (5210 ms)",
      "0.430": "4. Relleno de color gouache (7225 ms)",
      "0.483": "5. Despegue izquierdo y rebote (8115 ms)",
      "0.690": "6. Vuelo derecho → Invierno (11590 ms)",
      "0.846": "7. Posa en la rama — silencio (14210 ms)",
      "0.905": "8. Encendido del neón: 2 destellos (15210 ms)",
      "1.000": "9. Final: neón cálido, nieve y mirada"
    },
    secComp: "Composición y Rayos X",
    xrayBtn: "🔍 Rayos X de hojas (bird01)",
    chkThirds: "Regla de los tercios (3×3)",
    chkSpiral: "Espiral áurea (↙ → ↘)",
    chkTriangles: "Triángulos áureos",
    chkSafe: "Márgenes seguros (Safe Area)",
    chkGray: "Prueba tonal en B/N",
    xrayTitle: "Rayos X: Plantas GIMP reales (hosta1 + fern2) = bird01",
    xrayRows: [
      "Ala cercana: borde blanco de hosta1-1 + frondas de fern2",
      "Cabeza, pico y pecho: dos hojas de hosta1-1 con borde blanco",
      "Ala lejana: fronda arqueada de helecho fern2",
      "Cola y dorso: fronda arqueada de helecho fern2"
    ],
    ph1: "1. Crecimiento botánico",
    ph2: "2. Destello del ojo en la hoja",
    ph3: "3. Revelado directo bird06",
    ph4: "4. Relleno de color",
    ph5: "5. Vuelo izquierdo y giro",
    ph6: "6. Vuelo derecho → invierno",
    ph7Land: "7. Giro y aterrizaje",
    ph7Quiet: "7. En la rama (pausa 1 s)",
    ph8: "8. Encendido del neón",
    ph9: "9. Final de invierno",
    stgLeaves: "hojas vivas",
    stgBird01: "el ojo despierta en la hoja",
    stgMorphPrefix: "contorno bird06",
    stgColor: "color gouache",
    stgFlyLeft: "vuelo izq. ↺",
    stgFlyRight: "vuelo der. →",
    stgFoldWings: "plegando alas ↙",
    gazeForward: "mirando al frente (al espectador)",
    gazeDown: "mirando abajo a la hierba nevada",
    gazeScene: "mirando la escena",
    neonBlink1: "destello neón 1/2",
    neonGap1: "pausa cebador 1",
    neonBlink2: "destello neón 2/2",
    neonGap2: "enganche cebador 2",
    neonCatch: "encendiendo brillo total",
    neonSteady: "brillo cálido estable"
  }
};

function normalizeLangCode(raw) {
  if (!raw) return "";
  const v = String(raw).toLowerCase().trim().replace("_", "-");
  if (VALID_LANGS.includes(v)) return v;
  if (v.startsWith("en")) return "eng-us";
  if (v.startsWith("ru")) return "ru-ru";
  if (v.startsWith("fr")) return "fr-fr";
  if (v.startsWith("zh") || v.startsWith("ch") || v === "cn") return "ch-ch";
  if (v.startsWith("es")) return "es-es";
  return "";
}

function normalizeLangPreference(raw) {
  if (!raw) return "auto";
  const v = String(raw).toLowerCase().trim().replace("_", "-");
  if (v === "auto" || v === "automatic" || v === "browser" || v === "system") return "auto";
  const mapped = normalizeLangCode(v);
  return mapped || "auto";
}

function detectBrowserLanguage() {
  const navCandidates = (navigator.languages && navigator.languages.length)
    ? navigator.languages
    : [navigator.language || "en-US"];
  for (const cand of navCandidates) {
    const mapped = normalizeLangCode(cand);
    if (mapped) return mapped;
  }
  return "eng-us";
}

function resolveEffectiveLang(pref) {
  return pref === "auto" ? detectBrowserLanguage() : (normalizeLangCode(pref) || "eng-us");
}

function encodeUtf8Base64Url(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = "";
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
}

function decodeUtf8Base64Url(token) {
  if (!token || typeof token !== "string") return null;
  try {
    let b64 = token.trim().replace(/-/g, "+").replace(/_/g, "/");
    while (b64.length % 4 !== 0) b64 += "=";
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  } catch (_) {
    return null;
  }
}

function decodeCardStateToken(token) {
  const jsonStr = decodeUtf8Base64Url(token);
  if (!jsonStr) return null;
  try {
    const parsed = JSON.parse(jsonStr);
    return (parsed && typeof parsed === "object" && !Array.isArray(parsed)) ? parsed : null;
  } catch (_) {
    return null;
  }
}

const TELEGRAM_MINI_APP_BASE_URL = "https://t.me/winter_greeting_card_bot/card";
const TELEGRAM_STARTAPP_MAX_LEN = 512;

const rawQueryParams = new URLSearchParams(window.location.search);
const rawHashParams = (() => {
  try {
    return new URLSearchParams((window.location.hash || "").replace(/^#/, ""));
  } catch (_) {
    return new URLSearchParams();
  }
})();

function extractTelegramStartParam() {
  const fromQuery = rawQueryParams.get("tgWebAppStartParam");
  if (fromQuery) return fromQuery;
  const tgData = rawHashParams.get("tgWebAppData");
  if (tgData) {
    try {
      const fromData = new URLSearchParams(tgData).get("start_param");
      if (fromData) return fromData;
    } catch (_) {}
  }
  const tg = window.Telegram && window.Telegram.WebApp;
  if (tg && tg.initDataUnsafe && tg.initDataUnsafe.start_param) {
    return String(tg.initDataUnsafe.start_param);
  }
  return null;
}

function parseColorSchemeFromBgHex(rawHex) {
  const hex = String(rawHex || "").replace("#", "").trim();
  if (hex.length !== 6) return null;
  const r = parseInt(hex.slice(0, 2), 16);
  const g = parseInt(hex.slice(2, 4), 16);
  const b = parseInt(hex.slice(4, 6), 16);
  if (!isFinite(r) || !isFinite(g) || !isFinite(b)) return null;
  return (0.299 * r + 0.587 * g + 0.114 * b) < 128 ? "dark" : "light";
}

function parseTelegramHashColorScheme() {
  const rawTheme = rawHashParams.get("tgWebAppThemeParams");
  if (!rawTheme) return null;
  try {
    const obj = JSON.parse(rawTheme);
    return parseColorSchemeFromBgHex(obj && obj.bg_color);
  } catch (_) {}
  return null;
}

const isTelegramMiniApp = Boolean(
  rawQueryParams.has("tgWebAppStartParam") ||
  rawHashParams.has("tgWebAppData") ||
  rawHashParams.has("tgWebAppPlatform") ||
  rawHashParams.has("tgWebAppVersion") ||
  typeof window.TelegramWebviewProxy !== "undefined" ||
  (window.Telegram && window.Telegram.WebApp && (
    window.Telegram.WebApp.initData ||
    (window.Telegram.WebApp.platform && window.Telegram.WebApp.platform !== "unknown")
  ))
);

// Zero-CDN native Telegram WebView bridge (zero requests to telegram.org so blocked/slow networks never hang)
let tgLiveColorScheme = parseTelegramHashColorScheme();
let tgFullscreenActive = false;

function postTelegramEvent(eventType, eventData) {
  if (!isTelegramMiniApp) return false;
  const hasData = eventData !== undefined && eventData !== null;
  const dataStr = hasData ? JSON.stringify(eventData) : "";
  try {
    if (window.TelegramWebviewProxy && typeof window.TelegramWebviewProxy.postEvent === "function") {
      window.TelegramWebviewProxy.postEvent(eventType, dataStr);
      return true;
    }
  } catch (_) {}
  try {
    if (window.external && typeof window.external.notify === "function") {
      window.external.notify(JSON.stringify({ eventType, eventData: hasData ? eventData : "" }));
      return true;
    }
  } catch (_) {}
  try {
    if (window.parent && window.parent !== window) {
      window.parent.postMessage(JSON.stringify({ eventType, eventData: hasData ? eventData : "" }), "*");
      return true;
    }
  } catch (_) {}
  return false;
}

function handleTelegramReceiveEvent(eventType, eventData) {
  let payload = eventData;
  if (typeof payload === "string" && payload) {
    try { payload = JSON.parse(payload); } catch (_) {}
  }
  if (eventType === "theme_changed") {
    const tp = payload && (payload.theme_params || payload);
    const nextScheme = parseColorSchemeFromBgHex(tp && tp.bg_color);
    if (nextScheme) {
      tgLiveColorScheme = nextScheme;
      if (typeof handleSystemColorSchemeChange === "function") handleSystemColorSchemeChange();
    }
  } else if (eventType === "fullscreen_changed") {
    tgFullscreenActive = Boolean(payload && payload.is_fullscreen);
    if (typeof updateFullscreenUi === "function") updateFullscreenUi();
  } else if (eventType === "fullscreen_failed") {
    if (!payload || payload.error !== "ALREADY_FULLSCREEN") {
      tgFullscreenActive = false;
      if (typeof updateFullscreenUi === "function") updateFullscreenUi();
    }
  }
}

if (isTelegramMiniApp) {
  window.Telegram = window.Telegram || {};
  window.Telegram.WebView = window.Telegram.WebView || {};
  const prevReceive = window.Telegram.WebView.receiveEvent;
  window.Telegram.WebView.receiveEvent = (eventType, eventData) => {
    if (typeof prevReceive === "function") {
      try { prevReceive(eventType, eventData); } catch (_) {}
    }
    handleTelegramReceiveEvent(eventType, eventData);
  };
  window.TelegramGameProxy = window.TelegramGameProxy || {};
  window.TelegramGameProxy.receiveEvent = window.Telegram.WebView.receiveEvent;
  window.TelegramGameProxy_receiveEvent = window.Telegram.WebView.receiveEvent;
  window.addEventListener("message", (evt) => {
    if (!evt || typeof evt.data !== "string") return;
    try {
      const msg = JSON.parse(evt.data);
      if (msg && msg.eventType) handleTelegramReceiveEvent(msg.eventType, msg.eventData);
    } catch (_) {}
  });
  // Signal readiness and expand synchronously on boot so Telegram dismisses its native loading placeholder immediately
  postTelegramEvent("web_app_ready");
  postTelegramEvent("web_app_expand");
}

const rawCardToken = rawQueryParams.get("card") || extractTelegramStartParam();
const initialCardPayload = decodeCardStateToken(rawCardToken);
const loadedFromCardToken = Boolean(rawCardToken && initialCardPayload);

// Thin wrapper merging manual query parameters (highest priority) over decoded ?card=<base64url> capsule fields
const CARD_PARAM_SHORT_KEYS = {
  text: "t",
  lang: "l",
  mode: "m",
  bird_back: "b",
  bird_scale: "s",
  wipe: "w",
  winter_bg: "bg",
  material: "mt",
  backing: "bk",
  res: "r",
  sound: "snd",
  vol: "v",
  sfx: "fx"
};
const params = {
  get(name) {
    if (rawQueryParams.has(name)) return rawQueryParams.get(name);
    if (initialCardPayload) {
      const sk = CARD_PARAM_SHORT_KEYS[name];
      if (sk && initialCardPayload[sk] !== undefined && initialCardPayload[sk] !== null) {
        if (name === "sound") return initialCardPayload[sk] === 0 || initialCardPayload[sk] === "off" ? "off" : "on";
        return String(initialCardPayload[sk]);
      }
    }
    return null;
  },
  has(name) {
    return this.get(name) !== null;
  }
};

let langPreference = normalizeLangPreference(params.get("lang"));
let currentLang = resolveEffectiveLang(langPreference);
let currentText = params.get("text") || getDefaultGreetingForLang(currentLang);

function getUiDict() {
  return I18N[currentLang] || I18N["eng-us"];
}
function getThemeBadgeLabel(isNight) {
  const tr = getUiDict();
  return isNight ? tr.themeNight : tr.themeDay;
}
function getShareToastMessage() {
  return getUiDict().shareToast;
}

function setSelectOptionsText(selectId, mapObj) {
  const sel = document.getElementById(selectId);
  if (!sel || !mapObj) return;
  for (const opt of sel.options) {
    if (mapObj[opt.value]) opt.textContent = mapObj[opt.value];
  }
}

function applyLanguageToDom() {
  const tr = getUiDict();
  document.documentElement.lang = tr.htmlLang;
  document.title = tr.docTitle;

  const setTxt = (id, val) => { const el = document.getElementById(id); if (el && val !== undefined) el.textContent = val; };
  const setTip = (id, val) => { const el = document.getElementById(id); if (el && val !== undefined) el.title = val; };

  setTip("card-frame", tr.stageTip);
  setTxt("loading-title", tr.loadingTitle);
  const elLoadOv = document.getElementById("loading-overlay");
  if (elLoadOv && tr.loadingTitle) elLoadOv.setAttribute("aria-label", tr.loadingTitle);
  setTip("mini-play-btn", tr.miniPlayTip);
  setTip("mini-replay-btn", tr.miniReplayTip);
  setTip("progress-hit", tr.scrubTip);
  setTip("mini-mute-btn", tr.miniMuteTip);
  setTip("mini-volume-slider", tr.miniVolTip);
  setTip("mini-share-btn", isTelegramMiniApp ? tr.shareTgBtnTip : tr.miniShareTip);
  setTip("mini-record-btn", tr.miniRecordTip);
  setTip("mini-fs-btn", tr.miniFsTip);
  setTip("hamburger-btn", tr.burgerTip);
  if (typeof updateThemeCycleButtonUi === "function" && typeof modePreference === "string") {
    updateThemeCycleButtonUi();
  }
  const drw = document.getElementById("studio-drawer");
  if (drw) drw.setAttribute("aria-label", tr.drawerAria);

  setTxt("lbl-drawer-title", tr.drawerTitle);
  setTxt("lbl-sec-appearance", tr.secAppearance);
  const ti = document.getElementById("text-input");
  if (ti) ti.placeholder = tr.textPlaceholder;
  setTip("toggle-text-pos", tr.togglePosTip);
  setTxt("lbl-field-lang", tr.fieldLang);
  setTxt("lbl-field-mode", tr.fieldMode);
  setTip("mode-select", tr.modeTip);
  setTxt("lbl-field-skin", tr.fieldSkin);
  setTxt("lbl-field-winter-bg", tr.fieldWinterBg);
  setTxt("lbl-field-wipe", tr.fieldWipe);
  setTxt("lbl-field-backing", tr.fieldBacking);
  setTxt("lbl-field-material", tr.fieldMaterial);
  setTxt("lbl-bird-scale", tr.birdScale);
  const elShareDrawerBtn = document.getElementById("btn-share-drawer");
  const elShareTgBtn = document.getElementById("btn-share-tg-drawer");
  if (elShareDrawerBtn) {
    elShareDrawerBtn.classList.toggle("btn-share-cta", !isTelegramMiniApp);
    elShareDrawerBtn.style.order = isTelegramMiniApp ? "2" : "1";
  }
  if (elShareTgBtn) {
    elShareTgBtn.classList.toggle("btn-share-cta", isTelegramMiniApp);
    elShareTgBtn.style.order = isTelegramMiniApp ? "1" : "2";
  }
  setTxt("btn-share-drawer", isTelegramMiniApp ? tr.shareWebBtn : tr.shareBtn);
  setTip("btn-share-drawer", isTelegramMiniApp ? tr.shareWebBtnTip : tr.shareBtnTip);
  setTxt("lbl-share-tg-drawer", tr.shareTgBtn);
  setTip("btn-share-tg-drawer", tr.shareTgBtnTip);
  setTxt("btn-record-drawer", tr.recordBtn);
  setTip("btn-record-drawer", tr.recordBtnTip);
  const elOpenBrowserBtn = document.getElementById("btn-open-browser-drawer");
  if (elOpenBrowserBtn) elOpenBrowserBtn.style.display = isTelegramMiniApp ? "" : "none";
  setTxt("btn-open-browser-drawer", tr.openBrowserBtn);
  setTip("btn-open-browser-drawer", tr.openBrowserBtnTip);
  setTxt("export-title", tr.exportTitle);
  setTxt("btn-export-cancel", tr.exportCancelBtn);
  setTxt("share-toast", tr.shareToast);

  setTxt("lbl-audio-sec", tr.secAudio);
  setTxt("lbl-sfx-forest", tr.sfxForest);
  setTxt("lbl-sfx-wings", tr.sfxWings);
  setTxt("lbl-sfx-flicker", tr.sfxFlicker);
  setTxt("lbl-sfx-hum", tr.sfxHum);
  setTxt("lbl-dev-tools", tr.devToolsTitle);
  setTxt("lbl-chk-telemetry", tr.chkTelemetry);
  setTxt("lbl-help-title", tr.helpTitle);
  setTxt("lbl-help-desc", tr.helpDesc);
  setTxt("lbl-help-privacy", tr.helpPrivacy);
  setTxt("lbl-help-version", tr.helpVersion);
  setTxt("lbl-help-repo", tr.helpRepo);
  setTxt("lbl-help-issue", tr.helpReportIssue);

  setTxt("lbl-sec-player", tr.secPlayer);
  setTxt("lbl-st-phase", tr.stPhase);
  setTxt("lbl-st-stage", tr.stStage);
  setTxt("lbl-st-res", tr.stRes);
  setTip("btn-replay", tr.replayTip);
  setTxt("btn-prev-frame", tr.prevFrameBtn);
  setTxt("btn-next-frame", tr.nextFrameBtn);
  setTip("btn-prev-frame", tr.prevFrameTip);
  setTip("btn-next-frame", tr.nextFrameTip);

  setTxt("lbl-sec-scenes", tr.secScenes);
  document.querySelectorAll("[data-jump]").forEach(btn => {
    const key = btn.getAttribute("data-jump");
    if (tr.jumps[key]) btn.textContent = tr.jumps[key];
  });

  setTxt("lbl-sec-comp", tr.secComp);
  setTxt("btn-xray", tr.xrayBtn);
  setTxt("lbl-chk-thirds", tr.chkThirds);
  setTxt("lbl-chk-spiral", tr.chkSpiral);
  setTxt("lbl-chk-triangles", tr.chkTriangles);
  setTxt("lbl-chk-safe", tr.chkSafe);
  setTxt("lbl-chk-gray", tr.chkGray);

  setSelectOptionsText("mode-select", tr.modeOpts);
  setSelectOptionsText("winter-bg-select", tr.winterBgOpts);
  setSelectOptionsText("wipe-select", tr.wipeOpts);
  setSelectOptionsText("backing-select", tr.backingOpts);
  setSelectOptionsText("material-select", tr.materialOpts);
  setSelectOptionsText("res-select", tr.resOpts);

  const elSkinSel = document.getElementById("skin-select");
  if (elSkinSel) {
    for (const opt of elSkinSel.options) {
      const sk = SKINS[parseInt(opt.value, 10)];
      if (sk && tr.skins[sk.key]) opt.textContent = tr.skins[sk.key];
    }
  }
  const elLangSel = document.getElementById("lang-select");
  if (elLangSel) {
    for (const opt of elLangSel.options) {
      if (opt.value === "auto" && tr.langAutoOpt) opt.textContent = tr.langAutoOpt;
    }
    elLangSel.value = langPreference;
  }
  const elPlay = document.getElementById("btn-play");
  if (elPlay && typeof isPlaying === "boolean") {
    elPlay.textContent = isPlaying ? tr.pauseBtn : tr.playBtn;
  }
  if (typeof syncAllCustomDropdowns === "function") {
    syncAllCustomDropdowns();
  }
}

function normalizeModePreference(raw) {
  if (!raw) return "automatic";
  const v = String(raw).toLowerCase().trim();
  if (v === "day") return "day";
  if (v === "night") return "night";
  if (v === "automatic" || v === "auto" || v === "system") return "automatic";
  return "automatic";
}

const colorSchemeMql = (typeof window.matchMedia === "function")
  ? window.matchMedia("(prefers-color-scheme: dark)")
  : null;

function resolveEffectiveMode(pref) {
  if (pref === "day" || pref === "night") return pref;
  if (isTelegramMiniApp) {
    const tg = window.Telegram && window.Telegram.WebApp;
    const tgScheme = tgLiveColorScheme || (
      tg && (tg.colorScheme === "dark" || tg.colorScheme === "light") ? tg.colorScheme : null
    );
    if (tgScheme === "dark") return "night";
    if (tgScheme === "light") return "day";
  }
  const darkNow = (typeof window.matchMedia === "function")
    ? window.matchMedia("(prefers-color-scheme: dark)").matches
    : (colorSchemeMql && colorSchemeMql.matches);
  return darkNow ? "night" : "day";
}

const THEME_MODE_CYCLE = ["day", "night", "automatic"];
function getNextModePreference(pref) {
  const idx = THEME_MODE_CYCLE.indexOf(pref);
  return THEME_MODE_CYCLE[(idx >= 0 ? idx + 1 : 0) % THEME_MODE_CYCLE.length];
}

function updateThemeCycleButtonUi() {
  const btn = document.getElementById("theme-cycle-btn");
  if (!btn) return;
  const icoDay = document.getElementById("ico-theme-day");
  const icoNight = document.getElementById("ico-theme-night");
  const icoAuto = document.getElementById("ico-theme-auto");
  if (icoDay) icoDay.style.display = modePreference === "day" ? "block" : "none";
  if (icoNight) icoNight.style.display = modePreference === "night" ? "block" : "none";
  if (icoAuto) icoAuto.style.display = modePreference === "automatic" ? "block" : "none";
  const nextMode = getNextModePreference(modePreference);
  const tr = getUiDict();
  const tip = (tr.themeCycleNextTips && tr.themeCycleNextTips[nextMode]) || "";
  if (tip) {
    btn.title = tip;
    btn.setAttribute("aria-label", tip);
  }
  btn.dataset.mode = modePreference;
}

let modePreference = normalizeModePreference(params.get("mode"));
let currentMode = resolveEffectiveMode(modePreference);

function syncTelegramChromeColors(isNight) {
  if (!isTelegramMiniApp) return;
  const chromeHex = isNight ? "#0b1420" : "#e8f3fb";
  postTelegramEvent("web_app_set_header_color", { color: chromeHex });
  postTelegramEvent("web_app_set_background_color", { color: chromeHex });
}

// Synchronize Tailwind control panel light/dark theme with Day / Night / System Automatic mode (Ticket #33)
function applyPanelTheme(effectiveMode) {
  const isNight = effectiveMode === "night";
  document.documentElement.classList.toggle("dark", isNight);
  document.documentElement.setAttribute("data-theme", isNight ? "night" : "day");
  document.documentElement.style.colorScheme = isNight ? "dark" : "light";
  syncTelegramChromeColors(isNight);
  const badge = document.getElementById("lbl-theme-badge");
  if (badge && typeof getThemeBadgeLabel === "function") {
    badge.textContent = getThemeBadgeLabel(isNight);
  } else if (badge) {
    badge.textContent = isNight ? "🌙 Night" : "☀️ Day";
  }
}
applyPanelTheme(currentMode);

function handleSystemColorSchemeChange() {
  if (modePreference !== "automatic") return;
  const nextResolved = resolveEffectiveMode("automatic");
  if (nextResolved !== currentMode) {
    currentMode = nextResolved;
    syncUrlAndUi();
    if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  }
}
if (colorSchemeMql) {
  if (typeof colorSchemeMql.addEventListener === "function") {
    colorSchemeMql.addEventListener("change", handleSystemColorSchemeChange);
  } else if (typeof colorSchemeMql.addListener === "function") {
    colorSchemeMql.addListener(handleSystemColorSchemeChange);
  }
}
const VALID_RES_MODES = ["auto", "1k", "2k", "4k", "5k"];
const rawResParam = (params.get("res") || "auto").toLowerCase().trim();
let resPreference = VALID_RES_MODES.includes(rawResParam) ? rawResParam : "auto";
const RES_TIERS = {
  "1k": { w: 1920, h: 1080, label: "1K" },
  "2k": { w: 2560, h: 1440, label: "2K" },
  "4k": { w: 3840, h: 2160, label: "4K" },
  "5k": { w: 5120, h: 2880, label: "5K" }
};
let renderScale = 1.0;
let activeResTier = "1K";
let activeIs8kCapped = false;

const rawBirdBackParam = params.get("bird_back") || params.get("birf_back") || "nordic-soul";
const normalizedBirdBack = rawBirdBackParam === "bird1" ? "matisse" : rawBirdBackParam;
let currentSkinIdx = Math.max(0, SKINS.findIndex(s => s.key === normalizedBirdBack));
const DEFAULT_BIRD_SCALE = 1.20;
const rawScaleParam = parseFloat(params.get("bird_scale") || String(DEFAULT_BIRD_SCALE));
let finalBirdScaleMult = isFinite(rawScaleParam) ? Math.max(1.0, Math.min(1.5, rawScaleParam)) : DEFAULT_BIRD_SCALE;
const VALID_WIPES = ["cone-smooth", "curtain", "cone-dynamic", "cone-static"];
let currentWipeType = VALID_WIPES.includes(params.get("wipe")) ? params.get("wipe") : "cone-smooth";
let currentWinterBg = VALID_WINTER_BGS.includes(params.get("winter_bg")) ? params.get("winter_bg") : "nano-side-expanse";
if (VALID_MATERIALS.includes(params.get("material"))) currentMaterial = params.get("material");
if (VALID_BACKINGS.includes(params.get("backing"))) neonBackingMode = params.get("backing");

// ============================================================================
// SYNCHRONIZED CARD FOLEY & NEON AUDIO ENGINE (Ticket #23)
//   - On HTTP/HTTPS (GitHub Pages, localhost, iOS Safari, Android Chrome):
//     Pre-fetches & decodes all 4 MP3s into PCM AudioBuffers in RAM and plays via Web Audio API
//     (zero HTTP 206 Range seek bugs on python http.server, zero 60Hz currentTime buzzsaw, 0ms loop seam).
//   - On file:// (direct local HTML open):
//     Seamlessly falls back to seek-throttled HTMLAudioElement pools with zero CORS errors.
// ============================================================================
let soundMuted = params.get("sound") === "off" || params.get("sound") === "0";
const rawVolParam = parseFloat(params.get("vol") || "0.75");
let masterVolume = isFinite(rawVolParam) ? clamp01(rawVolParam) : 0.75;
const rawSfxParam = params.get("sfx"); // Optional comma-separated subset: forest,wings,flicker,hum or "none"
let sfxForestEnabled  = rawSfxParam ? (rawSfxParam !== "none" && rawSfxParam.includes("forest"))  : true;
let sfxWingsEnabled   = rawSfxParam ? (rawSfxParam !== "none" && rawSfxParam.includes("wings"))   : true;
let sfxFlickerEnabled = rawSfxParam ? (rawSfxParam !== "none" && rawSfxParam.includes("flicker")) : true;
let sfxHumEnabled     = rawSfxParam ? (rawSfxParam !== "none" && rawSfxParam.includes("hum"))     : true;
let audioBlockedByAutoplay = false;
let lastAutoplayUnlockWallMs = -1e9;
const IS_HTTP_ORIGIN = window.location.protocol === "http:" || window.location.protocol === "https:";
const WebAudioCtxCtor = window.AudioContext || window.webkitAudioContext || null;
let liveAudioCtx = null;
let cachedDecodedAudioBuffers = null;
let audioBuffersDecodePromise = null;
let audioBuffersDecodeFailed = false;

const AUDIO_FILES = {
  forest:  "./data/audio/forest-night.mp3",
  wing:    "./data/audio/wing-flap.mp3",
  flicker: "./data/audio/neon-ignition.mp3",
  hum:     "./data/audio/neon-hum.mp3"
};

function ensureDecodedAudioBuffers(sampleRate = 48000) {
  if (cachedDecodedAudioBuffers) return Promise.resolve(cachedDecodedAudioBuffers);
  if (audioBuffersDecodePromise) return audioBuffersDecodePromise;
  if (!IS_HTTP_ORIGIN || (!WebAudioCtxCtor && typeof OfflineAudioContext === "undefined")) {
    audioBuffersDecodeFailed = true;
    return Promise.resolve(null);
  }
  audioBuffersDecodeFailed = false;
  audioBuffersDecodePromise = (async () => {
    const entries = [
      ["forestBuf", AUDIO_FILES.forest],
      ["wingBuf", AUDIO_FILES.wing],
      ["flickerBuf", AUDIO_FILES.flicker],
      ["humBuf", AUDIO_FILES.hum]
    ];
    for (const [, url] of entries) {
      registerTrackedAsset("wabuf:" + url, url.split("/").pop() || url);
    }
    // Fetch all 4 audio clips concurrently over the network, then decode sequentially on a single
    // AudioContext so Android WebView never hits hardware MediaCodec concurrent-decoder limits.
    const fetched = await Promise.all(entries.map(async ([key, url]) => {
      try {
        const resp = await fetch(url);
        if (!resp.ok) throw new Error(`HTTP ${resp.status} loading ${url}`);
        return { key, url, arr: await resp.arrayBuffer() };
      } catch (_) {
        markTrackedAssetDone("wabuf:" + url, url.split("/").pop() || url);
        return { key, url, arr: null };
      }
    }));

    const decodeCtx = liveAudioCtx || (typeof OfflineAudioContext !== "undefined"
      ? new OfflineAudioContext(2, 4800, sampleRate)
      : null);
    const out = { forestBuf: null, wingBuf: null, flickerBuf: null, humBuf: null };
    let decodedCount = 0;

    for (const item of fetched) {
      const shortName = item.url.split("/").pop() || item.url;
      const trackKey = "wabuf:" + item.url;
      if (!item.arr || !decodeCtx) {
        markTrackedAssetDone(trackKey, shortName);
        continue;
      }
      try {
        out[item.key] = await decodeCtx.decodeAudioData(item.arr.slice(0));
        decodedCount++;
      } catch (_) {
        out[item.key] = null;
      } finally {
        markTrackedAssetDone(trackKey, shortName);
      }
    }

    if (decodedCount > 0) {
      cachedDecodedAudioBuffers = out;
      return cachedDecodedAudioBuffers;
    }
    audioBuffersDecodeFailed = true;
    audioBuffersDecodePromise = null;
    return null;
  })().catch(() => {
    audioBuffersDecodeFailed = true;
    audioBuffersDecodePromise = null;
    return null;
  });
  return audioBuffersDecodePromise;
}

if (IS_HTTP_ORIGIN) {
  ensureDecodedAudioBuffers();
}

// Instant 0-network autoplay permission probe (44-byte 1-sample silent PCM WAV):
//   - Rejects in <1ms with NotAllowedError when browser blocks cold-tab audio -> immediately shows honest 🔇 icon!
//   - Resolves in <2ms when browser permits autoplay -> verifies live Web Audio context actually enters "running"!
(function probeBrowserAutoplayPolicy() {
  if (soundMuted || masterVolume <= 0.005) return;
  try {
    const probe = new Audio("data:audio/wav;base64,UklGRigAAABXQVZFZm10IBIAAAABAAEARKwAAIhYAQACABAAAABkYXRhAgAAAAEA");
    probe.volume = 0.01;
    const pr = probe.play();
    if (pr && typeof pr.then === "function") {
      pr.then(() => {
        probe.pause();
        if (IS_HTTP_ORIGIN) {
          const ctx = ensureLiveWebAudioContext();
          if (ctx && ctx.state !== "running") {
            // Some Android WebViews allow silent <audio> probe while keeping AudioContext suspended until tap
            audioBlockedByAutoplay = true;
            refreshAudioUiState();
            return;
          }
        }
        if (audioBlockedByAutoplay) {
          audioBlockedByAutoplay = false;
          refreshAudioUiState();
        }
      }).catch((err) => {
        if (err && err.name === "NotAllowedError" && (!liveAudioCtx || liveAudioCtx.state !== "running")) {
          audioBlockedByAutoplay = true;
          refreshAudioUiState();
        }
      });
    }
  } catch (_) {}
})();

function createAudioEl(src, loop = false, trackLoad = false) {
  const a = new Audio();
  a.preload = "auto";
  if (trackLoad) {
    const shortName = src.split("/").pop() || src;
    const key = "aud:" + src;
    registerTrackedAsset(key, shortName);
    const done = () => markTrackedAssetDone(key, shortName);
    a.addEventListener("loadeddata", done, { once: true });
    a.addEventListener("error", done, { once: true });
    // Some browsers defer audio preload until gesture; mark metadata non-blocking after 650ms
    setTimeout(done, 650);
  }
  a.src = src;
  a.loop = loop;
  a.playsInline = true;
  return a;
}

const FOREST_AMBIENCE_AUDIO = createAudioEl(AUDIO_FILES.forest, false, !IS_HTTP_ORIGIN);
const WING_AUDIO_POOL = [
  createAudioEl(AUDIO_FILES.wing, false, !IS_HTTP_ORIGIN),
  createAudioEl(AUDIO_FILES.wing, false, false),
  createAudioEl(AUDIO_FILES.wing, false, false),
  createAudioEl(AUDIO_FILES.wing, false, false)
];
let wingPoolCursor = 0;
const NEON_FLICKER_AUDIO = createAudioEl(AUDIO_FILES.flicker, false, !IS_HTTP_ORIGIN);

// Dual-deck overlap crossfader for file:// HTMLAudioElement fallback:
const NEON_HUM_DECKS = [
  createAudioEl(AUDIO_FILES.hum, false, !IS_HTTP_ORIGIN),
  createAudioEl(AUDIO_FILES.hum, false, false)
];
let humPrimaryIdx = 0;
let humCrossfading = false;
let humEnvelope = 0.0;
const FOREST_REL_VOLUME = 0.125;
const WING_REL_VOLUME = 1.00;
const FLICKER_REL_VOLUME = 1.00;
const HUM_REL_VOLUME = 0.65;
const HUM_TRIM_HEAD_SEC = 0.09;
const HUM_XFADE_SEC = 1.40;
const HUM_END_MARGIN_SEC = 0.24;

// Act I opening forest ambience choreography bounds:
//   - Plays at 12.5% of masterVolume (FOREST_REL_VOLUME) from t=0.000 up to bird takeoff (actT = 0.540 -> 7.830s)
//   - Smoothly fades 12.5% -> 0% as bird climbs/turns around, stopping completely at winter transition start (actT = 0.732 -> 10.614s)
const FOREST_FULL_UNTIL_ACT_T = 0.540;
const FOREST_STOP_ACT_T = 0.732;
const FOREST_FULL_UNTIL_SEC = FOREST_FULL_UNTIL_ACT_T * ACT_DURATION_SEC; // 7.830s
const FOREST_STOP_SEC = FOREST_STOP_ACT_T * ACT_DURATION_SEC;             // 10.614s
const FOREST_STOP_T = FOREST_STOP_SEC / DURATION_SEC;                     // ~0.6318

function computeForestAmbienceEnvelope(currT) {
  const sec = currT * DURATION_SEC;
  const actT = sec / ACT_DURATION_SEC;
  if (actT < 0.0 || actT >= FOREST_STOP_ACT_T) return 0.0;
  if (actT <= FOREST_FULL_UNTIL_ACT_T) return 1.0;
  return 1.0 - smoothstep(FOREST_FULL_UNTIL_ACT_T, FOREST_STOP_ACT_T, actT);
}

// Exact physical downstroke instants in Act-I normalized time, converted to global timelineT [0..1]
const WING_FLAP_BEATS = [
  { t: 0.546 * (ACT_DURATION_SEC / DURATION_SEC), gain: 1.00, rate: 0.98 }, // Strong takeoff kick 1
  { t: 0.598 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.92, rate: 1.02 }, // Climb left 2
  { t: 0.650 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.85, rate: 1.04 }, // Climb left 3
  { t: 0.697 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.78, rate: 1.06 }, // Left bank turnaround
  { t: 0.729 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.88, rate: 1.00 }, // Winter sweep 1
  { t: 0.778 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.92, rate: 1.01 }, // Center stage sweep 2
  { t: 0.824 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.84, rate: 1.03 }, // Approach right 3
  { t: 0.876 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.58, rate: 1.08 }, // Right-loop curve
  { t: 0.938 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.68, rate: 1.12 }, // Air-brake pulse 1
  { t: 0.962 * (ACT_DURATION_SEC / DURATION_SEC), gain: 0.46, rate: 1.16 }  // Hover-brake pulse 2
];
const NEON_IGNITE_T = 15.21 / DURATION_SEC; // Exact start of 2-blink neon starter
const NEON_IGNITE_END_T = (15.21 + 1.38) / DURATION_SEC;
const NEON_HUM_START_T = (15.21 + 0.375) / DURATION_SEC; // Starts right at Phase 2 "Uuuuu" arc catch!

// Active Web Audio API live playback nodes (used on HTTP/HTTPS across desktop & mobile)
let waForestNode = null;  // { src, gain, startedCtxSec, startedMediaSec, rate }
let waFlickerNode = null; // { src, gain, startedCtxSec, startedMediaSec, rate }
let waHumNode = null;     // { src, gain }
const waWingNodes = new Set(); // Set<{ src, gain, beatGain }>
let lastForestElSeekMs = -1e9;
let lastFlickerElSeekMs = -1e9;

function ensureLiveWebAudioContext() {
  if (!IS_HTTP_ORIGIN || !WebAudioCtxCtor) return null;
  if (!liveAudioCtx) {
    try {
      liveAudioCtx = new WebAudioCtxCtor();
      liveAudioCtx.addEventListener("statechange", () => {
        if (liveAudioCtx && liveAudioCtx.state === "running" && audioBlockedByAutoplay) {
          audioBlockedByAutoplay = false;
          lastAutoplayUnlockWallMs = performance.now();
          refreshAudioUiState();
        }
      });
    } catch (_) {
      liveAudioCtx = null;
      return null;
    }
  }
  if (liveAudioCtx.state === "suspended") {
    liveAudioCtx.resume().catch(() => {});
  }
  return liveAudioCtx;
}

function useWebAudioLive() {
  return Boolean(
    IS_HTTP_ORIGIN &&
    liveAudioCtx &&
    liveAudioCtx.state === "running" &&
    cachedDecodedAudioBuffers
  );
}

function stopWebAudioNode(handleRefSetter, nodeObj, fadeSec = 0.025) {
  if (!nodeObj) return;
  handleRefSetter(null);
  try {
    if (liveAudioCtx && liveAudioCtx.state === "running" && fadeSec > 0.002) {
      const now = liveAudioCtx.currentTime;
      nodeObj.gain.gain.cancelScheduledValues(now);
      nodeObj.gain.gain.setValueAtTime(nodeObj.gain.gain.value, now);
      nodeObj.gain.gain.linearRampToValueAtTime(0.0001, now + fadeSec);
      nodeObj.src.stop(now + fadeSec + 0.005);
    } else {
      nodeObj.src.stop();
    }
  } catch (_) {}
}

function stopAllWebAudioNodes(immediate = false) {
  const fade = immediate ? 0 : 0.022;
  stopWebAudioNode((v) => { waForestNode = v; }, waForestNode, fade);
  stopWebAudioNode((v) => { waFlickerNode = v; }, waFlickerNode, fade);
  stopWebAudioNode((v) => { waHumNode = v; }, waHumNode, fade);
  for (const wn of Array.from(waWingNodes)) {
    waWingNodes.delete(wn);
    try { wn.src.stop(); } catch (_) {}
  }
}

function safePlayAudio(audioEl) {
  const p = audioEl.play();
  if (p && typeof p.catch === "function") {
    p.catch((err) => {
      if (err && err.name === "NotAllowedError") {
        if (!audioBlockedByAutoplay) {
          audioBlockedByAutoplay = true;
          refreshAudioUiState();
        }
      }
    });
  }
}

function stopDualDeckHum() {
  stopWebAudioNode((v) => { waHumNode = v; }, waHumNode, 0.025);
  for (const d of NEON_HUM_DECKS) {
    if (!d.paused) d.pause();
  }
  humCrossfading = false;
  humEnvelope = 0.0;
}

let anyAudioPossiblyActive = false;

function stopAllActiveAudio() {
  if (!anyAudioPossiblyActive && !waForestNode && !waFlickerNode && !waHumNode && waWingNodes.size === 0) {
    return;
  }
  anyAudioPossiblyActive = false;
  stopAllWebAudioNodes(false);
  if (!FOREST_AMBIENCE_AUDIO.paused) {
    FOREST_AMBIENCE_AUDIO.pause();
  }
  for (const w of WING_AUDIO_POOL) {
    if (!w.paused) { w.pause(); try { w.currentTime = 0; } catch (_) {} }
  }
  if (!NEON_FLICKER_AUDIO.paused) {
    NEON_FLICKER_AUDIO.pause();
  }
  stopDualDeckHum();
}

function setElVolumeIfChanged(el, targetVol) {
  const v = clamp01(targetVol);
  if (typeof el.__lastVol !== "number" || Math.abs(el.__lastVol - v) > 0.003) {
    el.volume = v;
    el.__lastVol = v;
  }
}

function setWaGainIfChanged(nodeObj, targetVol, now, timeConst = 0.018) {
  const v = clamp01(targetVol);
  if (typeof nodeObj.lastVol !== "number" || Math.abs(nodeObj.lastVol - v) > 0.003) {
    nodeObj.gain.gain.cancelScheduledValues(now);
    nodeObj.gain.gain.setTargetAtTime(v, now, timeConst);
    nodeObj.lastVol = v;
  }
}

function applyLiveVolumeToActiveAudio() {
  if (soundMuted || masterVolume <= 0.005) return;
  if (useWebAudioLive()) {
    const now = liveAudioCtx.currentTime;
    if (waForestNode) {
      const target = clamp01(masterVolume * FOREST_REL_VOLUME * computeForestAmbienceEnvelope(timelineT));
      setWaGainIfChanged(waForestNode, target, now, 0.015);
    }
    for (const wn of waWingNodes) {
      setWaGainIfChanged(wn, masterVolume * WING_REL_VOLUME * wn.beatGain, now, 0.010);
    }
    if (waFlickerNode) {
      setWaGainIfChanged(waFlickerNode, masterVolume * FLICKER_REL_VOLUME, now, 0.012);
    }
    if (waHumNode) {
      setWaGainIfChanged(waHumNode, masterVolume * HUM_REL_VOLUME * humEnvelope, now, 0.020);
    }
    return;
  }
  if (!FOREST_AMBIENCE_AUDIO.paused) {
    FOREST_AMBIENCE_AUDIO.volume = clamp01(masterVolume * FOREST_REL_VOLUME * computeForestAmbienceEnvelope(timelineT));
  }
  for (const w of WING_AUDIO_POOL) {
    if (!w.paused) {
      const g = typeof w.__lastBeatGain === "number" ? w.__lastBeatGain : 1.0;
      w.volume = clamp01(masterVolume * WING_REL_VOLUME * g);
    }
  }
  if (!NEON_FLICKER_AUDIO.paused) {
    NEON_FLICKER_AUDIO.volume = clamp01(masterVolume * FLICKER_REL_VOLUME);
  }
  const baseHumVol = clamp01(masterVolume * HUM_REL_VOLUME * humEnvelope);
  const primary = NEON_HUM_DECKS[humPrimaryIdx];
  const secondary = NEON_HUM_DECKS[1 - humPrimaryIdx];
  if (!primary.paused && !humCrossfading) {
    primary.volume = baseHumVol;
  } else if (!primary.paused && humCrossfading) {
    const dur = (isFinite(primary.duration) && primary.duration > 4.0) ? primary.duration : 12.0;
    const xfadeStart = Math.max(1.5, dur - HUM_END_MARGIN_SEC - HUM_XFADE_SEC);
    const u = clamp01((primary.currentTime - xfadeStart) / HUM_XFADE_SEC);
    primary.volume = clamp01(baseHumVol * Math.cos(u * Math.PI * 0.5));
    if (!secondary.paused) secondary.volume = clamp01(baseHumVol * Math.sin(u * Math.PI * 0.5));
  }
}

function unlockAudioOnUserGesture() {
  const wasBlocked = audioBlockedByAutoplay;
  if (IS_HTTP_ORIGIN && WebAudioCtxCtor && !audioBuffersDecodeFailed) {
    const ctx = ensureLiveWebAudioContext();
    if (!cachedDecodedAudioBuffers && !audioBuffersDecodePromise) {
      ensureDecodedAudioBuffers();
    }
    if (ctx && ctx.state === "suspended") {
      // Play a 1-sample silent buffer synchronously inside the user gesture to force iOS/Android WebKit unlock
      try {
        const silentBuf = ctx.createBuffer(1, 1, 22050);
        const sSrc = ctx.createBufferSource();
        sSrc.buffer = silentBuf;
        sSrc.connect(ctx.destination);
        sSrc.start(0);
      } catch (_) {}
      ctx.resume().then(() => {
        if (ctx.state === "running" && audioBlockedByAutoplay) {
          audioBlockedByAutoplay = false;
          lastAutoplayUnlockWallMs = performance.now();
          refreshAudioUiState();
        }
      }).catch(() => {});
    }
    if (wasBlocked && ctx && ctx.state === "running") {
      audioBlockedByAutoplay = false;
      lastAutoplayUnlockWallMs = performance.now();
      refreshAudioUiState();
    }
    return;
  }

  if (!wasBlocked) return;
  audioBlockedByAutoplay = false;
  lastAutoplayUnlockWallMs = performance.now();
  refreshAudioUiState();
  // file:// or failed Web Audio decode fallback: prime silent play/pause on idle HTMLAudioElements
  for (const el of [FOREST_AMBIENCE_AUDIO, WING_AUDIO_POOL[0], NEON_FLICKER_AUDIO, NEON_HUM_DECKS[0], NEON_HUM_DECKS[1]]) {
    if (el.paused) {
      const prevVol = el.volume;
      el.volume = 0;
      const pr = el.play();
      if (pr && typeof pr.then === "function") {
        pr.then(() => {
          el.pause();
          el.volume = prevVol;
        }).catch(() => {});
      }
    }
  }
}
window.addEventListener("pointerdown", unlockAudioOnUserGesture, { capture: true, passive: true });
window.addEventListener("touchstart", unlockAudioOnUserGesture, { capture: true, passive: true });
window.addEventListener("touchend", unlockAudioOnUserGesture, { capture: true });
window.addEventListener("click", unlockAudioOnUserGesture, { capture: true });
window.addEventListener("keydown", unlockAudioOnUserGesture, { capture: true, passive: true });

function triggerWingFlapSfx(beat) {
  if (soundMuted || !sfxWingsEnabled || masterVolume <= 0.005) return;
  const vol = clamp01(masterVolume * WING_REL_VOLUME * beat.gain);
  const rate = Math.max(0.5, Math.min(2.0, beat.rate * Math.sqrt(speedMult)));
  if (useWebAudioLive() && cachedDecodedAudioBuffers.wingBuf) {
    const src = liveAudioCtx.createBufferSource();
    src.buffer = cachedDecodedAudioBuffers.wingBuf;
    src.playbackRate.value = rate;
    const gain = liveAudioCtx.createGain();
    gain.gain.value = vol;
    src.connect(gain);
    gain.connect(liveAudioCtx.destination);
    const entry = { src, gain, beatGain: beat.gain, lastVol: vol };
    waWingNodes.add(entry);
    anyAudioPossiblyActive = true;
    src.onended = () => waWingNodes.delete(entry);
    src.start(0);
    return;
  }
  const v = WING_AUDIO_POOL[wingPoolCursor % WING_AUDIO_POOL.length];
  wingPoolCursor++;
  v.__lastBeatGain = beat.gain;
  try { v.currentTime = 0; } catch (_) {}
  setElVolumeIfChanged(v, vol);
  if (Math.abs(v.playbackRate - rate) > 0.01) v.playbackRate = rate;
  anyAudioPossiblyActive = true;
  safePlayAudio(v);
}

function stepDualDeckNeonHum(dt) {
  // Smooth 0.45s warm-in matching the 70% -> 100% "Uuuuu" thermal stabilization ramp
  humEnvelope = Math.min(1.0, humEnvelope + dt * 2.25);
  const baseVol = clamp01(masterVolume * HUM_REL_VOLUME * humEnvelope);

  if (useWebAudioLive() && cachedDecodedAudioBuffers.humBuf) {
    for (const d of NEON_HUM_DECKS) { if (!d.paused) d.pause(); }
    const buf = cachedDecodedAudioBuffers.humBuf;
    const now = liveAudioCtx.currentTime;
    if (!waHumNode) {
      const src = liveAudioCtx.createBufferSource();
      src.buffer = buf;
      src.loop = true;
      src.loopStart = HUM_TRIM_HEAD_SEC;
      src.loopEnd = Math.max(2.0, buf.duration - HUM_END_MARGIN_SEC);
      const gain = liveAudioCtx.createGain();
      gain.gain.setValueAtTime(0.0001, now);
      gain.gain.setTargetAtTime(baseVol, now, 0.035);
      src.connect(gain);
      gain.connect(liveAudioCtx.destination);
      src.start(0, HUM_TRIM_HEAD_SEC);
      waHumNode = { src, gain, lastVol: baseVol };
      anyAudioPossiblyActive = true;
    } else {
      setWaGainIfChanged(waHumNode, baseVol, now, 0.025);
    }
    return;
  }

  const primary = NEON_HUM_DECKS[humPrimaryIdx];
  const secondary = NEON_HUM_DECKS[1 - humPrimaryIdx];

  if (primary.paused) {
    humCrossfading = false;
    if (primary.readyState >= 1) {
      try { primary.currentTime = HUM_TRIM_HEAD_SEC; } catch (_) {}
    }
    primary.volume = baseVol;
    safePlayAudio(primary);
    if (!secondary.paused) secondary.pause();
    return;
  }

  const dur = (isFinite(primary.duration) && primary.duration > 4.0) ? primary.duration : 12.0;
  const xfadeStart = Math.max(1.5, dur - HUM_END_MARGIN_SEC - HUM_XFADE_SEC);

  if (!humCrossfading && primary.currentTime >= xfadeStart) {
    if (secondary.readyState >= 1) {
      try { secondary.currentTime = HUM_TRIM_HEAD_SEC; } catch (_) {}
    }
    secondary.volume = 0.0;
    safePlayAudio(secondary);
    humCrossfading = true;
  }

  if (humCrossfading) {
    const u = clamp01((primary.currentTime - xfadeStart) / HUM_XFADE_SEC);
    // Equal-power cosine/sine crossfade (cos^2 + sin^2 = 1.000 -> zero dip, zero gap!)
    primary.volume = clamp01(baseVol * Math.cos(u * Math.PI * 0.5));
    secondary.volume = clamp01(baseVol * Math.sin(u * Math.PI * 0.5));
    if (u >= 0.999 || primary.ended) {
      primary.pause();
      if (primary.readyState >= 1) {
        try { primary.currentTime = HUM_TRIM_HEAD_SEC; } catch (_) {}
      }
      secondary.volume = baseVol;
      humPrimaryIdx = 1 - humPrimaryIdx;
      humCrossfading = false;
    }
  } else {
    primary.volume = baseVol;
    if (!secondary.paused) secondary.pause();
  }
}

function stepSyncedWebAudioClip(nodeGetter, nodeSetter, buf, targetSec, maxSec, targetVol) {
  const now = liveAudioCtx.currentTime;
  const clampedOffset = Math.max(0, Math.min(Math.min(maxSec, buf.duration - 0.04), targetSec));
  const existing = nodeGetter();
  if (existing) {
    const estSec = existing.startedMediaSec + (now - existing.startedCtxSec) * existing.rate;
    const rateChanged = Math.abs(existing.rate - speedMult) > 0.01;
    const scrubbed = Math.abs(estSec - clampedOffset) > 0.45;
    if (!rateChanged && !scrubbed) {
      setWaGainIfChanged(existing, targetVol, now, 0.018);
      return;
    }
    stopWebAudioNode(nodeSetter, existing, 0.020);
  }
  const src = liveAudioCtx.createBufferSource();
  src.buffer = buf;
  src.playbackRate.value = speedMult;
  const gain = liveAudioCtx.createGain();
  gain.gain.setValueAtTime(0.0001, now);
  gain.gain.setTargetAtTime(targetVol, now, 0.016);
  src.connect(gain);
  gain.connect(liveAudioCtx.destination);
  const handle = { src, gain, startedCtxSec: now, startedMediaSec: clampedOffset, rate: speedMult, lastVol: targetVol };
  anyAudioPossiblyActive = true;
  nodeSetter(handle);
  src.onended = () => {
    if (nodeGetter() === handle) nodeSetter(null);
  };
  src.start(0, clampedOffset);
}

function stepCardAudioEngine(prevT, currT, dt) {
  if (!isPlaying || soundMuted || masterVolume <= 0.005) {
    stopAllActiveAudio();
    return;
  }

  // On HTTP/HTTPS, if Web Audio buffers are still decoding or context is suspended awaiting first tap,
  // do NOT fall through to HTMLAudioElement (prevents HTTP 206 Range seek buzzsaw on mobile / python http.server).
  if (IS_HTTP_ORIGIN && WebAudioCtxCtor && !audioBuffersDecodeFailed) {
    if (!useWebAudioLive()) {
      return;
    }
    // 0) Act I summer forest night ambience (12.5% of masterVolume until bird takeoff at 7.83s, smooth fade to 0% & stop at 10.61s)
    if (sfxForestEnabled && currT >= 0.0 && currT < FOREST_STOP_T && cachedDecodedAudioBuffers.forestBuf) {
      const env = computeForestAmbienceEnvelope(currT);
      const vol = clamp01(masterVolume * FOREST_REL_VOLUME * env);
      stepSyncedWebAudioClip(
        () => waForestNode,
        (v) => { waForestNode = v; },
        cachedDecodedAudioBuffers.forestBuf,
        currT * DURATION_SEC,
        FOREST_STOP_SEC,
        vol
      );
    } else if (waForestNode) {
      stopWebAudioNode((v) => { waForestNode = v; }, waForestNode, 0.030);
    }

    const forwardDelta = currT - prevT;
    const isNormalStep = forwardDelta > 0 && forwardDelta < 0.09;

    // 1) Wingstroke Foley triggers (100% of masterVolume)
    if (sfxWingsEnabled && isNormalStep) {
      for (const beat of WING_FLAP_BEATS) {
        if (prevT < beat.t && currT >= beat.t) {
          triggerWingFlapSfx(beat);
        }
      }
    }

    // 2) Neon two-blink cold-gas breakdown & catch sound (100% of masterVolume, 15.21s .. 16.59s)
    if (sfxFlickerEnabled && currT >= NEON_IGNITE_T && currT < NEON_IGNITE_END_T && cachedDecodedAudioBuffers.flickerBuf) {
      const targetOffsetSec = (currT - NEON_IGNITE_T) * DURATION_SEC;
      const vol = clamp01(masterVolume * FLICKER_REL_VOLUME);
      stepSyncedWebAudioClip(
        () => waFlickerNode,
        (v) => { waFlickerNode = v; },
        cachedDecodedAudioBuffers.flickerBuf,
        targetOffsetSec,
        1.35,
        vol
      );
    } else if (waFlickerNode) {
      stopWebAudioNode((v) => { waFlickerNode = v; }, waFlickerNode, 0.020);
    }

    // 3) Seamless working neon transformer hum (65% of masterVolume)
    if (sfxHumEnabled && currT >= NEON_HUM_START_T) {
      stepDualDeckNeonHum(dt);
    } else {
      stopDualDeckHum();
    }
    return;
  }

  // ---- file:// fallback path using seek-throttled HTMLAudioElement ----
  const nowWallMs = performance.now();
  if (sfxForestEnabled && currT >= 0.0 && currT < FOREST_STOP_T) {
    const env = computeForestAmbienceEnvelope(currT);
    const targetSec = currT * DURATION_SEC;
    setElVolumeIfChanged(FOREST_AMBIENCE_AUDIO, masterVolume * FOREST_REL_VOLUME * env);
    if (Math.abs(FOREST_AMBIENCE_AUDIO.playbackRate - speedMult) > 0.01) {
      FOREST_AMBIENCE_AUDIO.playbackRate = speedMult;
    }
    if (FOREST_AMBIENCE_AUDIO.paused) {
      if (FOREST_AMBIENCE_AUDIO.readyState >= 1) {
        try { FOREST_AMBIENCE_AUDIO.currentTime = Math.max(0, Math.min(FOREST_STOP_SEC, targetSec)); } catch (_) {}
        lastForestElSeekMs = nowWallMs;
      }
      anyAudioPossiblyActive = true;
      safePlayAudio(FOREST_AMBIENCE_AUDIO);
    } else if (
      !FOREST_AMBIENCE_AUDIO.seeking &&
      FOREST_AMBIENCE_AUDIO.readyState >= 2 &&
      (nowWallMs - lastForestElSeekMs) > 1200 &&
      Math.abs(FOREST_AMBIENCE_AUDIO.currentTime - targetSec) > 0.75
    ) {
      try { FOREST_AMBIENCE_AUDIO.currentTime = Math.max(0, Math.min(FOREST_STOP_SEC, targetSec)); } catch (_) {}
      lastForestElSeekMs = nowWallMs;
    }
  } else if (!FOREST_AMBIENCE_AUDIO.paused) {
    FOREST_AMBIENCE_AUDIO.pause();
  }

  const forwardDelta = currT - prevT;
  const isNormalStep = forwardDelta > 0 && forwardDelta < 0.09;

  if (sfxWingsEnabled && isNormalStep) {
    for (const beat of WING_FLAP_BEATS) {
      if (prevT < beat.t && currT >= beat.t) {
        triggerWingFlapSfx(beat);
      }
    }
  }

  if (sfxFlickerEnabled && currT >= NEON_IGNITE_T && currT < NEON_IGNITE_END_T) {
    const targetOffsetSec = (currT - NEON_IGNITE_T) * DURATION_SEC;
    setElVolumeIfChanged(NEON_FLICKER_AUDIO, masterVolume * FLICKER_REL_VOLUME);
    if (Math.abs(NEON_FLICKER_AUDIO.playbackRate - speedMult) > 0.01) {
      NEON_FLICKER_AUDIO.playbackRate = speedMult;
    }
    if (NEON_FLICKER_AUDIO.paused) {
      if (NEON_FLICKER_AUDIO.readyState >= 1) {
        try { NEON_FLICKER_AUDIO.currentTime = Math.max(0, Math.min(1.34, targetOffsetSec)); } catch (_) {}
        lastFlickerElSeekMs = nowWallMs;
      }
      anyAudioPossiblyActive = true;
      safePlayAudio(NEON_FLICKER_AUDIO);
    } else if (
      !NEON_FLICKER_AUDIO.seeking &&
      NEON_FLICKER_AUDIO.readyState >= 2 &&
      (nowWallMs - lastFlickerElSeekMs) > 1200 &&
      Math.abs(NEON_FLICKER_AUDIO.currentTime - targetOffsetSec) > 0.60
    ) {
      try { NEON_FLICKER_AUDIO.currentTime = Math.max(0, Math.min(1.34, targetOffsetSec)); } catch (_) {}
      lastFlickerElSeekMs = nowWallMs;
    }
  } else if (!NEON_FLICKER_AUDIO.paused) {
    NEON_FLICKER_AUDIO.pause();
  }

  if (sfxHumEnabled && currT >= NEON_HUM_START_T) {
    stepDualDeckNeonHum(dt);
  } else {
    stopDualDeckHum();
  }
}

function refreshAudioUiState(activeSliderEl = null) {
  const miniMute = document.getElementById("mini-mute-btn");
  const icoOn = document.getElementById("mini-icon-sound-on");
  const icoOff = document.getElementById("mini-icon-sound-off");
  const miniVol = document.getElementById("mini-volume-slider");
  const drwMute = document.getElementById("btn-mute-drawer");
  const drwVol = document.getElementById("drawer-volume-slider");
  const volVal = document.getElementById("audio-vol-val");
  const chkFo = document.getElementById("chk-sfx-forest");
  const chkW = document.getElementById("chk-sfx-wings");
  const chkF = document.getElementById("chk-sfx-flicker");
  const chkH = document.getElementById("chk-sfx-hum");

  // Pattern 1 (industry standard): show honest muted speaker icon whenever sound is muted OR blocked by browser autoplay
  const userMuted = soundMuted || masterVolume <= 0.005;
  const effectivelySilent = userMuted || audioBlockedByAutoplay;
  if (icoOn) icoOn.style.display = effectivelySilent ? "none" : "block";
  if (icoOff) icoOff.style.display = effectivelySilent ? "block" : "none";
  if (miniMute) {
    miniMute.classList.toggle("muted", effectivelySilent);
  }
  if (miniVol && miniVol !== activeSliderEl) miniVol.value = masterVolume.toFixed(2);
  if (drwVol && drwVol !== activeSliderEl) drwVol.value = masterVolume.toFixed(2);
  if (volVal) volVal.textContent = (userMuted ? "0%" : Math.round(masterVolume * 100) + "%");
  if (drwMute) {
    const tr = getUiDict();
    drwMute.classList.toggle("active", !effectivelySilent);
    drwMute.textContent = effectivelySilent ? tr.soundOff : tr.soundOn;
  }
  if (chkFo) chkFo.checked = sfxForestEnabled;
  if (chkW) chkW.checked = sfxWingsEnabled;
  if (chkF) chkF.checked = sfxFlickerEnabled;
  if (chkH) chkH.checked = sfxHumEnabled;
}

const skinSelect = document.getElementById("skin-select");
SKINS.forEach((s, idx) => {
  const opt = document.createElement("option");
  opt.value = String(idx);
  opt.textContent = s.label;
  skinSelect.appendChild(opt);
});
const textInput = document.getElementById("text-input");
textInput.value = currentText;

function serializeActiveSfxParam() {
  if (sfxForestEnabled && sfxWingsEnabled && sfxFlickerEnabled && sfxHumEnabled) {
    return null;
  }
  const activeCh = [
    sfxForestEnabled ? "forest" : "",
    sfxWingsEnabled ? "wings" : "",
    sfxFlickerEnabled ? "flicker" : "",
    sfxHumEnabled ? "hum" : ""
  ].filter(Boolean);
  return activeCh.length ? activeCh.join(",") : "none";
}

function encodeCardStateToken(alwaysIncludeText = true) {
  const skin = SKINS[currentSkinIdx];
  const payload = {};
  const activeDefaultText = getDefaultGreetingForLang(currentLang);
  const textToStore = (currentText || "").trim() ? currentText : activeDefaultText;
  if (alwaysIncludeText || textToStore !== activeDefaultText) payload.t = textToStore;
  if (langPreference !== "auto") payload.l = langPreference;
  if (modePreference !== "automatic") payload.m = modePreference;
  if (skin.key !== "nordic-soul") payload.b = skin.key;
  if (Math.abs(finalBirdScaleMult - DEFAULT_BIRD_SCALE) > 0.004) payload.s = Number(finalBirdScaleMult.toFixed(2));
  if (currentWipeType !== "cone-smooth") payload.w = currentWipeType;
  if (currentWinterBg !== "nano-side-expanse") payload.bg = currentWinterBg;
  if (USER_GEOM_BGS.includes(currentWinterBg) && currentMaterial !== "frost-ice") payload.mt = currentMaterial;
  if (neonBackingMode !== "contour") payload.bk = neonBackingMode;
  if (resPreference !== "auto") payload.r = resPreference;
  if (soundMuted) payload.snd = 0;
  else if (Math.abs(masterVolume - 0.75) > 0.015) payload.v = Number(masterVolume.toFixed(2));
  const sfxVal = serializeActiveSfxParam();
  if (sfxVal !== null) payload.fx = sfxVal;
  return encodeUtf8Base64Url(JSON.stringify(payload));
}

function hasNonDefaultCardState() {
  const skin = SKINS[currentSkinIdx];
  const activeDefaultText = getDefaultGreetingForLang(currentLang);
  const textVal = (currentText || "").trim() ? currentText : activeDefaultText;
  return (
    textVal !== activeDefaultText ||
    langPreference !== "auto" ||
    modePreference !== "automatic" ||
    skin.key !== "nordic-soul" ||
    Math.abs(finalBirdScaleMult - DEFAULT_BIRD_SCALE) > 0.004 ||
    currentWipeType !== "cone-smooth" ||
    currentWinterBg !== "nano-side-expanse" ||
    (USER_GEOM_BGS.includes(currentWinterBg) && currentMaterial !== "frost-ice") ||
    neonBackingMode !== "contour" ||
    resPreference !== "auto" ||
    soundMuted ||
    Math.abs(masterVolume - 0.75) > 0.015 ||
    serializeActiveSfxParam() !== null
  );
}

function syncUrlParamsOnly(forceCardToken = false) {
  try {
    const url = new URL(window.location.href);
    url.search = "";
    // Never write raw ?text=... into the browser address bar from JS:
    // keep the root URL completely clean (stripping both ?text and ?card) when all settings match defaults,
    // and encode any non-default state as ?card=<base64url>.
    if (forceCardToken || hasNonDefaultCardState()) {
      url.searchParams.set("card", encodeCardStateToken(true));
    }
    window.history.replaceState({}, "", url);
  } catch (_) {}
}

let urlSyncDebounceTimer = null;
function scheduleUrlParamsSync() {
  if (urlSyncDebounceTimer) clearTimeout(urlSyncDebounceTimer);
  urlSyncDebounceTimer = setTimeout(() => {
    urlSyncDebounceTimer = null;
    syncUrlParamsOnly();
  }, 180);
}

function syncUrlAndUi(updateHistory = true) {
  const tr = getUiDict();
  currentMode = resolveEffectiveMode(modePreference);
  applyLanguageToDom();
  applyPanelTheme(currentMode);
  updateThemeCycleButtonUi();
  const skin = SKINS[currentSkinIdx];
  skinSelect.value = String(currentSkinIdx);
  bakeBirdBoneSprites(skin.key);
  bakeNeonSignCanvas(currentText, currentMode);

  const elModeSelect = document.getElementById("mode-select");
  if (elModeSelect) elModeSelect.value = modePreference;
  const btnTextPos = document.getElementById("toggle-text-pos");
  if (btnTextPos) {
    btnTextPos.textContent = neonAlignMode === "on-line" ? tr.onLineY : tr.midLineY;
  }
  const elScaleSlider = document.getElementById("bird-scale-slider");
  const elScaleVal = document.getElementById("bird-scale-val");
  if (elScaleSlider) elScaleSlider.value = finalBirdScaleMult.toFixed(2);
  if (elScaleVal) elScaleVal.textContent = finalBirdScaleMult.toFixed(2) + "×";
  const elWipeSelect = document.getElementById("wipe-select");
  if (elWipeSelect) elWipeSelect.value = currentWipeType;
  const elWinterBgSelect = document.getElementById("winter-bg-select");
  if (elWinterBgSelect) elWinterBgSelect.value = currentWinterBg;
  const elMaterialSelect = document.getElementById("material-select");
  if (elMaterialSelect) {
    elMaterialSelect.value = currentMaterial;
    const geomActive = USER_GEOM_BGS.includes(currentWinterBg);
    elMaterialSelect.disabled = !geomActive;
  }
  const elBackingSelect = document.getElementById("backing-select");
  if (elBackingSelect) elBackingSelect.value = neonBackingMode;
  const elResSelect = document.getElementById("res-select");
  if (elResSelect) elResSelect.value = resPreference;
  if (typeof syncAllCustomDropdowns === "function") syncAllCustomDropdowns();
  if (typeof updateCanvasResolution === "function") updateCanvasResolution(false);
  refreshAudioUiState();
  rebakeSnowflakeSprites();
  if (updateHistory) syncUrlParamsOnly();
}

function preloadLocalNeonFonts(sampleText) {
  if (!document.fonts || typeof document.fonts.load !== "function") return null;
  // Include currentText plus 1 probe char per self-hosted unicode-range (latin, latin-ext, vietnamese, cyrillic, cyrillic-ext)
  const probe = (sampleText || "") + "A\u0100\u1EA0\u0410\u0462";
  return Promise.allSettled([
    document.fonts.load("600 100px 'Quicksand'", probe),
    document.fonts.load("700 100px 'Nunito'", probe)
  ]);
}
if (document.fonts && typeof document.fonts.load === "function") {
  registerTrackedAsset("fonts:quicksand", "Quicksand");
  // Explicitly request every needed local Canvas 2D font subset before initial neon bake!
  preloadLocalNeonFonts(currentText).then(() => {
    bakeNeonSignCanvas(currentText, currentMode);
    markTrackedAssetDone("fonts:quicksand", "Quicksand");
    if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  }).catch(() => {
    markTrackedAssetDone("fonts:quicksand", "Quicksand");
  });
} else if (document.fonts && document.fonts.ready) {
  registerTrackedAsset("fonts:quicksand", "Quicksand");
  document.fonts.ready.then(() => {
    bakeNeonSignCanvas(currentText, currentMode);
    markTrackedAssetDone("fonts:quicksand", "Quicksand");
    if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  }).catch(() => {
    markTrackedAssetDone("fonts:quicksand", "Quicksand");
  });
}

// ============================================================================
// 6. UNIFIED SINGLE-CANVAS RENDERER
// ============================================================================
const cardFrame = document.getElementById("card-frame");
const progressFill = document.getElementById("progress-fill");
const elStTimecode = document.getElementById("st-timecode");
const elStPhase = document.getElementById("st-phase");
const elStStage = document.getElementById("st-stage");
const elStRes = document.getElementById("st-res");
const elTelemetryHud = document.getElementById("telemetry-hud");
const elTlFrame = document.getElementById("tl-frame");
const elTlSec = document.getElementById("tl-sec");
const elTlFps = document.getElementById("tl-fps");
const elTlMs = document.getElementById("tl-ms");
const elTlSub = document.getElementById("tl-sub");
const elChkTelemetry = document.getElementById("chk-telemetry");
const elDevToolsDetails = document.getElementById("dev-tools-details");

// ============================================================================
// DISPLAY RESOLUTION CONTROLLER: 1K / 2K / 4K / 5K & 8K->4K CAP (Ticket #25)
// ============================================================================
function resolveTargetResolution() {
  const dpr = Math.max(1, window.devicePixelRatio || 1);
  const rect = cardFrame.getBoundingClientRect();
  const cardPhysW = Math.round((rect.width > 0 ? rect.width : (window.innerWidth || 1920)) * dpr);
  const screenW = Math.max(window.screen ? (window.screen.width || 0) : 0, window.innerWidth || 0);
  const screenPhysW = Math.round(screenW * dpr);

  // Auto mode selects 1K up to 2040 px physical width and caps at 2K above that (1K-2K, 4K+ -> 2K)
  // across desktop, mobile, and tablet browsers with zero runtime mid-playback resolution switching;
  // manual 4K and 5K stay inside Developer tools.
  const is8kDisplay = screenPhysW >= 6000 || cardPhysW >= 6000;
  const isMobile = detectMobileOrTabletBrowser();

  let chosenKey = "1k";
  if (resPreference !== "auto" && RES_TIERS[resPreference]) {
    chosenKey = (is8kDisplay && resPreference === "5k") ? "4k" : resPreference;
  } else if (cardPhysW <= 2040) {
    chosenKey = "1k";
  } else {
    chosenKey = "2k";
  }

  const tier = RES_TIERS[chosenKey];
  return {
    w: tier.w,
    h: tier.h,
    tier: tier.label,
    isMobile,
    is8kDisplay,
    cardPhysW,
    screenPhysW,
    dpr
  };
}

function formatResolutionBadge() {
  const capSuffix = activeIs8kCapped ? " (8K→4K)" : "";
  const pipeTag = USE_CPU_CANVAS_2D ? "CPU" : "GPU";
  return `${canvas.width}×${canvas.height} · ${activeResTier}${capSuffix} · ${pipeTag}`;
}

function updateCanvasResolution(redrawIfPaused = true) {
  const info = resolveTargetResolution();
  activeResTier = info.tier;
  activeIs8kCapped = info.is8kDisplay && info.w === 3840;
  let changed = false;
  if (canvas.width !== info.w || canvas.height !== info.h) {
    canvas.width = info.w;
    canvas.height = info.h;
    renderScale = info.w / 1920.0;
    changed = true;
  }
  if (elStRes) {
    const txt = formatResolutionBadge();
    if (elStRes.textContent !== txt) elStRes.textContent = txt;
  }
  if (changed && redrawIfPaused && !isPlaying) {
    renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  }
  return info;
}

window.__getRenderResolutionInfo = () => {
  const info = resolveTargetResolution();
  return {
    width: canvas.width,
    height: canvas.height,
    tier: activeResTier,
    renderScale,
    isMobile: info.isMobile,
    is8kDisplay: info.is8kDisplay,
    is8kCapped: activeIs8kCapped,
    cardPhysW: info.cardPhysW,
    screenPhysW: info.screenPhysW,
    dpr: info.dpr,
    mode: resPreference,
    backend: USE_CPU_CANVAS_2D ? "CPU" : "GPU"
  };
};

let resizeRafId = 0;
function scheduleResolutionCheck() {
  if (resizeRafId) return;
  resizeRafId = requestAnimationFrame(() => {
    resizeRafId = 0;
    updateCanvasResolution(true);
  });
}
window.addEventListener("resize", scheduleResolutionCheck, { passive: true });
window.addEventListener("orientationchange", scheduleResolutionCheck, { passive: true });
if (typeof ResizeObserver === "function") {
  const ro = new ResizeObserver(scheduleResolutionCheck);
  ro.observe(cardFrame);
}

let timelineT = 0.0;
let isPlaying = true;
let speedMult = 1.0;
let xrayOn = false;
let telemetryOn = (params.get("telemetry") === "1" || params.get("telemetry") === "on");
let smoothedFps = 60.0;
let smoothedRenderMs = 0.0;
let prevTlFrame = "", prevTlSec = "", prevTlFps = "", prevTlFpsCls = "telemetry-fps-ok", prevTlMs = "", prevTlSub = "";
let drawerOpen = false;
let compThirds = false;
let compSpiral = false;
let compTriangles = false;
let compSafe = false;
let compGray = false;

function setTelemetryEnabled(enabled, redrawIfPaused = true) {
  telemetryOn = !!enabled;
  if (elChkTelemetry) elChkTelemetry.checked = telemetryOn;
  if (elTelemetryHud) elTelemetryHud.classList.toggle("visible", telemetryOn);
  if (redrawIfPaused && !isPlaying) {
    renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  }
}

const GOLDEN_PHI = (1 + Math.sqrt(5)) / 2;
const GOLDEN_INV = 1 / GOLDEN_PHI;

function drawCompositionOverlays() {
  if (compGray) {
    ctx.save();
    ctx.globalCompositeOperation = "saturation";
    ctx.fillStyle = "#808080";
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.restore();
  }

  if (!compThirds && !compSpiral && !compTriangles && !compSafe) return;

  ctx.save();
  ctx.lineCap = "round";
  ctx.lineJoin = "round";

  // 1) Safe Margins (80px L/R, 65px T/B -> 1760x950 working title/action box + center cross)
  if (compSafe) {
    ctx.save();
    ctx.strokeStyle = "rgba(2, 6, 23, 0.45)";
    ctx.lineWidth = 3.0;
    ctx.setLineDash([10, 8]);
    ctx.strokeRect(80, 65, 1760, 950);
    ctx.strokeStyle = "rgba(56, 189, 248, 0.72)";
    ctx.lineWidth = 1.6;
    ctx.strokeRect(80, 65, 1760, 950);
    ctx.setLineDash([]);
    // Center crosshair at (960, 540)
    ctx.beginPath();
    ctx.moveTo(942, 540); ctx.lineTo(978, 540);
    ctx.moveTo(960, 522); ctx.lineTo(960, 558);
    ctx.stroke();
    ctx.restore();
  }

  // 2) Golden Triangles (Main diagonal bottom-left -> top-right + two perpendicular altitudes)
  if (compTriangles) {
    ctx.save();
    const pTri = new Path2D();
    pTri.moveTo(0, 1080); pTri.lineTo(1920, 0);
    // Altitude from (0,0) onto (0,1080)->(1920,0): foot at (466.4, 817.6)? Let's use exact projection:
    // v = (1920, -1080), u = (0, -1080) -> t = (-1080*-1080)/(1920^2 + 1080^2) = 1166400 / 4852800 = 0.240356
    // Foot 1 = (461.5, 820.4); Foot 2 from (1920, 1080) = (1920 - 461.5, 1080 - 820.4) = (1458.5, 259.6)
    pTri.moveTo(0, 0); pTri.lineTo(461.5, 820.4);
    pTri.moveTo(1920, 1080); pTri.lineTo(1458.5, 259.6);
    ctx.strokeStyle = "rgba(2, 6, 23, 0.45)";
    ctx.lineWidth = 3.2;
    ctx.stroke(pTri);
    ctx.strokeStyle = "rgba(167, 139, 250, 0.72)";
    ctx.lineWidth = 1.7;
    ctx.stroke(pTri);
    ctx.restore();
  }

  // 3) Rule of Thirds (4 lines dividing 1920x1080 into 9 equal rectangles + 4 power-point intersections)
  if (compThirds) {
    ctx.save();
    const pThirds = new Path2D();
    pThirds.moveTo(640, 0);  pThirds.lineTo(640, 1080);
    pThirds.moveTo(1280, 0); pThirds.lineTo(1280, 1080);
    pThirds.moveTo(0, 360);  pThirds.lineTo(1920, 360);
    pThirds.moveTo(0, 720);  pThirds.lineTo(1920, 720);
    ctx.strokeStyle = "rgba(2, 6, 23, 0.46)";
    ctx.lineWidth = 3.2;
    ctx.stroke(pThirds);
    ctx.strokeStyle = "rgba(241, 245, 249, 0.56)";
    ctx.lineWidth = 1.6;
    ctx.stroke(pThirds);

    for (const [px, py] of [[640, 360], [1280, 360], [640, 720], [1280, 720]]) {
      ctx.beginPath();
      ctx.arc(px, py, 7, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(241, 245, 249, 0.78)";
      ctx.lineWidth = 1.6;
      ctx.stroke();
    }
    ctx.restore();
  }

  // 4) Golden Spiral starting bottom-left (0, 1080) and curling clockwise down-right into (1392.8, 783.5)
  if (compSpiral) {
    ctx.save();
    let x0 = 0, y0 = 0, x1 = 1920, y1 = 1080;
    const boxesPath = new Path2D();
    const spiralPath = new Path2D();
    spiralPath.moveTo(0, 1080);

    for (let step = 0; step < 10; step++) {
      const w = x1 - x0, h = y1 - y0;
      const side = step % 4;
      if (side === 0) {
        // Cut left Golden chamber; quarter-ellipse from bottom-left (x0, y1) clockwise to top-split (xs, y0)
        const xs = x0 + w * GOLDEN_INV;
        boxesPath.moveTo(xs, y0); boxesPath.lineTo(xs, y1);
        const rx = xs - x0, ry = y1 - y0;
        spiralPath.ellipse(xs, y1, rx, ry, 0, Math.PI, Math.PI * 1.5, false);
        x0 = xs;
      } else if (side === 1) {
        // Cut top Golden chamber; quarter-ellipse from (x0, y0) clockwise to (x1, ys)
        const ys = y0 + h * GOLDEN_INV;
        boxesPath.moveTo(x0, ys); boxesPath.lineTo(x1, ys);
        const rx = x1 - x0, ry = ys - y0;
        spiralPath.ellipse(x0, ys, rx, ry, 0, Math.PI * 1.5, Math.PI * 2, false);
        y0 = ys;
      } else if (side === 2) {
        // Cut right Golden chamber; quarter-ellipse from (x1, y0) clockwise to (xs, y1)
        const xs = x1 - w * GOLDEN_INV;
        boxesPath.moveTo(xs, y0); boxesPath.lineTo(xs, y1);
        const rx = x1 - xs, ry = y1 - y0;
        spiralPath.ellipse(xs, y0, rx, ry, 0, 0, Math.PI * 0.5, false);
        x1 = xs;
      } else {
        // Cut bottom Golden chamber; quarter-ellipse from (x1, y1) clockwise to (x0, ys)
        const ys = y1 - h * GOLDEN_INV;
        boxesPath.moveTo(x0, ys); boxesPath.lineTo(x1, ys);
        const rx = x1 - x0, ry = y1 - ys;
        spiralPath.ellipse(x1, ys, rx, ry, 0, Math.PI * 0.5, Math.PI, false);
        y1 = ys;
      }
    }

    // Golden subdivision lines
    ctx.strokeStyle = "rgba(251, 191, 36, 0.28)";
    ctx.lineWidth = 1.3;
    ctx.stroke(boxesPath);

    // Main Golden Spiral curve with dark halo for contrast on both night & day snow
    ctx.strokeStyle = "rgba(2, 6, 23, 0.52)";
    ctx.lineWidth = 4.2;
    ctx.stroke(spiralPath);
    ctx.strokeStyle = "rgba(251, 191, 36, 0.90)";
    ctx.lineWidth = 2.3;
    ctx.stroke(spiralPath);

    const eyeX = 0.5 * (x0 + x1), eyeY = 0.5 * (y0 + y1);
    ctx.beginPath();
    ctx.arc(eyeX, eyeY, 6, 0, Math.PI * 2);
    ctx.fillStyle = "#fbbf24";
    ctx.fill();
    ctx.beginPath();
    ctx.arc(eyeX, eyeY, 13, 0, Math.PI * 2);
    ctx.strokeStyle = "rgba(251, 191, 36, 0.80)";
    ctx.lineWidth = 1.6;
    ctx.stroke();
    ctx.restore();
  }

  ctx.restore();
}

function drawXrayLegend() {
  if (!xrayOn) return;
  const tr = getUiDict();
  ctx.save();
  const titleFont = "600 16.5px system-ui, -apple-system, 'Segoe UI', Roboto, 'PingFang SC', 'Noto Sans CJK SC', sans-serif";
  const rowFont = "500 15px system-ui, -apple-system, 'Segoe UI', Roboto, 'PingFang SC', 'Noto Sans CJK SC', sans-serif";
  const rowColors = ["#f43f5e", "#f59e0b", "#38bdf8", "#a855f7"];
  const rows = rowColors.map((col, i) => [col, tr.xrayRows[i] || ""]);

  ctx.font = titleFont;
  let maxTextW = ctx.measureText(tr.xrayTitle).width + 32;
  ctx.font = rowFont;
  for (const [, txt] of rows) {
    maxTextW = Math.max(maxTextW, ctx.measureText(txt).width + 54);
  }
  const lx = 18, ly = telemetryOn ? 84 : 18, lw = Math.min(900, Math.max(560, Math.ceil(maxTextW))), lh = 152;
  ctx.beginPath();
  ctx.roundRect(lx, ly, lw, lh, 11);
  ctx.fillStyle = "rgba(5, 11, 22, 0.90)";
  ctx.fill();
  ctx.strokeStyle = "rgba(94, 234, 212, 0.48)";
  ctx.lineWidth = 1.4;
  ctx.stroke();

  ctx.font = titleFont;
  ctx.fillStyle = "#5eead4";
  ctx.fillText(tr.xrayTitle, lx + 16, ly + 26);

  ctx.font = rowFont;
  rows.forEach(([col, txt], idx) => {
    const ry = ly + 55 + idx * 25;
    ctx.beginPath();
    ctx.arc(lx + 23, ry - 5, 5.8, 0, Math.PI * 2);
    ctx.fillStyle = col;
    ctx.fill();
    ctx.fillStyle = "#e2e8f0";
    ctx.fillText(txt, lx + 38, ry);
  });
  ctx.restore();
}

let prevPctStr = "";
let prevEnded = false;

// Interactive multi-plane spring parallax state ([-1..+1], always springs smoothly back to 0,0 on release/leave!)
let parallaxX = 0.0, parallaxY = 0.0;
let parallaxVelX = 0.0, parallaxVelY = 0.0;
let parallaxTargetX = 0.0, parallaxTargetY = 0.0;
let overrideParallax = false;

function drawSnowLayer(list, nowSec, layerOpacity, parDx = 0, parDy = 0) {
  if (layerOpacity <= 0.005) return;
  const spanY = 1160.0;
  const spanX = 2000.0;
  ctx.save();
  ctx.fillStyle = currentMode === "day" ? "#ffffff" : "#f8fafc";
  for (const s of list) {
    const yPos = ((((s.y + nowSec * s.speed + parDy) % spanY) + spanY) % spanY) - 40.0;
    const xPos = ((((s.x + Math.sin(nowSec * 0.95 + s.phase) * s.drift + parDx) % spanX) + spanX) % spanX) - 40.0;
    const spr = SNOW_TINTED_SPRITES[s.spriteIdx];
    ctx.globalAlpha = layerOpacity * s.alpha;
    if (spr) {
      const sz = s.size * SNOW_SIZE_MULT;
      const half = sz * 0.5;
      const ang = s.rot0 + nowSec * s.rotSpeed;
      ctx.save();
      ctx.translate(xPos, yPos);
      ctx.rotate(ang);
      ctx.drawImage(spr, -half, -half, sz, sz);
      ctx.restore();
    } else {
      ctx.beginPath();
      ctx.arc(xPos, yPos, s.dotR * SNOW_SIZE_MULT, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  ctx.restore();
}

// Build unified winter wipe geometry (shared by Winter Sky/Neon AND 3rd-plane Snowy Branch!):
//   1) "curtain": classic bowed vertical arc
//   2) "cone-dynamic": slipstream cone with apex on Upper-Third line (y=360), organic wavy flanks,
//      and Mach/wake dynamic half-angle (pierces sharp at 34 deg while overtaking the bird, then fans open to 64 deg!)
//   3) "cone-static": wavy cone with apex on y=360 and constant 48 deg half-angle for direct A/B comparison
function buildWinterWipeState(wu, nowSec, wipeType) {
  if (wu <= 0.0005) return { active: false, full: false, clipPath: null, edgePath: null, maxXAtPerch: -100 };
  if (wu >= 0.9995) return { active: true, full: true, clipPath: null, edgePath: null, maxXAtPerch: 2400 };

  const clipPath = new Path2D();
  const edgePath = new Path2D();

  if (wipeType === "curtain") {
    const wx = lerp(-20, 2140, wu);
    clipPath.moveTo(0, 0);
    clipPath.lineTo(wx - 45, 0);
    clipPath.quadraticCurveTo(wx + 135, 510, wx - 110, 1080);
    clipPath.lineTo(0, 1080);
    clipPath.closePath();

    edgePath.moveTo(wx - 45, 0);
    edgePath.quadraticCurveTo(wx + 135, 510, wx - 110, 1080);
    return { active: wx > -35, full: false, clipPath, edgePath, maxXAtPerch: wx + 35 };
  }

  if (wipeType === "cone-smooth") {
    // Calm calligraphic bow-wave cone on y=360 with ONE single long, silky S-bend along each flank (zero fussy teeth!)
    const APEX_Y = 360.0;
    const NOSE_R = 72.0; // Broad, soft parabolic bow nose
    const halfAngleDeg = lerp(38.0, 66.0, smoothstep(0.16, 0.92, wu));
    const cotTheta = 1.0 / Math.tan(halfAngleDeg * (Math.PI / 180));
    const apexX = lerp(-36.0, 2490.0, wu);

    const N_SEG = 48;
    const pts = [];
    let maxEdgeX = -999;
    let perchXEst = -999;

    for (let i = 0; i <= N_SEG; i++) {
      const y = (i / N_SEG) * 1080.0;
      const dy = y - APEX_Y;
      const ady = Math.abs(dy);
      const coneLag = (Math.sqrt(NOSE_R * NOSE_R + ady * ady) - NOSE_R) * cotTheta;

      // Normalized distance along upper (360px) or lower (720px) flank -> ONE single long gentle swell!
      const uFlank = dy < 0 ? (-dy / 360.0) : (dy / 720.0);
      const swellAmp = dy < 0 ? 24.0 : 42.0;
      const swellEnv = smoothstep(0.06, 0.36, uFlank);
      const singleBend = swellEnv * swellAmp * Math.sin(uFlank * Math.PI * 1.22 - wu * 1.65 + (dy < 0 ? -0.25 : 0.20));

      const x = apexX - coneLag + singleBend;
      if (x > maxEdgeX) maxEdgeX = x;
      if (Math.abs(y - 690.0) < 28.0 && x > perchXEst) perchXEst = x;
      pts.push([x, y]);
    }

    if (maxEdgeX <= 0) {
      return { active: false, full: false, clipPath: null, edgePath: null, maxXAtPerch: perchXEst };
    }

    edgePath.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length - 1; i++) {
      edgePath.quadraticCurveTo(pts[i][0], pts[i][1], 0.5 * (pts[i][0] + pts[i + 1][0]), 0.5 * (pts[i][1] + pts[i + 1][1]));
    }
    edgePath.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);

    clipPath.moveTo(-10, 0);
    clipPath.lineTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length - 1; i++) {
      clipPath.quadraticCurveTo(pts[i][0], pts[i][1], 0.5 * (pts[i][0] + pts[i + 1][0]), 0.5 * (pts[i][1] + pts[i + 1][1]));
    }
    clipPath.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
    clipPath.lineTo(-10, 1080);
    clipPath.closePath();

    return { active: true, full: false, clipPath, edgePath, maxXAtPerch: perchXEst };
  }

  const isDynamic = wipeType === "cone-dynamic";
  const APEX_Y = 360.0; // Exact Upper-Third line!
  const NOSE_R = 28.0;  // Smooth rounded bow-wave nose radius so the tip isn't a harsh polygonal corner
  const halfAngleDeg = isDynamic ? lerp(34.0, 64.0, smoothstep(0.18, 0.92, wu)) : 48.0;
  const cotTheta = 1.0 / Math.tan(halfAngleDeg * (Math.PI / 180));
  const apexX = lerp(-36.0, isDynamic ? 2520.0 : 2650.0, wu);

  const N_SEG = 54;
  const pts = [];
  let maxEdgeX = -999;
  let perchXEst = -999;

  for (let i = 0; i <= N_SEG; i++) {
    const y = (i / N_SEG) * 1080.0;
    const dy = y - APEX_Y;
    const ady = Math.abs(dy);
    const coneLag = (Math.sqrt(NOSE_R * NOSE_R + ady * ady) - NOSE_R) * cotTheta;
    // Two-harmonic traveling slipstream waves propagating backward from the apex along both flanks
    const waveEnv = smoothstep(14.0, 135.0, ady);
    const asym = dy >= 0 ? 1.05 : -0.75;
    const wave = waveEnv * (
      19.0 * Math.sin(ady * 0.036 - nowSec * 7.6) +
      9.5  * Math.sin(ady * 0.083 - nowSec * 11.4 + asym)
    );
    const x = apexX - coneLag + wave;
    if (x > maxEdgeX) maxEdgeX = x;
    if (Math.abs(y - 690.0) < 25.0 && x > perchXEst) perchXEst = x;
    pts.push([x, y]);
  }

  if (maxEdgeX <= 0) {
    return { active: false, full: false, clipPath: null, edgePath: null, maxXAtPerch: perchXEst };
  }

  edgePath.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length - 1; i++) {
    const mx = 0.5 * (pts[i][0] + pts[i + 1][0]);
    const my = 0.5 * (pts[i][1] + pts[i + 1][1]);
    edgePath.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
  }
  edgePath.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);

  clipPath.moveTo(-10, 0);
  clipPath.lineTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length - 1; i++) {
    const mx = 0.5 * (pts[i][0] + pts[i + 1][0]);
    const my = 0.5 * (pts[i][1] + pts[i + 1][1]);
    clipPath.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
  }
  clipPath.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
  clipPath.lineTo(-10, 1080);
  clipPath.closePath();

  return { active: true, full: false, clipPath, edgePath, maxXAtPerch: perchXEst };
}

function drawBirdAndPerch(st, carrierSwayRad, wipeState, parDx = 0, parDy = 0) {
  const activeVeinOp = st.mitoIdx < 0 ? 0 : (st.veinShow * st.veinFadeOut);
  const useFinalJointOutlines = (st.mitoIdx === 4 && st.mitoU >= 0.999);
  const outlineReveal = st.outlineReveal ?? 1.0;
  const pareidoliaEye = st.pareidoliaEye ?? 0.0;
  const pareidoliaSpark = st.pareidoliaSpark ?? 0.0;
  // Compensate uniScale so illustrative contour/vein lines keep a constant screen-space weight
  // across flight depths and perched sizes (dirScaleX is intentionally not compensated so 180-deg turns foreshorten).
  const invScale = 1.0 / Math.max(0.35, st.uniScale);
  const screenVeinW = lerp(2.25, 1.95, smoothstep(0.300, 0.440, st.actT));
  const veinW = screenVeinW * invScale;
  const hasBird = (activeVeinOp > 0.004) || (st.colorFill > 0.001) || (pareidoliaEye > 0.003);

  const sx = st.dirScaleX * st.uniScale;
  const sy = st.uniScale;
  const bodyRad = st.bodyRot * (Math.PI / 180);
  const usePerchedRig = Boolean(PERCHED_BAKED_BONES && PERCHED_BAKED_BONES.body && (st.perchMorph || 0.0) >= 0.5);
  const screenPerchedVeinW = 1.85;
  const perchedVeinW = screenPerchedVeinW * invScale;
  const perchedVeinOp = activeVeinOp * 0.84;
  // Phase-lock Act-I bird to the swaying hero leaf cluster so wind continues during morphing with 0.0px seam drift!
  const birdSwayRad = carrierSwayRad * st.birdCarrierWeight;

  if (hasBird && !usePerchedRig) {
    const [lpx, lpy] = BUNDLE.pivots.legs_back;
    ctx.save();
    ctx.translate(parDx, parDy);
    if (Math.abs(birdSwayRad) > 0.0001) {
      ctx.translate(CARRIER_RX, CARRIER_RY);
      ctx.rotate(birdSwayRad);
      ctx.translate(-CARRIER_RX, -CARRIER_RY);
    }
    ctx.translate(st.bx, st.by);
    ctx.rotate(bodyRad);
    ctx.scale(sx, sy);
    ctx.translate(lpx, lpy);
    ctx.rotate(st.legsDeg * (Math.PI / 180));
    ctx.translate(-lpx, -lpy);
    blitBonePart(ctx, "legs_back", st.colorFill);
    if (useFinalJointOutlines) strokeProgressiveOutlinePart(ctx, "legs_back", veinW, activeVeinOp, outlineReveal);
    ctx.restore();
  }

  if (hasBird && usePerchedRig && BUNDLE.perched) {
    // Behind-branch pass: perched tail + rear hallux talons sit naturally behind the snowy perch bough!
    const [tpx, tpy] = BUNDLE.perched.pivots.tail;
    const [lpx, lpy] = BUNDLE.perched.pivots.legs_back;
    ctx.save();
    ctx.translate(parDx + st.bx, parDy + st.by);
    ctx.rotate(bodyRad);
    ctx.scale(sx, sy);
    ctx.save();
    ctx.translate(tpx, tpy);
    ctx.rotate(st.tailDeg * (Math.PI / 180));
    ctx.translate(-tpx, -tpy);
    blitBonePart(ctx, "tail", st.colorFill, PERCHED_BAKED_BONES);
    strokeFinalOutlinePart(ctx, "tail", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
    ctx.restore();
    if (Math.abs(st.legsDeg) > 0.01) {
      ctx.translate(lpx, lpy);
      ctx.rotate(st.legsDeg * (Math.PI / 180));
      ctx.translate(-lpx, -lpy);
    }
    blitBonePart(ctx, "legs_back", st.colorFill, PERCHED_BAKED_BONES);
    strokeFinalOutlinePart(ctx, "legs_back", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
    ctx.restore();
  }

  // Physical Day vs Night contrast for overhead neon grazing light on the 3rd-plane perch tree & perched bird:
  //   - Day: bright winter sky ambient light dominates, leaving only a faint warm trace & subtle 120% flash glint.
  //   - Night: the neon sign is the primary warm light source in dark twilight (~4.5x stronger grazing rim & flash!).
  const isDayLight = currentMode === "day";
  const neonSignSteadyRaw = 0.55 * st.neonHalo + 0.45 * st.neonCore;
  const neonSteadyRaw = st.colorFill * neonSignSteadyRaw;
  const neonSteadyEnv = neonSteadyRaw * (isDayLight ? 0.08 : 0.36);
  const neonFlashEnv  = st.colorFill * (
    isDayLight
      ? (st.neonBloom * 0.14)
      : (st.neonBloom * 0.64 + neonSteadyRaw * 0.04)
  );
  const treeSteadyEnv = neonSignSteadyRaw * (isDayLight ? 0.07 : 0.32);
  const treeFlashEnv  = isDayLight
    ? (st.neonBloom * 0.13)
    : (st.neonBloom * 0.56 + neonSignSteadyRaw * 0.04);

  // During winter approach & right-hand loop (actT in [0.70, 0.973)), the entire bird flies BEHIND the right tree
  // and its twigs; right at hover-settle (actT >= 0.973), front talons/body/head/wing step over the snowy perch
  // while the hanging tail & rear hallux talons remain cleanly behind the branch!
  const birdBehindTree = st.actT >= 0.70 && st.actT < 0.973;
  const drawRightPerchTree = () => {
    if (!wipeState.active || (!wipeState.full && wipeState.maxXAtPerch < 1195)) return;
    ctx.save();
    if (!wipeState.full && wipeState.clipPath) {
      ctx.clip(wipeState.clipPath);
    }
    ctx.translate(parDx, parDy);
    const treeSprite = RIGHT_PERCH_TREE_CANVAS[currentMode];
    if (Math.abs(RIGHT_TREE_ANCHOR.scaleX - 1) > 0.001 || Math.abs(RIGHT_TREE_ANCHOR.scaleY - 1) > 0.001) {
      ctx.translate(RIGHT_TREE_ANCHOR.x, RIGHT_TREE_ANCHOR.y);
      ctx.scale(RIGHT_TREE_ANCHOR.scaleX, RIGHT_TREE_ANCHOR.scaleY);
      ctx.translate(-RIGHT_TREE_ANCHOR.x, -RIGHT_TREE_ANCHOR.y);
    }
    ctx.drawImage(treeSprite, -RIGHT_TREE_PAD_X, -RIGHT_TREE_PAD_Y);
    if (treeSteadyEnv > 0.004 || treeFlashEnv > 0.004) {
      const tn = RIGHT_PERCH_TREE_NEON;
      if (treeSteadyEnv > 0.004) {
        ctx.save();
        ctx.globalAlpha *= clamp01(treeSteadyEnv);
        ctx.drawImage(tn.steady, tn.ox, tn.oy, tn.w, tn.h);
        ctx.restore();
      }
      if (treeFlashEnv > 0.004) {
        ctx.save();
        ctx.globalCompositeOperation = "lighter";
        ctx.globalAlpha *= clamp01(treeFlashEnv);
        ctx.drawImage(tn.flash, tn.ox, tn.oy, tn.w, tn.h);
        ctx.restore();
      }
    }
    ctx.restore();
  };

  if (!birdBehindTree) drawRightPerchTree();

  if (hasBird) {
    const hasNeonBirdRim = (neonSteadyEnv > 0.004 || neonFlashEnv > 0.004);
    const makeNeonRimBlitter = (g) => (pair, weight = 1.0) => {
      if (!hasNeonBirdRim || !pair || weight <= 0.005) return;
      const sA = clamp01(neonSteadyEnv * weight);
      const fA = clamp01(neonFlashEnv * weight);
      if (sA > 0.004) {
        g.save();
        g.globalAlpha *= sA;
        g.drawImage(pair.steady.canvas, pair.steady.ox, pair.steady.oy, pair.steady.wLog, pair.steady.hLog);
        g.restore();
      }
      if (fA > 0.004) {
        g.save();
        g.globalCompositeOperation = "lighter";
        g.globalAlpha *= fA;
        g.drawImage(pair.flash.canvas, pair.flash.ox, pair.flash.oy, pair.flash.wLog, pair.flash.hLog);
        g.restore();
      }
    };

    const renderFlightForegroundInLocal = (g) => {
      const blitNeonRimPair = makeNeonRimBlitter(g);
      const farAlpha = 1 - smoothstep(0.55, 0.96, st.wingFold);
      if (farAlpha > 0.003) {
        const [px, py] = BUNDLE.pivots.wing_right;
        const swing = st.wingRightFlapDeg * (1 - st.wingFold) + (-140) * st.wingFold;
        g.save();
        if (farAlpha < 0.999) g.globalAlpha *= farAlpha;
        g.translate(px - 70 * st.wingFold, py + 58 * st.wingFold);
        g.rotate((-84 + swing) * (Math.PI / 180));
        g.scale(lerp(1.0, 0.75, st.wingFold), lerp(1.0, 0.25, st.wingFold));
        g.rotate(84 * (Math.PI / 180));
        g.translate(-px, -py);
        blitBonePart(g, "wing_right", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "wing_right", veinW, activeVeinOp * 0.78, outlineReveal);
        g.restore();
      }

      {
        const [px, py] = BUNDLE.pivots.tail;
        g.save();
        g.translate(px, py);
        g.rotate(st.tailDeg * (Math.PI / 180));
        g.translate(-px, -py);
        blitBonePart(g, "tail", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "tail", veinW, activeVeinOp, outlineReveal);
        g.restore();
      }

      {
        const [px, py] = BUNDLE.pivots.legs;
        g.save();
        g.translate(px, py);
        g.rotate(st.legsDeg * (Math.PI / 180));
        g.translate(-px, -py);
        blitBonePart(g, "legs", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "legs", veinW, activeVeinOp, outlineReveal);
        g.restore();
      }

      blitBonePart(g, "body", st.colorFill);
      if (st.colorFill > 0.02) {
        const foldSh = BAKED_BONES.wing_shadow_folded;
        const fltSh = BAKED_BONES.wing_shadow_flight;
        const bodyAlpha = boneColorAlpha("body", st.colorFill);
        if (fltSh && st.wingFold < 0.98) {
          g.save();
          g.globalAlpha *= bodyAlpha * (1 - st.wingFold);
          g.drawImage(fltSh.canvas, fltSh.ox, fltSh.oy, fltSh.wLog, fltSh.hLog);
          g.restore();
        }
        if (foldSh && st.wingFold > 0.02) {
          g.save();
          g.globalAlpha *= bodyAlpha * st.wingFold;
          g.drawImage(foldSh.canvas, foldSh.ox, foldSh.oy, foldSh.wLog, foldSh.hLog);
          g.restore();
        }
      }
      if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "body", veinW, activeVeinOp, outlineReveal);
      blitNeonRimPair(BAKED_BONES.neon_withers, 0.92);

      {
        const [hx, hy] = BUNDLE.pivots.head;
        const vt = st.viewerTurn;
        const nodRatio = clamp01(st.headDeg / 14.0);
        const crownNodWeight = lerp(1.00, 1.08, nodRatio);
        const beakNodWeight  = lerp(1.00, 0.80, nodRatio);
        g.save();
        g.translate(hx, hy);
        g.rotate(st.headDeg * (Math.PI / 180));
        g.scale(1 - vt * 0.16, 1);
        g.translate(-hx, -hy);
        blitBonePart(g, "head_cranium", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "head_cranium", veinW, activeVeinOp, outlineReveal);
        g.save();
        g.translate(-8.5 * vt, 1.2 * vt);
        blitBonePart(g, "head_beak", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "head_beak", veinW, activeVeinOp, outlineReveal);
        blitNeonRimPair(BAKED_BONES.neon_beak, beakNodWeight);
        g.restore();
        g.save();
        g.translate(-2.5 * vt, 0.8 * vt);
        drawPareidoliaEye(g, pareidoliaEye, pareidoliaSpark);
        blitBonePart(g, "head_face", st.colorFill);
        if (useFinalJointOutlines) strokeProgressiveOutlinePart(g, "head_face", veinW, activeVeinOp, outlineReveal);
        g.restore();
        blitNeonRimPair(BAKED_BONES.neon_crown, crownNodWeight);
        g.restore();
      }

      {
        const [px, py] = BUNDLE.pivots.wing_left;
        const swing = st.wingLeftFlapDeg * (1 - st.wingFold) + (-68) * st.wingFold;
        g.save();
        // Fold toward the upper dorsal spine ridge during the landing flare right before handing off to bird07!
        g.translate(px - 10 * st.wingFold, py - 4 * st.wingFold);
        g.rotate((-143 + swing) * (Math.PI / 180));
        g.scale(lerp(1.0, 0.82, st.wingFold), lerp(1.0, 0.44, st.wingFold));
        g.rotate(143 * (Math.PI / 180));
        g.translate(-px, -py);
        blitBonePart(g, "wing_left", st.colorFill);
        if (useFinalJointOutlines) {
          const wVeinW = veinW * lerp(1.0, 1.22, st.wingFold);
          const wVeinOp = activeVeinOp * lerp(1.0, 0.72, st.wingFold);
          strokeProgressiveOutlinePart(g, "wing_left", wVeinW, wVeinOp, outlineReveal);
        }
        blitNeonRimPair(BAKED_BONES.neon_wing_shoulder, st.wingFold * 0.88);
        g.restore();
      }
    };

    const renderPerchedForegroundInLocal = (g) => {
      if (!BUNDLE.perched) return;
      const blitNeonRimPair = makeNeonRimBlitter(g);
      const pPiv = BUNDLE.perched.pivots;

      // 0) Far braking open wing behind perched torso during descent, tucking behind back before edge-on crossover
      if (st.perchedOpenWings) {
        const farAlpha = 1.0 - smoothstep(0.18, 0.78, st.wingFold);
        if (farAlpha > 0.004) {
          const [px6, py6] = BUNDLE.pivots.wing_right;
          const swing = st.wingRightFlapDeg * (1.0 - st.wingFold) + (-115.0) * st.wingFold;
          g.save();
          if (farAlpha < 0.999) g.globalAlpha *= farAlpha;
          g.translate(12.0 - 42.0 * st.wingFold, -66.0 + 34.0 * st.wingFold);
          g.scale(0.84, 0.84);
          g.rotate((-84.0 + swing) * (Math.PI / 180));
          g.scale(lerp(1.0, 0.72, st.wingFold), lerp(1.0, 0.24, st.wingFold));
          g.rotate(84.0 * (Math.PI / 180));
          g.translate(-px6, -py6);
          blitBonePart(g, "wing_right", st.colorFill);
          strokeFinalOutlinePart(g, "wing_right", veinW / 0.84, activeVeinOp * 0.78);
          g.restore();
        }
      }

      // 1) Tail is rendered in the behind-branch pass alongside legs_back so the snowy bough cleanly crosses in front!

      // 2) Front legs & toes reaching forward in air and gripping over the snowy branch on touchdown
      {
        const [lpx, lpy] = pPiv.legs;
        g.save();
        if (Math.abs(st.legsDeg) > 0.01) {
          g.translate(lpx, lpy);
          g.rotate(st.legsDeg * (Math.PI / 180));
          g.translate(-lpx, -lpy);
        }
        blitBonePart(g, "legs", st.colorFill, PERCHED_BAKED_BONES);
        strokeFinalOutlinePart(g, "legs", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
        g.restore();
      }

      // 3) Upright torso, convex breast, soft folded-wing cast shadow, & dorsal mantle neon rim
      blitBonePart(g, "body", st.colorFill, PERCHED_BAKED_BONES);
      const pFoldSh = PERCHED_BAKED_BONES.wing_shadow_folded;
      if (pFoldSh && st.colorFill > 0.02) {
        // Contact shadow materializes smoothly only as the outer dorsal wing lowers onto the flank (wingLiftDeg < 34 deg)
        const shWeight = 1.0 - smoothstep(2.0, 34.0, st.wingLiftDeg || 0.0);
        if (shWeight > 0.01) {
          g.save();
          g.globalAlpha *= boneColorAlpha("body", st.colorFill) * shWeight;
          g.drawImage(pFoldSh.canvas, pFoldSh.ox, pFoldSh.oy, pFoldSh.wLog, pFoldSh.hLog);
          g.restore();
        }
      }
      strokeFinalOutlinePart(g, "body", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
      const spineExpose = st.perchedOpenWings ? 1.0 : smoothstep(1.5, 10.0, st.wingLiftDeg || 0.0);
      if (spineExpose > 0.004 && perchedVeinOp > 0.004) {
        // Crisp snow-white spine contour along the exposed back until the dorsal wing settles onto the spine
        g.save();
        g.strokeStyle = "#f8fafc";
        g.lineWidth = perchedVeinW;
        g.lineCap = "round";
        g.globalAlpha *= perchedVeinOp * spineExpose;
        g.stroke(PERCHED_OPEN_SPINE_PATH);
        g.restore();
      }
      blitNeonRimPair(PERCHED_BAKED_BONES.neon_withers, 0.78);

      // 4) Proud upright head with 2.5D downward nods, viewer gaze turns, & crown/beak neon rims
      {
        const [hx, hy] = pPiv.head;
        const vt = st.viewerTurn;
        const nodRatio = clamp01(st.headDeg / 14.0);
        const crownNodWeight = lerp(1.00, 1.08, nodRatio);
        const beakNodWeight  = lerp(1.00, 0.80, nodRatio);
        g.save();
        g.translate(hx, hy);
        g.rotate(st.headDeg * (Math.PI / 180));
        g.scale(1 - vt * 0.14, 1);
        g.translate(-hx, -hy);
        blitBonePart(g, "head_cranium", st.colorFill, PERCHED_BAKED_BONES);
        strokeFinalOutlinePart(g, "head_cranium", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
        g.save();
        g.translate(-5.5 * vt, 0.85 * vt);
        blitBonePart(g, "head_beak", st.colorFill, PERCHED_BAKED_BONES);
        strokeFinalOutlinePart(g, "head_beak", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
        blitNeonRimPair(PERCHED_BAKED_BONES.neon_beak, beakNodWeight);
        g.restore();
        g.save();
        g.translate(-1.7 * vt, 0.5 * vt);
        blitBonePart(g, "head_face", st.colorFill, PERCHED_BAKED_BONES);
        strokeFinalOutlinePart(g, "head_face", perchedVeinW, perchedVeinOp, PERCHED_OUTLINE_PATHS);
        g.restore();
        blitNeonRimPair(PERCHED_BAKED_BONES.neon_crown, crownNodWeight);
        g.restore();
      }

      // 5) Wing on high dorsal shoulder — continuous 3D pronation fold from underside to outer dorsal side:
      //    - Before edge-on (u < 0.72): open underside wing descends toward the back while foreshortening into an
      //      edge-on ribbon (+35.7 deg above the spine, length 264.1, thickness 24.4 units) — never overshooting onto belly!
      //    - After edge-on (u >= 0.72): outer dorsal wing emerges from that exact same edge-on ribbon (+35.7 deg, length 264.1,
      //      thickness 24.4 units) and widens smoothly while laying down onto the bird's spine (wingLiftDeg -> 0 deg)!
      const liftDeg = st.wingLiftDeg || 0.0;
      if (st.perchedOpenWings) {
        const [px, py] = pPiv.wing_left;
        const [px6, py6] = BUNDLE.pivots.wing_left;
        const wf = st.wingFold;
        const alongScale = lerp(0.86, 0.700, wf);
        const underPerpScale = lerp(0.86, 0.082, wf);
        g.save();
        g.translate(px + 8.5 * (1.0 - wf), py + 14.0 * (1.0 - wf));
        g.rotate((134.7 + liftDeg) * (Math.PI / 180));
        g.translate(-22.5 * wf, 5.5 * wf);
        g.scale(alongScale, underPerpScale);
        g.rotate(143.1 * (Math.PI / 180));
        g.translate(-px6, -py6);
        blitBonePart(g, "wing_left", st.colorFill);
        const wVeinW = (veinW / 0.86) * lerp(1.0, 1.45, wf);
        const wVeinOp = activeVeinOp * lerp(1.0, 0.54, wf);
        strokeFinalOutlinePart(g, "wing_left", wVeinW, wVeinOp);
        g.restore();
      } else {
        const [px, py] = pPiv.wing_left;
        const dUnfold = st.dorsalUnfold ?? 1.0;
        const dorsalPerpScale = lerp(0.25, 1.00, dUnfold);
        g.save();
        if (Math.abs(liftDeg) > 0.01 || dorsalPerpScale < 0.999) {
          g.translate(px, py);
          g.rotate((134.7 + liftDeg) * (Math.PI / 180));
          if (dorsalPerpScale < 0.999) {
            g.scale(1.0, dorsalPerpScale);
          }
          g.rotate(-134.7 * (Math.PI / 180));
          g.translate(-px, -py);
        }
        blitBonePart(g, "wing_left", st.colorFill, PERCHED_BAKED_BONES);
        const dVeinW = perchedVeinW * lerp(1.42, 1.0, dUnfold);
        const dVeinOp = perchedVeinOp * lerp(0.60, 1.0, dUnfold);
        strokeFinalOutlinePart(g, "wing_left", dVeinW, dVeinOp, PERCHED_OUTLINE_PATHS);
        g.restore();
      }
    };

    if (!usePerchedRig) {
      ctx.save();
      ctx.translate(parDx, parDy);
      if (Math.abs(birdSwayRad) > 0.0001) {
        ctx.translate(CARRIER_RX, CARRIER_RY);
        ctx.rotate(birdSwayRad);
        ctx.translate(-CARRIER_RX, -CARRIER_RY);
      }
      ctx.translate(st.bx, st.by);
      ctx.rotate(bodyRad);
      ctx.scale(sx, sy);
      renderFlightForegroundInLocal(ctx);
      ctx.restore();
    } else {
      ctx.save();
      ctx.translate(parDx + st.bx, parDy + st.by);
      ctx.rotate(bodyRad);
      ctx.scale(sx, sy);
      renderPerchedForegroundInLocal(ctx);
      ctx.restore();
      if (!birdBehindTree) {
        // Occlude the hanging folded wingtip behind the snowy perch bough (to the right of both front feet!)
        ctx.save();
        const wingClipX = parDx + st.bx + 75.0 * st.uniScale;
        ctx.beginPath();
        ctx.rect(wingClipX, -200, 2400 - wingClipX, 1480);
        ctx.clip();
        drawRightPerchTree();
        ctx.restore();
      }
    }
  }
  if (birdBehindTree) drawRightPerchTree();
}

// ============================================================================
// PHYSICAL OPTICAL MATERIAL ENGINE FOR GEOMETRIC WINTER BACKDROPS
//   Active ONLY on user's geometric second backdrops ("perspective-3rows", "backdrop2"):
//     1) "frost-ice"    — Thick frosted glass / cast ice (lens refraction offset, beveled ice rims, sliding sheen, neon edge catch)
//     2) "smoke-mirror" — Smoked half-mirror theatre panels + polished mirror stage floor + live neon/bird panel reflections
//     3) "thin-glass"   — Thin transparent float glass (94% pure air transmission, razor 1.2px diamond edges, narrow gliding glint)
//     4) "flat"         — Plain matte semi-transparency for A/B comparison
// ============================================================================
function blitPrebakedSheenLow(gLow, sheenCenterX, sheenCenterY, halfWidth, peakAlpha, doubleStreak) {
  const spr = doubleStreak ? SHEEN_DOUBLE_LOW : SHEEN_SINGLE_LOW;
  const scaleW = (halfWidth / 560.0);
  const dstW = 960.0 * scaleW * 1.45;
  const dstH = 540.0 * 1.45;
  const cxLow = sheenCenterX * 0.5;
  const cyLow = sheenCenterY * 0.5;
  gLow.save();
  gLow.globalAlpha = peakAlpha;
  gLow.drawImage(spr, cxLow - dstW * 0.5, cyLow - dstH * 0.5, dstW, dstH);
  gLow.restore();
}

function renderPerspective3RowsOptical(st, pX, pY, neonDx, neonDy) {
  const isDay = currentMode === "day";
  const mat = currentMaterial;
  const gStageL = get2d(OPTIC_STAGE_LOW);
  const gWorkL  = get2d(OPTIC_WORK_LOW);

  // Per-row monotonic depth parallax (farther layers shift less than nearer layers!)
  const dx3 = pX * 6.0,  dy3 = pY * 2.5;
  const dx2 = pX * 12.0, dy2 = pY * 5.0;
  const dx1 = pX * 20.0, dy1 = pY * 8.0;

  // 1) Accumulate base sky + all 3 refracted/glinted rows + mirror floor on 960x540 OPTIC_STAGE_LOW,
  //    then upscale to 1920x1080 ctx ONCE and overlay integer-aligned 1920x1080 razor bevel rims!
  const baseSky = (mat === "smoke-mirror") ? PERSP_MIRROR_SKY[currentMode] : PERSP_BASE_SKY[currentMode];
  gStageL.drawImage(baseSky, 0, 0, 960, 540);

  function compositeOpticalRow(rowObj, dx, dy, opts) {
    const mxLow = Math.round((-OPTIC_PAD_X + dx) * 0.5);
    const myLow = Math.round((-OPTIC_PAD_Y + dy) * 0.5);

    gWorkL.save();
    gWorkL.globalCompositeOperation = "source-over";
    gWorkL.clearRect(0, 0, 960, 540);

    // 1) Optical Refraction on 960x540 stage buffer
    if (opts.refractPx > 0.05) {
      const rxL = Math.round((opts.refractPx + pX * opts.refractPar) * 0.5);
      const ryL = Math.round((opts.refractPx * 0.48 + pY * opts.refractPar * 0.5) * 0.5);
      gWorkL.drawImage(OPTIC_STAGE_LOW, rxL, ryL);
      if (opts.mediumFill) {
        gWorkL.fillStyle = opts.mediumFill;
        gWorkL.fillRect(0, 0, 960, 540);
      }
    } else if (opts.flatFill) {
      gWorkL.fillStyle = opts.flatFill;
      gWorkL.fillRect(0, 0, 960, 540);
    }

    // 2) Live Mirror Reflection of Neon Sign & Bird caught inside smoked-mirror panels!
    if (opts.reflectScene) {
      if (st.neonHalo > 0.01 || st.neonCore > 0.01) {
        gWorkL.save();
        gWorkL.globalAlpha = 0.45 * Math.max(st.neonHalo, st.neonCore * 0.7);
        gWorkL.drawImage(
          NEON_HALO_CANVAS,
          Math.round((neonDx + 14 - pX * 12) * 0.5),
          Math.round((NEON_BLIT_Y + neonDy + 10 - pY * 6) * 0.5),
          960, 210
        );
        gWorkL.restore();
      } else {
        gWorkL.save();
        gWorkL.globalAlpha = isDay ? 0.16 : 0.22;
        gWorkL.drawImage(
          NEON_UNLIT_CANVAS,
          Math.round((neonDx + 12 - pX * 10) * 0.5),
          Math.round((NEON_BLIT_Y + neonDy + 8) * 0.5),
          960, 210
        );
        gWorkL.restore();
      }
      const reflBodySp = (st.perchMorph >= 0.5 && PERCHED_BAKED_BONES.body) ? PERCHED_BAKED_BONES.body : BAKED_BONES.body;
      if (st.colorFill > 0.2 && reflBodySp) {
        const bSp = reflBodySp;
        gWorkL.save();
        gWorkL.globalAlpha = isDay ? 0.16 : 0.22;
        gWorkL.translate((st.bx + pX * 18 - 18) * 0.5, (st.by + pY * 8 + 12) * 0.5);
        gWorkL.scale(st.dirScaleX * st.uniScale * 0.47, st.uniScale * 0.47);
        gWorkL.drawImage(bSp.canvas, bSp.ox, bSp.oy, bSp.wLog, bSp.hLog);
        gWorkL.restore();
      }
    }

    // 3) Sliding Counter-Parallax Specular Sheen
    if (opts.sheenAlpha > 0.002) {
      blitPrebakedSheenLow(gWorkL, opts.sheenX, opts.sheenY, opts.sheenW, opts.sheenAlpha, opts.doubleStreak);
    }

    // 4) Clip strictly to this row's geometric silhouette!
    gWorkL.globalCompositeOperation = "destination-in";
    gWorkL.drawImage(rowObj.maskLow, mxLow, myLow);
    gWorkL.restore();

    gStageL.save();
    gStageL.globalAlpha = opts.layerAlpha;
    gStageL.drawImage(OPTIC_WORK_LOW, 0, 0);
    if (opts.bakeRimIntoLow && opts.rimCanvas && opts.rimAlpha > 0.005) {
      gStageL.globalAlpha = opts.rimAlpha;
      gStageL.drawImage(opts.rimCanvas, mxLow, myLow, OPTIC_LOW_W, OPTIC_LOW_H);
    }
    gStageL.restore();
  }

  function blitFullResRim(rowObj, dx, dy, rimCanvas, litComboCanvas, warmRimCanvas, rimAlpha, neonRimCatch) {
    const mxFull = Math.round(-OPTIC_PAD_X + dx);
    const myFull = Math.round(-OPTIC_PAD_Y + dy);
    if (st.neonHalo >= 0.999 && litComboCanvas) {
      // Single integer-aligned 1:1 blit when neon is steady-lit!
      ctx.save();
      ctx.globalAlpha = clamp01(rimAlpha / 0.84);
      ctx.drawImage(litComboCanvas, mxFull, myFull);
      ctx.restore();
      return;
    }
    ctx.save();
    ctx.globalAlpha = rimAlpha;
    ctx.drawImage(rimCanvas, mxFull, myFull);
    if (warmRimCanvas && neonRimCatch > 0.005 && (st.neonHalo > 0.01 || st.neonCore > 0.01)) {
      ctx.globalAlpha = neonRimCatch * Math.max(st.neonHalo, st.neonCore * 0.65);
      ctx.drawImage(warmRimCanvas, mxFull, myFull);
    }
    ctx.restore();
  }

  if (mat === "flat") {
    compositeOpticalRow(PERSP_ROW_OPTICS.row3, dx3, dy3, {
      refractPx: 0, flatFill: isDay ? "#6791b8" : "#3a7391", layerAlpha: isDay ? 0.20 : 0.18, sheenAlpha: 0
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row2, dx2, dy2, {
      refractPx: 0, flatFill: isDay ? "#4d7ba6" : "#2f6a7d", layerAlpha: isDay ? 0.24 : 0.24, sheenAlpha: 0
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row1, dx1, dy1, {
      refractPx: 0, flatFill: isDay ? "#3a6994" : "#255e6a", layerAlpha: isDay ? 0.24 : 0.27, sheenAlpha: 0
    });
    ctx.drawImage(OPTIC_STAGE_LOW, 0, 0, 1920, 1080);
  } else if (mat === "frost-ice") {
    const r3Rim = isDay ? PERSP_ROW_OPTICS.row3.iceRimDay : PERSP_ROW_OPTICS.row3.iceRimNight;
    const r2Rim = isDay ? PERSP_ROW_OPTICS.row2.iceRimDay : PERSP_ROW_OPTICS.row2.iceRimNight;
    const r1Rim = isDay ? PERSP_ROW_OPTICS.row1.iceRimDay : PERSP_ROW_OPTICS.row1.iceRimNight;
    const r2Lit = isDay ? PERSP_ROW_OPTICS.row2.litIceRimDay : PERSP_ROW_OPTICS.row2.litIceRimNight;
    const r1Lit = isDay ? PERSP_ROW_OPTICS.row1.litIceRimDay : PERSP_ROW_OPTICS.row1.litIceRimNight;

    compositeOpticalRow(PERSP_ROW_OPTICS.row3, dx3, dy3, {
      bakeRimIntoLow: true,
      refractPx: 0,
      flatFill: isDay ? "#6c97bf" : "#38728f",
      layerAlpha: isDay ? 0.20 : 0.19,
      sheenX: 960 - pX * 360, sheenY: 540 + pY * 90, sheenW: 480, sheenAlpha: isDay ? 0.16 : 0.14,
      rimCanvas: r3Rim, rimAlpha: isDay ? 0.36 : 0.32
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row2, dx2, dy2, {
      bakeRimIntoLow: true,
      refractPx: 5.5, refractPar: 3.0,
      mediumFill: isDay ? "rgba(88, 138, 186, 0.30)" : "rgba(42, 102, 126, 0.34)",
      layerAlpha: 0.90,
      sheenX: 960 - pX * 580, sheenY: 520 + pY * 140, sheenW: 520, sheenAlpha: isDay ? 0.24 : 0.20,
      rimCanvas: r2Rim, rimAlpha: isDay ? 0.42 : 0.38
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row1, dx1, dy1, {
      refractPx: 10.5, refractPar: 5.5,
      mediumFill: isDay ? "rgba(74, 126, 178, 0.24)" : "rgba(38, 96, 118, 0.30)",
      layerAlpha: 0.94,
      sheenX: 960 - pX * 820, sheenY: 480 + pY * 190, sheenW: 560, sheenAlpha: isDay ? 0.32 : 0.25
    });

    // Single upscale blit of all 3 refracted layers + razor full-res 1:1 integer rims!
    ctx.drawImage(OPTIC_STAGE_LOW, 0, 0, 1920, 1080);
    blitFullResRim(PERSP_ROW_OPTICS.row2, dx2, dy2, r2Rim, r2Lit, PERSP_ROW_OPTICS.row2.warmIceRim, isDay ? 0.56 : 0.50, 0.48);
    blitFullResRim(PERSP_ROW_OPTICS.row1, dx1, dy1, r1Rim, r1Lit, PERSP_ROW_OPTICS.row1.warmIceRim, isDay ? 0.84 : 0.76, 0.88);
  } else if (mat === "smoke-mirror") {
    const r3Rim = isDay ? PERSP_ROW_OPTICS.row3.iceRimDay : PERSP_ROW_OPTICS.row3.iceRimNight;
    const r2Rim = isDay ? PERSP_ROW_OPTICS.row2.iceRimDay : PERSP_ROW_OPTICS.row2.iceRimNight;
    const r1Rim = isDay ? PERSP_ROW_OPTICS.row1.iceRimDay : PERSP_ROW_OPTICS.row1.iceRimNight;
    const r2Lit = isDay ? PERSP_ROW_OPTICS.row2.litIceRimDay : PERSP_ROW_OPTICS.row2.litIceRimNight;
    const r1Lit = isDay ? PERSP_ROW_OPTICS.row1.litIceRimDay : PERSP_ROW_OPTICS.row1.litIceRimNight;

    compositeOpticalRow(PERSP_ROW_OPTICS.row3, dx3, dy3, {
      bakeRimIntoLow: true,
      refractPx: 0,
      flatFill: isDay ? "#2d4f73" : "#102844",
      layerAlpha: isDay ? 0.20 : 0.34,
      sheenX: 960 - pX * 420, sheenY: 540 + pY * 100, sheenW: 360, sheenAlpha: 0.22, doubleStreak: true,
      rimCanvas: r3Rim, rimAlpha: 0.34
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row2, dx2, dy2, {
      bakeRimIntoLow: true,
      refractPx: 3.0, refractPar: 2.0,
      mediumFill: isDay ? "rgba(28, 54, 82, 0.34)" : "rgba(11, 29, 50, 0.50)",
      layerAlpha: 0.92,
      sheenX: 960 - pX * 660, sheenY: 510 + pY * 160, sheenW: 400, sheenAlpha: isDay ? 0.34 : 0.30, doubleStreak: true,
      reflectScene: true,
      rimCanvas: r2Rim, rimAlpha: 0.38
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row1, dx1, dy1, {
      bakeRimIntoLow: true,
      refractPx: 4.5, refractPar: 3.0,
      mediumFill: isDay ? "rgba(22, 46, 74, 0.32)" : "rgba(8, 22, 40, 0.54)",
      layerAlpha: 0.94,
      sheenX: 960 - pX * 920, sheenY: 470 + pY * 220, sheenW: 440, sheenAlpha: isDay ? 0.44 : 0.38, doubleStreak: true,
      reflectScene: true,
      rimCanvas: r1Rim, rimAlpha: 0.40
    });

    // Composite Mirror Stage Floor directly into OPTIC_STAGE_LOW before the single upscale!
    const yHLow = PERSP_Y_HORIZON * 0.5;
    gWorkL.save();
    gWorkL.globalCompositeOperation = "source-over";
    gWorkL.clearRect(0, 0, 960, 540);
    gWorkL.save();
    gWorkL.translate(0, yHLow);
    gWorkL.scale(1.0, -0.46);
    gWorkL.drawImage(OPTIC_STAGE_LOW, 0, -yHLow);
    if (st.neonHalo > 0.01 || st.neonCore > 0.01) {
      gWorkL.globalAlpha = 0.65 * Math.max(st.neonHalo, st.neonCore * 0.6);
      gWorkL.drawImage(NEON_HALO_CANVAS, neonDx * 0.5, (NEON_BLIT_Y + neonDy - PERSP_Y_HORIZON) * 0.5, 960, 210);
    }
    gWorkL.restore();
    gWorkL.globalCompositeOperation = "destination-in";
    const mFade = gWorkL.createLinearGradient(0, yHLow, 0, 495);
    mFade.addColorStop(0.00, isDay ? "rgba(0,0,0,0.34)" : "rgba(0,0,0,0.44)");
    mFade.addColorStop(0.55, isDay ? "rgba(0,0,0,0.14)" : "rgba(0,0,0,0.18)");
    mFade.addColorStop(1.00, "rgba(0,0,0,0.0)");
    gWorkL.fillStyle = mFade;
    gWorkL.fillRect(0, yHLow, 960, 160);
    gWorkL.restore();
    gStageL.drawImage(OPTIC_WORK_LOW, 0, 0);

    // Single upscale blit + razor 1:1 rims + crisp Fresnel mirror-ice horizon streaks!
    ctx.drawImage(OPTIC_STAGE_LOW, 0, 0, 1920, 1080);
    blitFullResRim(PERSP_ROW_OPTICS.row2, dx2, dy2, r2Rim, r2Lit, PERSP_ROW_OPTICS.row2.warmIceRim, 0.52, 0.58);
    blitFullResRim(PERSP_ROW_OPTICS.row1, dx1, dy1, r1Rim, r1Lit, PERSP_ROW_OPTICS.row1.warmIceRim, 0.72, 0.95);

    ctx.save();
    ctx.fillStyle = isDay ? "rgba(255, 255, 255, 0.55)" : "rgba(168, 214, 255, 0.16)";
    ctx.fillRect(0, PERSP_Y_HORIZON, 1920, 1.5);
    ctx.fillRect(140 - pX * 14, PERSP_Y_HORIZON + 24, 1640, 1.2);
    ctx.fillRect(280 - pX * 22, PERSP_Y_HORIZON + 58, 1360, 1.5);
    ctx.restore();
  } else if (mat === "thin-glass") {
    const r3Rim = isDay ? PERSP_ROW_OPTICS.row3.thinRimDay : PERSP_ROW_OPTICS.row3.thinRimNight;
    const r2Rim = isDay ? PERSP_ROW_OPTICS.row2.thinRimDay : PERSP_ROW_OPTICS.row2.thinRimNight;
    const r1Rim = isDay ? PERSP_ROW_OPTICS.row1.thinRimDay : PERSP_ROW_OPTICS.row1.thinRimNight;
    const r2Lit = isDay ? PERSP_ROW_OPTICS.row2.litThinRimDay : PERSP_ROW_OPTICS.row2.litThinRimNight;
    const r1Lit = isDay ? PERSP_ROW_OPTICS.row1.litThinRimDay : PERSP_ROW_OPTICS.row1.litThinRimNight;

    compositeOpticalRow(PERSP_ROW_OPTICS.row3, dx3, dy3, {
      bakeRimIntoLow: true,
      refractPx: 0,
      flatFill: isDay ? "#8ab4dc" : "#4a8eb0",
      layerAlpha: isDay ? 0.08 : 0.08,
      sheenX: 960 - pX * 440, sheenY: 540 + pY * 90, sheenW: 190, sheenAlpha: 0.22,
      rimCanvas: r3Rim, rimAlpha: isDay ? 0.44 : 0.38
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row2, dx2, dy2, {
      bakeRimIntoLow: true,
      refractPx: 2.2, refractPar: 1.4,
      mediumFill: isDay ? "rgba(180, 220, 255, 0.07)" : "rgba(85, 165, 210, 0.08)",
      layerAlpha: 0.96,
      sheenX: 960 - pX * 680, sheenY: 510 + pY * 150, sheenW: 210, sheenAlpha: isDay ? 0.32 : 0.24,
      rimCanvas: r2Rim, rimAlpha: 0.30
    });
    compositeOpticalRow(PERSP_ROW_OPTICS.row1, dx1, dy1, {
      refractPx: 3.4, refractPar: 2.2,
      mediumFill: isDay ? "rgba(195, 230, 255, 0.06)" : "rgba(95, 180, 225, 0.07)",
      layerAlpha: 0.98,
      sheenX: 960 - pX * 920, sheenY: 470 + pY * 210, sheenW: 230, sheenAlpha: isDay ? 0.38 : 0.28
    });

    ctx.drawImage(OPTIC_STAGE_LOW, 0, 0, 1920, 1080);
    blitFullResRim(PERSP_ROW_OPTICS.row2, dx2, dy2, r2Rim, r2Lit, PERSP_ROW_OPTICS.row2.warmThinRim, isDay ? 0.66 : 0.56, 0.58);
    blitFullResRim(PERSP_ROW_OPTICS.row1, dx1, dy1, r1Rim, r1Lit, PERSP_ROW_OPTICS.row1.warmThinRim, isDay ? 0.90 : 0.80, 0.92);
  }
}

// Fast SIMD surface sheen overlay for user's single-image geometric backdrop ("backdrop2")
function applyRasterGeometricMaterialOverlay(st, pX, pY, neonDx, neonDy) {
  if (!USER_GEOM_BGS.includes(currentWinterBg) || currentWinterBg === "perspective-3rows") return;
  if (currentMaterial === "flat") return;
  const isDay = currentMode === "day";
  ctx.save();
  if (currentMaterial === "frost-ice") {
    ctx.globalAlpha = isDay ? 0.22 : 0.16;
    ctx.drawImage(SHEEN_SINGLE_LOW, (960 - pX * 760) - 960, (500 + pY * 180) - 540, 1920, 1080);
  } else if (currentMaterial === "smoke-mirror") {
    ctx.globalAlpha = isDay ? 0.30 : 0.24;
    ctx.drawImage(SHEEN_DOUBLE_LOW, (960 - pX * 880) - 820, (490 + pY * 210) - 540, 1640, 1080);
    if (st.neonHalo > 0.01) {
      ctx.globalAlpha = 0.26 * st.neonHalo;
      ctx.drawImage(NEON_HALO_CANVAS, neonDx + 14 - pX * 10, NEON_BLIT_Y + neonDy + 10);
    }
  } else if (currentMaterial === "thin-glass") {
    ctx.globalAlpha = isDay ? 0.26 : 0.18;
    ctx.drawImage(SHEEN_SINGLE_LOW, (960 - pX * 860) - 460, (490 + pY * 200) - 540, 920, 1080);
  }
  ctx.restore();
}

function renderScene(t, nowSec) {
  const tRender0 = performance.now();
  // Apply HiDPI / 1K..5K & 8K->4K transform so all downstream calls operate in logical 1920x1080 space!
  ctx.setTransform(renderScale, 0, 0, renderScale, 0, 0);
  ctx.imageSmoothingEnabled = true;
  ctx.imageSmoothingQuality = renderScale > 1.05 ? "low" : "medium";

  const st = computeSceneState(t, nowSec);

  const ms = Math.round(t * DURATION_SEC * 1000);
  const frameNum = Math.round(t * TOTAL_FRAMES);
  const fStr = String(frameNum).padStart(4, "0");
  const msStr = String(ms).padStart(5, "0");
  const tStr = t.toFixed(3);

  // Update Stories progress hairline (width % inside fixed bar -> zero layout shift!)
  const pctStr = (t * 100).toFixed(2) + "%";
  if (prevPctStr !== pctStr) {
    progressFill.style.width = pctStr;
    prevPctStr = pctStr;
  }
  const endedNow = t >= 0.998;
  if (endedNow !== prevEnded) {
    cardFrame.classList.toggle("ended", endedNow);
    prevEnded = endedNow;
  }

  // Only update drawer DOM text when drawer is actually open!
  if (drawerOpen) {
    const tc = `#${fStr} · ${msStr} ${getUiDict().msUnit} · t=${tStr}`;
    if (elStTimecode.textContent !== tc) elStTimecode.textContent = tc;
    if (elStPhase.textContent !== st.phaseName) elStPhase.textContent = st.phaseName;
    if (elStStage.textContent !== st.stageLabel) elStStage.textContent = st.stageLabel;
  }

  const actT = st.actT;
  const carrierSwayRad = computeCarrierSwayRad(nowSec, st);
  const snowOp = smoothstep(0.78, 0.91, actT);
  const birdOnThirdPlane = actT >= 0.70;
  const wipeState = buildWinterWipeState(st.wipeU, nowSec, currentWipeType);

  // Monotonic depth parallax displacements (farther plane -> smaller shift; snowdrift & UI = 0px!)
  const pX = parallaxX;
  const pY = parallaxY;
  const bgRasterDx   = pX * 8.0,  bgRasterDy   = pY * 3.5;
  const act1Row1Dx   = pX * 20.0, act1Row1Dy   = pY * 8.0; // Matches Row 1 of perspective-3rows 1:1!
  const neonDx       = pX * 15.5, neonDy       = pY * 6.5;
  const snowMidDx    = pX * 18.0, snowMidDy    = pY * 7.5;
  const perchPlaneDx = pX * 26.0, perchPlaneDy = pY * 10.0;
  const bushBackDx   = pX * 30.0, bushBackDy   = pY * 11.5;
  const bushMidDx    = pX * 35.5, bushMidDy    = pY * 13.5;
  const bushFrontDx  = pX * 42.0, bushFrontDy  = pY * 15.5;
  const snowFgDx     = pX * 54.0, snowFgDy     = pY * 20.0;

  // 1) PLANE 5: NIGHT FOREST BACKDROP (Act I — overscanned [V3 | V0 | V1] locked to Row 1 parallax!)
  if (!wipeState.full) {
    ctx.drawImage(NIGHT_BG_OVERSCAN, -OPTIC_PAD_X + act1Row1Dx, -OPTIC_PAD_Y + act1Row1Dy);
  }

  // 2) PLANES 5 & 4: WINTER BACKDROP (WITH PHYSICAL GLASS/MIRROR OPTICS ON USER'S GEOMETRIC BACKDROPS) + NEON SIGN + MID SNOWFLAKES
  if (wipeState.active) {
    const wBg = WINTER_BG_CACHE[currentWinterBg][currentMode];
    const drawWinterContent = () => {
      if (currentWinterBg === "perspective-3rows") {
        renderPerspective3RowsOptical(st, pX, pY, neonDx, neonDy);
      } else {
        // Draw single-image backdrop with subtle overscan so 8px far-plane parallax never reveals an edge!
        ctx.drawImage(wBg, -12 + bgRasterDx, -8 + bgRasterDy, 1944, 1096);
        applyRasterGeometricMaterialOverlay(st, pX, pY, neonDx, neonDy);
      }

      if (st.neonCore >= 0.999 && st.neonHalo >= 0.999 && st.neonBloom <= 0.002) {
        blitCroppedNeonCanvas(NEON_SIGN_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
      } else if (st.neonCore <= 0.003 && st.neonHalo <= 0.003 && st.neonBloom <= 0.003) {
        // Unlit frosted glass sign already mounted in the winter sky!
        blitCroppedNeonCanvas(NEON_UNLIT_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
      } else {
        const unlitAlpha = clamp01(1.0 - st.neonCore * 0.92);
        if (unlitAlpha > 0.01) {
          ctx.save();
          ctx.globalAlpha = unlitAlpha;
          blitCroppedNeonCanvas(NEON_UNLIT_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
          ctx.restore();
        }
        if (st.neonHalo > 0.003) {
          ctx.save();
          ctx.globalAlpha = clamp01(st.neonHalo);
          blitCroppedNeonCanvas(NEON_HALO_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
          ctx.restore();
        }
        if (st.neonCore > 0.003) {
          ctx.save();
          ctx.globalAlpha = clamp01(st.neonCore);
          blitCroppedNeonCanvas(NEON_CORE_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
          ctx.restore();
        }
        if (st.neonBloom > 0.003) {
          // 120% stroboscopic overexposure bloom & warm diffused halation emanation!
          ctx.save();
          if (currentMode === "day") {
            ctx.globalAlpha = clamp01(st.neonBloom * 0.82);
            blitCroppedNeonCanvas(NEON_BLOOM_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
            ctx.globalCompositeOperation = "lighter";
            ctx.globalAlpha = clamp01(st.neonBloom * 0.26);
            blitCroppedNeonCanvas(NEON_BLOOM_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
          } else {
            ctx.globalCompositeOperation = "lighter";
            ctx.globalAlpha = clamp01(st.neonBloom * 0.98);
            blitCroppedNeonCanvas(NEON_BLOOM_CANVAS, neonDx, NEON_BLIT_Y + neonDy);
          }
          ctx.restore();
        }
      }
      const unclampedActT = (t * DURATION_SEC) / ACT_DURATION_SEC;
      drawNeonLetterSnowCaps(unclampedActT, neonDx, neonDy);
      drawSnowLayer(SNOW_MID_LIST, nowSec, snowOp * 0.92, snowMidDx, snowMidDy);
    };

    if (!wipeState.full && wipeState.clipPath) {
      ctx.save();
      ctx.clip(wipeState.clipPath);
      drawWinterContent();
      ctx.restore();

      // Delicate snowy frost rim along the moving transition boundary
      if (wipeState.edgePath) {
        ctx.save();
        ctx.strokeStyle = "rgba(248, 250, 252, 0.38)";
        ctx.lineWidth = 2.6;
        ctx.lineCap = "round";
        ctx.stroke(wipeState.edgePath);
        ctx.restore();
      }
    } else {
      drawWinterContent();
    }
  }

  // 3) PLANE 3 (ACT II, t >= 0.70): MIDGROUND BIRD + RIGHT-EDGE PERCH TREE BEHIND FOREGROUND PLANTS!
  //    Shared (perchPlaneDx, perchPlaneDy) keeps bird's talons 0.0px locked onto the tree's perch bough!
  if (birdOnThirdPlane) {
    drawBirdAndPerch(st, carrierSwayRad, wipeState, perchPlaneDx, perchPlaneDy);
  }

  // 4) PLANE 2: 10 AUTHENTIC GIMP BUSHES (3 SUB-PLANES OF FOREGROUND PARALLAX!) + 6 NATURAL HERO LEAVES + STATIONARY SNOW CAP
  const sinkY = st.winterSinkY + st.leafRecoilY * 0.35;
  const heroPoses = {};
  for (const h of HERO_ITEMS) heroPoses[h.id] = computeHeroPose(h, actT, nowSec, st, sinkY);

  ctx.save();
  ctx.translate(bushBackDx, bushBackDy);
  for (let i = 0; i < 3; i++) drawBushItem(BUSH_ITEMS[i], actT, nowSec, st, sinkY);
  ctx.restore();

  // Mid fern cradle + ALL 6 hero leaves + Act-I bird share (bushMidDx, bushMidDy) so leaf->bird06 lock stays 0.0px exact!
  ctx.save();
  ctx.translate(bushMidDx, bushMidDy);
  drawHeroItem(HERO_ITEMS[0], heroPoses[HERO_ITEMS[0].id], carrierSwayRad, sinkY, st.plantSnowOpacity, "both");
  for (const i of [3, 4, 5, 6]) drawBushItem(BUSH_ITEMS[i], actT, nowSec, st, sinkY);
  // Draw rooted botanical stems behind all mid-tier hero leaf blades so no stem slices across front leaves
  for (let i = 1; i < HERO_ITEMS.length; i++) drawHeroItem(HERO_ITEMS[i], heroPoses[HERO_ITEMS[i].id], carrierSwayRad, sinkY, st.plantSnowOpacity, "stem");
  for (let i = 1; i < HERO_ITEMS.length; i++) drawHeroItem(HERO_ITEMS[i], heroPoses[HERO_ITEMS[i].id], carrierSwayRad, sinkY, st.plantSnowOpacity, "leaf");
  ctx.restore();

  ctx.save();
  ctx.translate(bushFrontDx, bushFrontDy);
  for (const i of [7, 8, 9, 10]) drawBushItem(BUSH_ITEMS[i], actT, nowSec, st, sinkY);
  ctx.restore();

  // Snowdrift at bottom stays stationary (0px parallax, anchoring the bottom edge!)
  if (st.snowCapOpacity > 0.002) {
    ctx.save();
    ctx.translate(0, sinkY);
    ctx.globalAlpha = st.snowCapOpacity * (currentMode === "day" ? 0.93 : 0.90);
    ctx.fillStyle = currentMode === "day" ? "#edf4fb" : "#b6c8da";
    ctx.fill(SNOW_CAP_PATH);
    ctx.restore();
  }

  if (!xrayOn && st.leafDim > 0.002) {
    ctx.fillStyle = `rgba(4, 11, 24, ${(st.leafDim * 0.28).toFixed(3)})`;
    ctx.fillRect(0, 0, 1920, 1080);
  }

  if (xrayOn || st.heroRimGlow > 0.003) {
    ctx.save();
    ctx.translate(bushMidDx, bushMidDy);
    for (const rs of RIM_CANVAS_SPECS) {
      const hp = heroPoses[rs.heroId];
      const h = HERO_ITEMS.find(it => it.id === rs.heroId);
      if (!hp || !h || !hp.visible) continue;
      ctx.save();
      if (Math.abs(carrierSwayRad) > 0.0001) {
        ctx.translate(CARRIER_RX, CARRIER_RY + sinkY);
        ctx.rotate(carrierSwayRad);
        ctx.translate(-CARRIER_RX, -(CARRIER_RY + sinkY));
      }
      ctx.translate(h.rx, hp.ty);
      ctx.rotate(hp.angRad);
      ctx.scale(hp.scX, hp.scY);
      ctx.translate(-h.rx, -h.ry);
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      if (xrayOn) {
        ctx.strokeStyle = rs.xrayColor; ctx.globalAlpha = 0.32; ctx.lineWidth = 9.5; ctx.stroke(rs.path);
        ctx.globalAlpha = 1.0; ctx.lineWidth = 3.8; ctx.stroke(rs.path);
      } else {
        ctx.strokeStyle = "#bae6fd"; ctx.globalAlpha = st.heroRimGlow * 0.28; ctx.lineWidth = 8.0; ctx.stroke(rs.path);
        ctx.strokeStyle = "#ffffff"; ctx.globalAlpha = st.heroRimGlow * 0.85; ctx.lineWidth = 2.8; ctx.stroke(rs.path);
      }
      ctx.restore();
    }
    ctx.restore();
  }

  // ACT I BIRD (t < 0.70): Locked to (bushMidDx, bushMidDy) -> 0.0px seam with hero leaves during morphing!
  if (!birdOnThirdPlane) {
    const flyBlend = smoothstep(0.55, 0.70, actT);
    const act1BirdDx = lerp(bushMidDx, perchPlaneDx, flyBlend);
    const act1BirdDy = lerp(bushMidDy, perchPlaneDy, flyBlend);
    drawBirdAndPerch(st, carrierSwayRad, wipeState, act1BirdDx, act1BirdDy);
  }

  // 5) PLANE 1: SOFT FOREGROUND WATERCOLOR SNOWFLAKES IN FRONT OF PLANTS (widest parallax shift!)
  drawSnowLayer(SNOW_FG_LIST, nowSec, snowOp * 0.92, snowFgDx, snowFgDy);

  // 6) OPTIONAL COMPOSITION CHECK OVERLAYS (OFF BY DEFAULT) + X-RAY LEGEND
  drawCompositionOverlays();
  drawXrayLegend();

  // Measure CPU Canvas render time and update optional Developer Telemetry HUD when enabled
  const renderElapsedMs = performance.now() - tRender0;
  smoothedRenderMs = smoothedRenderMs <= 0.001 ? renderElapsedMs : lerp(smoothedRenderMs, renderElapsedMs, 0.18);

  if (telemetryOn && elTelemetryHud) {
    const secStr = (t * DURATION_SEC).toFixed(3).padStart(6, "0");
    const frameTxt = `F ${fStr}/${TOTAL_FRAMES}`;
    const secTxt = `${secStr} s (t=${tStr})`;
    const fpsVal = smoothedFps;
    const fpsTxt = `${fpsVal.toFixed(1)} FPS`;
    const fpsCls = fpsVal >= 54.5 ? "telemetry-fps-ok" : (fpsVal >= 35.0 ? "telemetry-fps-warn" : "telemetry-fps-low");
    const msTxt = `${smoothedRenderMs.toFixed(1)} ms`;

    const phaseIdx = parseInt(st.phaseName, 10) || 1;
    let neonPct = 0;
    if (st.neonBloom > 0.05) {
      neonPct = Math.round(100 + st.neonBloom * 20);
    } else if (st.neonCore >= 0.999) {
      neonPct = 100;
    } else if (st.neonCore >= 0.595) {
      neonPct = Math.round(lerp(70, 100, clamp01((st.neonCore - 0.60) / 0.40)));
    } else if (st.neonCore > 0.004) {
      neonPct = Math.round(st.neonCore * 100);
    }
    const dprStr = (window.devicePixelRatio || 1).toFixed(2);
    const capTag = activeIs8kCapped ? " 8K→4K" : "";
    const audioStr = soundMuted ? "MUTE" : (audioBlockedByAutoplay ? "WAIT" : "ON");
    const pipeTag = USE_CPU_CANVAS_2D ? "CPU" : "GPU";
    const subTxt = `Ph ${phaseIdx}/9 · ${canvas.width}×${canvas.height} (${activeResTier}${capTag} · ${pipeTag} · DPR ${dprStr}) · Neon ${neonPct}% · Audio ${audioStr}`;

    if (prevTlFrame !== frameTxt) { elTlFrame.textContent = frameTxt; prevTlFrame = frameTxt; }
    if (prevTlSec !== secTxt) { elTlSec.textContent = secTxt; prevTlSec = secTxt; }
    if (prevTlFps !== fpsTxt) { elTlFps.textContent = fpsTxt; prevTlFps = fpsTxt; }
    if (prevTlFpsCls !== fpsCls) { elTlFps.className = fpsCls; prevTlFpsCls = fpsCls; }
    if (prevTlMs !== msTxt) { elTlMs.textContent = msTxt; prevTlMs = msTxt; }
    if (prevTlSub !== subTxt) { elTlSub.textContent = subTxt; prevTlSub = subTxt; }
  }
}

// ============================================================================
// 7. STORIES / REELS PLAY-PAUSE-SCRUB + FLOATING HAMBURGER DRAWER
// ============================================================================
const scrubber = document.getElementById("scrubber");
const btnPlay = document.getElementById("btn-play");
const tapIndicator = document.getElementById("tap-indicator");
const tapIconPause = document.getElementById("tap-icon-pause");
const tapIconPlay = document.getElementById("tap-icon-play");
const miniIconPause = document.getElementById("mini-icon-pause");
const miniIconPlay = document.getElementById("mini-icon-play");
const hamburgerBtn = document.getElementById("hamburger-btn");
const themeCycleBtn = document.getElementById("theme-cycle-btn");
const studioDrawer = document.getElementById("studio-drawer");

let tapFlashTimer = null;

function setPlaying(play, showCenterFeedback = false) {
  const tr = getUiDict();
  isPlaying = play;
  cardFrame.classList.toggle("paused", !isPlaying);
  btnPlay.textContent = isPlaying ? tr.pauseBtn : tr.playBtn;
  btnPlay.classList.toggle("active", isPlaying);
  miniIconPause.style.display = isPlaying ? "block" : "none";
  miniIconPlay.style.display = isPlaying ? "none" : "block";

  if (tapFlashTimer) { clearTimeout(tapFlashTimer); tapFlashTimer = null; }

  if (!isPlaying) {
    // Persistent calm Play badge in center when paused (Reels / Stories style) if feedback requested
    tapIconPause.style.display = "none";
    tapIconPlay.style.display = "block";
    if (showCenterFeedback) {
      tapIndicator.classList.remove("flash");
      tapIndicator.classList.add("show-persistent");
    } else {
      tapIndicator.classList.remove("show-persistent", "flash");
    }
  } else {
    tapIndicator.classList.remove("show-persistent");
    if (showCenterFeedback) {
      tapIconPause.style.display = "none";
      tapIconPlay.style.display = "block";
      tapIndicator.classList.add("flash");
      tapFlashTimer = setTimeout(() => tapIndicator.classList.remove("flash"), 360);
    } else {
      tapIndicator.classList.remove("flash");
    }
  }
}

function togglePlayFromCard() {
  if (!isPlaying && timelineT >= 0.999) {
    timelineT = 0;
    scrubber.value = "0";
  }
  setPlaying(!isPlaying, true);
}

// Click anywhere on the greeting card canvas -> Pause / Resume (ignoring transport bar, bottom snow, & touch-parallax drags!)
let suppressNextClickAfterDrag = false;
cardFrame.addEventListener("click", (e) => {
  if (e.target.closest("#card-transport")) return;
  if (!ASSET_LOADER.ready) {
    if (!soundMuted) unlockAudioOnUserGesture();
    return;
  }
  if (suppressNextClickAfterDrag) {
    suppressNextClickAfterDrag = false;
    return;
  }
  // If browser autoplay blocked sound on cold load (honest 🔇 icon), let the first tap on the card
  // simply turn sound ON without pausing the animation!
  if (isPlaying && !soundMuted && (audioBlockedByAutoplay || (performance.now() - lastAutoplayUnlockWallMs) < 450)) {
    unlockAudioOnUserGesture();
    wakeUiControls(UI_IDLE_DELAY_MS);
    return;
  }
  togglePlayFromCard();
});

// ============================================================================
// MOUSE & TABLET TOUCH PARALLAX WITH EXCLUDED ZONES & SPRING RETURN TO CENTER
//   Excluded zones (zero parallax + smooth spring back to 0,0):
//     - #studio-drawer (panel)
//     - #hamburger-btn (burger button)
//     - #theme-cycle-btn (theme-mode cycle button)
//     - #card-transport (bottom progress bar & mini buttons)
//     - bottom snowdrift band (canvasY >= 920)
// ============================================================================
function clientToCanvasCoords(clientX, clientY) {
  const rect = canvas.getBoundingClientRect();
  if (rect.width <= 0 || rect.height <= 0) return { cx: -1, cy: -1, rect };
  return {
    cx: ((clientX - rect.left) / rect.width) * 1920.0,
    cy: ((clientY - rect.top) / rect.height) * 1080.0,
    rect
  };
}

function isParallaxExcluded(targetEl, cx, cy) {
  if (targetEl && typeof targetEl.closest === "function" && (
    targetEl.closest("#studio-drawer") ||
    targetEl.closest(".ui-dd-menu") ||
    targetEl.closest("#hamburger-btn") ||
    targetEl.closest("#theme-cycle-btn") ||
    targetEl.closest("#card-transport")
  )) return true;
  // Outside canvas or on bottom snowdrift / scrubber band (y >= 920)
  if (cx < 0 || cx > 1920 || cy < 0 || cy >= 920) return true;
  return false;
}

let activeTouchParallax = null; // { id, startX, startY, moved }

window.addEventListener("pointermove", (e) => {
  if (!ASSET_LOADER.ready || draggingBar || draggingVolume) {
    parallaxTargetX = 0;
    parallaxTargetY = 0;
    return;
  }
  if (e.pointerType === "mouse" || !e.pointerType) {
    overrideParallax = false;
    const { cx, cy } = clientToCanvasCoords(e.clientX, e.clientY);
    if (isParallaxExcluded(e.target, cx, cy)) {
      parallaxTargetX = 0;
      parallaxTargetY = 0;
    } else {
      parallaxTargetX = Math.max(-1, Math.min(1, (cx - 960.0) / 860.0));
      parallaxTargetY = Math.max(-1, Math.min(1, (cy - 460.0) / 420.0));
    }
    return;
  }

  // Tablet / Touch drag parallax (relative to finger touchdown -> springs back to 0,0 on lift!)
  if (activeTouchParallax && e.pointerId === activeTouchParallax.id) {
    overrideParallax = false;
    const dxPx = e.clientX - activeTouchParallax.startX;
    const dyPx = e.clientY - activeTouchParallax.startY;
    if (Math.hypot(dxPx, dyPx) > 7.0) {
      activeTouchParallax.moved = true;
    }
    const { cx, cy, rect } = clientToCanvasCoords(e.clientX, e.clientY);
    if (isParallaxExcluded(e.target, cx, cy)) {
      parallaxTargetX = 0;
      parallaxTargetY = 0;
    } else if (rect.width > 0 && rect.height > 0) {
      parallaxTargetX = Math.max(-1, Math.min(1, dxPx / (rect.width * 0.30)));
      parallaxTargetY = Math.max(-1, Math.min(1, dyPx / (rect.height * 0.30)));
    }
  }
});

cardFrame.addEventListener("pointerdown", (e) => {
  if (e.pointerType === "mouse" || !e.pointerType) return;
  const { cx, cy } = clientToCanvasCoords(e.clientX, e.clientY);
  if (isParallaxExcluded(e.target, cx, cy)) return;
  activeTouchParallax = { id: e.pointerId, startX: e.clientX, startY: e.clientY, moved: false };
});

function releaseTouchParallax(e) {
  if (activeTouchParallax && (!e || e.pointerId === activeTouchParallax.id)) {
    if (activeTouchParallax.moved) {
      suppressNextClickAfterDrag = true;
      setTimeout(() => { suppressNextClickAfterDrag = false; }, 250);
    }
    activeTouchParallax = null;
  }
  if (!e || e.pointerType !== "mouse") {
    parallaxTargetX = 0;
    parallaxTargetY = 0;
  }
}
window.addEventListener("pointerup", releaseTouchParallax);
window.addEventListener("pointercancel", releaseTouchParallax);
document.addEventListener("mouseleave", () => {
  if (!overrideParallax) { parallaxTargetX = 0; parallaxTargetY = 0; }
});
window.addEventListener("blur", () => {
  if (!overrideParallax) { parallaxTargetX = 0; parallaxTargetY = 0; }
});

document.getElementById("mini-play-btn").addEventListener("click", (e) => {
  e.stopPropagation();
  togglePlayFromCard();
});

function replayFromStart() {
  timelineT = 0;
  scrubber.value = "0";
  stopWebAudioNode((v) => { waForestNode = v; }, waForestNode, 0.015);
  try { FOREST_AMBIENCE_AUDIO.currentTime = 0; } catch (_) {}
  setPlaying(true, false);
}

document.getElementById("mini-replay-btn").addEventListener("click", (e) => {
  e.stopPropagation();
  replayFromStart();
});
document.getElementById("btn-replay").addEventListener("click", replayFromStart);

function toggleSoundMute() {
  soundMuted = !soundMuted;
  if (!soundMuted && masterVolume <= 0.02) masterVolume = 0.75;
  if (soundMuted) stopAllActiveAudio();
  else applyLiveVolumeToActiveAudio();
  refreshAudioUiState();
  syncUrlParamsOnly();
}

function handleMuteToggleAction() {
  const justUnlocked = (performance.now() - lastAutoplayUnlockWallMs) < 450;
  if (audioBlockedByAutoplay || (justUnlocked && !soundMuted)) {
    // First tap on 🔇 when blocked by browser autoplay: unlock and play sound instead of double-muting!
    soundMuted = false;
    if (masterVolume <= 0.02) masterVolume = 0.75;
    unlockAudioOnUserGesture();
    applyLiveVolumeToActiveAudio();
    refreshAudioUiState();
    syncUrlParamsOnly();
    return;
  }
  toggleSoundMute();
}

document.getElementById("mini-mute-btn").addEventListener("click", (e) => {
  e.stopPropagation();
  handleMuteToggleAction();
});
document.getElementById("btn-mute-drawer").addEventListener("click", () => {
  handleMuteToggleAction();
});

let draggingVolume = false;
const miniAudioGroup = document.getElementById("mini-audio-group");
const miniVolSlider = document.getElementById("mini-volume-slider");
const drawerVolSlider = document.getElementById("drawer-volume-slider");

function handleVolumeInput(val, sourceEl = null) {
  const parsed = parseFloat(val);
  masterVolume = clamp01(isFinite(parsed) ? parsed : 0);
  if (masterVolume > 0.005 && soundMuted) soundMuted = false;
  if (masterVolume <= 0.005) {
    stopAllActiveAudio();
  } else {
    applyLiveVolumeToActiveAudio();
  }
  refreshAudioUiState(sourceEl);
  scheduleUrlParamsSync();
}

function beginVolumeDrag(e) {
  e.stopPropagation();
  unlockAudioOnUserGesture();
  draggingVolume = true;
  if (miniAudioGroup) miniAudioGroup.classList.add("dragging");
  wakeUiControls(UI_IDLE_DELAY_MS);
}

function endVolumeDrag() {
  if (!draggingVolume) return;
  draggingVolume = false;
  if (miniAudioGroup) miniAudioGroup.classList.remove("dragging");
  suppressNextClickAfterDrag = true;
  setTimeout(() => { suppressNextClickAfterDrag = false; }, 220);
  syncUrlParamsOnly();
  if (!drawerOpen) scheduleUiIdle(UI_IDLE_DELAY_MS);
}

if (miniAudioGroup) {
  miniAudioGroup.addEventListener("click", (e) => e.stopPropagation());
  miniAudioGroup.addEventListener("pointerdown", (e) => e.stopPropagation());
}
miniVolSlider.addEventListener("pointerdown", beginVolumeDrag);
miniVolSlider.addEventListener("input", (e) => {
  e.stopPropagation();
  handleVolumeInput(e.target.value, miniVolSlider);
});
miniVolSlider.addEventListener("change", () => syncUrlParamsOnly());

drawerVolSlider.addEventListener("pointerdown", beginVolumeDrag);
drawerVolSlider.addEventListener("input", (e) => handleVolumeInput(e.target.value, drawerVolSlider));
drawerVolSlider.addEventListener("change", () => syncUrlParamsOnly());

window.addEventListener("pointerup", endVolumeDrag);
window.addEventListener("pointercancel", endVolumeDrag);

document.getElementById("chk-sfx-forest").addEventListener("change", (e) => {
  sfxForestEnabled = e.target.checked;
  if (!sfxForestEnabled) {
    stopWebAudioNode((v) => { waForestNode = v; }, waForestNode, 0.020);
    if (!FOREST_AMBIENCE_AUDIO.paused) FOREST_AMBIENCE_AUDIO.pause();
  }
  refreshAudioUiState();
  syncUrlParamsOnly();
});
document.getElementById("chk-sfx-wings").addEventListener("change", (e) => {
  sfxWingsEnabled = e.target.checked;
  refreshAudioUiState();
  syncUrlParamsOnly();
});
document.getElementById("chk-sfx-flicker").addEventListener("change", (e) => {
  sfxFlickerEnabled = e.target.checked;
  if (!sfxFlickerEnabled) {
    stopWebAudioNode((v) => { waFlickerNode = v; }, waFlickerNode, 0.020);
    if (!NEON_FLICKER_AUDIO.paused) NEON_FLICKER_AUDIO.pause();
  }
  refreshAudioUiState();
  syncUrlParamsOnly();
});
document.getElementById("chk-sfx-hum").addEventListener("change", (e) => {
  sfxHumEnabled = e.target.checked;
  if (!sfxHumEnabled) stopDualDeckHum();
  refreshAudioUiState();
  syncUrlParamsOnly();
});

// Scrubbing directly on the Stories bottom hairline bar
const progressHit = document.getElementById("progress-hit");
let draggingBar = false;
function scrubFromPointer(clientX) {
  const rect = progressHit.getBoundingClientRect();
  if (rect.width <= 0) return;
  timelineT = clamp01((clientX - rect.left) / rect.width);
  scrubber.value = timelineT.toFixed(4);
}
progressHit.addEventListener("pointerdown", (e) => {
  e.stopPropagation();
  draggingBar = true;
  progressHit.setPointerCapture(e.pointerId);
  setPlaying(false, false);
  scrubFromPointer(e.clientX);
});
progressHit.addEventListener("pointermove", (e) => {
  if (draggingBar) scrubFromPointer(e.clientX);
});
function endBarDrag() {
  if (!draggingBar) return;
  draggingBar = false;
  suppressNextClickAfterDrag = true;
  setTimeout(() => { suppressNextClickAfterDrag = false; }, 220);
}
progressHit.addEventListener("pointerup", endBarDrag);
progressHit.addEventListener("pointercancel", endBarDrag);

// ============================================================================
// SHARE ENCODED ?card=<base64url> URL & CLIPBOARD TOAST (Ticket #31)
// ============================================================================
function buildFullShareUrl() {
  const url = new URL(window.location.href);
  url.search = "";
  // Always strip location.hash so private #tgWebAppData tokens never leak into shared URLs
  url.hash = "";
  if (hasNonDefaultCardState()) {
    url.searchParams.set("card", encodeCardStateToken(true));
  }
  return url.toString();
}

function buildTelegramMiniAppShareUrl() {
  if (!hasNonDefaultCardState()) return TELEGRAM_MINI_APP_BASE_URL;
  const token = encodeCardStateToken(true);
  if (!token || token.length > TELEGRAM_STARTAPP_MAX_LEN) return null;
  return `${TELEGRAM_MINI_APP_BASE_URL}?startapp=${token}`;
}

let tgShareCooldownUntil = 0;
function shouldAutoCloseTelegramOnShare() {
  const plat = (rawHashParams.get("tgWebAppPlatform") || "").toLowerCase();
  if (plat === "tdesktop" || plat === "macos" || plat === "web" || plat === "weba" || plat === "webk") {
    return true;
  }
  // On Android/iPadOS tablets in two-pane modal mode, Telegram opens the chat picker behind the Mini App modal.
  // On phones, the native chat picker opens in the foreground so keeping the Mini App open lets users send multiple cards.
  const minScreenDim = Math.min(window.screen.width || 0, window.screen.height || 0);
  return minScreenDim >= 600;
}
function shareInTelegram() {
  const now = performance.now();
  if (now < tgShareCooldownUntil) return null;
  tgShareCooldownUntil = now + 1200;
  syncUrlParamsOnly(false);
  const targetUrl = buildTelegramMiniAppShareUrl() || buildFullShareUrl();
  const sharePath = "/share/url?url=" + encodeURIComponent(targetUrl);
  if (isTelegramMiniApp && postTelegramEvent("web_app_open_tg_link", { path_full: sharePath })) {
    if (shouldAutoCloseTelegramOnShare()) {
      setTimeout(() => {
        postTelegramEvent("web_app_close");
      }, 180);
    }
    return targetUrl;
  }
  // From desktop or mobile browsers, open Telegram's official share intent so users can
  // preview on desktop and send the spoiler-free Mini App card straight into any Telegram chat.
  window.open("https://t.me" + sharePath, "_blank", "noopener,noreferrer");
  return targetUrl;
}

function openCardInExternalBrowser() {
  const webUrl = buildFullShareUrl();
  if (postTelegramEvent("web_app_open_link", { url: webUrl })) {
    return;
  }
  window.open(webUrl, "_blank", "noopener,noreferrer");
}

let shareToastTimer = null;
function showShareCopiedFeedback(msgText) {
  const toast = document.getElementById("share-toast");
  const miniBtn = document.getElementById("mini-share-btn");
  const icoShare = document.getElementById("mini-icon-share");
  const icoCheck = document.getElementById("mini-icon-check");
  if (toast) {
    if (msgText) toast.textContent = msgText;
    toast.classList.add("visible");
  }
  if (miniBtn) miniBtn.classList.add("copied");
  if (icoShare) icoShare.style.display = "none";
  if (icoCheck) icoCheck.style.display = "block";
  if (shareToastTimer) clearTimeout(shareToastTimer);
  shareToastTimer = setTimeout(() => {
    if (toast) toast.classList.remove("visible");
    if (miniBtn) miniBtn.classList.remove("copied");
    if (icoShare) icoShare.style.display = "block";
    if (icoCheck) icoCheck.style.display = "none";
  }, 2200);
}

async function copyShareUrlToClipboard(explicitUrl) {
  const fullUrl = typeof explicitUrl === "string" && explicitUrl ? explicitUrl : buildFullShareUrl();
  syncUrlParamsOnly(false);
  let copiedOk = false;
  if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
    try {
      await navigator.clipboard.writeText(fullUrl);
      copiedOk = true;
    } catch (_) {}
  }
  if (!copiedOk) {
    const ta = document.createElement("textarea");
    ta.value = fullUrl;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try { copiedOk = document.execCommand("copy"); } catch (_) {}
    document.body.removeChild(ta);
  }
  showShareCopiedFeedback(getShareToastMessage());
  return fullUrl;
}
window.__buildFullShareUrl = buildFullShareUrl;

function showToastBanner(msgText, durationMs = 2600) {
  const toast = document.getElementById("share-toast");
  if (!toast) return;
  if (msgText) toast.textContent = msgText;
  toast.classList.add("visible");
  if (shareToastTimer) clearTimeout(shareToastTimer);
  shareToastTimer = setTimeout(() => {
    toast.classList.remove("visible");
  }, durationMs);
}

document.getElementById("mini-share-btn").addEventListener("click", (e) => {
  e.stopPropagation();
  if (isTelegramMiniApp) {
    shareInTelegram();
  } else {
    copyShareUrlToClipboard();
  }
});
document.getElementById("btn-share-drawer").addEventListener("click", () => {
  copyShareUrlToClipboard(buildFullShareUrl());
});
const elShareTgDrawerBtn = document.getElementById("btn-share-tg-drawer");
if (elShareTgDrawerBtn) {
  elShareTgDrawerBtn.addEventListener("click", () => {
    shareInTelegram();
  });
}
const elOpenBrowserDrawerBtn = document.getElementById("btn-open-browser-drawer");
if (elOpenBrowserDrawerBtn) {
  elOpenBrowserDrawerBtn.addEventListener("click", () => {
    openCardInExternalBrowser();
  });
}
window.__buildTelegramMiniAppShareUrl = buildTelegramMiniAppShareUrl;
window.__isTelegramMiniApp = () => isTelegramMiniApp;

// ============================================================================
// DETERMINISTIC 21.0s (630 FRAMES @ 30 FPS) HIGH-QUALITY MP4 (H.264 + AAC) EXPORTER
//   - Universal 30 FPS cadence (zero 3:2 pulldown judder on 60/120 Hz screens, 2x faster export)
//   - Broadcast-standard ITU-R BT.709 TV-range (16..235, fullRange: false) I420 (yuv420p) encoding
//     so hardware decoders (VLC VDPAU/VAAPI, QuickTime, TVs, Telegram) never crush dark skies
//   - Compact 10 Mbps VBR + latencyMode: "quality" (~15-18 MB file, ~333 kb/frame)
//   - OfflineAudioContext 48 kHz stereo soundtrack mixing matching active channels & volume
//   - Lazy-loads self-hosted Mediabunny + WASM AAC fallback on demand (0 KB overhead on page load)
// ============================================================================
const EXPORT_DURATION_SEC = 21.0; // Full 16.6s story + 4.4s living winter finale (glowing neon, snow, bird gaze)
const EXPORT_FPS = 30;
const EXPORT_TOTAL_FRAMES = Math.round(EXPORT_DURATION_SEC * EXPORT_FPS); // 630 frames
const EXPORT_WIDTH = 1920;
const EXPORT_HEIGHT = 1080;
const EXPORT_VIDEO_BITRATE = 10_000_000; // 10 Mbps VBR (~15-18 MB for 21s @ 30 FPS, ~333 kb/frame)
const EXPORT_AUDIO_BITRATE = 192_000;    // 192 kbps stereo 48 kHz AAC-LC

// Fixed-point ITU-R BT.709 studio-swing (Y: 16..235, Cb/Cr: 16..240) 2x2 box-filtered I420 converter.
// Converts RGBA/RGBX/BGRA/BGRX VideoFrame planes to standard yuv420p (nclx 1/1/1 fullRange=false),
// avoiding browser CanvasSource YUVJ420P (sRGB full-range) black-crush quirks in hardware players.
function pixelBufferToBt709I420(src, baseOffset, stride, isBgra, i420, w, h) {
  const ySize = w * h;
  const uOffset = ySize;
  const vOffset = ySize + (ySize >> 2);
  const halfW = w >> 1;
  const rOff = isBgra ? 2 : 0;
  const bOff = isBgra ? 0 : 2;

  for (let py = 0; py < h; py += 2) {
    const row0Base = baseOffset + py * stride;
    const row1Base = row0Base + stride;
    const yRow0 = py * w;
    const yRow1 = yRow0 + w;
    const uvRow = (py >> 1) * halfW;

    for (let px = 0; px < w; px += 2) {
      const p00 = row0Base + (px << 2);
      const p01 = p00 + 4;
      const p10 = row1Base + (px << 2);
      const p11 = p10 + 4;

      const r00 = src[p00 + rOff], g00 = src[p00 + 1], b00 = src[p00 + bOff];
      const r01 = src[p01 + rOff], g01 = src[p01 + 1], b01 = src[p01 + bOff];
      const r10 = src[p10 + rOff], g10 = src[p10 + 1], b10 = src[p10 + bOff];
      const r11 = src[p11 + rOff], g11 = src[p11 + 1], b11 = src[p11 + bOff];

      i420[yRow0 + px]     = ((11966 * r00 + 40254 * g00 + 4064 * b00 + 32768) >> 16) + 16;
      i420[yRow0 + px + 1] = ((11966 * r01 + 40254 * g01 + 4064 * b01 + 32768) >> 16) + 16;
      i420[yRow1 + px]     = ((11966 * r10 + 40254 * g10 + 4064 * b10 + 32768) >> 16) + 16;
      i420[yRow1 + px + 1] = ((11966 * r11 + 40254 * g11 + 4064 * b11 + 32768) >> 16) + 16;

      const rSum = r00 + r01 + r10 + r11;
      const gSum = g00 + g01 + g10 + g11;
      const bSum = b00 + b01 + b10 + b11;
      const uvIdx = uvRow + (px >> 1);
      i420[uOffset + uvIdx] = ((-1649 * rSum - 5547 * gSum + 7196 * bSum + 32768) >> 16) + 128;
      i420[vOffset + uvIdx] = (( 7196 * rSum - 6536 * gSum -  660 * bSum + 32768) >> 16) + 128;
    }
  }
}

let isExportingVideo = false;
let exportCancelRequested = false;
let cachedMediabunnyMod = null;

function buildExportFilename() {
  const cleaned = (currentText || "greeting-card")
    .replace(/([❤♥♡])\uFE0F?/g, "love")
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9\u0400-\u04ff]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 38);
  return (cleaned ? `greeting-card-${cleaned}` : "greeting-card") + ".mp4";
}

async function loadMediabunnyWithAac() {
  if (!cachedMediabunnyMod) {
    cachedMediabunnyMod = await import("./data/vendor/mediabunny.min.mjs");
  }
  const mb = cachedMediabunnyMod;
  const nativeAacOk = await mb.canEncodeAudio("aac", { sampleRate: 48000, numberOfChannels: 2, bitrate: 160000 });
  if (!nativeAacOk) {
    globalThis[Symbol.for("@mediabunny/aac-encoder:workerUrl")] =
      new URL("./data/vendor/mediabunny-aac-encoder.worker.js", window.location.href).href;
    const aacExt = await import("./data/vendor/mediabunny-aac-encoder.min.mjs");
    if (!globalThis.__agyAacRegistered) {
      aacExt.registerAacEncoder();
      globalThis.__agyAacRegistered = true;
    }
  }
  return { mb, usedWasmAac: !nativeAacOk };
}

async function mixOfflineSoundtrack(durationSec) {
  const sampleRate = 48000;
  const totalSamples = Math.ceil(durationSec * sampleRate);
  const offlineCtx = new OfflineAudioContext(2, totalSamples, sampleRate);

  const anyChannelActive = !soundMuted && masterVolume > 0.005 && (
    sfxForestEnabled || sfxWingsEnabled || sfxFlickerEnabled || sfxHumEnabled
  );
  if (!anyChannelActive) {
    return await offlineCtx.startRendering();
  }

  const bufs = await ensureDecodedAudioBuffers(sampleRate);
  if (!bufs) {
    return await offlineCtx.startRendering();
  }
  const { forestBuf, wingBuf, flickerBuf, humBuf } = bufs;

  // 0) Act I summer forest night ambience: 12.5% of masterVolume until bird takeoff (7.83s), smooth fade to 0% & stop at 10.614s
  if (sfxForestEnabled && forestBuf) {
    const playEndSec = Math.min(FOREST_STOP_SEC, durationSec);
    if (playEndSec > 0.02) {
      const src = offlineCtx.createBufferSource();
      src.buffer = forestBuf;
      const gain = offlineCtx.createGain();
      const fullVol = clamp01(masterVolume * FOREST_REL_VOLUME);
      gain.gain.setValueAtTime(fullVol, 0.0);
      if (durationSec > FOREST_FULL_UNTIL_SEC) {
        const fadeDur = Math.max(0.05, Math.min(FOREST_STOP_SEC, durationSec) - FOREST_FULL_UNTIL_SEC);
        const steps = 64;
        const curve = new Float32Array(steps);
        for (let i = 0; i < steps; i++) {
          const segSec = FOREST_FULL_UNTIL_SEC + (i / (steps - 1)) * fadeDur;
          const env = computeForestAmbienceEnvelope(segSec / DURATION_SEC);
          curve[i] = clamp01(fullVol * env);
        }
        curve[steps - 1] = 0.0;
        gain.gain.setValueCurveAtTime(curve, FOREST_FULL_UNTIL_SEC, fadeDur);
      }
      src.connect(gain);
      gain.connect(offlineCtx.destination);
      src.start(0.0, 0.0, playEndSec);
    }
  }

  // 1) 9 synchronized wingbeat foley strokes (100% relative scale)
  if (sfxWingsEnabled && wingBuf) {
    for (const beat of WING_FLAP_BEATS) {
      const startSec = beat.t * DURATION_SEC;
      if (startSec >= durationSec) continue;
      const src = offlineCtx.createBufferSource();
      src.buffer = wingBuf;
      src.playbackRate.setValueAtTime(Math.max(0.5, Math.min(2.0, beat.rate)), startSec);
      const gain = offlineCtx.createGain();
      gain.gain.setValueAtTime(clamp01(masterVolume * WING_REL_VOLUME * beat.gain), startSec);
      src.connect(gain);
      gain.connect(offlineCtx.destination);
      src.start(startSec);
    }
  }

  // 2) Neon two-blink cold-gas starter breakdown at 15.21s (100% relative scale)
  if (sfxFlickerEnabled && flickerBuf) {
    const igniteSec = NEON_IGNITE_T * DURATION_SEC;
    if (igniteSec < durationSec) {
      const src = offlineCtx.createBufferSource();
      src.buffer = flickerBuf;
      const gain = offlineCtx.createGain();
      gain.gain.setValueAtTime(clamp01(masterVolume * FLICKER_REL_VOLUME), igniteSec);
      src.connect(gain);
      gain.connect(offlineCtx.destination);
      src.start(igniteSec, 0, Math.min(1.38, durationSec - igniteSec));
    }
  }

  // 3) Warm working neon transformer hum from 15.585s -> 21.0s (65% relative scale + smooth fade-in/out)
  if (sfxHumEnabled && humBuf) {
    const humStartSec = NEON_HUM_START_T * DURATION_SEC;
    if (humStartSec < durationSec) {
      const targetVol = clamp01(masterVolume * HUM_REL_VOLUME);
      const playDur = durationSec - humStartSec;
      const availBufDur = Math.max(1.0, humBuf.duration - HUM_TRIM_HEAD_SEC - 0.15);
      let cursor = humStartSec;
      let firstSeg = true;
      while (cursor < durationSec - 0.02) {
        const segDur = Math.min(availBufDur, durationSec - cursor);
        const src = offlineCtx.createBufferSource();
        src.buffer = humBuf;
        const gain = offlineCtx.createGain();
        if (firstSeg) {
          gain.gain.setValueAtTime(0.0, cursor);
          gain.gain.linearRampToValueAtTime(targetVol, Math.min(durationSec, cursor + 0.45));
          firstSeg = false;
        } else {
          gain.gain.setValueAtTime(targetVol, cursor);
        }
        // Gentle 0.30s fade-out at the end of the video so audio closes cleanly with zero click
        const fadeOutStart = Math.max(cursor + 0.05, durationSec - 0.32);
        if (cursor + segDur >= fadeOutStart) {
          gain.gain.setValueAtTime(targetVol, fadeOutStart);
          gain.gain.linearRampToValueAtTime(0.0001, durationSec);
        }
        src.connect(gain);
        gain.connect(offlineCtx.destination);
        src.start(cursor, HUM_TRIM_HEAD_SEC, segDur);
        cursor += segDur - 0.5;
        if (playDur <= availBufDur) break;
      }
    }
  }

  return await offlineCtx.startRendering();
}

// Walks the ISO-BMFF moov/trak/mdia/minf/stbl/stsd/avc1/avcC hierarchy in-place and promotes
// H.264 level_idc to 5.2 (0x34) when lower. Every valid Level 4.0 bitstream is a conformant
// Level 5.2 bitstream (ISO/IEC 14496-10 Annex A), and modern decoders (Chrome, Firefox, Safari,
// iOS/macOS VideoToolbox, Windows D3D11VA, Android MediaCodec, NVDEC, VA-API) support Level 5.2
// natively — while legacy Linux X11 NVIDIA VDPAU (capped at Level 5.1) cleanly yields to VLC's
// multi-threaded software avcodec + progressive OpenGL output instead of VDPAU's interlaced
// 4:2:0 VdpVideoMixer chroma upsampler, eliminating diagonal red/green chroma teeth in VLC.
function promoteMp4AvcLevel52(mp4ArrayBuffer) {
  const u8 = new Uint8Array(mp4ArrayBuffer);
  const dv = new DataView(mp4ArrayBuffer);
  const TARGET_LEVEL = 0x34; // Level 5.2 (52)
  const readFourCC = (off) => String.fromCharCode(u8[off], u8[off + 1], u8[off + 2], u8[off + 3]);

  function walkBoxes(start, end) {
    let pos = start;
    while (pos + 8 <= end) {
      let sz = dv.getUint32(pos, false);
      const typ = readFourCC(pos + 4);
      let hdr = 8;
      if (sz === 1) {
        if (pos + 16 > end) break;
        const hi = dv.getUint32(pos + 8, false);
        const lo = dv.getUint32(pos + 12, false);
        sz = hi * 4294967296 + lo;
        hdr = 16;
      } else if (sz === 0) {
        sz = end - pos;
      }
      if (sz < hdr || pos + sz > end) break;
      const boxEnd = pos + sz;

      if (typ === "moov" || typ === "trak" || typ === "mdia" || typ === "minf" || typ === "stbl") {
        walkBoxes(pos + hdr, boxEnd);
      } else if (typ === "stsd") {
        // FullBox (4 bytes version/flags) + uint32 entry_count (4 bytes) = 8 bytes
        if (pos + hdr + 8 < boxEnd) walkBoxes(pos + hdr + 8, boxEnd);
      } else if (typ === "avc1" || typ === "avc3") {
        // VisualSampleEntry fixed header is 78 bytes before child boxes (avcC, colr, pasp, btrt)
        if (pos + hdr + 78 < boxEnd) walkBoxes(pos + hdr + 78, boxEnd);
      } else if (typ === "avcC") {
        const p = pos + hdr;
        if (p + 7 <= boxEnd && u8[p] === 1) {
          if (u8[p + 3] < TARGET_LEVEL) u8[p + 3] = TARGET_LEVEL;
          const numSps = u8[p + 5] & 0x1f;
          let q = p + 6;
          for (let i = 0; i < numSps && q + 2 <= boxEnd; i++) {
            const spsLen = dv.getUint16(q, false);
            q += 2;
            if (q + spsLen <= boxEnd && spsLen >= 4 && (u8[q] & 0x1f) === 7) {
              if (u8[q + 3] < TARGET_LEVEL) u8[q + 3] = TARGET_LEVEL;
            }
            q += spsLen;
          }
        }
      }
      pos = boxEnd;
    }
  }

  walkBoxes(0, u8.byteLength);
}

function updateExportModalDom(pct, detailTxt) {
  const elPct = document.getElementById("export-pct");
  const elFill = document.getElementById("export-fill");
  const elDetail = document.getElementById("export-detail");
  const clamped = Math.max(0, Math.min(100, Math.round(pct)));
  if (elPct) elPct.textContent = clamped + "%";
  if (elFill) elFill.style.width = clamped + "%";
  if (elDetail && detailTxt !== undefined) elDetail.textContent = detailTxt;
}

async function waitForAllAssetsReady() {
  if (!ASSET_LOADER.ready) {
    await new Promise((resolve) => {
      ASSET_LOADER.onReadyCallbacks.push(resolve);
      setTimeout(resolve, 3600);
    });
  }
  if (document.fonts && document.fonts.ready) {
    try { await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))]); } catch (_) {}
  }
  bakeNeonSignCanvas(currentText, currentMode);
}

async function exportGreetingCardMp4(opts = {}) {
  if (isExportingVideo) return null;
  const tr = getUiDict();
  const elOverlay = document.getElementById("export-overlay");
  const btnDrawer = document.getElementById("btn-record-drawer");
  const btnMini = document.getElementById("mini-record-btn");

  isExportingVideo = true;
  exportCancelRequested = false;
  stopAllActiveAudio();

  // Snapshot live viewer state so everything restores seamlessly after export or cancel
  const prevState = {
    isPlaying,
    timelineT,
    canvasW: canvas.width,
    canvasH: canvas.height,
    renderScale,
    xrayOn,
    compThirds, compSpiral, compTriangles, compSafe, compGray,
    telemetryOn,
    parallaxX, parallaxY, parallaxVelX, parallaxVelY, overrideParallax
  };

  if (btnDrawer) btnDrawer.disabled = true;
  if (btnMini) btnMini.disabled = true;
  if (elOverlay) elOverlay.classList.add("active");
  updateExportModalDom(0, tr.exportPrep);

  let output = null;
  const tExportStart = performance.now();

  try {
    await waitForAllAssetsReady();
    if (exportCancelRequested) throw new Error("__EXPORT_CANCELED__");

    if (!window.isSecureContext || typeof VideoEncoder === "undefined") {
      throw new Error("WebCodecs requires HTTPS or localhost");
    }

    const [{ mb, usedWasmAac }, mixedAudioBuf] = await Promise.all([
      loadMediabunnyWithAac(),
      mixOfflineSoundtrack(EXPORT_DURATION_SEC)
    ]);
    if (exportCancelRequested) throw new Error("__EXPORT_CANCELED__");

    // Lock canvas to clean 1920x1080 Full HD without debug grids or mouse parallax shift
    xrayOn = false;
    compThirds = false; compSpiral = false; compTriangles = false; compSafe = false; compGray = false;
    if (elTelemetryHud) elTelemetryHud.classList.remove("visible");
    telemetryOn = false;
    overrideParallax = true;
    parallaxX = 0; parallaxY = 0; parallaxVelX = 0; parallaxVelY = 0;

    canvas.width = EXPORT_WIDTH;
    canvas.height = EXPORT_HEIGHT;
    renderScale = EXPORT_WIDTH / 1920.0;

    const target = new mb.BufferTarget();
    output = new mb.Output({
      format: new mb.Mp4OutputFormat({ fastStart: "in-memory" }),
      target
    });

    const videoSource = new mb.VideoSampleSource({
      codec: "avc",
      quality: new mb.Quality({ bitrate: EXPORT_VIDEO_BITRATE, bitrateMode: "variable" }),
      latencyMode: "quality",
      keyFrameInterval: 1.0
    });
    output.addVideoTrack(videoSource, { frameRate: EXPORT_FPS });

    const audioSource = new mb.AudioBufferSource({
      codec: "aac",
      quality: new mb.Quality({ bitrate: EXPORT_AUDIO_BITRATE })
    });
    output.addAudioTrack(audioSource);

    await output.start();

    // Feed complete 21.0s stereo soundtrack up front; Mediabunny interleaves packets monotonically
    const audioPromise = audioSource.add(mixedAudioBuf).then(() => audioSource.close());

    const frameDurSec = 1.0 / EXPORT_FPS;
    const tFramesStart = performance.now();
    let pixelBuf = new Uint8Array(EXPORT_WIDTH * EXPORT_HEIGHT * 4);
    const i420Buf = new Uint8Array((EXPORT_WIDTH * EXPORT_HEIGHT * 3) >> 1);

    for (let f = 0; f < EXPORT_TOTAL_FRAMES; f++) {
      if (exportCancelRequested) throw new Error("__EXPORT_CANCELED__");

      const sec = f * frameDurSec;
      const normT = Math.min(1.0, sec / DURATION_SEC);
      renderScene(normT, sec);

      const rawVf = new VideoFrame(canvas, { timestamp: 0 });
      const allocBytes = rawVf.allocationSize();
      if (pixelBuf.byteLength < allocBytes) {
        pixelBuf = new Uint8Array(allocBytes);
      }
      const rawFmt = rawVf.format || "RGBA";
      const isBgra = rawFmt === "BGRA" || rawFmt === "BGRX";
      const layouts = await rawVf.copyTo(pixelBuf);
      rawVf.close();
      const rowStride = (layouts && layouts[0] && layouts[0].stride) ? layouts[0].stride : (EXPORT_WIDTH * 4);
      const rowOffset = (layouts && layouts[0] && layouts[0].offset) ? layouts[0].offset : 0;

      pixelBufferToBt709I420(pixelBuf, rowOffset, rowStride, isBgra, i420Buf, EXPORT_WIDTH, EXPORT_HEIGHT);

      const i420Vf = new VideoFrame(i420Buf, {
        format: "I420",
        codedWidth: EXPORT_WIDTH,
        codedHeight: EXPORT_HEIGHT,
        timestamp: Math.round(sec * 1e6),
        duration: Math.round(frameDurSec * 1e6),
        colorSpace: {
          primaries: "bt709",
          transfer: "bt709",
          matrix: "bt709",
          fullRange: false
        }
      });
      const isKeyframe = (f % EXPORT_FPS) === 0;
      const sample = new mb.VideoSample(i420Vf);
      try {
        await videoSource.add(sample, isKeyframe ? { keyFrame: true } : undefined);
      } finally {
        sample.close();
        try { i420Vf.close(); } catch (_) {}
      }

      if ((f & 1) === 0 || f === EXPORT_TOTAL_FRAMES - 1) {
        const doneFrames = f + 1;
        const pct = (doneFrames / EXPORT_TOTAL_FRAMES) * 96;
        const elapsedSec = (performance.now() - tFramesStart) / 1000;
        const rate = doneFrames / Math.max(0.05, elapsedSec);
        const etaSec = Math.max(0, Math.ceil((EXPORT_TOTAL_FRAMES - doneFrames) / Math.max(1, rate)));
        updateExportModalDom(pct, `${tr.exportFrame} ${doneFrames} / ${EXPORT_TOTAL_FRAMES} · ~${etaSec} s`);
        // Yield to UI event loop so progress bar paints smoothly and Cancel button stays instant
        await new Promise((r) => setTimeout(r, 0));
      }
    }

    updateExportModalDom(98, tr.exportFinalizing);
    await new Promise((r) => setTimeout(r, 0));

    videoSource.close();
    await audioPromise;
    await output.finalize();

    const mp4Buffer = target.buffer;
    promoteMp4AvcLevel52(mp4Buffer);
    const blob = new Blob([mp4Buffer], { type: "video/mp4" });
    const filename = buildExportFilename();

    const summary = {
      ok: true,
      filename,
      bytes: blob.size,
      durationSec: EXPORT_DURATION_SEC,
      fps: EXPORT_FPS,
      frames: EXPORT_TOTAL_FRAMES,
      width: EXPORT_WIDTH,
      height: EXPORT_HEIGHT,
      audioCodec: "aac",
      usedWasmAac,
      elapsedMs: Math.round(performance.now() - tExportStart)
    };
    window.__lastExportSummary = summary;

    if (!opts.skipDownload) {
      const blobUrl = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = blobUrl;
      a.download = filename;
      a.style.display = "none";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(blobUrl), 15000);
    }

    updateExportModalDom(100, filename);
    showToastBanner(`${tr.exportDoneToast} (${(blob.size / (1024 * 1024)).toFixed(1)} MB)`);
    return opts.returnBlob ? { summary, blob } : summary;
  } catch (err) {
    if (output) {
      try { await output.cancel(); } catch (_) {}
    }
    const msg = err && err.message ? err.message : String(err);
    if (msg === "__EXPORT_CANCELED__" || exportCancelRequested) {
      window.__lastExportSummary = { ok: false, canceled: true };
      showToastBanner(tr.exportCanceledToast, 2200);
      return null;
    }
    console.error("MP4 export error:", err);
    window.__lastExportSummary = { ok: false, error: msg };
    showToastBanner(tr.exportErrorToast + msg, 4200);
    return null;
  } finally {
    // Restore exact pre-export viewer state, resolution, overlays, and playback
    canvas.width = prevState.canvasW;
    canvas.height = prevState.canvasH;
    renderScale = prevState.renderScale;
    xrayOn = prevState.xrayOn;
    compThirds = prevState.compThirds;
    compSpiral = prevState.compSpiral;
    compTriangles = prevState.compTriangles;
    compSafe = prevState.compSafe;
    compGray = prevState.compGray;
    telemetryOn = prevState.telemetryOn;
    if (elTelemetryHud) elTelemetryHud.classList.toggle("visible", telemetryOn);
    overrideParallax = prevState.overrideParallax;
    parallaxX = prevState.parallaxX;
    parallaxY = prevState.parallaxY;
    parallaxVelX = prevState.parallaxVelX;
    parallaxVelY = prevState.parallaxVelY;
    timelineT = prevState.timelineT;
    isExportingVideo = false;
    exportCancelRequested = false;

    if (elOverlay) elOverlay.classList.remove("active");
    if (btnDrawer) btnDrawer.disabled = false;
    if (btnMini) btnMini.disabled = false;

    renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
    if (prevState.isPlaying) {
      lastTs = performance.now();
      setPlaying(true, false);
    }
  }
}
window.__exportGreetingCardMp4 = exportGreetingCardMp4;

document.getElementById("mini-record-btn").addEventListener("click", (e) => {
  e.stopPropagation();
  exportGreetingCardMp4();
});
document.getElementById("btn-record-drawer").addEventListener("click", () => {
  exportGreetingCardMp4();
});
document.getElementById("btn-export-cancel").addEventListener("click", (e) => {
  e.stopPropagation();
  if (isExportingVideo) exportCancelRequested = true;
});
document.getElementById("export-overlay").addEventListener("click", (e) => {
  e.stopPropagation();
});

// ============================================================================
// CROSS-BROWSER FULLSCREEN CONTROLLER (Chrome / Firefox / Safari — Tickets #24, #28)
// ============================================================================
const miniFsBtn = document.getElementById("mini-fs-btn");
const miniIconFsEnter = document.getElementById("mini-icon-fs-enter");
const miniIconFsExit = document.getElementById("mini-icon-fs-exit");

function getFullscreenElement() {
  return document.fullscreenElement || document.webkitFullscreenElement || null;
}
function isFullscreenSupported() {
  if (isTelegramMiniApp) return true;
  return !!(
    document.fullscreenEnabled ||
    document.webkitFullscreenEnabled ||
    document.documentElement.requestFullscreen ||
    document.documentElement.webkitRequestFullscreen
  );
}
function updateFullscreenUi() {
  const active = Boolean(getFullscreenElement() || (isTelegramMiniApp && tgFullscreenActive));
  if (miniIconFsEnter) miniIconFsEnter.style.display = active ? "none" : "block";
  if (miniIconFsExit) miniIconFsExit.style.display = active ? "block" : "none";
  scheduleResolutionCheck();
}
function toggleStageFullscreen() {
  if (!isFullscreenSupported()) return;
  if (isTelegramMiniApp) {
    postTelegramEvent(tgFullscreenActive ? "web_app_exit_fullscreen" : "web_app_request_fullscreen");
    return;
  }
  const fsEl = getFullscreenElement();
  if (!fsEl) {
    const root = document.documentElement;
    const req = root.requestFullscreen || root.webkitRequestFullscreen;
    if (req) {
      try {
        const pr = req.call(root);
        if (pr && typeof pr.catch === "function") pr.catch(() => {});
      } catch (_) {}
    }
  } else {
    const exit = document.exitFullscreen || document.webkitExitFullscreen;
    if (exit) {
      try {
        const pr = exit.call(document);
        if (pr && typeof pr.catch === "function") pr.catch(() => {});
      } catch (_) {}
    }
  }
}
if (miniFsBtn) {
  if (!isFullscreenSupported()) {
    miniFsBtn.style.display = "none";
  } else {
    miniFsBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleStageFullscreen();
    });
  }
}
document.addEventListener("fullscreenchange", updateFullscreenUi);
document.addEventListener("webkitfullscreenchange", updateFullscreenUi);

// ============================================================================
// AUTO-HIDING CONTROLS ON POINTER IDLE OR STAGE LEAVE (Ticket #20)
//   Hides progress bar, Play/Continue, Pause, From Start, Audio controls, Share,
//   and Hamburger button when pointer is outside stage or idle for 2.4 seconds.
// ============================================================================
const UI_IDLE_DELAY_MS = 2400;
const UI_LEAVE_DELAY_MS = 380;
let uiIdleTimer = null;
let pointerInsideUiOrStage = false;

function setUiIdle(idle) {
  if (idle && (drawerOpen || draggingBar || draggingVolume)) return;
  document.body.classList.toggle("ui-idle", idle);
}

function scheduleUiIdle(delayMs = UI_IDLE_DELAY_MS) {
  if (uiIdleTimer) clearTimeout(uiIdleTimer);
  uiIdleTimer = setTimeout(() => {
    if (!drawerOpen && !draggingBar && !draggingVolume) {
      setUiIdle(true);
    }
  }, delayMs);
}

function wakeUiControls(delayMs = UI_IDLE_DELAY_MS) {
  setUiIdle(false);
  if (!drawerOpen) scheduleUiIdle(delayMs);
  else if (uiIdleTimer) { clearTimeout(uiIdleTimer); uiIdleTimer = null; }
}

cardFrame.addEventListener("pointerenter", () => {
  pointerInsideUiOrStage = true;
  wakeUiControls(UI_IDLE_DELAY_MS);
});
cardFrame.addEventListener("pointerleave", (e) => {
  if (e.pointerType === "mouse" || !e.pointerType) {
    pointerInsideUiOrStage = false;
    scheduleUiIdle(UI_LEAVE_DELAY_MS);
  }
});
hamburgerBtn.addEventListener("pointerenter", () => {
  pointerInsideUiOrStage = true;
  wakeUiControls(UI_IDLE_DELAY_MS);
});
hamburgerBtn.addEventListener("pointerleave", () => {
  pointerInsideUiOrStage = false;
  if (!drawerOpen) scheduleUiIdle(UI_LEAVE_DELAY_MS);
});
if (themeCycleBtn) {
  themeCycleBtn.addEventListener("pointerenter", () => {
    pointerInsideUiOrStage = true;
    wakeUiControls(UI_IDLE_DELAY_MS);
  });
  themeCycleBtn.addEventListener("pointerleave", () => {
    pointerInsideUiOrStage = false;
    if (!drawerOpen) scheduleUiIdle(UI_LEAVE_DELAY_MS);
  });
}
window.addEventListener("pointermove", (e) => {
  const rect = cardFrame.getBoundingClientRect();
  const insideStageRect = e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom;
  if (insideStageRect) pointerInsideUiOrStage = true;
  if (pointerInsideUiOrStage || drawerOpen) wakeUiControls(UI_IDLE_DELAY_MS);
}, { passive: true });
window.addEventListener("pointerdown", () => wakeUiControls(UI_IDLE_DELAY_MS), { passive: true });
window.addEventListener("keydown", () => wakeUiControls(UI_IDLE_DELAY_MS), { passive: true });
document.addEventListener("mouseleave", () => {
  pointerInsideUiOrStage = false;
  if (!drawerOpen) scheduleUiIdle(220);
});
scheduleUiIdle(UI_IDLE_DELAY_MS);

function toggleDrawer(force) {
  drawerOpen = force !== undefined ? force : !drawerOpen;
  studioDrawer.classList.toggle("open", drawerOpen);
  hamburgerBtn.classList.toggle("open", drawerOpen);
  if (themeCycleBtn) themeCycleBtn.classList.toggle("drawer-hidden", drawerOpen);
  document.getElementById("ico-burger").style.display = drawerOpen ? "none" : "block";
  document.getElementById("ico-close").style.display = drawerOpen ? "block" : "none";
  if (drawerOpen) {
    setUiIdle(false);
    if (uiIdleTimer) { clearTimeout(uiIdleTimer); uiIdleTimer = null; }
  } else {
    if (typeof closeCustomDropdown === "function") closeCustomDropdown(false);
    scheduleUiIdle(UI_IDLE_DELAY_MS);
  }
}
hamburgerBtn.addEventListener("click", () => toggleDrawer());

function stepFrames(deltaFrames) {
  setPlaying(false, false);
  timelineT = clamp01(timelineT + deltaFrames / TOTAL_FRAMES);
  scrubber.value = timelineT.toFixed(4);
}

btnPlay.addEventListener("click", () => {
  if (!isPlaying && timelineT >= 0.999) timelineT = 0;
  setPlaying(!isPlaying, false);
});
document.getElementById("btn-prev-frame").addEventListener("click", () => stepFrames(-1));
document.getElementById("btn-next-frame").addEventListener("click", () => stepFrames(1));

scrubber.addEventListener("input", (e) => {
  setPlaying(false, false);
  timelineT = parseFloat(e.target.value);
});

document.querySelectorAll("[data-jump]").forEach(btn => {
  btn.addEventListener("click", () => {
    const targetT = parseFloat(btn.getAttribute("data-jump"));
    timelineT = targetT;
    scrubber.value = String(timelineT);
    // Keep playing when jumping into the neon double-blink ignition (0.905) or final idle loop (1.000)!
    setPlaying(targetT >= 0.900, false);
  });
});

document.getElementById("btn-speed").addEventListener("click", (e) => {
  speedMult = speedMult === 1.0 ? 0.5 : (speedMult === 0.5 ? 1.5 : 1.0);
  e.target.textContent = speedMult.toFixed(1) + "×";
});

document.getElementById("btn-xray").addEventListener("click", (e) => {
  xrayOn = !xrayOn;
  e.target.classList.toggle("active", xrayOn);
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("bird-scale-slider").addEventListener("input", (e) => {
  finalBirdScaleMult = Math.max(1.0, Math.min(1.5, parseFloat(e.target.value) || 1.0));
  document.getElementById("bird-scale-val").textContent = finalBirdScaleMult.toFixed(2) + "×";
  scheduleUrlParamsSync();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});
document.getElementById("bird-scale-slider").addEventListener("change", () => syncUrlParamsOnly());

function bindCompCheckbox(id, setter) {
  const el = document.getElementById(id);
  el.checked = false; // Explicitly OFF by default
  el.addEventListener("change", () => {
    setter(el.checked);
    if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
  });
}
bindCompCheckbox("chk-thirds",    v => { compThirds = v; });
bindCompCheckbox("chk-spiral",    v => { compSpiral = v; });
bindCompCheckbox("chk-triangles", v => { compTriangles = v; });
bindCompCheckbox("chk-safe",      v => { compSafe = v; });
bindCompCheckbox("chk-gray",      v => { compGray = v; });

// Initialize Developer Tools & Help accordions (collapsed by default) & optional Telemetry HUD checkbox (OFF by default unless ?telemetry=1)
if (elDevToolsDetails) {
  elDevToolsDetails.open = (params.get("devtools") === "1" || params.get("devtools") === "open");
}
const elHelpDetails = document.getElementById("help-details");
if (elHelpDetails) {
  elHelpDetails.open = (params.get("help") === "1" || params.get("help") === "open");
}
setTelemetryEnabled(telemetryOn, false);
if (elChkTelemetry) {
  elChkTelemetry.addEventListener("change", () => {
    setTelemetryEnabled(elChkTelemetry.checked, true);
  });
}

skinSelect.addEventListener("change", (e) => {
  currentSkinIdx = parseInt(e.target.value, 10) || 0;
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("wipe-select").addEventListener("change", (e) => {
  currentWipeType = VALID_WIPES.includes(e.target.value) ? e.target.value : "cone-smooth";
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("lang-select").addEventListener("change", (e) => {
  const prevIsDefault = isAnyDefaultGreeting(currentText);
  langPreference = normalizeLangPreference(e.target.value);
  currentLang = resolveEffectiveLang(langPreference);
  if (prevIsDefault) {
    currentText = getDefaultGreetingForLang(currentLang);
    if (textInput) textInput.value = currentText;
  }
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

function applyModePreferenceChange(nextPref) {
  modePreference = normalizeModePreference(nextPref);
  currentMode = resolveEffectiveMode(modePreference);
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
}

document.getElementById("mode-select").addEventListener("change", (e) => {
  applyModePreferenceChange(e.target.value);
});

if (themeCycleBtn) {
  themeCycleBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    applyModePreferenceChange(getNextModePreference(modePreference));
    wakeUiControls(UI_IDLE_DELAY_MS);
  });
}

document.getElementById("toggle-text-pos").addEventListener("click", () => {
  neonAlignMode = neonAlignMode === "on-line" ? "mid-line" : "on-line";
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("winter-bg-select").addEventListener("change", (e) => {
  currentWinterBg = VALID_WINTER_BGS.includes(e.target.value) ? e.target.value : "nano-side-expanse";
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("material-select").addEventListener("change", (e) => {
  currentMaterial = VALID_MATERIALS.includes(e.target.value) ? e.target.value : "frost-ice";
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("backing-select").addEventListener("change", (e) => {
  neonBackingMode = VALID_BACKINGS.includes(e.target.value) ? e.target.value : "contour";
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

document.getElementById("res-select").addEventListener("change", (e) => {
  resPreference = VALID_RES_MODES.includes(e.target.value) ? e.target.value : "auto";
  updateCanvasResolution(false);
  syncUrlAndUi();
  if (!isPlaying) renderScene(timelineT, overrideWallSec ?? (performance.now() / 1000));
});

textInput.addEventListener("input", (e) => {
  currentText = e.target.value;
  syncUrlAndUi();
});

// ============================================================================
// CUSTOM FLOWBITE-STYLE FLOATING ROUNDED DROPDOWNS FOR STUDIO SELECT CONTROLS
// ============================================================================
const customDropdowns = [];
const customDropdownById = new Map();
let activeOpenDropdown = null;

function buildDropdownSvg(pathMarkup, className) {
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("class", className);
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("aria-hidden", "true");
  svg.innerHTML = pathMarkup;
  return svg;
}

function setDropdownHighlight(dd, nextIdx) {
  if (!dd || !dd.items.length) return;
  const count = dd.items.length;
  let idx = ((nextIdx % count) + count) % count;
  for (let step = 0; step < count; step++) {
    const candidate = (idx + step) % count;
    if (!dd.items[candidate].disabled) {
      idx = candidate;
      break;
    }
  }
  dd.highlightIdx = idx;
  dd.items.forEach((btn, i) => {
    btn.classList.toggle("highlighted", i === idx);
  });
  const activeBtn = dd.items[idx];
  if (activeBtn && typeof activeBtn.scrollIntoView === "function") {
    activeBtn.scrollIntoView({ block: "nearest" });
  }
}

function moveDropdownHighlight(dd, delta) {
  if (!dd || !dd.items.length) return;
  const count = dd.items.length;
  const start = dd.highlightIdx >= 0 ? dd.highlightIdx : (dd.select.selectedIndex >= 0 ? dd.select.selectedIndex : 0);
  for (let step = 1; step <= count; step++) {
    const candidate = (start + delta * step + count * 2) % count;
    if (!dd.items[candidate].disabled) {
      setDropdownHighlight(dd, candidate);
      return;
    }
  }
}

function positionDropdownMenu(dd) {
  if (!dd) return;
  const GAP_PX = 7;
  const VIEWPORT_PAD = 8;
  const MIN_MENU_HEIGHT = 120;
  const rect = dd.trigger.getBoundingClientRect();
  const menuWidth = Math.min(Math.max(rect.width, 172), window.innerWidth - VIEWPORT_PAD * 2);
  dd.menu.style.width = `${Math.round(menuWidth)}px`;
  dd.menu.style.maxHeight = "";

  let left = rect.left;
  if (left + menuWidth > window.innerWidth - VIEWPORT_PAD) {
    left = rect.right - menuWidth;
  }
  left = Math.max(VIEWPORT_PAD, Math.min(left, window.innerWidth - VIEWPORT_PAD - menuWidth));

  const naturalHeight = Math.max(40, dd.menu.scrollHeight + 2);
  const spaceBelow = window.innerHeight - rect.bottom - GAP_PX - VIEWPORT_PAD;
  const spaceAbove = rect.top - GAP_PX - VIEWPORT_PAD;
  const shouldFlipUp = spaceBelow < naturalHeight && spaceAbove > spaceBelow;

  if (shouldFlipUp) {
    const maxH = Math.max(MIN_MENU_HEIGHT, Math.floor(spaceAbove));
    const renderedH = Math.min(naturalHeight, maxH);
    const top = Math.max(VIEWPORT_PAD, rect.top - GAP_PX - renderedH);
    dd.menu.classList.add("flip-up");
    dd.menu.style.top = `${Math.round(top)}px`;
    dd.menu.style.maxHeight = `${maxH}px`;
  } else {
    const maxH = Math.max(MIN_MENU_HEIGHT, Math.floor(spaceBelow));
    const top = rect.bottom + GAP_PX;
    dd.menu.classList.remove("flip-up");
    dd.menu.style.top = `${Math.round(top)}px`;
    dd.menu.style.maxHeight = `${maxH}px`;
  }
  dd.menu.style.left = `${Math.round(left)}px`;
}

function closeCustomDropdown(restoreFocus = false) {
  if (!activeOpenDropdown) return;
  const dd = activeOpenDropdown;
  activeOpenDropdown = null;
  dd.trigger.classList.remove("open");
  dd.trigger.setAttribute("aria-expanded", "false");
  dd.menu.classList.remove("open");
  dd.items.forEach((btn) => btn.classList.remove("highlighted"));
  dd.highlightIdx = -1;
  if (restoreFocus && !dd.trigger.disabled) {
    dd.trigger.focus();
  }
}

function selectDropdownIndex(dd, idx) {
  if (!dd || idx < 0 || idx >= dd.select.options.length) return;
  const opt = dd.select.options[idx];
  if (!opt || opt.disabled) return;
  const changed = dd.select.value !== opt.value;
  closeCustomDropdown(true);
  if (changed) {
    dd.select.value = opt.value;
    dd.select.dispatchEvent(new Event("change", { bubbles: true }));
  }
  syncCustomDropdown(dd);
  wakeUiControls(UI_IDLE_DELAY_MS);
}

function openCustomDropdown(dd) {
  if (!dd || dd.select.disabled) return;
  if (activeOpenDropdown && activeOpenDropdown !== dd) {
    closeCustomDropdown(false);
  }
  syncCustomDropdown(dd);
  positionDropdownMenu(dd);
  activeOpenDropdown = dd;
  dd.trigger.classList.add("open");
  dd.trigger.setAttribute("aria-expanded", "true");
  dd.menu.classList.add("open");
  const selectedIdx = dd.select.selectedIndex >= 0 ? dd.select.selectedIndex : 0;
  setDropdownHighlight(dd, selectedIdx);
  wakeUiControls(UI_IDLE_DELAY_MS);
}

function syncCustomDropdown(dd) {
  if (!dd) return;
  const { select, trigger, labelEl, listEl } = dd;
  trigger.disabled = !!select.disabled;
  trigger.title = select.title || "";
  if (select.disabled && activeOpenDropdown === dd) {
    closeCustomDropdown(false);
  }
  const selectedOpt = select.options[select.selectedIndex] || select.options[0];
  labelEl.textContent = selectedOpt ? selectedOpt.textContent : "";

  listEl.innerHTML = "";
  dd.items = [];
  for (let i = 0; i < select.options.length; i++) {
    const opt = select.options[i];
    const isSelected = opt.value === select.value;
    const itemBtn = document.createElement("button");
    itemBtn.type = "button";
    itemBtn.className = "ui-dd-item" + (isSelected ? " selected" : "");
    itemBtn.setAttribute("role", "option");
    itemBtn.setAttribute("aria-selected", isSelected ? "true" : "false");
    itemBtn.dataset.value = opt.value;
    itemBtn.disabled = !!opt.disabled;

    const itemLabel = document.createElement("span");
    itemLabel.className = "ui-dd-item-label";
    itemLabel.textContent = opt.textContent;
    itemBtn.appendChild(itemLabel);
    itemBtn.appendChild(buildDropdownSvg('<polyline points="20 6 9 17 4 12"/>', "ui-dd-check"));

    itemBtn.addEventListener("pointerenter", () => {
      if (!itemBtn.disabled) setDropdownHighlight(dd, i);
    });
    itemBtn.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      selectDropdownIndex(dd, i);
    });
    listEl.appendChild(itemBtn);
    dd.items.push(itemBtn);
  }
  if (activeOpenDropdown === dd) {
    positionDropdownMenu(dd);
  }
}

function syncAllCustomDropdowns() {
  for (const dd of customDropdowns) {
    syncCustomDropdown(dd);
  }
}

function initCustomDropdowns() {
  const selects = studioDrawer ? studioDrawer.querySelectorAll("select.ui-select") : [];
  selects.forEach((select) => {
    if (select.classList.contains("ui-select-enhanced")) return;
    const wrap = document.createElement("div");
    wrap.className = "ui-dd-wrap";
    if (select.classList.contains("mt-1")) {
      wrap.classList.add("mt-1");
      select.classList.remove("mt-1");
    }
    select.parentNode.insertBefore(wrap, select);
    wrap.appendChild(select);
    select.classList.add("ui-select-enhanced");
    select.tabIndex = -1;
    select.setAttribute("aria-hidden", "true");

    const menuId = `${select.id}-menu`;
    const trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "ui-dd-trigger";
    trigger.id = `${select.id}-trigger`;
    trigger.dataset.selectId = select.id;
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");
    trigger.setAttribute("aria-controls", menuId);

    const labelEl = document.createElement("span");
    labelEl.className = "ui-dd-label";
    trigger.appendChild(labelEl);
    trigger.appendChild(buildDropdownSvg('<polyline points="6 9 12 15 18 9"/>', "ui-dd-chevron"));
    wrap.appendChild(trigger);

    const menu = document.createElement("div");
    menu.className = "ui-dd-menu";
    menu.id = menuId;
    menu.setAttribute("role", "listbox");
    menu.dataset.selectId = select.id;
    const listEl = document.createElement("div");
    listEl.className = "ui-dd-list";
    menu.appendChild(listEl);
    document.body.appendChild(menu);

    const dd = { select, wrap, trigger, labelEl, menu, listEl, items: [], highlightIdx: -1 };
    customDropdowns.push(dd);
    customDropdownById.set(select.id, dd);

    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      if (activeOpenDropdown === dd) {
        closeCustomDropdown(false);
      } else {
        openCustomDropdown(dd);
      }
    });

    trigger.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        e.stopPropagation();
        if (activeOpenDropdown === dd) {
          if (dd.highlightIdx >= 0) selectDropdownIndex(dd, dd.highlightIdx);
          else closeCustomDropdown(true);
        } else {
          openCustomDropdown(dd);
        }
      } else if (e.key === "ArrowDown") {
        e.preventDefault();
        e.stopPropagation();
        if (activeOpenDropdown !== dd) openCustomDropdown(dd);
        else moveDropdownHighlight(dd, 1);
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        e.stopPropagation();
        if (activeOpenDropdown !== dd) openCustomDropdown(dd);
        else moveDropdownHighlight(dd, -1);
      } else if (e.key === "Home" && activeOpenDropdown === dd) {
        e.preventDefault();
        e.stopPropagation();
        setDropdownHighlight(dd, 0);
      } else if (e.key === "End" && activeOpenDropdown === dd) {
        e.preventDefault();
        e.stopPropagation();
        setDropdownHighlight(dd, dd.items.length - 1);
      } else if (e.key === "Escape" && activeOpenDropdown === dd) {
        e.preventDefault();
        e.stopPropagation();
        closeCustomDropdown(true);
      } else if (e.key === "Tab" && activeOpenDropdown === dd) {
        closeCustomDropdown(false);
      }
    });

    menu.addEventListener("pointerenter", () => {
      pointerInsideUiOrStage = true;
      wakeUiControls(UI_IDLE_DELAY_MS);
    });
    menu.addEventListener("pointermove", () => {
      pointerInsideUiOrStage = true;
      wakeUiControls(UI_IDLE_DELAY_MS);
    }, { passive: true });

    select.addEventListener("change", () => syncCustomDropdown(dd));
    syncCustomDropdown(dd);
  });

  document.addEventListener("pointerdown", (e) => {
    if (!activeOpenDropdown) return;
    if (e.target.closest(".ui-dd-menu") || e.target.closest(".ui-dd-wrap")) return;
    closeCustomDropdown(false);
  });

  if (studioDrawer) {
    studioDrawer.addEventListener("scroll", () => {
      if (activeOpenDropdown) closeCustomDropdown(false);
    }, { passive: true });
  }
  window.addEventListener("resize", () => {
    if (activeOpenDropdown) closeCustomDropdown(false);
  }, { passive: true });
}

initCustomDropdowns();

window.addEventListener("keydown", (e) => {
  const activeTag = document.activeElement?.tagName;
  if (activeOpenDropdown) {
    if (e.key === "Escape") {
      e.preventDefault();
      closeCustomDropdown(true);
      return;
    }
    if (e.key === "ArrowDown") {
      e.preventDefault();
      moveDropdownHighlight(activeOpenDropdown, 1);
      return;
    }
    if (e.key === "ArrowUp") {
      e.preventDefault();
      moveDropdownHighlight(activeOpenDropdown, -1);
      return;
    }
    if (e.key === "Home") {
      e.preventDefault();
      setDropdownHighlight(activeOpenDropdown, 0);
      return;
    }
    if (e.key === "End") {
      e.preventDefault();
      setDropdownHighlight(activeOpenDropdown, activeOpenDropdown.items.length - 1);
      return;
    }
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      if (activeOpenDropdown.highlightIdx >= 0) {
        selectDropdownIndex(activeOpenDropdown, activeOpenDropdown.highlightIdx);
      } else {
        closeCustomDropdown(true);
      }
      return;
    }
    if (e.key === "Tab") {
      closeCustomDropdown(false);
      return;
    }
  }
  if (e.key === "Escape") {
    if (isExportingVideo) { e.preventDefault(); exportCancelRequested = true; return; }
    if (drawerOpen) { e.preventDefault(); toggleDrawer(false); }
    return;
  }
  if (isExportingVideo) return;
  if (["INPUT", "TEXTAREA", "SELECT"].includes(activeTag)) return;
  if (document.activeElement && document.activeElement.closest(".ui-dd-trigger, .ui-dd-menu")) return;
  if (e.key === "ArrowLeft") {
    currentSkinIdx = (currentSkinIdx - 1 + SKINS.length) % SKINS.length;
    syncUrlAndUi();
  } else if (e.key === "ArrowRight") {
    currentSkinIdx = (currentSkinIdx + 1) % SKINS.length;
    syncUrlAndUi();
  } else if (e.key === "[") stepFrames(-1);
  else if (e.key === "]") stepFrames(1);
  else if (e.code === "KeyM" || e.key === "m" || e.key === "M") toggleDrawer();
  else if (e.code === "KeyD" || e.key === "d" || e.key === "D") setTelemetryEnabled(!telemetryOn, true);
  else if (e.code === "KeyS" || e.key === "s" || e.key === "S") handleMuteToggleAction();
  else if (e.code === "KeyR" || e.key === "r" || e.key === "R") replayFromStart();
  else if (e.code === "KeyF" || e.key === "f" || e.key === "F") toggleStageFullscreen();
  else if (e.key === " " || e.key === "MediaPlayPause") { e.preventDefault(); togglePlayFromCard(); }
  else if (e.key === "MediaPlay") { setPlaying(true, true); }
  else if (e.key === "MediaPause") { setPlaying(false, true); }
  else if (e.key === "Enter" && (!activeTag || activeTag === "BODY" || document.activeElement === cardFrame)) {
    // Smart TV remote OK/Enter key toggles Play/Pause when no specific UI button is focused
    e.preventDefault();
    togglePlayFromCard();
  }
});

let overrideWallSec = null;
window.__setProtoTime = (tVal, opts = {}) => {
  setPlaying(false, false);
  timelineT = clamp01(tVal);
  scrubber.value = String(timelineT);
  if (opts.xray !== undefined) {
    xrayOn = !!opts.xray;
    document.getElementById("btn-xray").classList.toggle("active", xrayOn);
  }
  if (opts.birdScale !== undefined) {
    finalBirdScaleMult = Math.max(1.0, Math.min(1.5, Number(opts.birdScale) || DEFAULT_BIRD_SCALE));
    syncUrlAndUi();
  }
  if (opts.wipe && VALID_WIPES.includes(opts.wipe)) {
    currentWipeType = opts.wipe;
    syncUrlAndUi();
  }
  if (opts.backing && VALID_BACKINGS.includes(opts.backing)) {
    neonBackingMode = opts.backing;
    syncUrlAndUi();
  }
  if (opts.winterBg && VALID_WINTER_BGS.includes(opts.winterBg)) {
    currentWinterBg = opts.winterBg;
    syncUrlAndUi();
  }
  if (opts.material && VALID_MATERIALS.includes(opts.material)) {
    currentMaterial = opts.material;
    syncUrlAndUi();
  }
  if (opts.parallaxX !== undefined || opts.parallaxY !== undefined) {
    overrideParallax = true;
    parallaxX = parallaxTargetX = Math.max(-1, Math.min(1, Number(opts.parallaxX) || 0));
    parallaxY = parallaxTargetY = Math.max(-1, Math.min(1, Number(opts.parallaxY) || 0));
    parallaxVelX = 0;
    parallaxVelY = 0;
  }
  if (opts.drawer !== undefined) {
    studioDrawer.classList.add("no-anim");
    toggleDrawer(!!opts.drawer);
    void studioDrawer.offsetWidth;
    studioDrawer.classList.remove("no-anim");
  }
  if (opts.skin) {
    const skKey = opts.skin === "bird1" ? "matisse" : opts.skin;
    const idx = SKINS.findIndex(s => s.key === skKey);
    if (idx >= 0) { currentSkinIdx = idx; syncUrlAndUi(); }
  }
  if (opts.lang) {
    const prevIsDefault = isAnyDefaultGreeting(currentText);
    langPreference = normalizeLangPreference(opts.lang);
    currentLang = resolveEffectiveLang(langPreference);
    if (prevIsDefault && opts.text === undefined) {
      currentText = getDefaultGreetingForLang(currentLang);
      textInput.value = currentText;
    }
    syncUrlAndUi();
  }
  if (opts.mode) {
    modePreference = normalizeModePreference(opts.mode);
    currentMode = resolveEffectiveMode(modePreference);
    syncUrlAndUi();
  }
  if (opts.text !== undefined) { currentText = opts.text; textInput.value = currentText; syncUrlAndUi(); }
  if (opts.thirds !== undefined) { compThirds = !!opts.thirds; document.getElementById("chk-thirds").checked = compThirds; }
  if (opts.spiral !== undefined) { compSpiral = !!opts.spiral; document.getElementById("chk-spiral").checked = compSpiral; }
  if (opts.triangles !== undefined) { compTriangles = !!opts.triangles; document.getElementById("chk-triangles").checked = compTriangles; }
  if (opts.safe !== undefined) { compSafe = !!opts.safe; document.getElementById("chk-safe").checked = compSafe; }
  if (opts.gray !== undefined) { compGray = !!opts.gray; document.getElementById("chk-gray").checked = compGray; }
  if (opts.devTools !== undefined && elDevToolsDetails) { elDevToolsDetails.open = !!opts.devTools; }
  if (opts.telemetry !== undefined) { setTelemetryEnabled(!!opts.telemetry, false); }
  overrideWallSec = opts.wallSec !== undefined ? opts.wallSec : null;
  renderScene(timelineT, overrideWallSec ?? 0.5);
};
window.__getNeonSnowStats = () => {
  syncNeonSnowCapTimings(false);
  let totalFines = 0;
  let totalClumps = 0;
  let bowlCount = 0;
  for (const c of NEON_SNOW_CAPS) {
    totalFines += c.fines.length;
    totalClumps += c.clumps.length;
    if (c.isBowl) bowlCount++;
  }
  return {
    count: NEON_SNOW_CAPS.length,
    bowlCount,
    totalFines,
    totalClumps,
    totalParticles: totalFines + totalClumps,
    maxTEnd: Number(neonSnowMaxTEnd.toFixed(4)),
    wipe: currentWipeType,
    mode: currentMode,
    text: currentText,
    caps: NEON_SNOW_CAPS.map((c) => ({
      cx: Math.round(c.cx),
      cy: Math.round(c.cy),
      w: Math.round(c.width),
      isBowl: !!c.isBowl,
      erodeDurSec: Number(c.erodeDurSec.toFixed(3)),
      tBlow: Number(c.tBlow.toFixed(4)),
      fines: c.fines.length,
      clumps: c.clumps.length
    }))
  };
};

// Initial boot: render UI & sprites without mutating the incoming URL (preserves clean '/', manual '?text=Hi', or '?card=...')
syncUrlAndUi(false);
renderScene(timelineT, 0);
const bootLoadingOverlay = document.getElementById("loading-overlay");
if (bootLoadingOverlay) bootLoadingOverlay.classList.add("canvas-painted");
let lastTs = performance.now();
function tick(now) {
  if (isExportingVideo) {
    lastTs = now;
    requestAnimationFrame(tick);
    return;
  }
  const rawDt = (now - lastTs) / 1000;
  if (rawDt > 0.001 && rawDt < 1.0) {
    const instFps = Math.min(240.0, 1.0 / rawDt);
    smoothedFps = lerp(smoothedFps, instFps, 0.12);
  }
  const dt = Math.min(0.05, Math.max(0, rawDt));
  lastTs = now;
  // Critically-damped spring integrator for silky 60fps parallax & smooth return to (0,0)!
  if (!overrideParallax) {
    const kSpring = 68.0;
    const cDamp = 16.5;
    const ax = (parallaxTargetX - parallaxX) * kSpring - parallaxVelX * cDamp;
    const ay = (parallaxTargetY - parallaxY) * kSpring - parallaxVelY * cDamp;
    parallaxVelX += ax * dt;
    parallaxVelY += ay * dt;
    parallaxX += parallaxVelX * dt;
    parallaxY += parallaxVelY * dt;
    if (Math.abs(parallaxTargetX - parallaxX) < 0.0004 && Math.abs(parallaxVelX) < 0.0004) {
      parallaxX = parallaxTargetX; parallaxVelX = 0;
    }
    if (Math.abs(parallaxTargetY - parallaxY) < 0.0004 && Math.abs(parallaxVelY) < 0.0004) {
      parallaxY = parallaxTargetY; parallaxVelY = 0;
    }
  }
  const prevT = timelineT;
  if (isPlaying && ASSET_LOADER.ready) {
    overrideWallSec = null;
    timelineT += (dt * speedMult) / DURATION_SEC;
    if (timelineT >= 1.0) timelineT = 1.0;
    if (drawerOpen) scrubber.value = timelineT.toFixed(4);
  }
  stepCardAudioEngine(prevT, timelineT, dt);
  renderScene(timelineT, overrideWallSec !== null ? overrideWallSec : (now / 1000));
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
</script>
</body>
</html>
"""


def compile_tailwind_css() -> str:
    cached_css = ASSETS_DIR / "compiled_tailwind.css"
    scan_html = ASSETS_DIR / "_tailwind_content.html"
    input_css = STYLES_DIR / "panel.tailwind.css"
    config_js = ROOT_DIR / "tailwind.config.js"
    html_only = html_template.rsplit("<script>", 1)[0]
    scan_html.write_text(html_only, encoding="utf-8")
    try:
        subprocess.run(
            [
                "npx",
                "--yes",
                "tailwindcss@3",
                "-c",
                str(config_js),
                "-i",
                str(input_css),
                "-o",
                str(cached_css),
                "--minify",
            ],
            cwd=str(ROOT_DIR),
            check=True,
            capture_output=True,
            text=True,
            timeout=45,
        )
    except Exception as exc:
        if not cached_css.exists():
            raise RuntimeError(f"Tailwind compilation failed and no cached CSS exists: {exc}") from exc
        print("Warning: using cached compiled_tailwind.css:", exc)
    finally:
        scan_html.unlink(missing_ok=True)
    return cached_css.read_text(encoding="utf-8").strip()


app_version = resolve_app_version()
tailwind_css = compile_tailwind_css()
final_html = (
    html_template.replace("__TAILWIND_CSS__", tailwind_css)
    .replace("__BUNDLE_JSON__", bundle_js)
    .replace("__APP_VERSION__", app_version)
)
out_path = ROOT_DIR / "index.html"
out_path.write_text(final_html, encoding="utf-8")
print("Wrote", out_path, "version:", app_version, "size:", round(out_path.stat().st_size / 1024, 1), "KB")
