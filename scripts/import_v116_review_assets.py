from pathlib import Path
from PIL import Image
import shutil
import re

ROOT = Path(__file__).resolve().parents[1]
COURSES = {"renewable-planning": ("新能源电力系统", 73),
           "power-system-computing": ("电力系统分析", 31)}
IMAGE = r"!\[(.*?)\]\(assets/([^)]*)\)"


def source(course):
    subject, count = COURSES[course]
    folder = Path.home() / "Documents/Saguadoodle/20_areas/academics" / f"2026-fall_{subject}" / "review_and_exams"
    outline, = folder.glob("*总纲*.md")
    minutes, = folder.glob("*纪要.md")
    return outline, minutes


def run():
    before = after = 0
    for course, (_, count) in COURSES.items():
        outline, _ = source(course)
        paths = [name for _, name in re.findall(IMAGE, outline.read_text())]
        assert len(set(paths)) == len(paths) == count
        for name in paths:
            src = outline.parent / "assets" / name
            dest = ROOT / "docs/public/images" / course / "final-review" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix == ".jpg":
                shutil.copyfile(src, dest)
                assert src.read_bytes() == dest.read_bytes()
            else:
                with Image.open(src) as im:
                    if im.width > 1600:
                        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.Resampling.LANCZOS)
                    im.save(dest, optimize=True, dpi=(240, 240))
                    with Image.open(dest) as saved:
                        assert saved.convert("RGBA").tobytes() == im.convert("RGBA").tobytes()
            before += src.stat().st_size
            after += dest.stat().st_size
        print(course, count)
    print(sum(n for _, n in COURSES.values()), before, after)


if __name__ == "__main__":
    run()

