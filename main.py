"""Write the winning AI video formula to entry.txt (single gated write)."""

import os
from pathlib import Path

TEXT = """LOCKED-3 FORMULA
TEMPLATE: 'Pixar 3D, 9:16, 24fps | [CHAR] | [ACTION] | [SETTING] | [LIGHT] | seed 42 | ref milo.png | neg: morphing.'
WORKFLOW: 1 Freeze Milo's sheet. 2 Approve ref. 3 Fill only ACTION/SETTING/LIGHT per scene. 4 Img2video 5s/scene, motion 3/10. 5 Sound pass. 6 QC frames.
TOOLS: Leonardo ref; Runway Gen-4 img2video; ElevenLabs clones; CapCut mix.
CHARACTER: 'Milo, small orange tabby, big green eyes, blue knitted scarf.' Same words+seed 42+milo.png every prompt; one changed word = a new character.
SOUND: one cloned voice/character (Milo: warm tenor); rain -18dB; piano 60bpm, same track; Milo's meow is one clip reused.
QUALITY: 1080x1920, 24fps, Pixar 3D, soft warm light, slow motion, no zoom, CFG 7.
SCENES: S1 walks alone in gentle rain, lantern unlit. S2 lantern lights warm gold, rain turns to sparkles. S3 shares light with friends under one big umbrella.
CARRY-OVER: same seed, ref, voices, style, music every scene; end each scene on the next scene's opening frame."""


def main():
    assert 1 <= len(TEXT) <= 1000, "gate: entry.txt must be 1-1000 chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
