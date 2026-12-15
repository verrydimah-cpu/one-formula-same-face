"""One Formula, Same Face: print/write a reusable AI image formula."""

import os

FORMULA = """FACE LOCK verbatim:MARA VOSS,34,long-oval,high cheekbones,wide almond hazel eyes(1 eye apart),straight brows(R split,8mm scar),straight nose,full lower lip,2mm tooth gap,olive skin,pores+freckles,black mole 1cm under L eye,low hairline,asym. copper bob #B4552D(L tucked,R jaw-length).
STYLE+LIGHT:matte gouache,dry-brush;only #1E3A3A,#E8DCC3,#B4552D,#D9A441;3200K warm key L 45°,soft shadows R,#7FA8A0 cool rim R,low-contrast,no gloss.
TEMPLATE:[FACE LOCK;ref.85,seed4217]+[pose=3/4,chin level]+[wardrobe=cream]+[scene=interior]+[camera=50mm eye-level]+[STYLE+LIGHT];neg:symmetric bob,round eyes,extra fingers
SCENES:1 Mara jars,dawn bakery,apron,gaze L.2 Mara rainy tram,teal coat,ticket,gaze lens.3 Mara rooftop herbs,dusk,ochre scarf,3/4 profile.Same scar/mole/gap/bob/light.
CHECK pass/fail:likeness drift=scar+mole+gap+spacing?light mismatch=warm-L/cool-R,shadows R?palette creep=4 hexes only,no blue/pink?almond eyes,5 fingers,matte grain.Fail:seed+1,ref.90,slots only.Reuse:swap name/markers."""

assert 1 <= len(FORMULA) <= 1000, len(FORMULA)

if __name__ == "__main__":
    print(FORMULA)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORMULA + "\n")
