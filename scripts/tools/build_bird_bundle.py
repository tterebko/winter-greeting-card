"""Offline bird vectorization, 7-bone rigging, and anchored Bezier morphing pipeline.

Rebuilds `scripts/assets/proto_bundle_v4.json` (and `wrap-512.webp`) from raw design drafts in `data/images/`:
  1. Centerline skeletonization (Zhang-Suen thinning + spur pruning + Ramer-Douglas-Peucker)
     across `bird01.webp .. bird06.webp`.
  2. Color quantization and layered silhouette-undercoat polygon tracing across the 7 skeletal bones
     (`legs_back`, `wing_right`, `tail`, `legs`, `body`, `head`, `wing_left`)
     from `data/images/birds-coloring/`.
  3. Root-hinged causal line morphing (`mitosis_transitions` 1->2 .. 5->6) so every child contour
     buds directly out of its nearest parent curve without detached mid-air lines.
"""

from __future__ import annotations

import json
import math
from collections import deque
from collections.abc import Callable
from pathlib import Path
from typing import Any

from PIL import Image, ImageFilter

ROOT_DIR = Path(__file__).resolve().parents[2]
IMAGES_DIR = ROOT_DIR / "data" / "images"
COLORING_DIR = IMAGES_DIR / "birds-coloring"
OUT_BUNDLE = ROOT_DIR / "scripts" / "assets" / "proto_bundle_v4.json"

W0, H0 = 864, 1152
S_B = 0.70
OY = 290.0
N_PTS = 28
N_DENSE = 110
BONE_NAMES = ["legs_back", "wing_right", "tail", "legs", "body", "head", "wing_left"]
PERCHED_BONE_NAMES = ["legs_back", "tail", "legs", "body", "head", "wing_left"]

# Perched rig (bird07) scale S_B7=0.46 matches bird06's crown-to-foot height (275 local units) 1:1,
# and origin (520.37, 505.87) centers the torso at (0,0) with foot-sole midpoint at (-5.0, +135.3).
S_B7 = 0.46
O7_X = 520.37
O7_Y = 505.87
PERCHED_FAR_LEG_DX = 8
PERCHED_FAR_LEG_DY = 33

CANONICAL_BIRD1_PALETTE: list[tuple[str, tuple[int, int, int]]] = [
    ("#19357f", (25, 53, 127)),
    ("#205f69", (32, 95, 105)),
    ("#2a5f8a", (42, 95, 138)),
    ("#66395f", (102, 57, 95)),
    ("#7f655e", (127, 101, 94)),
    ("#c1993a", (193, 153, 58)),
    ("#da2c1e", (218, 44, 30)),
    ("#e43f24", (228, 63, 36)),
    ("#f1aa2a", (241, 170, 42)),
    ("#f1c56d", (241, 197, 109)),
    ("#ffffdb", (255, 255, 219)),
]

CANONICAL_BRIGHT_PALETTE: list[tuple[str, tuple[int, int, int]]] = [
    ("#18173f", (24, 23, 63)),
    ("#22265c", (34, 38, 92)),
    ("#2a4494", (42, 68, 148)),
    ("#3e62b5", (62, 98, 181)),
    ("#5c2356", (92, 35, 86)),
    ("#7d3866", (125, 56, 102)),
    ("#19858f", (25, 133, 143)),
    ("#2ca6ad", (44, 166, 173)),
    ("#8d7cc2", (141, 124, 194)),
    ("#e85838", (232, 88, 56)),
    ("#f08c5b", (240, 140, 91)),
    ("#c8ca44", (200, 202, 68)),
]

CANONICAL_NEUTRAL_PALETTE: list[tuple[str, tuple[int, int, int]]] = [
    ("#1c153d", (28, 21, 61)),
    ("#261f54", (38, 31, 84)),
    ("#283578", (40, 53, 120)),
    ("#2e4ba0", (46, 75, 160)),
    ("#4669bf", (70, 105, 191)),
    ("#5d3c78", (93, 60, 120)),
    ("#8673b8", (134, 115, 184)),
    ("#2ea8b5", (46, 168, 181)),
    ("#e8543e", (232, 84, 62)),
    ("#f28668", (242, 134, 104)),
]


def to_perched_local(pt: tuple[float, float]) -> tuple[float, float]:
    return (round((pt[0] - O7_X) * S_B7, 1), round((pt[1] - O7_Y) * S_B7, 1))


def to_local(pt: tuple[float, float]) -> tuple[float, float]:
    return (round((pt[0] - 515.0) * S_B, 1), round((pt[1] - 545.0) * S_B, 1))


def to_local_exact(pt: tuple[float, float]) -> tuple[float, float]:
    return ((pt[0] - 515.0) * S_B, (pt[1] - 545.0) * S_B)


def tx_mir(pt: tuple[float, float]) -> tuple[float, float]:
    return (round(960.0 - (pt[0] - 443.0) * S_B, 1), round(OY + pt[1] * S_B, 1))


# ============================================================================
# 1. ZHANG-SUEN CENTERLINE THINNING & POLYLINE TRACING (bird01..06.webp)
# ============================================================================
def zhang_suen_thinning(mask: bytearray, w: int, h: int) -> set[int]:
    fg: set[int] = set()
    for y in range(1, h - 1):
        row = y * w
        for x in range(1, w - 1):
            if mask[row + x]:
                fg.add(row + x)

    d_n, d_ne, d_e, d_se = -w, -w + 1, 1, w + 1
    d_s, d_sw, d_w, d_nw = w, w - 1, -1, -w - 1

    changed = True
    iters = 0
    while changed and iters < 50:
        changed = False
        iters += 1
        for step in (0, 1):
            to_remove: list[int] = []
            for idx in fg:
                p2, p3, p4, p5 = mask[idx + d_n], mask[idx + d_ne], mask[idx + d_e], mask[idx + d_se]
                p6, p7, p8, p9 = mask[idx + d_s], mask[idx + d_sw], mask[idx + d_w], mask[idx + d_nw]
                b_cnt = p2 + p3 + p4 + p5 + p6 + p7 + p8 + p9
                if b_cnt < 2 or b_cnt > 6:
                    continue
                if step == 0:
                    if p2 * p4 * p6 != 0 or p4 * p6 * p8 != 0:
                        continue
                elif p2 * p4 * p8 != 0 or p2 * p6 * p8 != 0:
                    continue
                transitions = (
                    (p2 == 0 and p3 == 1)
                    + (p3 == 0 and p4 == 1)
                    + (p4 == 0 and p5 == 1)
                    + (p5 == 0 and p6 == 1)
                    + (p6 == 0 and p7 == 1)
                    + (p7 == 0 and p8 == 1)
                    + (p8 == 0 and p9 == 1)
                    + (p9 == 0 and p2 == 1)
                )
                if transitions == 1:
                    to_remove.append(idx)
            if to_remove:
                changed = True
                for idx in to_remove:
                    mask[idx] = 0
                    fg.discard(idx)
    return fg


def build_adj(fg: set[int], w: int, h: int) -> dict[int, list[int]]:
    nbr_offs = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
    adj: dict[int, list[int]] = {}
    for idx in fg:
        x, y = idx % w, idx // w
        nbs: list[int] = []
        for dx, dy in nbr_offs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h:
                nidx = ny * w + nx
                if nidx in fg:
                    nbs.append(nidx)
        adj[idx] = nbs

    for idx, nbs in list(adj.items()):
        x, y = idx % w, idx // w
        cardinals = {(n % w - x, n // w - y) for n in nbs if abs(n % w - x) + abs(n // w - y) == 1}
        adj[idx] = [
            n
            for n in nbs
            if not (
                abs(n % w - x) == 1
                and abs(n // w - y) == 1
                and ((n % w - x, 0) in cardinals or (0, n // w - y) in cardinals)
            )
        ]
    return adj


def prune_spurs(fg: set[int], w: int, h: int, max_spur_len: int = 14) -> set[int]:
    for _ in range(4):
        adj = build_adj(fg, w, h)
        endpoints = [u for u, nbs in adj.items() if len(nbs) == 1]
        removed_any = False
        for ep in endpoints:
            if ep not in adj or len(adj[ep]) != 1:
                continue
            chain = [ep]
            prev, cur = ep, adj[ep][0]
            while len(chain) <= max_spur_len and cur in adj and len(adj[cur]) == 2:
                chain.append(cur)
                n0, n1 = adj[cur]
                prev, cur = cur, (n1 if n0 == prev else n0)
            if len(chain) <= max_spur_len and cur in adj and len(adj[cur]) >= 3:
                for node in chain:
                    fg.discard(node)
                removed_any = True
        if not removed_any:
            break
    return fg


def trace_skeleton_paths(fg: set[int], w: int, h: int) -> list[list[tuple[int, int]]]:
    adj = build_adj(fg, w, h)
    visited_edges: set[tuple[int, int]] = set()
    polylines: list[list[tuple[int, int]]] = []
    starts = [u for u, nbs in adj.items() if len(nbs) != 2]
    starts.sort(key=lambda u: (len(adj[u]), u))

    def walk(u: int, v: int) -> list[tuple[int, int]] | None:
        edge = (min(u, v), max(u, v))
        if edge in visited_edges:
            return None
        visited_edges.add(edge)
        pts = [(u % w, u // w), (v % w, v // w)]
        prev, cur = u, v
        while len(adj[cur]) == 2:
            n0, n1 = adj[cur]
            nxt = n1 if n0 == prev else n0
            e2 = (min(cur, nxt), max(cur, nxt))
            if e2 in visited_edges:
                break
            visited_edges.add(e2)
            pts.append((nxt % w, nxt // w))
            prev, cur = cur, nxt
        return pts

    for u in starts:
        for v in adj[u]:
            poly = walk(u, v)
            if poly and len(poly) >= 4:
                polylines.append(poly)

    for u, nbs in adj.items():
        if len(nbs) == 2:
            for v in nbs:
                poly = walk(u, v)
                if poly and len(poly) >= 4:
                    polylines.append(poly)
    return polylines


def rdp(pts: list[tuple[float, float]], eps: float) -> list[tuple[float, float]]:
    if len(pts) <= 2:
        return pts
    x1, y1 = pts[0]
    x2, y2 = pts[-1]
    dx, dy = x2 - x1, y2 - y1
    denom = math.hypot(dx, dy)
    max_d, idx = -1.0, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = (
            math.hypot(px - x1, py - y1)
            if denom < 1e-6
            else abs(dy * px - dx * py + x2 * y1 - y2 * x1) / denom
        )
        if d > max_d:
            max_d, idx = d, i
    if max_d > eps:
        return rdp(pts[: idx + 1], eps)[:-1] + rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


def smooth_pts(pts: list[tuple[int, int]], passes: int = 3) -> list[tuple[float, float]]:
    cur: list[tuple[float, float]] = [(float(x), float(y)) for x, y in pts]
    closed = len(cur) > 4 and math.hypot(cur[0][0] - cur[-1][0], cur[0][1] - cur[-1][1]) <= 2.5
    for _ in range(passes):
        if len(cur) <= 3:
            break
        if closed:
            pts_c = cur[:-1]
            m = len(pts_c)
            nxt = [
                (
                    0.25 * pts_c[(i - 1) % m][0] + 0.5 * pts_c[i][0] + 0.25 * pts_c[(i + 1) % m][0],
                    0.25 * pts_c[(i - 1) % m][1] + 0.5 * pts_c[i][1] + 0.25 * pts_c[(i + 1) % m][1],
                )
                for i in range(m)
            ]
            nxt.append(nxt[0])
            cur = nxt
        else:
            nxt = [cur[0]]
            for i in range(1, len(cur) - 1):
                nxt.append(
                    (
                        0.25 * cur[i - 1][0] + 0.5 * cur[i][0] + 0.25 * cur[i + 1][0],
                        0.25 * cur[i - 1][1] + 0.5 * cur[i][1] + 0.25 * cur[i + 1][1],
                    )
                )
            nxt.append(cur[-1])
            cur = nxt
    return cur


def pts_to_bezier(pts: list[tuple[float, float]], tension: float = 0.20, close: bool = False) -> str:
    if len(pts) < 2:
        return ""
    if len(pts) == 2:
        return f"M {pts[0][0]:.1f} {pts[0][1]:.1f} L {pts[1][0]:.1f} {pts[1][1]:.1f}"
    parts = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    parts.append(bezier_segments_only(pts, tension=tension))
    if close:
        parts.append("Z")
    return " ".join(parts)


def bezier_segments_only(pts: list[tuple[float, float]], tension: float = 0.20) -> str:
    out: list[str] = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        c1x = p1[0] + (p2[0] - p0[0]) * tension
        c1y = p1[1] + (p2[1] - p0[1]) * tension
        c2x = p2[0] - (p3[0] - p1[0]) * tension
        c2y = p2[1] - (p3[1] - p1[1]) * tension
        out.append(f"C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {p2[0]:.1f} {p2[1]:.1f}")
    return " ".join(out)


def extract_stage_strokes() -> dict[str, dict[str, Any]]:
    summary: dict[str, dict[str, Any]] = {}
    for stage in range(1, 7):
        src_path = IMAGES_DIR / f"bird0{stage}.webp"
        if not src_path.exists():
            raise FileNotFoundError(
                f"Missing raw draft {src_path} (required only when rebuilding proto_bundle_v4.json)."
            )
        im = Image.open(src_path).convert("RGBA")
        w, h = im.size
        alpha = im.getchannel("A").filter(ImageFilter.GaussianBlur(1.4))
        mask = bytearray(1 if b > 105 else 0 for b in alpha.tobytes())
        fg = prune_spurs(zhang_suen_thinning(mask, w, h), w, h, max_spur_len=14)
        polys = trace_skeleton_paths(fg, w, h)
        polys.sort(key=lambda p: -len(p))

        paths_out: list[dict[str, Any]] = []
        for poly in polys:
            sm = smooth_pts(poly, passes=3)
            simp = rdp(sm, eps=2.2 if stage <= 3 else 1.7)
            length = sum(
                math.hypot(simp[k + 1][0] - simp[k][0], simp[k + 1][1] - simp[k][1])
                for k in range(len(simp) - 1)
            )
            if length < 5.0:
                continue
            cx = sum(pt[0] for pt in simp) / len(simp)
            cy = sum(pt[1] for pt in simp) / len(simp)
            paths_out.append(
                {
                    "d": pts_to_bezier(simp),
                    "len": round(length, 1),
                    "cx": round(cx, 1),
                    "cy": round(cy, 1),
                    "pts": [(round(x, 1), round(y, 1)) for x, y in simp],
                }
            )
        summary[f"bird0{stage}"] = {"w": w, "h": h, "num_paths": len(paths_out), "paths": paths_out}
        print(f"Stage {stage}: {len(paths_out)} clean strokes")
    return summary


# ============================================================================
# 2. ANATOMICAL 7-BONE CLASSIFIER & COLORED SKIN VECTORIZATION
# ============================================================================
def is_far_wing_native(x: float, y: float) -> bool:
    if x <= 466:
        return False
    if x <= 559:
        return y < 378.0 + (x - 468.0) * (68.0 / 91.0)
    if y < 431.0:
        return True
    if x <= 577:
        return y < 446.0
    if x <= 636:
        return y < 446.0 - (x - 577.0) * (7.0 / 59.0)
    return False


def is_back_toe_native(x: float, y: float) -> bool:
    if y >= 773 and x < 484.5:
        return True
    return bool(762 <= y <= 790 and 507 <= x < 551.0 - max(0.0, (770.0 - y) * 0.7))


def classify_bone_native(x: float, y: float) -> str:
    if y > 675 and x > 435:
        return "legs_back" if is_back_toe_native(x, y) else "legs"
    if is_far_wing_native(x, y):
        return "wing_right"
    if x >= 615 and y <= 565 and x >= 615.0 + max(0.0, y - 438.0) * (37.0 / 127.0):
        return "head"
    if (
        (y > 606 and x < 428)
        or (585 < y <= 606 and 396.0 - (y - 584.0) * 0.92 <= x < 428)
        or (y > 625 and x < 465 and y > 585 + (x - 425) * 1.1)
    ):
        return "tail"
    if y <= 606 and (x < 454 or y < 576 - 1.18 * (x - 454)):
        return "wing_left"
    return "body"


def pixel_belongs_to_bone_native(x: float, y: float, bone: str) -> bool:
    primary = classify_bone_native(x, y)
    if primary == bone:
        return True
    # Internal neck tenon tucked underneath head to prevent V-notches on +12 deg downward nods
    if bone == "body" and primary == "head" and x <= 638 and 442.5 + max(0.0, x - 615.0) * 0.28 <= y <= 548.0:
        return True
    # Smooth C1 Hermite convex dorsal spine tucked underneath wing_left
    if bone == "body" and primary == "wing_left" and 396.0 <= x <= 564.0:
        u = max(0.0, min(1.0, (562.0 - x) / 166.0))
        spine_y = 445.0 + 20.0 * u + 200.0 * (u * u) - 80.0 * (u * u * u)
        if y >= spine_y:
            return True
    # Rump/hip socket tenon tucked underneath tail root
    if bone == "body" and primary == "tail" and 396.0 <= x <= 438.0 and y <= 604.0:
        return True
    # Ankle socket overlap on legs_back tucked under legs
    return bool(
        bone == "legs_back"
        and primary == "legs"
        and ((772 <= y <= 786 and 484.5 <= x <= 488.5) or (762 <= y <= 776 and 548.0 <= x <= 554.5))
    )


def trace_binary_mask_polygons(
    mask_bytes: bytes,
    bw: int,
    bh: int,
    x0: int,
    y0: int,
    min_area: int = 18,
    eps: float = 1.6,
    coord_fn: Callable[[tuple[float, float]], tuple[float, float]] = to_local,
) -> list[dict[str, Any]]:
    im_m = Image.frombytes("L", (bw, bh), mask_bytes).filter(ImageFilter.MaxFilter(3))
    mb = im_m.tobytes()
    visited = bytearray(bw * bh)
    polys: list[dict[str, Any]] = []
    q: deque[int] = deque()
    dirs = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]

    for idx in range(bw * bh):
        if mb[idx] <= 127 or visited[idx]:
            continue
        comp: list[int] = []
        q.append(idx)
        visited[idx] = 1
        while q:
            cur = q.popleft()
            comp.append(cur)
            cx, cy = cur % bw, cur // bw
            if cx > 0 and mb[cur - 1] > 127 and not visited[cur - 1]:
                visited[cur - 1] = 1
                q.append(cur - 1)
            if cx + 1 < bw and mb[cur + 1] > 127 and not visited[cur + 1]:
                visited[cur + 1] = 1
                q.append(cur + 1)
            if cy > 0 and mb[cur - bw] > 127 and not visited[cur - bw]:
                visited[cur - bw] = 1
                q.append(cur - bw)
            if cy + 1 < bh and mb[cur + bw] > 127 and not visited[cur + bw]:
                visited[cur + bw] = 1
                q.append(cur + bw)
        if len(comp) < min_area:
            continue

        cxs = [i % bw for i in comp]
        cys = [i // bw for i in comp]
        sx0, sx1 = max(0, min(cxs) - 2), min(bw - 1, max(cxs) + 2)
        sy0, sy1 = max(0, min(cys) - 2), min(bh - 1, max(cys) + 2)
        sw, sh = sx1 - sx0 + 1, sy1 - sy0 + 1
        sub = bytearray(sw * sh)
        for i in comp:
            sub[((i // bw) - sy0) * sw + ((i % bw) - sx0)] = 255

        start: tuple[int, int] | None = None
        for sy in range(sh):
            r_off = sy * sw
            for sx in range(sw):
                if sub[r_off + sx]:
                    start = (sx, sy)
                    break
            if start:
                break
        if not start:
            continue

        contour = [start]
        cur_p = start
        back_dir = 4
        for _ in range(sw * sh * 2):
            found = False
            for k in range(1, 9):
                di = (back_dir + k) % 8
                nx, ny = cur_p[0] + dirs[di][0], cur_p[1] + dirs[di][1]
                if 0 <= nx < sw and 0 <= ny < sh and sub[ny * sw + nx]:
                    cur_p = (nx, ny)
                    back_dir = (di + 4) % 8
                    found = True
                    break
            if not found or (cur_p == start and len(contour) > 4):
                break
            contour.append(cur_p)

        lpts = [coord_fn((p[0] + sx0 + x0, p[1] + sy0 + y0)) for p in contour]
        mid = len(lpts) // 2
        poly = rdp(lpts[: mid + 1], eps)[:-1] + rdp([*lpts[mid:], lpts[0]], eps)[:-1]
        if len(poly) >= 3:
            mean_x = sum(p[0] for p in poly) / len(poly)
            mean_y = sum(p[1] for p in poly) / len(poly)
            d_str = "M " + " L ".join(f"{p[0]:.1f} {p[1]:.1f}" for p in poly) + " Z"
            polys.append(
                {
                    "d": d_str,
                    "area": len(comp),
                    "lx": round(mean_x, 1),
                    "ly": round(mean_y, 1),
                }
            )
    return polys


def vectorize_colored_bird(
    img_path: Path,
    n_colors: int,
    special_fill_map: Callable[[tuple[int, int, int], str], str] | None = None,
) -> dict[str, list[dict[str, Any]]]:
    qw, qh = 432, 576
    im = Image.open(img_path).convert("RGBA").resize((qw, qh), Image.Resampling.LANCZOS)
    px = im.load()

    fg_mask = Image.new("L", (qw, qh), 0)
    fg_px = fg_mask.load()
    rgb_clean = Image.new("RGB", (qw, qh), (255, 255, 255))
    rc_px = rgb_clean.load()

    for y in range(qh):
        for x in range(qw):
            r, g, b, a = px[x, y]
            if a > 110 and not (r > 249 and g > 249 and b > 249):
                fg_px[x, y] = 255
                rc_px[x, y] = (r, g, b)

    quant = rgb_clean.quantize(
        colors=n_colors + 2,
        method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    )
    pal = quant.getpalette() or []
    q_bytes = quant.tobytes()
    fg_bytes = fg_mask.tobytes()

    skin_shapes: dict[str, list[dict[str, Any]]] = {b: [] for b in BONE_NAMES}
    color_counts: dict[int, int] = {}
    for idx in range(qw * qh):
        if fg_bytes[idx]:
            ci = q_bytes[idx]
            color_counts[ci] = color_counts.get(ci, 0) + 1

    valid_cis = [ci for ci, cnt in sorted(color_counts.items(), key=lambda x: -x[1]) if cnt >= 25]

    for b in BONE_NAMES:
        b_mask = bytearray(qw * qh)
        b_ci_counts: dict[int, int] = {}
        for idx in range(qw * qh):
            if fg_bytes[idx]:
                qx, qy = idx % qw, idx // qw
                if pixel_belongs_to_bone_native(qx * 2, qy * 2, b):
                    b_mask[idx] = 255
                    ci = q_bytes[idx]
                    b_ci_counts[ci] = b_ci_counts.get(ci, 0) + 1
        if not b_ci_counts:
            continue

        dom_ci = max(b_ci_counts.items(), key=lambda x: x[1])[0]
        dom_rgb = (pal[dom_ci * 3], pal[dom_ci * 3 + 1], pal[dom_ci * 3 + 2])
        dom_hex = "#{:02x}{:02x}{:02x}".format(*dom_rgb)
        if special_fill_map:
            dom_hex = special_fill_map(dom_rgb, dom_hex)

        bm_full = Image.frombytes("L", (qw, qh), bytes(b_mask)).resize((W0, H0), Image.Resampling.NEAREST)
        for p in trace_binary_mask_polygons(bm_full.tobytes(), W0, H0, 0, 0, min_area=60, eps=1.8):
            p["fill"] = dom_hex
            p["undercoat"] = True
            skin_shapes[b].append(p)

        for ci in valid_cis:
            if ci == dom_ci:
                continue
            c_rgb = (pal[ci * 3], pal[ci * 3 + 1], pal[ci * 3 + 2])
            c_hex = "#{:02x}{:02x}{:02x}".format(*c_rgb)
            if special_fill_map:
                c_hex = special_fill_map(c_rgb, c_hex)
            cmask = bytearray(qw * qh)
            hit = 0
            for idx in range(qw * qh):
                if b_mask[idx] and q_bytes[idx] == ci:
                    cmask[idx] = 255
                    hit += 1
            if hit < 8:
                continue
            cm_full = Image.frombytes("L", (qw, qh), bytes(cmask)).resize((W0, H0), Image.Resampling.NEAREST)
            for p in trace_binary_mask_polygons(cm_full.tobytes(), W0, H0, 0, 0, min_area=32, eps=1.7):
                if b == "body" and c_hex == "#ffffdb" and p["lx"] < 14.0 and p["ly"] < -42.0:
                    continue
                p["fill"] = c_hex
                skin_shapes[b].append(p)

    # Tag head sub-features (beak, face, cranium) for 2.5D 3/4 viewer gaze turns
    for sh in skin_shapes.get("head", []):
        if sh["lx"] > 128:
            sh["part"] = "beak"
        elif sh["lx"] > 92 and sh["ly"] < -15 and sh["area"] < 1200:
            sh["part"] = "face"
        else:
            sh["part"] = "cranium"

    total_shapes = sum(len(v) for v in skin_shapes.values())
    print(f"Vectorized {img_path.name} -> {total_shapes} layered vector shapes")
    return skin_shapes


def snap_to_canonical_bird1_color(rgb: tuple[int, int, int], _hx: str) -> str:
    r, g, b = rgb
    # Preserve warm cream collar & pale wing highlights distinctly from golden yellow
    if r > 225 and g > 220 and b > 185:
        return "#ffffdb"
    best_hex = CANONICAL_BIRD1_PALETTE[0][0]
    best_d2 = 1e18
    for hx, (cr, cg, cb) in CANONICAL_BIRD1_PALETTE:
        # Perceptual redmean-weighted RGB distance
        rm = 0.5 * (r + cr)
        dr, dg, db = r - cr, g - cg, b - cb
        d2 = (2.0 + rm / 256.0) * dr * dr + 4.0 * dg * dg + (2.0 + (255.0 - rm) / 256.0) * db * db
        if d2 < best_d2:
            best_d2 = d2
            best_hex = hx
    return best_hex


# ============================================================================
# 2B. PERCHED CORVID 6-BONE RIG & OUTLINES (bird07.webp + bird07-*.webp)
# ============================================================================
def is_raw_perched_far_leg(x: float, y: float) -> bool:
    """True for pixels belonging to the raw unshifted far (right) leg & its thigh cuff in 864x1152 bird07."""
    if y < 678.0 or x < 460.0:
        return False
    # Above y=715, require below the lower belly diagonal (455, 692) -> (545, 654)
    belly_y = 692.0 - max(0.0, x - 455.0) * 0.42
    if y < belly_y:
        return False
    if y <= 778.0:
        sep_x = 460.0 + max(0.0, y - 700.0) * (28.0 / 78.0)
        return x >= sep_x
    if y <= 796.0:
        sep_x = 488.0 + (y - 778.0) * (64.0 / 18.0)
        return x >= sep_x
    return x >= 554.0


def warp_perched_image_far_leg(im: Image.Image) -> Image.Image:
    """Drop the far leg by (+8, +33) with a thigh cuff tenon so both feet grip the 5.15 deg branch."""
    w, h = im.size
    src = im.convert("RGBA")
    spx = src.load()
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    opx = out.load()

    # 1. Copy all non-far-leg pixels
    for y in range(h):
        for x in range(w):
            if not is_raw_perched_far_leg(x, y):
                opx[x, y] = spx[x, y]

    # 2. Extrude top thigh cuff upward behind the belly so the shifted leg socket has zero gap
    for x in range(466, 522):
        top_y = None
        for y in range(678, 716):
            if is_raw_perched_far_leg(x, y) and spx[x, y][3] > 80:
                top_y = y
                break
        if top_y is not None:
            c_rgba = spx[x, min(h - 1, top_y + 3)]
            nx = x + PERCHED_FAR_LEG_DX
            if 0 <= nx < w:
                for ny in range(max(0, top_y - 4), min(h, top_y + PERCHED_FAR_LEG_DY + 2)):
                    if opx[nx, ny][3] < 80:
                        opx[nx, ny] = c_rgba

    # 3. Paste shifted far leg cleanly
    for y in range(678, h):
        for x in range(460, w):
            if is_raw_perched_far_leg(x, y):
                rgba = spx[x, y]
                if rgba[3] > 10:
                    nx, ny = x + PERCHED_FAR_LEG_DX, y + PERCHED_FAR_LEG_DY
                    if 0 <= nx < w and 0 <= ny < h:
                        opx[nx, ny] = rgba
    return out


def perched_wing_top_y(x: float) -> float:
    if x <= 356.0:
        return 0.0
    if x <= 428.0:
        return 468.0 - (x - 356.0) * (46.0 / 72.0)
    if x <= 476.0:
        return 422.0 - (x - 428.0) * (38.0 / 48.0)
    if x <= 536.0:
        return 384.0 - (x - 476.0) * (8.0 / 60.0)
    return 376.0 + (x - 536.0) * (28.0 / 31.0)


def perched_wing_bottom_y(x: float) -> float:
    pts = [
        (95.0, 838.0),
        (175.0, 796.0),
        (235.0, 752.0),
        (282.0, 720.0),
        (374.0, 662.0),
        (456.0, 608.0),
        (524.0, 534.0),
        (567.0, 452.0),
    ]
    if x <= pts[0][0]:
        return pts[0][1]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        if x <= x1:
            u = (x - x0) / (x1 - x0)
            return y0 + u * (y1 - y0)
    return pts[-1][1]


def is_perched_shifted_far_leg(x: float, y: float) -> bool:
    rx = x - PERCHED_FAR_LEG_DX
    ry = y - PERCHED_FAR_LEG_DY
    if is_raw_perched_far_leg(rx, ry):
        return True
    return bool(474.0 <= x <= 526.0 and 696.0 <= y <= 742.0 and y >= 704.0 - (x - 474.0) * 0.35)


def is_perched_back_toe(x: float, y: float) -> bool:
    # Rear hallux of near foot (left) or shifted far foot (right) — wraps BEHIND the snowy branch!
    if 395.0 <= x < 464.0 and 780.0 <= y <= 832.0:
        return True
    rx = x - PERCHED_FAR_LEG_DX
    ry = y - PERCHED_FAR_LEG_DY
    return bool(494.0 <= rx < 546.0 and 756.0 <= ry <= 792.0 and is_raw_perched_far_leg(rx, ry))


def is_perched_beak_native(x: float, y: float) -> bool:
    if y < 220.0 or y > 304.0 or x < 634.0:
        return False
    thresh_x = 666.0 - (y - 228.0) * (30.0 / 43.0) if y <= 271.0 else 636.0 + (y - 271.0) * (20.0 / 25.0)
    return x >= thresh_x


def classify_perched_bone_native(x: float, y: float) -> str:
    # 1. Head above neck collar
    neck_y = 343.0 + 0.05 * (x - 560.0)
    if y <= neck_y and x >= 445.0:
        return "head"

    # 2. Folded wing resting on the back
    if x <= 568.0 and perched_wing_top_y(x) <= y <= perched_wing_bottom_y(x):
        return "wing_left"

    # 3. Tail below folded wing & left of vent/rump
    if x < 398.0 and y > perched_wing_bottom_y(x) and not (x >= 390.0 and y < 726.0):
        return "tail"

    # 4. Near & shifted-far legs (orange tarsi, claws, and shifted far thigh cuff below belly)
    near_leg = y >= 721.0 and 395.0 <= x < 548.0 and not is_perched_shifted_far_leg(x, y)
    far_leg = is_perched_shifted_far_leg(x, y) and y >= 706.0 - max(0.0, x - 480.0) * 0.35
    if near_leg or far_leg:
        return "legs_back" if is_perched_back_toe(x, y) else "legs"

    return "body"


def pixel_belongs_to_perched_bone(x: float, y: float, bone: str) -> bool:
    primary = classify_perched_bone_native(x, y)
    if bone == "head_beak":
        return primary == "head" and is_perched_beak_native(x, y)
    if bone == "head":
        if primary != "head":
            return False
        if not is_perched_beak_native(x, y):
            return True
        # Tuck 10px cranium tenon behind beak base so 2.5D gaze turns have zero gap and zero protruding tip!
        return x <= 668.0
    if primary == bone:
        return True
    # Rounded neck tenon on body tucked strictly inside nape/throat (504..634) for nods & gaze turns
    if bone == "body" and primary == "head" and 504.0 <= x <= 634.0 and y >= 318.0:
        return True
    # Under-wing tenon on body tucked underneath folded wing
    if (
        bone == "body"
        and primary == "wing_left"
        and 358.0 <= x <= 567.0
        and (y <= perched_wing_top_y(x) + 22.0 or y >= perched_wing_bottom_y(x) - 24.0 or x >= 542.0)
    ):
        return True
    # Tail-root tenon tucked underneath wing_left and body
    if (
        bone == "tail"
        and primary in ("wing_left", "body")
        and 255.0 <= x <= 415.0
        and 646.0 <= y <= 738.0
        and y >= perched_wing_bottom_y(x) - 22.0
    ):
        return True
    # Thigh-top tenon on legs tucked underneath body belly
    if bone == "legs" and primary == "body" and 404.0 <= x <= 526.0 and 686.0 <= y <= 726.0:
        return True
    # Rear-toe ankle socket tenon on legs_back tucked under legs
    return bool(
        bone == "legs_back"
        and primary == "legs"
        and ((462.0 <= x <= 470.0 and 782.0 <= y <= 800.0) or (550.0 <= x <= 560.0 and 790.0 <= y <= 810.0))
    )


def nearest_palette_index(
    rgb: tuple[int, int, int],
    palette: list[tuple[str, tuple[int, int, int]]],
    interior: bool = True,
) -> int:
    r, g, b = rgb
    best_i = 0
    best_d2 = 1e18
    for idx, (hx, (cr, cg, cb)) in enumerate(palette):
        # Never allow exterior anti-aliased white border pixels to snap to cream #ffffdb
        if hx == "#ffffdb" and not interior:
            continue
        rm = 0.5 * (r + cr)
        dr, dg, db = r - cr, g - cg, b - cb
        d2 = (2.0 + rm / 256.0) * dr * dr + 4.0 * dg * dg + (2.0 + (255.0 - rm) / 256.0) * db * db
        if d2 < best_d2:
            best_d2 = d2
            best_i = idx
    return best_i


def vectorize_flying_bird_with_palette(
    img_path: Path,
    palette: list[tuple[str, tuple[int, int, int]]],
    eye_colors: tuple[str, str, str],
) -> dict[str, list[dict[str, Any]]]:
    """Vectorize flying bird06 coloring using the exact same canonical palette as perched bird07."""
    qw, qh = 432, 576
    im = Image.open(img_path).convert("RGBA").resize((qw, qh), Image.Resampling.LANCZOS)
    px = im.load()

    raw_fg = Image.new("L", (qw, qh), 0)
    rfg_px = raw_fg.load()
    for y in range(qh):
        for x in range(qw):
            r, g, b, a = px[x, y]
            chroma = max(r, g, b) - min(r, g, b)
            is_pale_halo = r > 238 and g > 238 and b > 236 and chroma < 14
            if a > 135 and not is_pale_halo:
                rfg_px[x, y] = 255

    interior_bytes = raw_fg.filter(ImageFilter.MinFilter(5)).tobytes()
    fg_bytes = raw_fg.tobytes()

    q_indices = bytearray(qw * qh)
    color_counts: dict[int, int] = {}
    for idx in range(qw * qh):
        if fg_bytes[idx]:
            qx, qy = idx % qw, idx // qw
            r, g, b, _ = px[qx, qy]
            ci = nearest_palette_index((r, g, b), palette, interior=bool(interior_bytes[idx]))
            q_indices[idx] = ci
            color_counts[ci] = color_counts.get(ci, 0) + 1

    skin_shapes: dict[str, list[dict[str, Any]]] = {b: [] for b in BONE_NAMES}
    valid_cis = [ci for ci, cnt in sorted(color_counts.items(), key=lambda x: -x[1]) if cnt >= 8]

    for b in BONE_NAMES:
        b_mask = bytearray(qw * qh)
        b_ci_counts: dict[int, int] = {}
        for idx in range(qw * qh):
            if fg_bytes[idx]:
                qx, qy = idx % qw, idx // qw
                if pixel_belongs_to_bone_native(qx * 2, qy * 2, b):
                    b_mask[idx] = 255
                    ci = q_indices[idx]
                    b_ci_counts[ci] = b_ci_counts.get(ci, 0) + 1
        if not b_ci_counts:
            continue

        dom_ci = max(b_ci_counts.items(), key=lambda x: x[1])[0]
        dom_hex = palette[dom_ci][0]

        bm_full = Image.frombytes("L", (qw, qh), bytes(b_mask)).resize((W0, H0), Image.Resampling.NEAREST)
        for p in trace_binary_mask_polygons(bm_full.tobytes(), W0, H0, 0, 0, min_area=55, eps=1.75):
            p["fill"] = dom_hex
            p["undercoat"] = True
            skin_shapes[b].append(p)

        for ci in valid_cis:
            if ci == dom_ci:
                continue
            c_hex = palette[ci][0]
            cmask = bytearray(qw * qh)
            hit = 0
            for idx in range(qw * qh):
                if b_mask[idx] and q_indices[idx] == ci:
                    cmask[idx] = 255
                    hit += 1
            if hit < 5:
                continue
            cm_full = Image.frombytes("L", (qw, qh), bytes(cmask)).resize((W0, H0), Image.Resampling.NEAREST)
            for p in trace_binary_mask_polygons(cm_full.tobytes(), W0, H0, 0, 0, min_area=26, eps=1.65):
                p["fill"] = c_hex
                skin_shapes[b].append(p)

    # Tag head sub-features and ensure crisp 3-circle eye matching perched bird07
    eye_lx, eye_ly = 123.5, -36.0
    filtered_head: list[dict[str, Any]] = []
    for sh in skin_shapes.get("head", []):
        if sh["lx"] > 128.0:
            sh["part"] = "beak"
            filtered_head.append(sh)
        elif (
            not sh.get("undercoat")
            and math.hypot(sh["lx"] - eye_lx, sh["ly"] - eye_ly) <= 10.0
            and sh["area"] < 450
        ):
            continue
        else:
            sh["part"] = "cranium"
            filtered_head.append(sh)

    iris_hex, pupil_hex, glint_hex = eye_colors
    filtered_head.extend(
        [
            {"circle": True, "cx": eye_lx, "cy": eye_ly, "r": 6.4, "fill": iris_hex, "part": "face"},
            {"circle": True, "cx": 123.9, "cy": eye_ly, "r": 4.2, "fill": pupil_hex, "part": "face"},
            {"circle": True, "cx": 125.1, "cy": -37.4, "r": 1.4, "fill": glint_hex, "part": "face"},
        ]
    )
    skin_shapes["head"] = filtered_head

    total_shapes = sum(len(v) for v in skin_shapes.values())
    print(f"Vectorized palette-locked flying {img_path.name} -> {total_shapes} layered vector shapes")
    return skin_shapes


def vectorize_perched_colored_bird(
    img_path: Path,
    palette: list[tuple[str, tuple[int, int, int]]],
    eye_colors: tuple[str, str, str],
) -> dict[str, list[dict[str, Any]]]:
    qw, qh = 432, 576
    im_full = warp_perched_image_far_leg(
        Image.open(img_path).convert("RGBA").resize((W0, H0), Image.Resampling.LANCZOS)
    )
    im = im_full.resize((qw, qh), Image.Resampling.LANCZOS)
    px = im.load()

    # Build clean foreground mask stripping any pale neutral JPEG anti-aliasing halo around the outer edge
    raw_fg = Image.new("L", (qw, qh), 0)
    rfg_px = raw_fg.load()
    for y in range(qh):
        for x in range(qw):
            r, g, b, a = px[x, y]
            chroma = max(r, g, b) - min(r, g, b)
            is_pale_halo = r > 234 and g > 234 and b > 232 and chroma < 16
            if a > 165 and not is_pale_halo:
                rfg_px[x, y] = 255

    # Interior mask (eroded by 2px at 432x576) so exterior edge pixels never snap to #ffffdb cream
    interior_bytes = raw_fg.filter(ImageFilter.MinFilter(5)).tobytes()
    fg_bytes = raw_fg.tobytes()

    q_indices = bytearray(qw * qh)
    color_counts: dict[int, int] = {}
    for idx in range(qw * qh):
        if fg_bytes[idx]:
            qx, qy = idx % qw, idx // qw
            r, g, b, _ = px[qx, qy]
            ci = nearest_palette_index((r, g, b), palette, interior=bool(interior_bytes[idx]))
            q_indices[idx] = ci
            color_counts[ci] = color_counts.get(ci, 0) + 1

    skin_shapes: dict[str, list[dict[str, Any]]] = {b: [] for b in PERCHED_BONE_NAMES}
    valid_cis = [ci for ci, cnt in sorted(color_counts.items(), key=lambda x: -x[1]) if cnt >= 6]

    for b in [*PERCHED_BONE_NAMES, "head_beak"]:
        b_mask = bytearray(qw * qh)
        b_ci_counts: dict[int, int] = {}
        for idx in range(qw * qh):
            if fg_bytes[idx]:
                qx, qy = idx % qw, idx // qw
                if pixel_belongs_to_perched_bone(qx * 2, qy * 2, b):
                    b_mask[idx] = 255
                    ci = q_indices[idx]
                    b_ci_counts[ci] = b_ci_counts.get(ci, 0) + 1
        if not b_ci_counts:
            continue

        target_list = skin_shapes["head"] if b == "head_beak" else skin_shapes[b]
        part_tag = "beak" if b == "head_beak" else None

        dom_ci = max(b_ci_counts.items(), key=lambda x: x[1])[0]
        dom_hex = palette[dom_ci][0]

        bm_full = Image.frombytes("L", (qw, qh), bytes(b_mask)).resize((W0, H0), Image.Resampling.NEAREST)
        for p in trace_binary_mask_polygons(
            bm_full.tobytes(),
            W0,
            H0,
            0,
            0,
            min_area=32 if b == "head_beak" else 48,
            eps=1.45,
            coord_fn=to_perched_local,
        ):
            p["fill"] = dom_hex
            p["undercoat"] = True
            if part_tag:
                p["part"] = part_tag
            target_list.append(p)

        for ci in valid_cis:
            if ci == dom_ci:
                continue
            c_hex = palette[ci][0]
            cmask = bytearray(qw * qh)
            hit = 0
            for idx in range(qw * qh):
                if b_mask[idx] and q_indices[idx] == ci:
                    cmask[idx] = 255
                    hit += 1
            if hit < 4:
                continue
            cm_full = Image.frombytes("L", (qw, qh), bytes(cmask)).resize((W0, H0), Image.Resampling.NEAREST)
            for p in trace_binary_mask_polygons(
                cm_full.tobytes(),
                W0,
                H0,
                0,
                0,
                min_area=14 if b in ("head_beak", "legs", "legs_back") else 22,
                eps=1.45,
                coord_fn=to_perched_local,
            ):
                p["fill"] = c_hex
                if part_tag:
                    p["part"] = part_tag
                target_list.append(p)

    # Tag head cranium polygons and append crisp layered 3-circle soulful eye on head_face
    eye_lx, eye_ly = to_perched_local((612.0, 249.0))
    filtered_head: list[dict[str, Any]] = []
    for sh in skin_shapes.get("head", []):
        if sh.get("part") == "beak":
            filtered_head.append(sh)
            continue
        if (
            not sh.get("undercoat")
            and math.hypot(sh["lx"] - eye_lx, sh["ly"] - eye_ly) <= 10.5
            and sh["area"] < 420
        ):
            continue
        sh["part"] = "cranium"
        filtered_head.append(sh)

    iris_hex, pupil_hex, glint_hex = eye_colors
    filtered_head.extend(
        [
            {"circle": True, "cx": eye_lx, "cy": eye_ly, "r": 6.5, "fill": iris_hex, "part": "face"},
            {
                "circle": True,
                "cx": round(eye_lx + 0.3, 1),
                "cy": eye_ly,
                "r": 4.2,
                "fill": pupil_hex,
                "part": "face",
            },
            {
                "circle": True,
                "cx": round(eye_lx - 1.1, 1),
                "cy": round(eye_ly - 1.4, 1),
                "r": 1.4,
                "fill": glint_hex,
                "part": "face",
            },
        ]
    )
    skin_shapes["head"] = filtered_head

    total_shapes = sum(len(v) for v in skin_shapes.values())
    print(f"Vectorized perched {img_path.name} -> {total_shapes} layered vector shapes")
    return skin_shapes


def extract_perched_outlines() -> dict[str, str]:
    """Extract white skeleton strokes from bird07.webp (with aligned far leg) across perched parts."""
    src_path = IMAGES_DIR / "bird07.webp"
    im = warp_perched_image_far_leg(
        Image.open(src_path).convert("RGBA").resize((W0, H0), Image.Resampling.LANCZOS)
    )
    w, h = im.size
    alpha = im.getchannel("A").filter(ImageFilter.GaussianBlur(1.1))
    mask = bytearray(1 if b > 72 else 0 for b in alpha.tobytes())
    fg = prune_spurs(zhang_suen_thinning(mask, w, h), w, h, max_spur_len=10)
    polys = trace_skeleton_paths(fg, w, h)

    buckets: dict[str, list[str]] = {
        "legs_back": [],
        "tail": [],
        "legs": [],
        "body": [],
        "head_cranium": [],
        "head_face": [],
        "head_beak": [],
        "wing_left": [],
    }

    def classify_part_native(nx: float, ny: float) -> str:
        bk = classify_perched_bone_native(nx, ny)
        if bk != "head":
            return bk
        if is_perched_beak_native(nx, ny):
            return "head_beak"
        if math.hypot(nx - 612.0, ny - 249.0) <= 29.0:
            return "head_face"
        return "head_cranium"

    for poly in polys:
        sm = smooth_pts(poly, passes=3)
        if len(sm) < 3:
            continue
        cur_k = classify_part_native(sm[0][0], sm[0][1])
        seg: list[tuple[float, float]] = [sm[0]]
        for pt in sm[1:]:
            k = classify_part_native(pt[0], pt[1])
            if k == cur_k:
                seg.append(pt)
            else:
                mid = (0.5 * (seg[-1][0] + pt[0]), 0.5 * (seg[-1][1] + pt[1]))
                seg.append(mid)
                simp = rdp([to_perched_local(p) for p in seg], eps=0.85)
                if len(simp) >= 2:
                    d_seg = pts_to_bezier(simp, tension=0.18)
                    if d_seg:
                        buckets[cur_k].append(d_seg)
                cur_k = k
                seg = [mid, pt]
        simp = rdp([to_perched_local(p) for p in seg], eps=0.85)
        if len(simp) >= 2:
            d_seg = pts_to_bezier(simp, tension=0.18)
            if d_seg:
                buckets[cur_k].append(d_seg)

    # Replace ragged skeleton eye fragments with a crisp concentric ring around the exact 3-circle eye
    eye_lx, eye_ly = to_perched_local((612.0, 249.0))
    eye_r = 6.8
    buckets["head_face"] = [
        f"M {eye_lx + eye_r:.1f} {eye_ly:.1f} "
        f"A {eye_r:.1f} {eye_r:.1f} 0 1 0 {eye_lx - eye_r:.1f} {eye_ly:.1f} "
        f"A {eye_r:.1f} {eye_r:.1f} 0 1 0 {eye_lx + eye_r:.1f} {eye_ly:.1f} Z"
    ]

    out = {k: " ".join(segs) for k, segs in buckets.items()}
    print("Perched outlines extracted:", {k: len(segs) for k, segs in buckets.items()})
    return out


def map_gift_wrap_color(rgb: tuple[int, int, int], _hx: str) -> str:
    r, g, _b = rgb
    return "url(#crimsonPrintGrad)" if r > g + 45 else "url(#goldFoilGrad)"


# ============================================================================
# 3. ANCHORED ROOT-HINGE MORPHING (bird01 -> bird06)
# ============================================================================
def resample_polyline(pts: list[tuple[float, float]], n_out: int) -> list[tuple[float, float]]:
    if len(pts) == 1:
        return [pts[0]] * n_out
    cum = [0.0]
    for i in range(len(pts) - 1):
        cum.append(cum[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    total = cum[-1]
    if total < 1e-6:
        return [pts[0]] * n_out
    out: list[tuple[float, float]] = []
    seg = 0
    for k in range(n_out):
        target = (k / (n_out - 1)) * total
        while seg < len(cum) - 2 and cum[seg + 1] < target:
            seg += 1
        seg_len = cum[seg + 1] - cum[seg]
        u = 0.0 if seg_len < 1e-6 else (target - cum[seg]) / seg_len
        out.append(
            (
                pts[seg][0] + u * (pts[seg + 1][0] - pts[seg][0]),
                pts[seg][1] + u * (pts[seg + 1][1] - pts[seg][1]),
            )
        )
    return out


def dist_pt_to_polyline(px: float, py: float, poly: list[list[float]] | list[tuple[float, float]]) -> float:
    best = 1e18
    for i in range(len(poly) - 1):
        x1, y1 = poly[i][0], poly[i][1]
        x2, y2 = poly[i + 1][0], poly[i + 1][1]
        dx, dy = x2 - x1, y2 - y1
        l2 = dx * dx + dy * dy
        if l2 < 1e-8:
            d2 = (px - x1) ** 2 + (py - y1) ** 2
        else:
            t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / l2))
            d2 = (px - (x1 + t * dx)) ** 2 + (py - (y1 + t * dy)) ** 2
        if d2 < best:
            best = d2
    return math.sqrt(best)


def nearest_param_on_dense(
    pt: tuple[float, float],
    dense: list[tuple[float, float]],
) -> tuple[float, float]:
    px, py = pt
    best_d2 = 1e18
    best_i = 0
    for i, (dx, dy) in enumerate(dense):
        d2 = (px - dx) ** 2 + (py - dy) ** 2
        if d2 < best_d2:
            best_d2 = d2
            best_i = i
    return best_i / (len(dense) - 1), math.sqrt(best_d2)


def eval_dense(dense: list[tuple[float, float]], s: float) -> tuple[float, float]:
    s_clamped = max(0.0, min(1.0, s))
    f = s_clamped * (len(dense) - 1)
    i0 = int(f)
    i1 = min(len(dense) - 1, i0 + 1)
    u = f - i0
    return (
        dense[i0][0] + u * (dense[i1][0] - dense[i0][0]),
        dense[i0][1] + u * (dense[i1][1] - dense[i0][1]),
    )


def build_anchored_origin(
    target_pts: list[tuple[float, float]],
    parent_dense: list[tuple[float, float]],
    parent_len: float,
) -> tuple[list[tuple[float, float]], list[tuple[float, float]], float, float]:
    dists_fwd = [nearest_param_on_dense(pt, parent_dense) for pt in target_pts]
    close_count = sum(1 for _, d in dists_fwd if d <= 4.5)

    # Continuing parent contour: lock 1:1 onto parent curve
    if close_count >= len(target_pts) * 0.60:
        params = [s for s, _ in dists_fwd]
        for _ in range(2):
            sm = [params[0]]
            for i in range(1, len(params) - 1):
                val = (
                    params[i]
                    if dists_fwd[i][1] <= 4.5
                    else 0.25 * params[i - 1] + 0.5 * params[i] + 0.25 * params[i + 1]
                )
                sm.append(val)
            sm.append(params[-1])
            params = sm
        orig = [
            eval_dense(parent_dense, dists_fwd[i][0] if dists_fwd[i][1] <= 4.5 else params[i])
            for i in range(len(target_pts))
        ]
        mean_dist = sum(d for _, d in dists_fwd) / len(dists_fwd)
        return orig, list(target_pts), mean_dist, min(dists_fwd[0][1], dists_fwd[-1][1])

    # New budding contour: hinge root endpoint directly out of parent junction
    t_pts = list(target_pts)
    if dists_fwd[-1][1] < dists_fwd[0][1]:
        t_pts.reverse()
        dists_fwd = [nearest_param_on_dense(pt, parent_dense) for pt in t_pts]

    s_root, root_dist = dists_fwd[0]
    s_far, _ = dists_fwd[-1]
    junction_pt = eval_dense(parent_dense, s_root)

    if 1.5 < root_dist <= 24.0:
        dx_snap = junction_pt[0] - t_pts[0][0]
        dy_snap = junction_pt[1] - t_pts[0][1]
        for k in range(min(5, len(t_pts))):
            weight = (1.0 - k / 5.0) ** 1.5
            t_pts[k] = (t_pts[k][0] + dx_snap * weight, t_pts[k][1] + dy_snap * weight)

    child_len = sum(
        math.hypot(t_pts[i + 1][0] - t_pts[i][0], t_pts[i + 1][1] - t_pts[i][1])
        for i in range(len(t_pts) - 1)
    )
    dir_sign = 1.0 if s_far >= s_root else -1.0
    if abs(s_far - s_root) < 0.01:
        p_plus = eval_dense(parent_dense, min(1.0, s_root + 0.03))
        p_minus = eval_dense(parent_dense, max(0.0, s_root - 0.03))
        v_par = (p_plus[0] - p_minus[0], p_plus[1] - p_minus[1])
        v_ch = (t_pts[-1][0] - t_pts[0][0], t_pts[-1][1] - t_pts[0][1])
        dir_sign = 1.0 if (v_par[0] * v_ch[0] + v_par[1] * v_ch[1]) >= 0 else -1.0

    ds = min(0.35, max(0.03, (child_len * 0.38) / max(20.0, parent_len))) * dir_sign
    s_end_fold = max(0.0, min(1.0, s_root + ds))
    orig = [
        eval_dense(parent_dense, s_root + (s_end_fold - s_root) * (k / (len(t_pts) - 1)))
        for k in range(len(t_pts))
    ]
    mean_d = sum(d for _, d in dists_fwd) / len(dists_fwd)
    return orig, t_pts, mean_d, root_dist


def build_mitosis_transitions(strokes_data: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    stages: dict[int, list[dict[str, Any]]] = {}
    for st in range(1, 7):
        st_strokes: list[dict[str, Any]] = []
        for sp in strokes_data[f"bird0{st}"]["paths"]:
            lpts = [to_local_exact(p) for p in sp["pts"]]
            st_strokes.append(
                {
                    "pts": resample_polyline(lpts, N_PTS),
                    "dense": resample_polyline(lpts, N_DENSE),
                    "len": sp["len"] * S_B,
                    "bone": classify_bone_native(sp["cx"], sp["cy"]),
                }
            )
        stages[st] = st_strokes

    transitions: list[dict[str, Any]] = []
    for k in range(1, 6):
        parents = stages[k]
        children = stages[k + 1]
        morph_pairs: list[dict[str, Any]] = []

        for ch in children:
            best_score = 1e18
            best_orig: list[tuple[float, float]] = ch["pts"]
            best_tpts: list[tuple[float, float]] = ch["pts"]
            for par in parents:
                orig_pts, snapped_tpts, mean_d, root_d = build_anchored_origin(
                    ch["pts"], par["dense"], par["len"]
                )
                bone_pen = 0.0 if (par["bone"] == ch["bone"] or k == 1) else 16.0
                score = 0.55 * mean_d + 1.35 * root_d + bone_pen
                if score < best_score:
                    best_score = score
                    best_orig = orig_pts
                    best_tpts = snapped_tpts

            morph_pairs.append(
                {
                    "bone": ch["bone"],
                    "p0": [[round(x, 1), round(y, 1)] for x, y in best_orig],
                    "p1": [[round(x, 1), round(y, 1)] for x, y in best_tpts],
                }
            )

        # Reverse coverage check so no parent segment vanishes abruptly
        u0_polys = [mp["p0"] for mp in morph_pairs]
        extra = 0
        for par in parents:
            dense = par["dense"]
            uncovered = [
                i
                for i, dpt in enumerate(dense)
                if min((dist_pt_to_polyline(dpt[0], dpt[1], poly) for poly in u0_polys), default=999.0) > 5.0
            ]
            if not uncovered:
                continue
            runs: list[tuple[int, int]] = []
            r0 = prev = uncovered[0]
            for idx_i in uncovered[1:]:
                if idx_i <= prev + 3:
                    prev = idx_i
                else:
                    runs.append((r0, prev))
                    r0 = prev = idx_i
            runs.append((r0, prev))

            for a, b_idx in runs:
                if b_idx - a < 3:
                    continue
                sub_slice = [dense[i] for i in range(max(0, a - 1), min(len(dense), b_idx + 2))]
                sub28 = resample_polyline(sub_slice, N_PTS)
                best_d = 1e18
                best_tgt: list[tuple[float, float]] | None = None
                for ch in children:
                    tgt, _, md, _ = build_anchored_origin(sub28, ch["dense"], ch["len"])
                    if md < best_d:
                        best_d = md
                        best_tgt = tgt
                if best_tgt is not None:
                    morph_pairs.append(
                        {
                            "bone": par["bone"],
                            "p0": [[round(x, 1), round(y, 1)] for x, y in sub28],
                            "p1": [[round(x, 1), round(y, 1)] for x, y in best_tgt],
                        }
                    )
                    extra += 1

        if k + 1 <= 6:
            stages[k + 1] = [
                {
                    "pts": [(p[0], p[1]) for p in morph_pairs[idx_c]["p1"]],
                    "dense": resample_polyline([(p[0], p[1]) for p in morph_pairs[idx_c]["p1"]], N_DENSE),
                    "len": ch["len"],
                    "bone": ch["bone"],
                }
                for idx_c, ch in enumerate(children)
            ]

        transitions.append({"from_stage": k, "to_stage": k + 1, "curves": morph_pairs})
        print(f"Anchored Transition {k}->{k + 1}: {len(morph_pairs)} curves ({extra} carriers)")

    return transitions


def main() -> None:
    wrap_raw = COLORING_DIR / "wrap.webp"
    if wrap_raw.exists():
        wrap_small = Image.open(wrap_raw).convert("RGB").resize((512, 597), Image.Resampling.LANCZOS)
        wrap_512 = COLORING_DIR / "wrap-512.webp"
        wrap_small.save(wrap_512, "WEBP", quality=88)
        print(f"Saved {wrap_512} ({wrap_512.stat().st_size} bytes)")

    strokes_data = extract_stage_strokes()
    skins_vec = {
        "bird1": vectorize_colored_bird(COLORING_DIR / "bird1.webp", 10),
        "gift-wrap": vectorize_colored_bird(
            COLORING_DIR / "Gemini_Generated_Image_48e145ea21b6dd8f.png",
            3,
            map_gift_wrap_color,
        ),
        "bright": vectorize_flying_bird_with_palette(
            COLORING_DIR / "bird10.webp",
            CANONICAL_BRIGHT_PALETTE,
            ("#c9bce8", "#18173f", "#ffffff"),
        ),
        "neutral": vectorize_flying_bird_with_palette(
            COLORING_DIR / "bird6.webp",
            CANONICAL_NEUTRAL_PALETTE,
            ("#b9b2e6", "#1c153d", "#ffffff"),
        ),
    }
    transitions = build_mitosis_transitions(strokes_data)

    pivots_local = {
        "wing_left": [38.0, -54.0],
        "wing_right": list(to_local((595, 415))),
        "tail": list(to_local((415, 610))),
        "legs": list(to_local((510, 665))),
        "legs_back": list(to_local((510, 665))),
        "head": [76.3, -44.1],
        "body": [0.0, 0.0],
    }

    perched_skins_vec = {
        "bird1": vectorize_perched_colored_bird(
            COLORING_DIR / "bird07-bird1.webp",
            CANONICAL_BIRD1_PALETTE,
            ("#f1c56d", "#19357f", "#ffffdb"),
        ),
        "bright": vectorize_perched_colored_bird(
            COLORING_DIR / "bird07-bird10.webp",
            CANONICAL_BRIGHT_PALETTE,
            ("#c9bce8", "#18173f", "#ffffff"),
        ),
        "neutral": vectorize_perched_colored_bird(
            COLORING_DIR / "bird07-bird6.webp",
            CANONICAL_NEUTRAL_PALETTE,
            ("#b9b2e6", "#1c153d", "#ffffff"),
        ),
    }
    perched_outlines = extract_perched_outlines()
    perched_pivots = {
        "wing_left": list(to_perched_local((515.0, 412.0))),
        "tail": list(to_perched_local((365.0, 695.0))),
        "legs": list(to_perched_local((475.0, 718.0))),
        "legs_back": list(to_perched_local((475.0, 718.0))),
        "head": list(to_perched_local((565.0, 336.0))),
        "body": [0.0, 0.0],
    }

    spawn_x = round(960.0 - (515.0 - 443.0) * S_B, 2)
    spawn_y = round(OY + 545.0 * S_B, 2)

    bundle = {
        "spawn": [spawn_x, spawn_y],
        "pivots": pivots_local,
        "skins": skins_vec,
        "perched": {
            "pivots": perched_pivots,
            "skins": perched_skins_vec,
            "outlines": perched_outlines,
        },
        "mitosis_transitions": transitions,
    }
    OUT_BUNDLE.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {OUT_BUNDLE} ({OUT_BUNDLE.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
