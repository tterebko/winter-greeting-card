"""Botanical scene builder: TPS-warps 6 hosta & fern leaves onto the bird01 silhouette.

Reads raw botanical sheets (`data/images/hosta1-1.png` and `data/images/fern2.png`) plus
`bird01.webp` (or existing rim curves in `scripts/assets/real_foliage_manifest.json`),
aligns 6 natural leaf cutouts with high-regularization Thin-Plate Spline (TPS) warping
into the left-center stage clearing (`spawn = [779.6, 733.5]`), writes `hero_01..06.webp`
into `data/images/plants-scene/`, and updates `scripts/assets/real_foliage_manifest.json`.
"""

from __future__ import annotations

import argparse
import json
import math
from collections.abc import Callable
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_IMG = ROOT_DIR / "data" / "images"
OUT_WEB = DATA_IMG / "plants-scene"
MANIFEST_PATH = ROOT_DIR / "scripts" / "assets" / "real_foliage_manifest.json"

GIMP_W, GIMP_H = 2688, 1512
SCALE_1920 = 1920.0 / GIMP_W
S_B = 0.70
X_MIR_CENTER = 830.0
OY = 352.0
SPAWN_X = round(X_MIR_CENTER - (515.0 - 443.0) * S_B, 2)
SPAWN_Y = round(OY + 545.0 * S_B, 2)


def solve_linear_system(a_mat: list[list[float]], b_mat: list[list[float]]) -> list[list[float]]:
    n = len(a_mat)
    m = len(b_mat[0])
    aug = [list(a_mat[i]) + list(b_mat[i]) for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        denom = aug[col][col]
        if abs(denom) < 1e-12:
            continue
        inv = 1.0 / denom
        for j in range(col, n + m):
            aug[col][j] *= inv
        for r in range(n):
            if r != col and abs(aug[r][col]) > 1e-15:
                factor = aug[r][col]
                for j in range(col, n + m):
                    aug[r][j] -= factor * aug[col][j]
    return [row[n:] for row in aug]


def tps_kernel(r2: float) -> float:
    return 0.0 if r2 < 1e-10 else r2 * math.log(r2)


def fit_tps_2d(
    ctrl_pts: list[tuple[float, float]],
    target_pts: list[tuple[float, float]],
    reg: float = 250.0,
) -> Callable[[float, float], tuple[float, float]]:
    n = len(ctrl_pts)
    k_mat = [[0.0] * (n + 3) for _ in range(n + 3)]
    y_mat = [[0.0, 0.0] for _ in range(n + 3)]
    for i in range(n):
        xi, yi = ctrl_pts[i]
        for j in range(n):
            if i == j:
                k_mat[i][j] = reg
            else:
                dx = xi - ctrl_pts[j][0]
                dy = yi - ctrl_pts[j][1]
                k_mat[i][j] = tps_kernel(dx * dx + dy * dy)
        k_mat[i][n] = 1.0
        k_mat[i][n + 1] = xi
        k_mat[i][n + 2] = yi
        k_mat[n][i] = 1.0
        k_mat[n + 1][i] = xi
        k_mat[n + 2][i] = yi
        y_mat[i][0] = target_pts[i][0]
        y_mat[i][1] = target_pts[i][1]
    weights = solve_linear_system(k_mat, y_mat)

    def eval_tps(x: float, y: float) -> tuple[float, float]:
        ox = weights[n][0] + weights[n + 1][0] * x + weights[n + 2][0] * y
        oy = weights[n][1] + weights[n + 1][1] * x + weights[n + 2][1] * y
        for i in range(n):
            dx = x - ctrl_pts[i][0]
            dy = y - ctrl_pts[i][1]
            u = tps_kernel(dx * dx + dy * dy)
            ox += weights[i][0] * u
            oy += weights[i][1] * u
        return (ox, oy)

    return eval_tps


def fit_similarity(
    src_pts: list[tuple[float, float]],
    dst_pts: list[tuple[float, float]],
) -> tuple[float, float, float, float]:
    n = len(src_pts)
    sx = sum(p[0] for p in src_pts) / n
    sy = sum(p[1] for p in src_pts) / n
    dx = sum(p[0] for p in dst_pts) / n
    dy = sum(p[1] for p in dst_pts) / n
    num_cos = num_sin = denom = 0.0
    for (x, y), (u, v) in zip(src_pts, dst_pts, strict=True):
        x0, y0 = x - sx, y - sy
        u0, v0 = u - dx, v - dy
        num_cos += x0 * u0 + y0 * v0
        num_sin += x0 * v0 - y0 * u0
        denom += x0 * x0 + y0 * y0
    a = num_cos / denom
    b = num_sin / denom
    tx = dx - (a * sx - b * sy)
    ty = dy - (b * sx + a * sy)
    return a, b, tx, ty


def apply_sim(pt: tuple[float, float], sim: tuple[float, float, float, float]) -> tuple[float, float]:
    a, b, tx, ty = sim
    return (a * pt[0] - b * pt[1] + tx, b * pt[0] + a * pt[1] + ty)


def cut_polygon_leaf(
    src_im: Image.Image,
    poly_pts: list[tuple[int, int]],
    feather: float = 0.8,
    soft_fade_fn: Callable[[int, int], float] | None = None,
) -> tuple[Image.Image, tuple[int, int]]:
    mask = Image.new("L", src_im.size, 0)
    ImageDraw.Draw(mask).polygon(poly_pts, fill=255)
    if feather > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(feather))
    orig_a = src_im.getchannel("A")
    comp = Image.composite(orig_a, Image.new("L", src_im.size, 0), mask)
    bbox = comp.point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox is None:
        raise ValueError("Cut polygon yielded an empty leaf mask.")
    orig_crop = orig_a.crop(bbox)
    mask_crop = mask.crop(bbox)
    res = src_im.crop(bbox).copy()
    cw, ch = res.size
    ox, oy = bbox[0], bbox[1]
    ob = orig_crop.tobytes()
    mb = mask_crop.tobytes()
    if soft_fade_fn is None:
        out_a = bytes(min(a, m) for a, m in zip(ob, mb, strict=True))
    else:
        out_arr = bytearray(cw * ch)
        for idx in range(cw * ch):
            base_a = ob[idx] if ob[idx] < mb[idx] else mb[idx]
            if base_a:
                fx = ox + (idx % cw)
                fy = oy + (idx // cw)
                w = max(0.0, min(1.0, soft_fade_fn(fx, fy)))
                out_arr[idx] = int(base_a * w)
        out_a = bytes(out_arr)
    res.putalpha(Image.frombytes("L", (cw, ch), out_a))
    tb = res.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    if tb is None:
        raise ValueError("Trimmed leaf mask is empty.")
    return res.crop(tb), (ox + tb[0], oy + tb[1])


def resample_curve(pts: list[tuple[float, float]], n_out: int) -> list[tuple[float, float]]:
    cum = [0.0]
    for i in range(len(pts) - 1):
        cum.append(cum[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    tot = cum[-1]
    out: list[tuple[float, float]] = []
    seg = 0
    for k in range(n_out):
        t = (k / (n_out - 1)) * tot
        while seg < len(cum) - 2 and cum[seg + 1] < t:
            seg += 1
        sl = cum[seg + 1] - cum[seg]
        u = 0.0 if sl < 1e-6 else (t - cum[seg]) / sl
        out.append(
            (
                pts[seg][0] + u * (pts[seg + 1][0] - pts[seg][0]),
                pts[seg][1] + u * (pts[seg + 1][1] - pts[seg][1]),
            )
        )
    return out


def warp_leaf_to_world(
    cut_im: Image.Image,
    cut_offset: tuple[int, int],
    src_landmarks_full: list[tuple[float, float]],
    dst_landmarks_world: list[tuple[float, float]],
    pad: int = 55,
    grid_step: int = 16,
    reg: float = 240.0,
    flip_x: bool = False,
) -> tuple[Image.Image, int, int]:
    w, h = cut_im.size
    ox, oy = cut_offset
    work_im = cut_im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip_x else cut_im

    def to_cut(pt: tuple[float, float]) -> tuple[float, float]:
        lx, ly = pt[0] - ox, pt[1] - oy
        return (w - 1 - lx, ly) if flip_x else (lx, ly)

    src_lm = [to_cut(p) for p in src_landmarks_full]
    sim = fit_similarity(src_lm, dst_landmarks_world)

    anchors_src: list[tuple[float, float]] = []
    anchors_dst: list[tuple[float, float]] = []
    for gx in (0.0, w * 0.5, float(w)):
        for gy in (0.0, h * 0.5, float(h)):
            min_d = min(math.hypot(gx - sx, gy - sy) for sx, sy in src_lm)
            if min_d > max(w, h) * 0.42:
                anchors_src.append((gx, gy))
                anchors_dst.append(apply_sim((gx, gy), sim))

    all_src = src_lm + anchors_src
    all_dst = list(dst_landmarks_world) + anchors_dst

    corners_w = [apply_sim((float(cx), float(cy)), sim) for cx in (0, w) for cy in (0, h)] + all_dst
    wx0 = math.floor(min(p[0] for p in corners_w)) - pad
    wy0 = math.floor(min(p[1] for p in corners_w)) - pad
    wx1 = math.ceil(max(p[0] for p in corners_w)) + pad
    wy1 = math.ceil(max(p[1] for p in corners_w)) + pad
    ow, oh = wx1 - wx0, wy1 - wy0

    dst_local = [(p[0] - wx0, p[1] - wy0) for p in all_dst]
    inv_tps = fit_tps_2d(dst_local, all_src, reg=reg)

    mesh = []
    nx = max(2, math.ceil(ow / grid_step))
    ny = max(2, math.ceil(oh / grid_step))
    nodes = [[inv_tps(ix * ow / nx, iy * oh / ny) for ix in range(nx + 1)] for iy in range(ny + 1)]
    for iy in range(ny):
        for ix in range(nx):
            x0_b = round(ix * ow / nx)
            x1_b = round((ix + 1) * ow / nx)
            y0_b = round(iy * oh / ny)
            y1_b = round((iy + 1) * oh / ny)
            if x1_b <= x0_b or y1_b <= y0_b:
                continue
            nw, sw, se, ne = (
                nodes[iy][ix],
                nodes[iy + 1][ix],
                nodes[iy + 1][ix + 1],
                nodes[iy][ix + 1],
            )
            mesh.append(
                (
                    (x0_b, y0_b, x1_b, y1_b),
                    (nw[0], nw[1], sw[0], sw[1], se[0], se[1], ne[0], ne[1]),
                )
            )

    warped = work_im.transform((ow, oh), Image.Transform.MESH, mesh, Image.Resampling.BICUBIC)
    tb = warped.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if tb:
        warped = warped.crop(tb)
        wx0 += tb[0]
        wy0 += tb[1]
    return warped, wx0, wy0


def rebuild_bushes_from_gimp_export(gimp_layers_dir: Path) -> list[dict[str, Any]]:
    manifest = json.loads((gimp_layers_dir / "manifest.json").read_text(encoding="utf-8"))
    shadows = json.loads((gimp_layers_dir / "per_plant_shadows.json").read_text(encoding="utf-8"))

    bush_imgs_gimp: list[dict[str, Any]] = []
    for item in manifest:
        im = Image.open(item["path"]).convert("RGBA")
        # Normalize legacy fern1-* GIMP layer names to hosta1-*
        clean_meta = dict(item)
        clean_meta["name"] = str(clean_meta["name"]).replace("fern1", "hosta1")
        bush_imgs_gimp.append({"meta": clean_meta, "im": im, "x": item["x"], "y": item["y"]})

    for sh_idx in range(1, len(manifest)):
        sh_info = shadows[sh_idx]
        if not sh_info:
            continue
        sh_im = Image.open(sh_info["path"]).convert("RGBA")
        sx, sy = sh_info["x"], sh_info["y"]
        sw, sh = sh_im.size
        for j in range(sh_idx):
            b = bush_imgs_gimp[j]
            bx, by = b["x"], b["y"]
            bw, bh = b["im"].size
            ix0, iy0 = max(sx, bx), max(sy, by)
            ix1, iy1 = min(sx + sw, bx + bw), min(sy + sh, by + bh)
            if ix1 <= ix0 or iy1 <= iy0:
                continue
            sh_crop = sh_im.crop((ix0 - sx, iy0 - sy, ix1 - sx, iy1 - sy))
            b_crop = b["im"].crop((ix0 - bx, iy0 - by, ix1 - bx, iy1 - by))
            clipped_a = Image.composite(
                sh_crop.getchannel("A"),
                Image.new("L", sh_crop.size, 0),
                b_crop.getchannel("A"),
            )
            sh_clipped = sh_crop.copy()
            sh_clipped.putalpha(clipped_a)
            b_crop.alpha_composite(sh_clipped)
            b["im"].paste(b_crop, (ix0 - bx, iy0 - by))

    custom_x_1920 = {1: 845.0, 4: 415.0, 5: 820.0, 7: 245.0, 8: 910.0}
    custom_y_offset = {1: 4.0, 4: -6.0, 5: 8.0, 8: -24.0}

    scene_bushes: list[dict[str, Any]] = []
    for idx, b in enumerate(bush_imgs_gimp):
        meta = b["meta"]
        im = b["im"]
        w1920 = max(1, round(im.width * SCALE_1920))
        h1920 = max(1, round(im.height * SCALE_1920))
        x1920 = custom_x_1920.get(idx, round(b["x"] * SCALE_1920, 1))
        y1920 = round(b["y"] * SCALE_1920 - 12.0 + custom_y_offset.get(idx, 0.0), 1)
        im_small = im.resize((w1920, h1920), Image.Resampling.LANCZOS)
        slug = f"bush_{idx:02d}_{meta['name']}.webp"
        im_small.save(OUT_WEB / slug, "WEBP", quality=86, method=4)
        tier = "back" if idx < 3 else ("mid" if idx < 7 else "front")
        scene_bushes.append(
            {
                "id": f"bush_{idx:02d}",
                "name": meta["name"],
                "href": f"./data/images/plants-scene/{slug}",
                "x": x1920,
                "y": y1920,
                "w": w1920,
                "h": h1920,
                "tier": tier,
                "root": [round(x1920 + w1920 * 0.5, 1), round(min(1095.0, y1920 + h1920 * 0.96), 1)],
            }
        )
    return scene_bushes


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild hero leaf cutouts and real_foliage_manifest.json.")
    parser.add_argument(
        "--gimp-layers-dir",
        type=Path,
        default=None,
        help="Optional directory with exported GIMP bush layers & shadows (otherwise keeps existing bushes).",
    )
    args = parser.parse_args()

    OUT_WEB.mkdir(parents=True, exist_ok=True)
    existing = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    scene_bushes = (
        rebuild_bushes_from_gimp_export(args.gimp_layers_dir)
        if args.gimp_layers_dir is not None
        else existing["bushes"]
    )

    hosta_path = DATA_IMG / "hosta1-1.png"
    fern_path = DATA_IMG / "fern2.png"
    if not hosta_path.exists() or not fern_path.exists():
        raise FileNotFoundError(
            f"Missing raw botanical sheets ({hosta_path} / {fern_path}) needed to re-cut hero leaves."
        )

    h1_src = Image.open(hosta_path).convert("RGBA")
    f2_src = Image.open(fern_path).convert("RGBA")

    rims = existing["rims"]
    c_wing = [(float(x), float(y)) for x, y in rims["wing"]]
    c_crown = [(float(x), float(y)) for x, y in rims["crown"]]
    c_chest = [(float(x), float(y)) for x, y in rims["chest"]]
    c_tail = [(float(x), float(y)) for x, y in rims["tail"]]
    c_far_wing = [(float(x), float(y)) for x, y in rims["far_wing"]]

    # 1. Far wing: slender top frond of fern2
    cut_fw, off_fw = cut_polygon_leaf(
        f2_src,
        [
            (1090, 46),
            (1150, 46),
            (1275, 155),
            (1355, 245),
            (1405, 365),
            (1385, 485),
            (1235, 495),
            (1182, 425),
            (1152, 330),
            (1126, 220),
            (1095, 105),
        ],
    )
    src_fw_rachis: list[tuple[float, float]] = [
        (1298, 475),
        (1268, 392),
        (1232, 308),
        (1192, 222),
        (1148, 136),
        (1102, 56),
    ]
    im_fw, x_fw, y_fw = warp_leaf_to_world(
        cut_fw, off_fw, src_fw_rachis, resample_curve(c_far_wing, 6), reg=280.0
    )

    # 2. Near wing outer primaries: isolated right frond of fern2
    frond_poly = [
        (2075, 790),
        (2115, 700),
        (2145, 616),
        (2215, 590),
        (2282, 554),
        (2355, 545),
        (2445, 545),
        (2532, 550),
        (2530, 566),
        (2455, 612),
        (2375, 670),
        (2325, 735),
        (2290, 798),
        (2248, 840),
        (2155, 835),
        (2090, 815),
    ]
    cut_nwf, off_nwf = cut_polygon_leaf(f2_src, frond_poly)
    src_nwf_edge: list[tuple[float, float]] = [
        (2125, 725),
        (2170, 648),
        (2238, 594),
        (2305, 564),
        (2385, 553),
        (2455, 552),
        (2522, 554),
    ]
    wing_dense = resample_curve(c_wing, 20)
    im_nwf, x_nwf, y_nwf = warp_leaf_to_world(
        cut_nwf, off_nwf, src_nwf_edge, resample_curve(wing_dense[5:], 7), reg=260.0
    )

    # 3. Near wing shoulder: white-rimmed hosta1-1 blade
    hosta_blade_poly = [
        (836, 700),
        (835, 675),
        (866, 634),
        (912, 586),
        (972, 554),
        (1048, 538),
        (1126, 520),
        (1198, 498),
        (1224, 502),
        (1212, 552),
        (1205, 618),
        (1178, 676),
        (1140, 735),
        (1098, 790),
        (1045, 822),
        (985, 832),
        (930, 820),
        (920, 780),
        (884, 738),
    ]
    cut_nwl, off_nwl = cut_polygon_leaf(
        h1_src,
        hosta_blade_poly,
        soft_fade_fn=lambda _fx, fy: (832.0 - fy) / 55.0 if fy > 777.0 else 1.0,
    )
    src_nwl_rim: list[tuple[float, float]] = [
        (840, 686),
        (862, 654),
        (892, 614),
        (930, 580),
        (978, 558),
        (1035, 546),
        (1095, 533),
        (1155, 516),
        (1214, 504),
    ]
    im_nwl, x_nwl, y_nwl = warp_leaf_to_world(
        cut_nwl, off_nwl, src_nwl_rim, resample_curve(wing_dense[:15], 9), reg=65.0
    )

    # 4. Tail & back: feathered fern2 frond sweeping down-right
    cut_tf, off_tf = cut_polygon_leaf(
        f2_src,
        frond_poly,
        soft_fade_fn=lambda fx, _fy: min(1.0, (fx - 2080.0) / 85.0) if fx < 2165.0 else 1.0,
    )
    src_tf_edge: list[tuple[float, float]] = [
        (2125, 725),
        (2185, 635),
        (2265, 580),
        (2355, 556),
        (2445, 553),
        (2522, 554),
    ]
    im_tf, x_tf, y_tf = warp_leaf_to_world(cut_tf, off_tf, src_tf_edge, resample_curve(c_tail, 6), reg=220.0)

    # 5. Breast leaf: dark emerald hosta1-1 blade
    cut_chest, off_chest = cut_polygon_leaf(
        h1_src,
        hosta_blade_poly,
        soft_fade_fn=lambda _fx, fy: (832.0 - fy) / 60.0 if fy > 772.0 else 1.0,
    )
    src_ch_rim: list[tuple[float, float]] = [
        (1214, 504),
        (1145, 520),
        (1065, 540),
        (978, 560),
        (905, 602),
        (845, 678),
    ]
    chest_dense = resample_curve(c_chest, 14)
    im_ch, x_ch, y_ch = warp_leaf_to_world(
        cut_chest, off_chest, src_ch_rim, resample_curve(chest_dense[3:], 6), reg=120.0
    )

    # 6. Head & beak leaf: flipped hosta1-1 stalk leaf matching crown + beak tip + upper throat
    cut_hb, off_hb = cut_polygon_leaf(
        h1_src,
        [
            (1395, 1055),
            (1412, 1026),
            (1448, 1008),
            (1492, 1006),
            (1536, 1022),
            (1592, 1058),
            (1652, 1100),
            (1698, 1148),
            (1735, 1196),
            (1766, 1244),
            (1725, 1240),
            (1655, 1236),
            (1578, 1226),
            (1505, 1206),
            (1445, 1178),
            (1410, 1130),
        ],
        soft_fade_fn=lambda fx, _fy: (fx - 1398.0) / 72.0 if fx < 1470.0 else 1.0,
    )
    src_hb_crown: list[tuple[float, float]] = [
        (1415, 1032),
        (1455, 1014),
        (1495, 1014),
        (1545, 1035),
        (1605, 1074),
        (1665, 1120),
        (1715, 1174),
        (1756, 1236),
    ]
    src_hb_throat: list[tuple[float, float]] = [(1702, 1232), (1635, 1226), (1560, 1214)]
    crown_dense = resample_curve(c_crown, 10)
    dst_hb = resample_curve(crown_dense[1:], 8) + resample_curve(chest_dense[:6], 4)[1:]
    im_hb, x_hb, y_hb = warp_leaf_to_world(
        cut_hb, off_hb, src_hb_crown + src_hb_throat, dst_hb, reg=65.0, flip_x=True
    )

    hero_specs = [
        (
            "hero_01_far_wing_frond",
            im_fw,
            x_fw,
            y_fw,
            "back",
            [770, 1075],
            "Дальнее крыло (перо fern2)",
        ),
        (
            "hero_02_near_wing_frond",
            im_nwf,
            x_nwf,
            y_nwf,
            "mid",
            [845, 1075],
            "Перья ближнего крыла (fern2)",
        ),
        (
            "hero_04_tail_leaf",
            im_tf,
            x_tf,
            y_tf,
            "mid",
            [870, 1080],
            "Хвост (перо папоротника fern2)",
        ),
        (
            "hero_06_chest_leaf",
            im_ch,
            x_ch,
            y_ch,
            "mid",
            [815, 1080],
            "Грудь (тёмный лист хосты hosta1)",
        ),
        (
            "hero_03_near_wing_leaf",
            im_nwl,
            x_nwl,
            y_nwl,
            "mid",
            [835, 1075],
            "Кромка ближнего крыла (белый кант хосты hosta1)",
        ),
        (
            "hero_05_head_beak_leaf",
            im_hb,
            x_hb,
            y_hb,
            "front",
            [805, 1080],
            "Голова и клюв (лист хосты hosta1)",
        ),
    ]

    hero_manifest = []
    for slug, him, hx, hy, tier, root_pt, role in hero_specs:
        out_p = OUT_WEB / f"{slug}.webp"
        him.save(out_p, "WEBP", quality=90, method=4)
        hero_manifest.append(
            {
                "id": slug,
                "role": role,
                "href": f"./data/images/plants-scene/{slug}.webp",
                "x": hx,
                "y": hy,
                "w": him.width,
                "h": him.height,
                "tier": tier,
                "root": root_pt,
            }
        )
        print(f"Saved {slug:26s} at ({hx:4d}, {hy:4d}) size=({him.width:3d}x{him.height:3d})")

    out_payload = {
        "spawn": [SPAWN_X, SPAWN_Y],
        "oy": OY,
        "s_b": S_B,
        "bushes": scene_bushes,
        "heroes": hero_manifest,
        "rims": existing["rims"],
    }
    MANIFEST_PATH.write_text(
        json.dumps(out_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
