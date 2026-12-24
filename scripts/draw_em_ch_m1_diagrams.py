"""Compact calculus diagrams for engineering electromagnetics."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Rectangle, Arc

OUT = Path(__file__).resolve().parents[1] / "docs/public/images/electromagnetics"
plt.rcParams.update({"mathtext.fontset": "stix", "font.size": 15})
ink, green, gold, red = "#37483e", "#398578", "#b88432", "#b65443"


def canvas():
    fig, ax = plt.subplots(figsize=(4, 2.35))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 8), ylim=(0, 4.7), aspect="equal")
    ax.axis("off")
    return fig, ax


def label(x, y, formula):
    ax.text(x, y, f"${formula}$", ha="center", va="center", color=ink)


def arrow(start, end, color=ink):
    ax.annotate("", end, start, arrowprops=dict(arrowstyle="->", color=color, lw=1.6))


fig, ax = canvas()
for radius, fill in [(1.49, "#f5deb1"), (1.32, "#eef6ed")]:
    ax.add_patch(Circle((2, 2.55), radius, fc=fill, ec=green))
ax.add_patch(Ellipse((2, 2.55), 2.64, .72, fill=False, ec=green, ls="--"))
arrow((2, 2.55), (2.94, 3.49))
label(2.24, 3.17, "r")
arrow((.75, 4.2), (1.14, 3.67), gold)
label(.52, 4.26, r"\mathrm{d}r")
ax.add_patch(Rectangle((4.7, 1.5), 2.3, 2.1, fc="#eef6ed", ec=green))
ax.add_patch(Arc((5.85, 1.5), 2.3, .94, theta1=180, theta2=360, ec=green))
ax.plot([6.82, 6.82], [1.25, 3.6], color=gold)
for width, fill in [(2.3, "#f5deb1"), (1.94, "white")]:
    ax.add_patch(Ellipse((5.85, 3.6), width, .94*width/2.3, fc=fill, ec=green))
arrow((5.85, 3.6), (4.88, 3.6))
label(5.4, 3.84, "s")
arrow((7.32, 4.15), (6.89, 3.64), gold)
label(7.52, 4.35, r"\mathrm{d}s")
ax.annotate("", (7.34, 3.6), (7.34, 1.5), arrowprops=dict(arrowstyle="<->", color=ink))
label(7.66, 2.55, "L")
label(2, .48, r"4\pi r^2\,\mathrm{d}r")
label(5.85, .48, r"2\pi sL\,\mathrm{d}s")
fig.savefig(OUT / "ch-1-shell-elements.png", dpi=240, facecolor="white")

fig, ax = canvas()
ax.add_patch(Arc((2, 1), 3.6, 3.6, theta1=10, theta2=170, ec=green, lw=2))
arrow((2, 2.8), (3.43, 2.8), red)
label(2.83, 3.28, r"\mathrm{d}\boldsymbol{\ell}")
ax.scatter(2, 2.8, color=ink, s=14)
label(.52, 1.04, "C")
ax.add_patch(Ellipse((5.98, 2), 3.36, 1.6, fc="#dfefe4", ec=green, lw=2))
arrow((5.98, 2), (5.98, 4.18), red)
label(6.46, 3.64, r"\mathbf{n}")
arrow((5.61, 1.21), (6.45, 1.21), green)
label(6.9, 1.82, r"\mathrm{d}S")
label(5.98, .81, r"\partial S")
label(2, .43, r"\mathbf{F}\cdot\mathbf{t}\,\mathrm{d}\ell")
label(5.98, .32, r"\mathrm{d}\mathbf{S}=\mathbf{n}\,\mathrm{d}S")
fig.savefig(OUT / "ch-1-line-surface.png", dpi=240, facecolor="white")
