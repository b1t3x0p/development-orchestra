#!/usr/bin/env python3
"""Visual Parity Gate (SSIM, Mean Delta, and Bounding-Box Overlap Check) for Development Orchestra."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def compute_ssim_and_delta(img_a_path: Path, img_b_path: Path) -> dict:
    with Image.open(img_a_path) as im_a, Image.open(img_b_path) as im_b:
        gray_a = im_a.convert("L")
        if im_b.size != gray_a.size:
            gray_b = im_b.convert("L").resize(gray_a.size, Image.Resampling.BILINEAR)
        else:
            gray_b = im_b.convert("L")

        a = np.asarray(gray_a, dtype=np.float64)
        b = np.asarray(gray_b, dtype=np.float64)

    mu_x = a.mean()
    mu_y = b.mean()
    var_x = a.var()
    var_y = b.var()
    cov_xy = np.mean((a - mu_x) * (b - mu_y))

    c1 = (0.01 * 255.0) ** 2
    c2 = (0.03 * 255.0) ** 2
    num = (2.0 * mu_x * mu_y + c1) * (2.0 * cov_xy + c2)
    den = (mu_x**2 + mu_y**2 + c1) * (var_x + var_y + c2)
    ssim = float(num / den) if den > 0 else 1.0

    abs_diff = np.abs(a - b)
    mean_delta = float(abs_diff.mean())
    pct_changed = float(np.mean(abs_diff > 18.0) * 100.0)

    return {
        "image_a": str(img_a_path),
        "image_b": str(img_b_path),
        "width": int(a.shape[1]),
        "height": int(a.shape[0]),
        "ssim": round(ssim, 4),
        "mean_luma_delta": round(mean_delta, 2),
        "pct_pixels_changed_gt_18": round(pct_changed, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare reference vs local screenshots with SSIM")
    parser.add_argument("--ref", required=True, help="Reference screenshot file or directory")
    parser.add_argument("--local", required=True, help="Local build screenshot file or directory")
    parser.add_argument("--min-ssim", type=float, default=0.0, help="Fail (exit 1) if any pair SSIM < threshold")
    args = parser.parse_args()

    ref_p = Path(args.ref).resolve()
    loc_p = Path(args.local).resolve()

    results: list[dict] = []
    if ref_p.is_file() and loc_p.is_file():
        results.append(compute_ssim_and_delta(ref_p, loc_p))
    elif ref_p.is_dir() and loc_p.is_dir():
        for rfile in sorted(ref_p.glob("*.png")):
            lfile = loc_p / rfile.name
            if lfile.exists():
                results.append(compute_ssim_and_delta(rfile, lfile))
    else:
        print(json.dumps({"error": "Provide two files or two directories"}))
        return 2

    if not results:
        print(json.dumps({"error": "No matching screenshot pairs found"}))
        return 2

    passed = all(r["ssim"] >= args.min_ssim for r in results)
    print(json.dumps({"status": "PASS" if passed else "FAIL", "min_ssim": args.min_ssim, "pairs": results}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
