#!/usr/bin/env python3
"""Print solution cards from the built VitePress page and prepend the original papers.

Run npm run docs:build from the repository root first (root-path build).
The pre-rendered MathJax SVG is retained byte-for-byte.
"""
from pathlib import Path
import html
import re
import subprocess
import tempfile
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "docs/.vitepress/dist"
PUBLIC = ROOT / "docs/public"
RAW = ROOT / "sources/raw/digital-electronics"
EXPORTS = ROOT / "exports"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
STYLE = """
@page { size: A4; margin: 16mm 16mm 17mm; }
body { font: 11.5pt/1.5 "Times New Roman","Songti SC","SimSun",serif; color: #19221e; }
h1 { font-size: 22pt; border-bottom: 2px solid #526840; padding-bottom: 8pt; }
h2 { font-size: 16pt; color: #38564a; break-after: avoid; margin: 16pt 0 6pt; }
h3 { font-size: 13pt; color: #38564a; break-after: avoid; margin: 8pt 0; }
p, li { margin: 5pt 0; overflow-wrap: anywhere; }
section.objective { break-inside: avoid; } 
section.major { margin-top: 10pt; }
section.major h3 { font-size: 15pt; }
img { display: block; max-width: 100%; max-height: 85mm; object-fit: contain; margin: 8pt auto; }
figure, img, tr, mjx-container[display="true"] { break-inside: avoid; }
p:has(> img) { break-inside: avoid; break-after: avoid; }
section.major:last-child { break-inside: avoid; font-size: 10.5pt; line-height: 1.25; }
section.major:last-child p, section.major:last-child li { margin: 3pt 0; }
section.major:last-child table { margin: 5pt 0; }
section.major:last-child table { font-size: 10pt; }
section.major:last-child td, section.major:last-child th { padding: 1.5pt; }
section.major:last-child img { max-height: 55mm; }
table { width: 100%; border-collapse: collapse; font-size: 10.5pt; margin: 8pt 0; }
td, th { border: 1px solid #a9b3a7; padding: 3pt; text-align: left; }
th { background: #eef1e8; }
thead { display: table-header-group; }
mjx-container { max-width: 100%; }
mjx-container[display="true"] { display: block; text-align: center; margin: 8pt auto; }
mjx-container svg { max-width: 100%; }
code { font-family: "Times New Roman","Songti SC",serif; background: #f1f3ee; }
.sol-conclusion { background: #edf3e9; border: 1px solid #7e967a; border-left: 3pt solid #526840; padding: 5pt 8pt; border-radius: 4pt; margin: 6pt 0; break-inside: avoid; }
.sol-conclusion > p:first-child, .sol-steps > p:first-child { margin-top: 0; color: #38564a; }
.sol-steps { padding: 3pt 0; }
.sol-steps > p:first-child { break-after: avoid; }
* { print-color-adjust: exact; }
"""

def solution_sections(page, prefix):
    cards = re.findall(r'<details class="exam-item" id="('+prefix+r'-[qp]\d+)">(.*?)</details>', page, re.S)
    expected = 19
    if len(cards) != expected:
        raise ValueError(f"{prefix}: expected {expected} cards, got {len(cards)}")
    sections = []
    for code, card in cards:
        label = re.search(r'<span class="exam-item-bar">(.*?)</span>', card, re.S).group(1)
        body = card.split('</summary>', 1)[1]
        body = re.sub(r'src="(/(?:SaguaNote/)?images/[^"]+)"',
                      lambda m: 'src="' + (PUBLIC / m.group(1).removeprefix('/SaguaNote').lstrip('/')).as_uri() + '"', body)
        kind = "objective" if "-q" in code else "major"
        sections.append((label, f'<section class="{kind}"><h3>{label}</h3>{body}</section>'))
    return sections

def build(credit, prefix, original_name, page):
    sections = solution_sections(page, prefix)
    title = f"数字电子技术 · {credit} 学分样卷详解"
    document = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><style>'+STYLE+'</style><body>'
    document += f'<h1>{html.escape(title)}</h1><h2>一、客观题详解</h2>'
    document += "".join(content for _, content in sections) + '</body></html>'
    with tempfile.TemporaryDirectory(prefix="de-exam-") as work:
        work = Path(work)
        source = work / "solutions.html"
        printed = work / "solutions.pdf"
        source.write_text(document, encoding="utf-8")
        subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={work / 'profile'}", f"--print-to-pdf={printed}",
                        source.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with pymupdf.open(RAW / original_name) as original, pymupdf.open(printed) as solution, pymupdf.open() as result:
            result.insert_pdf(original)
            result.insert_pdf(solution)
            first = len(original)+1
            toc = [[1, "原样卷", 1], [1, "习题详解", first], [2, "一、客观题", first]]
            for label, _ in sections:
                if "· 一(" in label:
                    continue
                needle = label.replace(" ", "")
                matches = [i for i, p in enumerate(solution) if needle in p.get_text().replace(" ", "").replace("\n", "")]
                if not matches:
                    raise ValueError(f"Cannot locate heading {label} in the printed PDF")
                toc.append([2, label, first+matches[0]])
            result.set_toc(toc)
            destination = EXPORTS / f"数字电子技术-{credit}学分样卷含详解.pdf"
            result.save(destination, garbage=4, deflate=True)
            print(f"{destination.name}: {len(original)} original + {len(solution)} solution = {len(result)} pages, {destination.stat().st_size} bytes")

def main():
    EXPORTS.mkdir(exist_ok=True)
    page = (DIST / "ee/digital-electronics/exam-papers.html").read_text()
    if "<mjx-merror" in page:
        raise ValueError("MathJax render errors in built exam page")
    build("2.5", "e25", "2.5学分-数字样卷.pdf", page)
    build("3", "e30", "3学分-数字样卷.pdf", page)

if __name__ == "__main__":
    main()
