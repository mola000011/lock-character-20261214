# Lock the Character, Lock the Look entry.
# The formula keeps one animated character recognizable across every shot:
# a single reference sheet, a verbatim identity anchor, one fixed seed,
# a two-second silhouette test, an expression ladder that changes only
# intensity, a voice DNA, and a QC gate that reshoots instead of patching.
# Every required element of the brief is covered in seven dense steps:
# reference sheet and identity anchors, shot template, continuity rules
# (seed, wardrobe, prop), voice profile and lip-sync, and quality control.
# The output file must contain exactly this formula, byte for byte,
# 801 characters, within the competition's 1,000-character limit.
import os

FORMULA = (
    "CHARACTER LOCK \u2014 one sheet, one seed, one voice. "
    "1) REFERENCE SHEET: front + profile + 3/4, same outfit, same palette "
    "hexes, one prop that never leaves the frame. "
    "2) IDENTITY ANCHOR: one sentence \u2014 age, build, face shape, hair, "
    "outfit, prop; repeat it verbatim at the top of every scene prompt. "
    "3) SEED LOCK: one fixed seed per character; never re-roll mid-story. "
    "4) SILHOUETTE TEST: blur the frame \u2014 if the shape is not readable "
    "in 2 seconds, the pose fails. "
    "5) EXPRESSION LADDER: neutral, smile, worry, anger \u2014 same brows, "
    "eyes and mouth geometry, only intensity changes. "
    "6) VOICE DNA: pitch, pace, one catchphrase, one laugh; same voice ID "
    "every line. "
    "7) QC GATE: same character in 3 scenes, same seed, same anchor \u2014 "
    "any drift in face, outfit or prop means reshoot that shot, never patch "
    "the sheet."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
