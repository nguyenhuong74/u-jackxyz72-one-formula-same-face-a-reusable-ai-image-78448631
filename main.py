#!/usr/bin/env python3
"""Write one reusable same-face AI image formula to /output/entry.txt."""
import os

ENTRY = """Locks verbatim;edit [slots] only.
FACE:Mara Voss,34,oval,wide cheeks,tapered chin,eyes 1-width apart,deep-set amber,thick low straight brows,long straight nose,small mouth/full lower lip,left-brow scar,mole below right lip,olive skin,pores/fine lines,straight hairline,centre-part black jaw-bob.
STYLE+LIGHT:35mm editorial,muted teal/ochre,soft grain,no filter;soft key cam-left 45° 5600K,warm fill,rim back-right,low contrast,teal shadows.
TEMPLATE:[FACE]+[STYLE+LIGHT]+[SCENE=studio]+[POSE=stand,eyes lens]+[WARDROBE=rust sweater]+[CAMERA=85mm eye-level waist-up];front/¾/profile refs,adapter .75,fixed seed/set.Negative:different/younger,twin,plastic/glam,new hair,extra fingers.
SCENES:1 rainy market,bag,raincoat 2 library,reading,50mm profile 3 rooftop dusk,rail,turtleneck—locks same.
QC any NO=reject:scar+mole?brows/nose/mouth same?amber eyes?key-left/rim-right,catchlights?teal/ochre+grain,not plastic?5 fingers/hand?Fix:restore locks,adapter+.05,denoise↓,seed+1.Reuse:swap FACE+refs only."""


def validate(text):
    """Enforce the gate: 1-1000 UTF-8 chars, non-blank, no control chars."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1..1000")
    bad = [c for c in text if ord(c) < 32 and c != "\n"]
    if bad:
        raise ValueError(f"entry has control characters: {bad!r}")
    text.encode("utf-8")  # raises if not encodable
    for marker in ("FACE:", "STYLE+LIGHT:", "TEMPLATE:", "SCENES:", "QC"):
        if marker not in text:
            raise ValueError(f"entry missing section {marker}")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
