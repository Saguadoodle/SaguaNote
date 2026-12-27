"""Render lecture figures. Coordinates use a 340, 400 or 600 pixel reference width."""
from pathlib import Path

import pymupdf
from PIL import Image, ImageChops

root = Path(__file__).resolve().parents[1]
power = 'power-electronics'
renew = 'renewable-planning'


def crop(prefix, folder, width, boxes):
    course = renew if folder == 'ch09' else power
    source, = (root / 'sources/raw' / course).glob(prefix + '*.pdf')
    target = root / 'docs/public/images' / course / folder
    target.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(source) as doc:
        for name, page, *coords in boxes:
            pg = doc[page - 1]
            clip = pymupdf.Rect(coords) * pymupdf.Matrix(pg.rect.width / width, pg.rect.width / width)
            pix = pg.get_pixmap(clip=clip, dpi=240)
            image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            if name == 'resistor':
                image.paste('white', (0, 0, image.width, int(image.height * .07)))
            if name == 'paper-half':
                image.paste('white', (0, 0, int(image.width * .444), int(image.height * .35)))
            if name == 'paper-bridge':
                image.paste('white', (0, 0, int(image.width * .53), int(image.height * .35)))
            if name == 'converter':
                image.paste('white', (int(image.width * .78), 0, image.width, int(image.height * .14)))
            if name == 'resistor':
                scale = pg.rect.width / width
                waves = pymupdf.Rect(161, 68, 256, 172) * pymupdf.Matrix(scale, scale)
                right = pg.get_pixmap(clip=waves, dpi=240)
                pair = Image.new('RGB', (image.width + right.width, right.height), 'white')
                pair.paste(image, (0, (right.height - image.height) // 2))
                pair.paste(Image.frombytes('RGB', (right.width, right.height), right.samples), (image.width, 0))
                image = pair
            diff = ImageChops.difference(image, Image.new('RGB', image.size, 'white'))
            image.crop(diff.getbbox()).save(target / (name + '.png'), dpi=(240, 240))


if __name__ == '__main__':
    crop('10_', 'ch09', 340, [
        ('support', 16, 31, 85, 182, 164),
        ('cascade', 23, 32, 84, 310, 166),
        ('granada', 24, 33, 84, 310, 166)])
    crop('05-1', 'ch05', 340, [
        ('resistor', 5, 78, 90, 154, 128),
        ('angle', 10, 176, 65, 271, 158),
        ('inductor', 11, 193, 45, 272, 175),
        ('star', 20, 202, 68, 270, 136),
        ('tcr', 24, 199, 88, 275, 152),
        ('chopper', 26, 184, 61, 267, 184),
        ('cycles', 36, 182, 73, 298, 133)])
    crop('05-2', 'ch05', 340, [
        ('converter', 9, 181, 70, 297, 168),
        ('zones', 11, 84, 69, 209, 148),
        ('frequency', 17, 41, 74, 199, 162)])
    crop('review_and_exams/01_', 'exam-review', 400, [
        ('half', 1, 68, 104, 323, 211),
        ('half-ref', 2, 75, 89, 322, 204),
        ('bridge', 3, 94, 102, 294, 202),
        ('bridge-ref', 4, 47, 45, 337, 200)])
    crop('review_and_exams/02_', 'exam-review', 400, [
        ('current', 1, 188, 101, 312, 169),
        ('buck', 4, 84, 111, 344, 151),
        ('rl', 5, 241, 88, 337, 144),
        ('resistive', 5, 54, 154, 133, 200)])
    crop('review_and_exams/03_', 'exam-review', 600, [
        ('motor', 1, 461, 90, 578, 148),
        ('reversible', 1, 337, 211, 549, 278),
        ('pwm', 1, 328, 318, 581, 397),
        ('paper-bridge', 2, 73, 69, 316, 198),
        ('paper-current', 2, 196, 215, 312, 292),
        ('paper-buck', 2, 335, 97, 566, 145),
        ('paper-rl', 2, 488, 191, 582, 245)])
    crop('review_and_exams/06_', 'exam-review', 600, [
        ('device', 1, 176, 187, 210, 233),
        ('three', 2, 253, 52, 304, 113),
        ('groups', 2, 348, 282, 581, 347),
        ('paper-half', 3, 77, 133, 306, 271),
        ('pulse', 3, 482, 74, 583, 129),
        ('dc', 3, 343, 220, 576, 271),
        ('ac', 3, 499, 273, 579, 327)])
    crop('review_and_exams/07_', 'exam-review', 600, [
        ('boost', 35, 68, 171, 508, 262)])
