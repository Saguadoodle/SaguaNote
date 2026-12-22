#!/usr/bin/env python3
"""Crop original questions at 240 DPI using coordinates measured at 150%."""
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "sources/raw/digital-electronics"
OUT = ROOT / "docs/public/images/digital-electronics/patterns"
DPI = 240

# Page index, question number, measured rectangle (1.5x page render).
QUESTIONS = [
    (0, "1-2-9", (70, 96, 818, 155)),
    (0, "1-4-2", (70, 165, 818, 222)),
    (0, "1-6-4", (70, 230, 818, 477)),
    (0, "2-1-4", (70, 532, 818, 598)),
    (0, "2-2-1", (70, 606, 818, 711)),
    (0, "2-2-3", (70, 718, 818, 819)),
    (0, "2-3-1", (70, 826, 818, 932)),
    (0, "2-3-3", (70, 941, 818, 998)),
    (0, "2-4-3", (70, 1005, 818, 1128)),
    (1, "3-2-1", (70, 96, 818, 380)),
    (1, "3-2-3", (70, 389, 818, 946)),
    (2, "4-1-1", (65, 96, 823, 578)),
    (2, "4-1-5", (65, 586, 823, 782)),
    (2, "4-2-1", (65, 790, 823, 846)),
    (2, "4-2-10", (65, 851, 823, 968)),
    (2, "4-4-8", (65, 980, 823, 1016)),
    (2, "4-4-20", (65, 1023, 823, 1111)),
    (2, "4-4-35", (65, 1119, 823, 1177)),
    (3, "5-2-6", (65, 97, 823, 390)),
    (3, "5-4-2", (65, 401, 823, 755)),
    (3, "5-5-8", (65, 765, 823, 1070)),
    (4, "6-2-5", (55, 98, 823, 410)),
    (4, "6-3-2", (55, 420, 823, 674)),
    (4, "6-4-2", (55, 685, 823, 1148)),
    (5, "6-5-14", (55, 98, 823, 367)),
    (5, "7-1-1", (55, 429, 823, 486)),
    (5, "7-2-4", (55, 495, 823, 554)),
    (5, "7-2-5", (55, 562, 823, 624)),
    (5, "9-4-6", (55, 681, 830, 1141)),
]

def crop(page, box, scale=1.5):
    pix = page.get_pixmap(clip=pymupdf.Rect(*(v / scale for v in box)), dpi=DPI, alpha=False)
    image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    assert ImageOps.grayscale(image).getextrema()[0] < 100
    return image

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    images = []
    with pymupdf.open(RAW / "数字电子技术_作业题汇编.pdf") as doc:
        for page, number, box in QUESTIONS:
            images.append(("hw-" + number, crop(doc[page], box)))
    # The partial textbook cache has blank pages. Use the complete local copy.
    with pymupdf.open(RAW / "textbook-kang-7.pdf") as partial:
        complete = RAW / "textbook-complete.pdf" if not partial[454].get_images() else RAW / "textbook-kang-7.pdf"
    with pymupdf.open(complete) as doc:
        stem = crop(doc[454], (44, 82, 468, 159), 1)
        circuit = crop(doc[422], (94, 337, 514, 534), 1.2)
        composite = Image.new("RGB", (stem.width, stem.height + circuit.height + 20), "white")
        composite.paste(stem, (0, 0))
        composite.paste(circuit, ((stem.width-circuit.width)//2, stem.height+20))
        images.append(("tb-10-1-2", composite))
    # The question spans the slide; only the two left-hand diagrams are stems.
    with pymupdf.open(next(RAW.rglob("ch07_241028_21p.pdf"))) as doc:
        stem = crop(doc[19], (115, 136, 1145, 181))
        circuit = crop(doc[19], (140, 191, 505, 733))
        composite = Image.new("RGB", (stem.width, stem.height + circuit.height + 20), "white")
        composite.paste(stem, (0, 0))
        composite.paste(circuit, ((stem.width-circuit.width)//2, stem.height+20))
        images.append(("slide-ch07-sram", composite))
    tiles = []
    for name, image in images:
        image.save(OUT / f"{name}.png", dpi=(DPI, DPI))
        image.thumbnail((560, 850))
        tile = Image.new("RGB", (580, image.height+35), "white")
        tile.paste(image, (10, 30))
        ImageDraw.Draw(tile).text((10, 8), name, fill="black")
        tiles.append(tile)
    rows = [tiles[i:i+3] for i in range(0, len(tiles), 3)]
    audit = Image.new("RGB", (1740, sum(max(t.height for t in row) for row in rows)), "#dddddd")
    y = 0
    for row in rows:
        for i, tile in enumerate(row):
            audit.paste(tile, (i*580, y))
        y += max(t.height for t in row)
    audit.save("/tmp/de_hw_crop_audit.png")
    print(f"{len(images)} original question crops at {DPI} DPI")

if __name__ == "__main__":
    main()
