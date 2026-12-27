#!/usr/bin/env python3
"""Free shot-list builder: script/lyrics -> timed, directed shot list.

Usage:
  shotlist.py script.txt [--bpm 120] [--bars-per-shot 2]
              [--style "reference style notes"] [--cast "cast lock text"]

Each non-empty line of the script becomes one shot. Timing assumes
4/4: one bar = 4 beats. Output is Markdown with a generation prompt
per shot, ready to paste into a video generator.
"""
import argparse
import sys

CAMERA_CYCLE = [
    ("wide", "slow push-in"),
    ("medium", "orbit left"),
    ("close-up", "static, slight handheld"),
    ("medium", "tracking alongside"),
    ("wide", "crane up reveal"),
    ("close-up", "whip pan in"),
]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script", help="text file, one lyric/script line per shot")
    ap.add_argument("--bpm", type=float, default=120.0)
    ap.add_argument("--bars-per-shot", type=float, default=2.0)
    ap.add_argument("--style", default="", help="reference style notes")
    ap.add_argument("--cast", default="", help="character cast-lock text")
    args = ap.parse_args()

    with open(args.script, encoding="utf-8") as fh:
        lines = [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    if not lines:
        print("No script lines found.", file=sys.stderr)
        return 1

    shot_seconds = args.bars_per_shot * 4 * 60.0 / args.bpm
    print(f"# Shot list — {len(lines)} shots, {shot_seconds:.1f}s each, "
          f"total {shot_seconds * len(lines):.1f}s at {args.bpm:g} BPM\n")
    for i, line in enumerate(lines):
        start, end = i * shot_seconds, (i + 1) * shot_seconds
        size, move = CAMERA_CYCLE[i % len(CAMERA_CYCLE)]
        prompt_parts = [p for p in (args.cast, args.style) if p]
        prompt = "; ".join(prompt_parts + [
            f"{size} shot, {move}", f"action: {line}",
            "no text, no watermark"])
        print(f"## Shot {i + 1} — {start:.1f}s–{end:.1f}s")
        print(f"- Line: {line}")
        print(f"- Camera: {size}, {move}")
        print(f"- Prompt: {prompt}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
