#!/usr/bin/env python3
"""
轻量大教材 PDF 书签查看与按页切章脚本（仅用于本地 sources/raw -> sources/chapters）

用法示例：
  # 1. 查看 PDF 总页数与目录书签（用于确认每章起止页码）
  python3 scripts/split_pdf.py toc sources/raw/power-system-analysis/电力系统分析基础_韦钢.pdf

  # 2. 按 1-based 闭区间页码切出单章小 PDF（例如第 15 到 48 页）
  python3 scripts/split_pdf.py slice sources/raw/power-system-analysis/电力系统分析基础_韦钢.pdf \
    --start 15 --end 48 --out sources/chapters/psa-ch01.pdf
"""

import argparse
import sys
from pathlib import Path


def load_pypdf():
    try:
        from pypdf import PdfReader, PdfWriter
        return PdfReader, PdfWriter
    except ImportError:
        try:
            from PyPDF2 import PdfReader, PdfWriter
            return PdfReader, PdfWriter
        except ImportError:
            print("未检测到 pypdf / PyPDF2，请先运行: pip install pypdf", file=sys.stderr)
            sys.exit(1)


def print_outline(reader, items, depth=0):
    for item in items:
        if isinstance(item, list):
            print_outline(reader, item, depth + 1)
        else:
            try:
                page_num = reader.get_destination_page_number(item) + 1
            except Exception:
                page_num = "?"
            indent = "  " * depth
            title = getattr(item, "title", str(item))
            print(f"{indent}- {title}  (p.{page_num})")


def cmd_toc(args):
    PdfReader, _ = load_pypdf()
    reader = PdfReader(args.pdf)
    print(f"文件: {args.pdf}")
    print(f"总页数: {len(reader.pages)}")
    outline = getattr(reader, "outline", None) or getattr(reader, "outlines", None)
    if not outline:
        print("该 PDF 未包含嵌入式目录书签，可直接查看前几页目录后用 slice 按页切分。")
        return
    print("\n目录书签:")
    print_outline(reader, outline)


def cmd_slice(args):
    PdfReader, PdfWriter = load_pypdf()
    reader = PdfReader(args.pdf)
    total = len(reader.pages)
    start = max(1, args.start)
    end = min(total, args.end)
    if start > end:
        print(f"页码范围无效: start={start}, end={end}, total={total}", file=sys.stderr)
        sys.exit(1)

    writer = PdfWriter()
    for p in range(start - 1, end):
        writer.add_page(reader.pages[p])

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "wb") as f:
        writer.write(f)
    print(f"已导出第 {start}-{end} 页（共 {end - start + 1} 页）到: {out_path}")


def main():
    parser = argparse.ArgumentParser(description="SaguaNote 大教材按章切分工具")
    sub = parser.add_subparsers(dest="command", required=True)

    p_toc = sub.add_parser("toc", help="查看 PDF 总页数与书签目录")
    p_toc.add_argument("pdf", help="PDF 文件路径")
    p_toc.set_defaults(func=cmd_toc)

    p_slice = sub.add_parser("slice", help="按页码区间切出单章 PDF")
    p_slice.add_argument("pdf", help="原 PDF 文件路径")
    p_slice.add_argument("--start", type=int, required=True, help="起始页（从 1 开始）")
    p_slice.add_argument("--end", type=int, required=True, help="结束页（包含）")
    p_slice.add_argument("--out", required=True, help="输出文件路径")
    p_slice.set_defaults(func=cmd_slice)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
