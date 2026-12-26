import os
from pathlib import Path

# Bench note, 30 g: coffee stays bitter, vanilla stays underneath it.
RECIPE = """Black Opium-Inspired Kitchen Perfume (30 g)
Weigh: black coffee absolute 1.5 g; vanilla absolute 1.2 g; jasmine absolute 0.5 g; orange blossom absolute 0.4 g; pear accord 0.3 g; pink pepper oil 0.15 g; patchouli oil 0.35 g; cedarwood oil 0.4 g; perfumer's alcohol 25.2 g.
In a clean glass bottle blend patchouli, cedar and vanilla, then coffee, until dark and syrupy: unsweetened coffee leads, vanilla only warms it. Add jasmine, orange blossom, pear and pink pepper as a lift, never the headline. Pour in half the alcohol, swirl clear, then the rest.
Cap, label, macerate 14 days cool and dark, shaking daily week one; cure 7 days untouched. Chill overnight, filter if cloudy, bottle.
Patch test one drop inside the elbow for 24 hours; stop if itching or redness occurs. Respect supplier skin-use limits; keep from eyes, broken skin and flames. Pepper-pear and white flowers should yield to bitter coffee over vanilla on patchouli-cedar: deep gourmand, not a sweet cafe drink."""

def pour():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    pour()
