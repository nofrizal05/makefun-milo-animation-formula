#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes one production-ready formula (under the 1000-character gate) to
/output/entry.txt: a verbatim character lock for Milo, a prompt template,
a concrete tool chain with settings, a locked sound bed, and a five-scene
application from the rainy street to the lantern's glow.
"""

import os

ENTRY = """MILO & RAIN LANTERN: paste verbatim/shot, vary only [ACTION]/[CAMERA].
LOCK:"Milo,small round orange tabby,cream muzzle/belly,3 forehead stripes,nicked left ear,amber eyes,teal scarf,2.5-head body,3D fur"+ref-sheet(front/side/3-4);same model,seed42.
PROMPT:[LOCK]+[ACTION]+"rainy street,rain-lantern(bamboo ribs,amber glow)"+[CAMERA]+"teal rain,amber key light,wet reflections,shallow DoF,16:9";neg:redesign/extra limbs/morph/text.
FLOW:Flux/Midjourney stills(--cref sheet --cw100 --ar16:9)>Kling/Runway i2v(5s,24fps,motion3/10;last frame=next first)>Topaz1080p denoise>DaVinci teal-amber LUT.
SOUND:one bed:rain-18dB,lantern hum220Hz,glass-chime/piano E-G-B@72bpm,no dialogue,same "mrrp";duck-6dB under chime.
SCENES:1 street,shakes rain,lantern dark.2 CU paw touches it,flicker+chime.3 tracking carries it,puddle reflections.4 alley gust,scarf flutters,shields flame.5 bridge,rain eases,glow blooms,wide end.
QC:reject stripe/ear/scarf/proportion drift;regen same seed+ref,never reword Milo.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
