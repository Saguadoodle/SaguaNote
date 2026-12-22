#!/usr/bin/env python3
"""Crop individual exam questions using the measured page coordinates at 240 DPI."""
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "sources/raw/digital-electronics"
OUT = ROOT / "docs/public/images/digital-electronics/exams"
DPI = 240

# Coordinates measured on the 1.5x page render; each row is (name, page, x0,y0,x1,y1).
def column(prefix, page, left, right, cuts):
    return [(f"{prefix}-q{i:02}", page, left, a, right, b)
            for i, (a, b) in enumerate(zip(cuts, cuts[1:]), 1)]

CROPS = {
    "2.5学分-数字样卷.pdf": column("e25", 0, 145, 680,
        [173, 244, 267, 314, 339, 432, 478, 502, 548, 573, 597, 642, 805]) + [
        ("e25-q13",0,690,149,1219,391), ("e25-q14",0,690,405,1219,700),
        ("e25-p2",1,145,101,680,246), ("e25-p3",1,145,287,680,663),
        ("e25-p4",1,689,101,1199,291), ("e25-p5",1,689,312,1199,593),
        ("e25-p6",1,689,594,1199,644)],
    "3学分-数字样卷.pdf": column("e30", 0, 145, 687,
        [187, 214, 267, 309, 359, 407, 546, 592, 664, 710]) + [
        ("e30-q10",0,690,162,1198,262), ("e30-q11",0,690,263,1198,426),
        ("e30-p2",0,690,448,1198,558), ("e30-p3",0,690,589,1198,640),
        ("e30-p4",1,139,101,721,443), ("e30-p5",1,139,451,721,800),
        ("e30-p6",1,727,101,1224,331), ("e30-p7",1,727,342,1224,701),
        ("e30-p8",2,145,101,683,359), ("e30-p9",2,145,404,683,475)],
}

def crop(doc, name, page, box, scale=1.5):
    rect = pymupdf.Rect(*(n / scale for n in box))
    pix = doc[page].get_pixmap(clip=rect, dpi=DPI, alpha=False)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    assert img.width > 0 and img.height > 0
    assert ImageOps.grayscale(img).getextrema()[0] < 100, name
    img.save(OUT / f"{name}.png", dpi=(DPI, DPI))
    return name, img

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    images = []
    for filename, rows in CROPS.items():
        with pymupdf.open(RAW / filename) as doc:
            for name, page, *box in rows:
                images.append(crop(doc, name, page, box))
    # Reference-answer diagrams, measured on the 0.5x reference pages.
    with pymupdf.open(RAW / "数字电子技术_作业题汇编（含参考答案）.pdf") as doc:
        for name, page, box in [
            ("hw-2-4-3-kmap",12,(107,258,184,326)),
            ("hw-7-2-5-sram",27,(79,171,219,309)),
        ]:
            images.append(crop(doc, name, page, box, .5))
    # Width-preserving overview, variable row height.
    width = 600
    rows = []
    for start in range(0, len(images), 3):
        tiles = []
        for name, img in images[start:start+3]:
            img.thumbnail((width-20, 800))
            tile = Image.new("RGB", (width, img.height+35), "white")
            tile.paste(img, (10, 30))
            ImageDraw.Draw(tile).text((10, 8), name, fill="black")
            tiles.append(tile)
        rows.append(tiles)
    audit = Image.new("RGB", (width*3, sum(max(t.height for t in row) for row in rows)), "#dddddd")
    y = 0
    for row in rows:
        for i,tile in enumerate(row):
            audit.paste(tile, (i*width,y))
        y += max(t.height for t in row)
    audit.save("/tmp/de_crop_audit.png")
    print(f"{len(images)} crops, {DPI} DPI")

if __name__ == "__main__":
    main()
