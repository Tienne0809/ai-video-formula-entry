#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (1-1000 UTF-8 chars).
The formula: one prompt template + workflow + tool chain + settings that
hold one character, one sound and one look across every scene, applied
scene by scene to the Milo story from the bounty.
"""

import os

ENTRY = (
    "AI ANIMATION FORMULA \u2014 one character, one sound, one look.\n"
    "TEMPLATE: [STYLE Pixar-style 3D, soft warm light] + [CHAR Milo, small orange "
    "tabby, big green eyes, blue knitted scarf] + [SCENE action + setting + mood] "
    "+ [CAMERA shot + slow move] + [MOTION smooth, 24fps] + [SOUND rain, piano, meow].\n"
    "WORKFLOW: 1 lock sheet, seed 4271, ref image. 2 write 3 scene prompts. "
    "3 stills. 4 image-to-video. 5 voice + SFX + score. 6 edit. 7 check vs ref.\n"
    "TOOLS: Midjourney stills \u00b7 Kling 2.1 video \u00b7 ElevenLabs voice \u00b7 Suno score \u00b7 CapCut edit.\n"
    "CHARACTER LOCK: same sheet text + seed 4271 + ref image in every prompt, every scene.\n"
    "SOUND LOCK: Milo voice M1 only; rain loop -18dB; piano 60bpm; same mix all scenes.\n"
    "QUALITY LOCK: 1080x1920, 9:16, 24fps, one style token, motion 4/10, no shake.\n"
    "MILO: S1 rain walk, lantern unlit. S2 lantern gold, rain turns sparkles. "
    "S3 friends share light, one umbrella.\n"
    "CARRY-OVER: last frame of each scene = first frame + ref of next; "
    "re-check sheet before every render."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
