#!/usr/bin/env python3
"""裁剪 PDF 的局部插图。依赖 pypdfium2 和 Pillow。"""

import argparse
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path, help='本地源 PDF')
    parser.add_argument('--page', type=int, required=True, help='PDF 页序，从 1 开始')
    parser.add_argument('--dpi', type=int, default=240, help='渲染分辨率，默认 240 DPI')
    parser.add_argument('--box', type=float, nargs=4, required=True,
                        metavar=('LEFT', 'TOP', 'RIGHT', 'BOTTOM'),
                        help='左上原点的四条边，默认归一化到 0–1')
    parser.add_argument('--pixels', action='store_true', help='以指定 DPI 渲染后的像素计量区域')
    parser.add_argument('--out', type=Path, required=True, help='输出 PNG 路径')
    args = parser.parse_args()

    left, top, right, bottom = args.box
    if not (all(map(math.isfinite, args.box)) and 0 <= left < right and 0 <= top < bottom):
        parser.error('裁剪区域必须为非空矩形，四条边必须是有限且非负的坐标')
    if not args.pixels and (right > 1 or bottom > 1):
        parser.error('归一化坐标必须在 0–1 内')
    if args.page < 1 or args.dpi < 1 or args.out.suffix.lower() != '.png':
        parser.error('页序和 DPI 必须为正整数，输出必须是 PNG 文件')

    try:
        import pypdfium2 as pdfium
        from PIL import Image
    except ImportError:
        parser.exit(1, '需要 Python 依赖 pypdfium2 和 Pillow。\n')

    try:
        with pdfium.PdfDocument(args.pdf) as document:
            if args.page > len(document):
                parser.error(f'第 {args.page} 页超出 PDF 页数（{len(document)} 页）')
            page = document[args.page - 1]
            bitmap = page.render(scale=args.dpi / 72)
            rendered: Image.Image = bitmap.to_pil()
            width, height = rendered.size
            if args.pixels:
                if right > width or bottom > height:
                    parser.error(f'像素裁剪区域超出页面大小 {width} × {height}')
            else:
                left, right = left * width, right * width
                top, bottom = top * height, bottom * height
            figure = rendered.crop((math.floor(left), math.floor(top), math.ceil(right), math.ceil(bottom)))
            args.out.parent.mkdir(parents=True, exist_ok=True)
            figure.save(args.out, dpi=(args.dpi, args.dpi), optimize=True)
    except (OSError, pdfium.PdfiumError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
