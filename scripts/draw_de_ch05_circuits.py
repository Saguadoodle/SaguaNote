#!/usr/bin/env python3
"""Original ANSI-style gate schematics and logic symbols for chapter 5."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle
from PIL import Image, ImageOps

OUT = (
    Path(__file__).resolve().parents[1] / "docs/public/images/digital-electronics/ch05"
)
INK, WIRE, FILL = "#37483e", "#40554f", "#eef3e9"
plt.rcParams.update(
    {"font.family": "DejaVu Sans", "mathtext.fontset": "stix", "font.size": 14}
)


def math(value):
    return "$" + value + "$"


class Drawing:
    def __init__(self, width, height):
        self.fig, self.ax = plt.subplots(figsize=(width * 0.65, height * 0.65))
        self.fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
        self.ax.set(xlim=(0, width), ylim=(0, height), aspect="equal")
        self.ax.axis("off")

    def line(self, *points):
        x, y = zip(*points)
        self.ax.plot(x, y, color=WIRE, lw=1.6, solid_capstyle="round", zorder=1)

    def dot(self, x, y):
        self.ax.add_patch(Circle((x, y), 0.045, color=INK, zorder=5))

    def label(self, x, y, value, align="center", size=14):
        self.ax.text(
            x, y, value, ha=align, va="center", color=INK, fontsize=size, zorder=6
        )

    def gate(self, x, y, kind="nand", count=2):
        """Return input pins (top to bottom) and output pin."""
        offsets = [0.22, -0.22] if count == 2 else [0.29, 0, -0.29]
        h = 0.46
        if kind in ("and", "nand"):
            vertices = [
                (0, h),
                (0.46, h),
                (0.98, h),
                (0.98, -h),
                (0.46, -h),
                (0, -h),
                (0, h),
                (0, h),
            ]
            codes = (
                [MPath.MOVETO, MPath.LINETO]
                + [MPath.CURVE4] * 3
                + [MPath.LINETO] * 2
                + [MPath.CLOSEPOLY]
            )
            tip = 0.85
        else:
            vertices = [
                (0, h),
                (0.42, h),
                (0.76, 0.36),
                (1, 0),
                (0.76, -0.36),
                (0.42, -h),
                (0, -h),
                (0.27, -0.15),
                (0.27, 0.15),
                (0, h),
                (0, h),
            ]
            codes = [MPath.MOVETO] + [MPath.CURVE4] * 9 + [MPath.CLOSEPOLY]
            tip = 1
        self.ax.add_patch(
            PathPatch(
                MPath([(x + a, y + b) for a, b in vertices], codes),
                fc=FILL,
                ec=INK,
                lw=1.6,
                zorder=3,
            )
        )
        if kind == "xor":
            curve = MPath(
                [
                    (x - 0.14, y + h),
                    (x + 0.13, y + 0.15),
                    (x + 0.13, y - 0.15),
                    (x - 0.14, y - h),
                ],
                [MPath.MOVETO] + [MPath.CURVE4] * 3,
            )
            self.ax.add_patch(PathPatch(curve, fill=False, ec=INK, lw=1.6, zorder=3))
        pins = [(x - 0.22, y + dy) for dy in offsets]
        for pin in pins:
            self.line(pin, (x + 0.25 if kind in ("or", "nor", "xor") else x, pin[1]))
        out = x + tip
        if kind in ("nand", "nor"):
            self.ax.add_patch(
                Circle((out + 0.09, y), 0.09, fc="white", ec=INK, lw=1.5, zorder=4)
            )
            out += 0.18
        return pins, (out, y)

    def inverter(self, x, y):
        self.ax.add_patch(
            Polygon(
                [(x, y - 0.32), (x, y + 0.32), (x + 0.62, y)],
                fc=FILL,
                ec=INK,
                lw=1.6,
                zorder=3,
            )
        )
        self.ax.add_patch(
            Circle((x + 0.71, y), 0.09, fc="white", ec=INK, lw=1.5, zorder=4)
        )
        return (x, y), (x + 0.8, y)

    def input(self, pin, value, length=0.55):
        x, y = pin
        self.line((x - length, y), pin)
        self.label(x - length - 0.08, y, math(value), "right")

    def output(self, pin, value, length=0.65):
        x, y = pin
        self.line(pin, (x + length, y))
        self.label(x + length + 0.08, y, math(value), "left")

    def symbol(self, x, y, inputs, edge=None, low=False):
        """Rectangular logic symbol with clock triangle and optional inversion."""
        w, h = 1.5, 2.25
        self.ax.add_patch(
            Rectangle((x, y - h / 2), w, h, fc=FILL, ec=INK, lw=1.5, zorder=3)
        )
        offsets = [0.65, -0.65] if len(inputs) == 2 else [0.72, 0, -0.72]
        for name, dy in zip(inputs, offsets):
            yy = y + dy
            bubble = low or (name == "CP" and edge == "fall")
            self.input(
                (x - 0.18 if bubble else x, yy),
                r"\overline{" + name + "}" if low else name,
                0.35,
            )
            if bubble:
                self.ax.add_patch(
                    Circle((x - 0.09, yy), 0.09, fc="white", ec=INK, lw=1.4, zorder=4)
                )
            if name == "CP" and edge:
                self.ax.add_patch(
                    Polygon(
                        [(x, yy - 0.17), (x, yy + 0.17), (x + 0.25, yy)],
                        fill=False,
                        ec=INK,
                        lw=1.4,
                        zorder=4,
                    )
                )
            else:
                self.label(x + 0.13, yy, math(name), "left", 12)
        for dy, name in [(0.65, "Q"), (-0.65, r"\overline{Q}")]:
            self.label(x + w - 0.12, y + dy, math(name), "right", 12)
            self.output((x + w, y + dy), name, 0.32)

    def latch(self, x, y, kind):
        """Cross-coupled pair. The crossed feedback lines have no junction."""
        a, q = self.gate(x, y + 1, kind)
        b, qb = self.gate(x, y - 1, kind)
        right = max(q[0], qb[0]) + 0.35
        left = x - 0.55
        self.line(
            q, (right, q[1]), (right, y + 0.54), (left, y - 0.54), (left, b[0][1]), b[0]
        )
        self.line(
            qb,
            (right, qb[1]),
            (right, y - 0.54),
            (left, y + 0.54),
            (left, a[1][1]),
            a[1],
        )
        self.dot(right, q[1])
        self.dot(right, qb[1])
        return a[0], b[1], q, qb

    def save(self, name):
        self.fig.savefig(OUT / f"circuit-{name}.png", dpi=240, facecolor="white")
        plt.close(self.fig)


def rs_latch():
    d = Drawing(16.4, 4.3)
    for x, kind, top, bottom, low in [
        (1.65, "nor", "R", "S", False),
        (9.65, "nand", r"\overline{S}", r"\overline{R}", True),
    ]:
        a, b, q, qb = d.latch(x, 2, kind)
        d.input(a, top)
        d.input(b, bottom)
        d.output(q, "Q", 0.75)
        d.output(qb, r"\overline{Q}", 0.75)
        d.symbol(x + 3.8, 2, ["S", "R"], low=low)
        d.label(x + 1.7, 3.85, kind.upper())
    d.save("rs-latch")


def d_latch():
    d = Drawing(12, 5.1)
    upper, lower, q, qb = d.latch(6, 2.6, "nand")
    a, s = d.gate(3, upper[1])
    b, r = d.gate(3, lower[1])
    d.line(s, upper)
    d.line(r, lower)
    d.input(a[0], "D")
    start, end = d.inverter(1.25, b[1][1])
    d.input(start, "D", 0.35)
    d.line(end, b[1])
    d.line(a[1], (2.4, a[1][1]), (2.4, b[0][1]), b[0])
    d.line((1.95, 2.6), (2.4, 2.6))
    d.dot(2.4, 2.6)
    d.label(1.85, 2.6, "$E$", "right")
    d.output(q, "Q", 0.85)
    d.output(qb, r"\overline{Q}", 0.85)
    d.symbol(9.7, 2.6, ["D", "E"])
    d.save("d-latch")


def rs_ff():
    d = Drawing(18.4, 5.4)
    # Master is transparent at CP=1, slave at CP=0.
    for x, first, second, clock, title in [
        (1.45, "S", "R", "CP", "Master"),
        (8.5, "M", r"\overline{M}", r"\overline{CP}", "Slave"),
    ]:
        a, b, q, qb = d.latch(x + 3, 2.7, "nand")
        s_inputs, s = d.gate(x, a[1])
        r_inputs, r = d.gate(x, b[1])
        d.line(s, a)
        d.line(r, b)
        d.input(s_inputs[0], first, 0.32)
        d.input(r_inputs[1], second, 0.32)
        d.line(
            s_inputs[1],
            (x - 0.45, s_inputs[1][1]),
            (x - 0.45, r_inputs[0][1]),
            r_inputs[0],
        )
        d.line((x - 0.78, 2.7), (x - 0.45, 2.7))
        d.dot(x - 0.45, 2.7)
        d.label(x - 0.83, 2.7, math(clock), "right", 12)
        d.output(q, "M" if title == "Master" else "Q", 0.65)
        d.output(qb, r"\overline{M}" if title == "Master" else r"\overline{Q}", 0.65)
        d.label(x + 2, 4.75, title)
    pin, out = d.inverter(7.55, 0.55)
    d.input(pin, "CP", 0.4)
    d.output(out, r"\overline{CP}", 0.4)
    d.symbol(15.5, 2.7, ["S", "CP", "R"], edge="fall")
    d.save("rs-ff")


def d_ff():
    d = Drawing(13.8, 6.4)
    # A=~(F B), B=~(A CP), C=~(B CP F), F=~(C D).
    # Identical net labels connect electrically; cross-coupled output pair is wired.
    a, A = d.gate(2, 4.8)
    d.input(a[0], "F")
    d.input(a[1], "B")
    d.output(A, "A", 0.48)
    f, F = d.gate(2, 1.6)
    d.input(f[0], "C")
    d.input(f[1], "D")
    d.output(F, "F", 0.48)
    top, bottom, q, qb = d.latch(8.05, 3.2, "nand")
    b, B = d.gate(5.15, top[1])
    c, C = d.gate(5.15, bottom[1], count=3)
    d.input(b[0], "A")
    d.input(b[1], "CP")
    d.input(c[0], "B")
    d.input(c[1], "CP")
    d.input(c[2], "F")
    d.line(B, top)
    d.line(C, bottom)
    d.label(6.6, B[1] + 0.25, "$B$")
    d.label(6.6, C[1] + 0.25, "$C$")
    d.output(q, "Q", 0.8)
    d.output(qb, r"\overline{Q}", 0.8)
    d.symbol(11.55, 3.2, ["D", "CP"], edge="rise")
    d.label(3.5, 5.85, "A, B, C, F: named nets", size=12)
    d.save("d-ff")


def jk_ff():
    d = Drawing(12.4, 5.3)
    a, p = d.gate(3, 3.8, "and")
    b, r = d.gate(3, 1.5, "and")
    o, z = d.gate(5, 2.65, "or")
    d.input(a[0], "J")
    d.input(a[1], r"\overline{Q}")
    i, j = d.inverter(1.05, b[0][1])
    d.input(i, "K", 0.38)
    d.line(j, b[0])
    d.input(b[1], "Q")
    d.line(p, (4.4, p[1]), (4.4, o[0][1]), o[0])
    d.line(r, (4.4, r[1]), (4.4, o[1][1]), o[1])
    d.ax.add_patch(Rectangle((6.8, 1.65), 1.2, 2, fc=FILL, ec=INK, lw=1.5, zorder=3))
    d.line(z, (6.8, 2.65))
    d.label(6.95, 2.65, "$D$", "left")
    d.input((6.8, 2), "CP", 0.36)
    d.ax.add_patch(
        Polygon(
            [(6.8, 1.83), (6.8, 2.17), (7.05, 2)], fill=False, ec=INK, lw=1.4, zorder=4
        )
    )
    d.output((8, 3.1), "Q", 0.45)
    d.output((8, 2.2), r"\overline{Q}", 0.45)
    d.label(7.85, 3.1, "$Q$", "right", 12)
    d.label(7.85, 2.2, r"$\overline{Q}$", "right", 12)
    d.symbol(10.1, 2.65, ["J", "CP", "K"], edge="rise")
    d.save("jk-ff")


def t_ff():
    d = Drawing(13.6, 4.5)
    d.ax.add_patch(Rectangle((2.4, 1), 1.6, 2.25, fc=FILL, ec=INK, lw=1.5, zorder=3))
    # Clock label sits inside the gap between the tied J/K branch and block.
    d.line((2.4, 2.85), (1.2, 2.85), (1.2, 1.4), (2.4, 1.4))
    d.line((0.75, 2.85), (1.2, 2.85))
    d.dot(1.2, 2.85)
    d.label(0.65, 2.85, "$T$", "right")
    d.label(2.55, 2.85, "$J$", "left")
    d.label(2.55, 1.4, "$K$", "left")
    d.input((2.4, 2.125), "CP", 0.32)
    d.ax.add_patch(
        Polygon(
            [(2.4, 1.95), (2.4, 2.3), (2.65, 2.125)],
            fill=False,
            ec=INK,
            lw=1.4,
            zorder=4,
        )
    )
    d.output((4, 2.85), "Q", 0.38)
    d.output((4, 1.4), r"\overline{Q}", 0.38)
    d.label(3.85, 2.85, "$Q$", "right", 12)
    d.label(3.85, 1.4, r"$\overline{Q}$", "right", 12)
    pins, z = d.gate(6.1, 2.6, "xor")
    d.input(pins[0], "T", 0.35)
    d.line(z, (7.65, 2.6))
    d.ax.add_patch(Rectangle((7.65, 1), 1.5, 2.25, fc=FILL, ec=INK, lw=1.5, zorder=3))
    d.label(7.8, 2.6, "$D$", "left")
    d.input((7.65, 1.45), "CP", 0.35)
    d.ax.add_patch(
        Polygon(
            [(7.65, 1.28), (7.65, 1.62), (7.9, 1.45)],
            fill=False,
            ec=INK,
            lw=1.4,
            zorder=4,
        )
    )
    d.output((9.15, 2.85), "Q", 0.48)
    d.output((9.15, 1.4), r"\overline{Q}", 0.48)
    d.label(9, 2.85, "$Q$", "right", 12)
    d.label(9, 1.4, r"$\overline{Q}$", "right", 12)
    d.line((9.45, 2.85), (9.45, 3.85), (5.0, 3.85), (5.0, pins[1][1]), pins[1])
    d.dot(9.45, 2.85)
    d.symbol(11.1, 2.15, ["T", "CP"], edge="rise")
    d.save("t-ff")


def audit():
    files = sorted(OUT.glob("circuit-*.png")) + sorted(OUT.glob("state-*.png"))
    canvas = Image.new("RGB", (1800, 430 * ((len(files) + 1) // 2)), "#e5e8df")
    for index, filename in enumerate(files):
        with Image.open(filename) as source:
            assert all(abs(dpi - 240) < 0.1 for dpi in source.info["dpi"])
            tile = ImageOps.contain(source.convert("RGB"), (880, 410))
            x = index % 2 * 900 + (900 - tile.width) // 2
            y = index // 2 * 430 + (430 - tile.height) // 2
            canvas.paste(tile, (x, y))
    canvas.save("/tmp/de_ch05_audit.png")


if __name__ == "__main__":
    for draw in (rs_latch, d_latch, rs_ff, d_ff, jk_ff, t_ff):
        draw()
    audit()
