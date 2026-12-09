#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13 standard library only; fully deterministic.
"""

import os
import sys

ENTRY = (
    "LOCK (paste verbatim in every scene): Milo, small orange tabby, round "
    "face, big amber eyes, cream belly, short tail, dark-orange tip; "
    "Pixar-style fur, palette #E8833A/#F5C98A, same proportions. Never "
    "change species, age, markings.\n"
    "TEMPLATE: [LOCK]+[SCENE]+[ACTION]+[CAMERA 35mm, eye-level, slow "
    "dolly]+[LIGHT warm lantern glow vs cool blue rain]+[SOUND]+[STYLE "
    "cinematic, 24fps, 16:9, seed 7, motion 4].\n"
    "SCENES: 1 Rainy street, Milo finds the lantern. 2 Alley, lantern "
    "hums, glow grows. 3 Rooftop, Milo lifts lantern, city blooms. 4 "
    "Home, lantern lights window, Milo sleeps.\n"
    "SOUND: rain -18dB throughout; lantern hum 220Hz, +3dB when lit; "
    "piano 72bpm A-minor; no dialogue, soft meows only.\n"
    "WORKFLOW: 1 lock character sheet + 3 ref frames. 2 scene 1, freeze "
    "seed 7. 3 batch scenes 2-4, same seed/prefix. 4 QC vs ref "
    "(SSIM >=0.92), re-roll drifts. 5 grade teal-blue shadows, amber "
    "highlights, LUT LanternWarm.\n"
    "TOOLS: seed-locked image-gen; video-gen motion 4, 24fps; audio mix; "
    "editor, 12f crossfades."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
