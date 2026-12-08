"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula for Milo the Orange Cat and the Rain
Lantern to /output/entry.txt (or MAKEFUN_OUTPUT_DIR/entry.txt).

The formula is 951 characters of UTF-8 text: a verbatim character lock,
a sound lock, four scenes from the rainy street to dawn, and a concrete
workflow with tool settings a studio can follow without guessing.
"""

import os
import sys

ENTRY = """MILO ANIMATION FORMULA - SCENE-LOCKED
CHARACTER LOCK (paste verbatim in every scene prompt): Milo, small orange tabby cat, white chest patch, green eyes, red scarf, round ears, 3:4 body proportions.
SOUND LOCK: steady rain patter -18dB; lantern hum 120Hz sine -24dB; sparse piano 72bpm, same 4-note motif every scene; no dialogue; one soft mew per scene.
S1 RAINY STREET: Milo shelters under an awning, lantern glowing beside him; wide shot, cold blue rain against warm light.
S2 ALLEY: Milo follows the lantern's glow, slow dolly-in, puddle reflections hold the same orange.
S3 LANTERN GLOW: close-up, flame reflected in Milo's green eyes, hum swells, piano motif returns.
S4 DAWN: rain stops, lantern dims, Milo sleeps curled, warm sunrise grade.
WORKFLOW: lock sheet -> storyboard -> Kling 2.1, 24fps, 16:9, seed 42, cfg 7, motion 5 -> Topaz 4K -> teal-orange grade -> QC every frame vs lock sheet. Camera: 35mm, slow dolly, shallow depth of field."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
