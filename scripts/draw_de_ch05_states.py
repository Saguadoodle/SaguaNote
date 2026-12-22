#!/usr/bin/env python3
"""Draw the legal state transitions of the chapter 5 devices at 240 DPI."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from matplotlib.path import Path as PlotPath
from PIL import Image, ImageOps

OUT = Path(__file__).resolve().parents[1] / "docs/public/images/digital-electronics/ch05"
plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "stix", "font.size": 14})

# Labels are ordered as 0→0, 0→1, 1→0, 1→1. None means no legal transition.
SR = (r"$SR=00,01$", r"$SR=10$", r"$SR=01$", r"$SR=00,10$")
DEVICES = {
    "sr-nor": SR,
    "sr-nand": (r"$\overline{S}\,\overline{R}=11,10$", r"$\overline{S}\,\overline{R}=01$",
                r"$\overline{S}\,\overline{R}=10$", r"$\overline{S}\,\overline{R}=11,01$"),
    "d-latch": (r"$E=0$" "\n" r"$E=1,\ D=0$", r"$E=1,\ D=1$",
                r"$E=1,\ D=0$", r"$E=0$" "\n" r"$E=1,\ D=1$"),
    "d-ff": (r"$D=0$", r"$D=1$", r"$D=0$", r"$D=1$"),
    "jk-ff": (r"$JK=0\times$", r"$JK=1\times$", r"$JK=\times1$", r"$JK=\times0$"),
    "t-ff": (r"$T=0$", r"$T=1$", r"$T=1$", r"$T=0$"),
    "sr-ff": SR,
}

# Cubic Bézier paths meet the circles at distinct points. The loops extend
# outward and the cross-state arcs occupy the space between the circles.
TRANSITIONS = (
    ([(-2.30, .30), (-4.25, 1.64), (-4.25, -1.64), (-2.30, -.30)], (-3.38, 1.40)),
    ([(-1.70, .30), (-.85, 1.35), (.85, 1.35), (1.70, .30)], (0, 1.30)),
    ([(1.70, -.30), (.85, -1.35), (-.85, -1.35), (-1.70, -.30)], (0, -1.30)),
    ([(2.30, .30), (4.25, 1.64), (4.25, -1.64), (2.30, -.30)], (3.38, 1.40)),
)


def draw(name, labels):
    fig, ax = plt.subplots(figsize=(8.6, 3.2))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(-4.75, 4.75), ylim=(-1.77, 1.77), aspect="equal")
    ax.axis("off")
    ax.add_patch(Rectangle((-4.70, -1.72), 9.40, 3.44, fill=False, ec="#a7b59c", lw=.8))
    for x, state in [(-2, "0"), (2, "1")]:
        ax.add_patch(Circle((x, 0), .42, fc="#eef3e9", ec="#326b63", lw=1.8))
        ax.text(x, 0, state, ha="center", va="center", fontsize=22, color="#37483e")
    for (points, position), label in zip(TRANSITIONS, labels):
        if label is None:
            continue
        path = PlotPath(points, [PlotPath.MOVETO] + [PlotPath.CURVE4] * 3)
        ax.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=15,
                                     color="#40554f", lw=1.65))
        ax.text(*position, label, ha="center", va="center", color="#37483e", fontsize=16)
    fig.savefig(OUT / f"state-{name}.png", dpi=240, facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, labels in DEVICES.items():
        draw(name, labels)
    tile_width, tile_height = 720, 285
    audit = Image.new("RGB", (3 * tile_width, 3 * tile_height), "#e5e8df")
    for index, name in enumerate(DEVICES):
        with Image.open(OUT / f"state-{name}.png") as source:
            tile = ImageOps.contain(source.convert("RGB"), (tile_width - 12, tile_height - 12))
            x = (index % 3) * tile_width + (tile_width - tile.width) // 2
            y = (index // 3) * tile_height + (tile_height - tile.height) // 2
            audit.paste(tile, (x, y))
    audit.save("/tmp/de_ch05_states_audit.png")


if __name__ == "__main__":
    main()
