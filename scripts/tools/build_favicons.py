"""Generate responsive SVG and PNG/ICO site favicons from the rigged bird bundle.

Builds:
  - favicon.svg (3-tier responsive SVG: Option B bird + sky snowflake + envelope seal above 192px,
    Option C bird + snow dots + envelope seal at 65-192px, crisp 60-degree crystal snowflake at <= 64px)
  - icon-512.png (large tier), apple-touch-icon.png (180x180 medium tier), and multi-size favicon.ico
    (16/32/48 small tier) when --rasterize is passed (uses headless Chromium via agent-browser + Pillow).
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import subprocess
from pathlib import Path

from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[2]
BUNDLE_PATH = ROOT_DIR / "scripts" / "assets" / "proto_bundle_v4.json"

NORDIC_ICON_MAP: dict[str, str] = {
    "#da2c1e": "#96223a",
    "#e43f24": "#ad2e46",
    "#f1aa2a": "#efd08e",
    "#f1c56d": "#fff6dc",
    "#c1993a": "#c79e55",
    "#ffffdb": "#ffffff",
    "#205f69": "#113d3c",
    "#19357f": "#0d1e42",
    "#2a5f8a": "#2c5680",
    "#7f655e": "#443d50",
    "#66395f": "#2d1f42",
}

DORSAL_PATH = "M 70 -73.5 C 44 -71.5, 10 -66, -24 -45 C -50 -29, -68 -5, -82 28 L -46 10 L 20 -38 L 70 -54 Z"
DORSAL_SPINE_OUTLINE = "M 70 -73.5 C 44 -71.5, 10 -66, -24 -45 C -50 -29, -68 -5, -82 28"


def map_icon_color(hex_col: str) -> str:
    return NORDIC_ICON_MAP.get(hex_col, hex_col)


def pts_to_quadratic_d(pts: list[list[float]]) -> str:
    if len(pts) < 2:
        return ""
    parts = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(1, len(pts) - 1):
        mx = 0.5 * (pts[i][0] + pts[i + 1][0])
        my = 0.5 * (pts[i][1] + pts[i + 1][1])
        parts.append(f"Q {pts[i][0]:.1f} {pts[i][1]:.1f} {mx:.1f} {my:.1f}")
    parts.append(f"L {pts[-1][0]:.1f} {pts[-1][1]:.1f}")
    return " ".join(parts)


def build_svg_markup(lod: str = "responsive") -> str:
    bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
    skin = bundle["skins"]["bird1"]

    undercoat_paths = [f'<path d="{DORSAL_PATH}"/>']
    for bone_key in ("body", "head"):
        for sh in skin[bone_key]:
            if sh.get("undercoat"):
                undercoat_paths.append(f'<path d="{sh["d"]}"/>')

    fill_paths = [f'<path d="{DORSAL_PATH}" fill="#113d3c"/>']
    for sh in skin["body"]:
        fill_paths.append(f'<path d="{sh["d"]}" fill="{map_icon_color(sh["fill"])}"/>')
    for part_pred in (
        lambda s: s.get("part") not in ("beak", "face"),
        lambda s: s.get("part") == "beak",
        lambda s: s.get("part") == "face",
    ):
        for sh in skin["head"]:
            if part_pred(sh):
                fill_paths.append(f'<path d="{sh["d"]}" fill="{map_icon_color(sh["fill"])}"/>')

    outline_paths = [f'<path d="{DORSAL_SPINE_OUTLINE}"/>']
    for curve in bundle["mitosis_transitions"][4]["curves"]:
        if curve["bone"] in ("head", "body"):
            d_str = pts_to_quadratic_d(curve["p1"])
            if d_str:
                outline_paths.append(f'<path d="{d_str}"/>')

    undercoats_svg = "\n        ".join(undercoat_paths)
    fills_svg = "\n        ".join(fill_paths)
    outlines_svg = "\n        ".join(outline_paths)

    if lod == "responsive":
        style_block = """  <style>
    .lod-bird { display: inline; }
    .lod-large-only { display: inline; }
    .lod-medium-only { display: none; }
    .lod-small { display: none; }
    @media (max-width: 192px), (max-height: 192px) {
      .lod-large-only { display: none; }
      .lod-medium-only { display: inline; }
    }
    @media (max-width: 64px), (max-height: 64px) {
      .lod-bird { display: none; }
      .lod-large-only { display: none; }
      .lod-medium-only { display: none; }
      .lod-small { display: inline; }
    }
  </style>"""
    elif lod == "large":
        style_block = (
            "  <style>.lod-bird, .lod-large-only { display: inline; } "
            ".lod-medium-only, .lod-small { display: none; }</style>"
        )
    elif lod == "medium":
        style_block = (
            "  <style>.lod-bird, .lod-medium-only { display: inline; } "
            ".lod-large-only, .lod-small { display: none; }</style>"
        )
    else:
        style_block = (
            "  <style>.lod-bird, .lod-large-only, .lod-medium-only { display: none; } "
            ".lod-small { display: inline; }</style>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
{style_block}
  <defs>
    <clipPath id="cardLeft">
      <rect x="0" y="0" width="256" height="512"/>
    </clipPath>
    <clipPath id="cardRight">
      <rect x="256" y="0" width="256" height="512"/>
    </clipPath>
    <clipPath id="cardClip">
      <path d="M 90 32 H 422 A 10 10 0 0 1 432 42 V 360 H 80 V 42 A 10 10 0 0 1 90 32 Z"/>
    </clipPath>
    <clipPath id="envBodyClip">
      <path d="M 50 224 A 12 12 0 0 1 62 212 H 66 L 256 334 L 446 212 H 450
               A 12 12 0 0 1 462 224 V 472 A 12 12 0 0 1 450 484 H 62 A 12 12 0 0 1 50 472 Z"/>
    </clipPath>
    <clipPath id="envRectClip">
      <rect x="50" y="212" width="412" height="272" rx="12"/>
    </clipPath>
    <g id="arm">
      <line x1="256" y1="184" x2="256" y2="94"/>
      <polyline points="234.8,125.8 256,138 277.2,125.8"/>
    </g>
    <g id="snowflake" fill="none" stroke-width="15.5" stroke-linecap="round" stroke-linejoin="round">
      <use href="#arm"/>
      <use href="#arm" transform="rotate(60 256 184)"/>
      <use href="#arm" transform="rotate(120 256 184)"/>
      <use href="#arm" transform="rotate(180 256 184)"/>
      <use href="#arm" transform="rotate(240 256 184)"/>
      <use href="#arm" transform="rotate(300 256 184)"/>
    </g>
  </defs>

  <!-- 1. Open Envelope Back Pocket -->
  <rect x="50" y="212" width="412" height="272" rx="12" fill="#006F33"/>

  <!-- 2. Folded Greeting Card in Rich Saturated Neon-Sign Orange -->
  <path d="M 90 32 H 256 V 360 H 80 V 42 A 10 10 0 0 1 90 32 Z" fill="#FF7A00"/>
  <path d="M 256 32 H 422 A 10 10 0 0 1 432 42 V 360 H 256 Z" fill="#C64E00"/>

  <!-- 3A-sky. Winter Sky Accents on the Orange Card (Large: flake + dots; Medium: crisp dots) -->
  <g class="lod-large-only" clip-path="url(#cardClip)">
    <g transform="translate(136 92) scale(0.27) rotate(10) translate(-256 -178)" opacity="0.94">
      <use href="#snowflake" stroke="#FFFFFF"/>
    </g>
    <circle cx="398" cy="76" r="8.5" fill="#FFF7ED" opacity="0.92"/>
    <circle cx="342" cy="276" r="8.0" fill="#FFF7ED" opacity="0.90"/>
  </g>
  <g class="lod-medium-only" clip-path="url(#cardClip)">
    <circle cx="134" cy="88" r="9.0" fill="#FFFFFF" opacity="0.92"/>
    <circle cx="394" cy="78" r="8.0" fill="#FFF7ED" opacity="0.88"/>
    <circle cx="342" cy="276" r="8.0" fill="#FFF7ED" opacity="0.88"/>
  </g>

  <!-- 3A. Large & Medium Icons (> 64px): Right-Facing Nordic Bird Profile -->
  <g class="lod-bird" clip-path="url(#cardClip)">
    <g transform="translate(132 272) scale(1.60) rotate(-30)">
      <g fill="#FFFFFF" stroke="#FFFFFF" stroke-width="4.2" stroke-linejoin="round" stroke-linecap="round">
        {undercoats_svg}
      </g>
      <g>
        {fills_svg}
      </g>
      <g fill="none" stroke="#F8FAFC" stroke-width="1.95"
         stroke-linecap="round" stroke-linejoin="round" opacity="0.92">
        {outlines_svg}
      </g>
    </g>
  </g>

  <!-- 3B. Small Tab Icon (<= 64px): High-Contrast Crystal Snowflake -->
  <g class="lod-small">
    <use href="#snowflake" stroke="#FFFFFF" clip-path="url(#cardLeft)"/>
    <use href="#snowflake" stroke="#E5E8EC" clip-path="url(#cardRight)"/>
  </g>

  <!-- 4. Envelope Front Flaps Clipped Below the V-Mouth -->
  <g clip-path="url(#envBodyClip)">
    <polygon points="50,212 270,354 50,484" fill="#009444"/>
    <polygon points="462,212 242,354 462,484" fill="#009444"/>
    <polygon points="46,486 256,296 466,486" fill="#04823A"
             stroke="#006F33" stroke-width="14" stroke-linejoin="round"/>
  </g>

  <!-- 5. Crisp V-Mouth Rim & Outer Envelope Frame -->
  <g clip-path="url(#envRectClip)" fill="none" stroke="#006F33"
     stroke-width="14" stroke-linejoin="round" stroke-linecap="round">
    <polyline points="54,214 256,336 458,214"/>
    <path d="M 57 214 V 477 H 455 V 214"/>
  </g>

  <!-- 6. Winter Snowflake Seal on the Lower Green Envelope Flap -->
  <g class="lod-large-only">
    <g transform="translate(256 412) scale(0.45) translate(-256 -178)" opacity="0.94">
      <use href="#snowflake" stroke="#ECFDF5"/>
    </g>
  </g>
  <g class="lod-medium-only">
    <g transform="translate(256 412) scale(0.48) translate(-256 -178)" opacity="0.96">
      <use href="#snowflake" stroke="#ECFDF5"/>
    </g>
  </g>
</svg>
"""


def rasterize_svg_via_agent_browser(svg_markup: str, session_name: str) -> Image.Image:
    b64_svg = base64.b64encode(svg_markup.encode("utf-8")).decode("ascii")
    js_expr = (
        "new Promise((resolve, reject) => {"
        " const img = new Image();"
        " img.onload = () => {"
        "   const c = document.createElement('canvas'); c.width = 1024; c.height = 1024;"
        "   c.getContext('2d').drawImage(img, 0, 0, 1024, 1024);"
        "   resolve(c.toDataURL('image/png'));"
        " };"
        " img.onerror = reject;"
        f" img.src = 'data:image/svg+xml;base64,{b64_svg}';"
        "})"
    )
    try:
        subprocess.run(
            ["agent-browser", "--session", session_name, "open", "about:blank"],
            check=True,
            capture_output=True,
            text=True,
        )
        proc = subprocess.run(
            ["agent-browser", "--session", session_name, "eval", js_expr],
            check=True,
            capture_output=True,
            text=True,
        )
        b64_png = proc.stdout.strip().split("base64,", 1)[1].rstrip("\"' \n")
        return Image.open(io.BytesIO(base64.b64decode(b64_png))).convert("RGBA")
    finally:
        subprocess.run(
            ["agent-browser", "--session", session_name, "close"],
            check=False,
            capture_output=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build favicon.svg and optional PNG/ICO site icons.")
    parser.add_argument(
        "--rasterize",
        action="store_true",
        help="Also rasterize icon-512.png, apple-touch-icon.png, and favicon.ico via agent-browser.",
    )
    args = parser.parse_args()

    svg_out = ROOT_DIR / "favicon.svg"
    svg_markup = build_svg_markup(lod="responsive")
    svg_out.write_text(svg_markup, encoding="utf-8")
    print(f"Wrote {svg_out} ({len(svg_markup) / 1024:.1f} KB)")

    if args.rasterize:
        large_1024 = rasterize_svg_via_agent_browser(
            build_svg_markup(lod="large"),
            "build-favicons-large",
        )
        large_1024.resize((512, 512), Image.Resampling.LANCZOS).save(ROOT_DIR / "icon-512.png")

        medium_1024 = rasterize_svg_via_agent_browser(
            build_svg_markup(lod="medium"),
            "build-favicons-medium",
        )
        medium_1024.resize((180, 180), Image.Resampling.LANCZOS).save(ROOT_DIR / "apple-touch-icon.png")

        snow_1024 = rasterize_svg_via_agent_browser(
            build_svg_markup(lod="small"),
            "build-favicons-small",
        )
        snow_1024.resize((48, 48), Image.Resampling.LANCZOS).save(
            ROOT_DIR / "favicon.ico",
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48)],
        )
        print("Rasterized icon-512.png, apple-touch-icon.png, and favicon.ico")


if __name__ == "__main__":
    main()
