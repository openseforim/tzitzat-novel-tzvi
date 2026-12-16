"""Cut high-res Sasportas page PNGs into overlapping horizontal strips for proofreading.

  py -3.13 -I scripts/crops.py OUTDIR p007 p008 ...
"""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT.parent / "openseforim-scans" / "kaggle" / "batch3" / "pages" / "sasportas"
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

# Source PNGs are ~3260x4700 px (about 41 printed lines). Use ~920 px strips with 140 px overlap (~8-9 lines each),
# resized to 2200 px wide for crisp, fast reading.
STRIP, OVER = 920, 140
TARGET_W = 2200

for stem in sys.argv[2:]:
    src = SRC_DIR / f"{stem}.png"
    if not src.exists():
        sys.exit(f"missing {src}")
    im = Image.open(src).convert("L")
    w, h = im.size
    top, bottom = int(h * 0.04), int(h * 0.96)
    k, y = 1, top
    while y < bottom - OVER:
        box = (int(w * 0.02), y, int(w * 0.98), min(y + STRIP, bottom))
        c = im.crop(box)
        if c.width > TARGET_W:
            c = c.resize((TARGET_W, round(c.height * TARGET_W / c.width)), Image.LANCZOS)
        c.save(out / f"{stem}_{k}.png")
        k += 1
        y += STRIP - OVER
    print(stem, im.size, k - 1, "strips", flush=True)
