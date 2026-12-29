#!/usr/bin/env python3
"""Extract scene-change keyframe boards from authorized site walkthrough videos using ffprobe + ffmpeg."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def extract_storyboard(
    video_path: Path,
    out_dir: Path,
    scene_threshold: float = 0.2,
    max_frames: int = 24,
) -> dict:
    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("ffmpeg and ffprobe are required on PATH")

    probe = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,size:stream=width,height,r_frame_rate",
            "-of",
            "json",
            str(video_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    meta = json.loads(probe.stdout)
    duration = float(meta.get("format", {}).get("duration") or 0.0)

    out_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    pattern = str(frames_dir / "frame_%02d.jpg")
    # Extract scene transitions; fallback to uniform interval if scene filter captures too few frames
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(video_path),
            "-vf",
            f"select='gt(scene,{scene_threshold})',scale=960:-2",
            "-fps_mode",
            "vfr",
            "-frames:v",
            str(max_frames),
            "-q:v",
            "3",
            pattern,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    frames = sorted(frames_dir.glob("frame_*.jpg"))
    if len(frames) < 4 and duration > 0:
        fps = min(1.0, max_frames / max(duration, 1.0))
        subprocess.run(
            [
                ffmpeg,
                "-y",
                "-i",
                str(video_path),
                "-vf",
                f"fps={fps:.4f},scale=960:-2",
                "-frames:v",
                str(max_frames),
                "-q:v",
                "3",
                pattern,
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        frames = sorted(frames_dir.glob("frame_*.jpg"))

    lines = [
        f"# Video Storyboard — {video_path.name}",
        "",
        f"- **Duration:** `{duration:.2f}s`",
        f"- **Extracted Frames:** `{len(frames)}`",
        "",
        "| Beat | Frame File | Est. Window |",
        "| :--- | :--- | :--- |",
    ]
    step = duration / max(len(frames), 1)
    for idx, fpath in enumerate(frames):
        lines.append(f"| `{idx + 1:02d}` | `frames/{fpath.name}` | `{idx * step:.1f}s` |")

    board_path = out_dir / "storyboard.md"
    board_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "video": str(video_path),
        "duration_seconds": round(duration, 2),
        "frames_count": len(frames),
        "storyboard_path": str(board_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract timestamped keyframe storyboard from video")
    parser.add_argument("video", help="Input video file path")
    parser.add_argument("--out", default=".orchestra/storyboard", help="Output directory")
    parser.add_argument("--threshold", type=float, default=0.2, help="ffmpeg scene change threshold (0..1)")
    parser.add_argument("--max-frames", type=int, default=24)
    args = parser.parse_args()

    result = extract_storyboard(
        Path(args.video).resolve(),
        Path(args.out).resolve(),
        scene_threshold=args.threshold,
        max_frames=args.max_frames,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
