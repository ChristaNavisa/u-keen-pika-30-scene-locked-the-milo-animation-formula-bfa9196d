#!/usr/bin/env python3
"""Milo Animation Formula r2 — scene-locked spec generator (stdlib only).

Writes the full scene-locked animation formula to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: same input, same bytes.
"""
import os

ENTRY = (
    "MILO FORMULA - SCENE-LOCKED / "
    "LOCK (verbatim every scene): Milo, small orange tabby, white chest, "
    "white tail tip, green eyes, red scarf, round ears, 3:4 body; "
    "brass lantern #B08D57, flame #FF9A3C. / "
    "SOUND LOCK: rain -18dB; lantern hum 120Hz sine -24dB, flicker 2Hz; "
    "piano 72bpm motif C-E-G-A; one soft mew per scene; no dialogue. / "
    "S1 FIRST RAIN: Milo under awning, lantern lit; wide 35mm, cold blue "
    "rain vs warm glow; rain loud, hum low. / "
    "S2 ALLEY: Milo follows the glow, slow dolly-in, puddles mirror orange; "
    "hum rises, motif returns. / "
    "S3 LANTERN: close-up, flame reflected in green eyes, hum swells, "
    "motif full. / "
    "S4 LANTERN LIT: Milo lifts lantern, light spreads, rain thins; "
    "dolly-out, warm grade. / "
    "S5 DAWN: rain stops, lantern dims, Milo sleeps curled; sunrise gold, "
    "hum fades, final motif note. / "
    "FLOW: lock sheet > storyboard > Kling 2.1, 24fps, 16:9, seed 42 every "
    "scene, cfg 7, motion 5 > Topaz 4K > teal-orange grade; "
    "QC every frame vs LOCK; neg: extra limbs, color drift."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
