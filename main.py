"""Write a locked-character AI video formula to /output/entry.txt.

Gate: UTF-8 text, 1-1000 characters.
"""

import os

ENTRY = (
    "1 SHEET (front/side/back/3-4+6 expressions, white bg): always: "
    "'Piko, original teal axolotl courier, round head=1/3 body, cream belly, "
    "3 navy freckles left cheek, coral scarf, mustard satchel; flat 2D, "
    "ink outline, #2BB3A3/#FF7A66/#FFC24B'.\n"
    "2 SHOT: '[anchors]+[action/pose/expression]+[setting]+[camera/move]+[light]'. "
    "Neg: 'new outfit,extra limbs/fingers,text,watermark,3D,photoreal,drift'.\n"
    "3 LOCK: fixed seed; sheet=image-ref, identity .75-.85; LoRA/adapter on 20 "
    "crops if supported; scarf/satchel/palette/bg plates/props unchanged; "
    "end frame=next start; match-cut on action.\n"
    "4 VOICE: one profile 'bright young, slight lisp, 150wpm'; dialogue first, "
    ".3s pauses; animate to audio, viseme lip-sync, check plosives; ambience "
    "-24LUFS, music -18, SFX on action.\n"
    "5 QC: reject freckle/scarf/palette drift; deflicker, temporal denoise, "
    "inpaint artifacts, upscale 2x, 12->24fps; export 1080x1920 H264 CRF16 AAC.\n"
    "FIX: drift=raise ref/lower motion; warped hands=crop/regenerate; "
    "lip lag=shift audio +/-2f."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"gate: {len(ENTRY)} chars, limit 1000"
    assert ENTRY.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
