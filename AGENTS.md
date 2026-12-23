# AGENTS.md

## Build & Source of Truth

- `index.html` and `scripts/assets/compiled_tailwind.css` are **generated artifacts**. Edit `scripts/build_card.py` and `scripts/styles/panel.tailwind.css`, then rebuild via `uv`:
  ```bash
  uv run scripts/build_card.py
  ```
- Offline asset generators and audio mastering scripts live in `scripts/process_audio.py` and `scripts/tools/`. Lint and format-check Python scripts with `uv run ruff check scripts && uv run ruff format --check scripts`.

## Runtime & Rendering Invariants

- **Static & `file://` execution:** Keep the card working both on static HTTPS subpaths (GitHub Pages) and when opened directly via `file://`. Use relative `./data/...` paths and degrade gracefully whenever browser APIs require an HTTP/HTTPS origin.
- **Platform-aware Canvas 2D (`willReadFrequently: true` on Linux Desktop only):** Pass `{ willReadFrequently: true }` only on Linux desktop (`shouldUseLinuxDesktopCpuCanvas()`) to avoid Chromium Wayland/NVIDIA `Accelerated 2D Canvas` DMA-BUF tile corruption while letting Android phones/tablets, iOS/iPadOS, macOS, and Windows use native hardware-accelerated GPU Canvas 2D. Keep `getImageData` / `toDataURL` out of the live animation loop.
- **Resolution ceiling:** Keep `Auto` mode capped at `2K (2560×1440)` across desktop, mobile, and tablet browsers (`1K–2K, 4K+ → 2K`) without mid-playback `canvas.width`/`height` switching. Manual `4K` and `5K` tiers stay inside `Developer tools`.
- **Scene anchors:** Preserve the perched bird's talon lock on the right-edge bough across the `1.00× – 1.50×` scale slider (defaults: `1.20×`, `nordic-soul` palette, `nano-side-expanse` Act II backdrop).

## Language & Localization

- **Code comments:** Write all comments across Python, JavaScript, HTML, and CSS strictly in **English**.
- **UI localization:** Update all 5 locales in `I18N` (`eng-us`, `ru-ru`, `fr-fr`, `ch-ch`, `es-es`) whenever adding or modifying user-facing UI text.
- **Documentation:** Maintain `README.md` and `docs/idea.md` in English, and `README.ru.md` and `docs/idea.ru.md` in Russian.

## Verification & Commits

1. Run `uv run scripts/build_card.py` and `uv run ruff check scripts`.
2. Verify affected timeline frames (`t` / frame `#`) in a browser across both `day` and `night` modes with zero console errors.
3. Format commit messages and PR titles using **Conventional Commits** (`feat(scope): ...`, `fix(scope): ...`, `perf(scope): ...`, etc.).

## Context Pointers

- **Storyboard, choreography timestamps, 5-plane depth order, and URL parameters:** read [`docs/idea.md`](docs/idea.md) (Russian: [`docs/idea.ru.md`](docs/idea.ru.md)).
- **Contribution workflow, AI-Assisted Contribution Policy, and commit rules:** read [`CONTRIBUTING.md`](CONTRIBUTING.md).
