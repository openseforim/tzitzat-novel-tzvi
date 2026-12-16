"""Page images for the scan panel: docs/scans/<stem>.jpg (900 px wide, greyscale) from the extracted batch3 PNGs.

  py -3.13 -I scripts/make_scans.py p006 p007 p008 p009 p010 p011
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT.parent / "openseforim-scans" / "kaggle" / "batch3" / "pages" / "sasportas"
OUT = ROOT / "docs" / "scans"
OUT.mkdir(parents=True, exist_ok=True)

for stem in sys.argv[1:]:
    out = OUT / f"{stem}.jpg"
    if out.exists():
        continue
    src = [p for p in SRC_DIR.glob(f"{stem}.*")]
    if not src:
        sys.exit(f"missing source image for {stem} in {SRC_DIR}")
    im = Image.open(src[0]).convert("L")
    if im.width > 900:
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
    im.save(out, quality=70, optimize=True, progressive=True)
    print(out.name, im.size, f"{out.stat().st_size // 1024} KB")
