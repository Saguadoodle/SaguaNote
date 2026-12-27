"""Static field relations for chapter 1."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "PingFang SC", "mathtext.fontset": "stix"})
font = plt.matplotlib.font_manager.FontProperties(fname="/System/Library/Fonts/STHeiti Medium.ttc")
fig = plt.figure(figsize=(16, 9), dpi=240)
ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 160), ylim=(90, 0))
ax.axis("off")
ink = "#30453e"
labels = []


def label(x, y, value, size=17, color=ink):
    labels.append(ax.text(x, y, value, fontproperties=font, fontsize=size, color=color,
                          ha="center", va="center"))


def panel(left, right, top, bottom, fill, color, title, rows):
    ax.add_patch(FancyBboxPatch((left, top), right-left, bottom-top,
                                boxstyle="round,pad=0,rounding_size=1",
                                facecolor=fill, edgecolor=color, linewidth=.8))
    center = (left + right) / 2
    label(center, top+3.5, title, 16, color)
    for y, formula in rows:
        label(center, y, formula)


def arrow(start, end, style="->"):
    ax.annotate("", xy=end, xytext=start, arrowprops=dict(
        arrowstyle=style, color=ink, lw=1.6, mutation_scale=16))


label(80, 4, "静电场物理量与计算关系", 22)
panel(2, 41, 9, 72, "#fff6df", "#86531d", "场源  /  自由电荷", [
    (19, r"$Q_{\mathrm{f}}=\int \mathrm{d}q_{\mathrm{f}}$"),
    (26, r"$\rho_{\mathrm{f}},\quad\sigma_{\mathrm{f}},\quad\lambda$"),
    (41, r"$\rho_{\mathrm{b}}=-\nabla\cdot\mathbf{P}$"),
    (48, r"$\sigma_{\mathrm{b}}=\mathbf{P}\cdot\mathbf{n}$"),
    (62, r"$\varepsilon_0\nabla\cdot\mathbf{E}$"),
    (68, r"$=\rho_{\mathrm{f}}+\rho_{\mathrm{b}}$")])
label(21.5, 34, "极化束缚电荷", 15, "#86531d")
label(21.5, 55, "总电荷与场强", 15, "#86531d")
arrow((41, 20), (46, 20))
arrow((41, 64), (46, 64), "<->")
panel(46, 101, 9, 49, "#edf5e8", "#386044", "高斯定理与电位差", [
    (18, r"$\nabla\cdot\mathbf{D}=\rho_{\mathrm{f}}$"),
    (24, r"$\iint_{\partial V}\mathbf{D}\cdot\mathrm{d}\mathbf{S}=Q_{\mathrm{f,in}}$"),
    (31, r"$\mathbf{D}\ \longleftrightarrow\ \mathbf{E}=-\nabla\varphi$"),
    (37, r"$U_{ab}=\varphi_a-\varphi_b=\int_a^b\mathbf{E}\cdot\mathrm{d}\mathbf{ℓ}$"),
    (45, r"$\nabla^2\varphi=-\rho_{\mathrm{f}}/\varepsilon\quad;\quad \varphi=\int\frac{\mathrm{d}q_{\mathrm{f}}}{4\pi\varepsilon R}$")])
arrow((74, 49), (74, 53), "<->")
panel(46, 101, 53, 72, "#e4f5f1", "#24695f", "线性各向同性介质", [
    (62, r"$\mathbf{D}=\varepsilon_0\mathbf{E}+\mathbf{P}=\varepsilon\mathbf{E}$"),
    (68, r"$\mathbf{P}=\varepsilon_0\chi_e\mathbf{E},\quad\varepsilon=\varepsilon_r\varepsilon_0,\quad\varepsilon_r=1+\chi_e$")])
arrow((101, 34), (106, 34))
panel(106, 158, 9, 72, "#f6eff5", "#705270", "电容与部分电容", [
    (18, r"$C=Q/U$"),
    (25, r"$Q_i=C_{i0}\varphi_i+\sum_{j\ne i}C_{ij}(\varphi_i-\varphi_j)$"),
    (36, r"$W_e=\frac{1}{2}\sum_i Q_i\varphi_i=\frac{1}{2}CU^2$"),
    (44, r"$W_e=\frac{1}{2}\iiint_V\mathbf{E}\cdot\mathbf{D}\,\mathrm{d}V$"),
    (51, r"$w_e=\frac{1}{2}\mathbf{E}\cdot\mathbf{D}$"),
    (62, r"$\mathbf{F}=q_0\mathbf{E}$"),
    (68, r"$F_x=-(\partial W_e/\partial x)_Q=+(\partial W_e/\partial x)_U$")])
label(132, 30, "静电能与能量密度", 14, "#705270")
label(132, 56, "试探电荷受力与虚位移法", 14, "#705270")
label(24, 79, "介质界面  /  法向由 1 指向 2", 14)
label(75, 79, r"$\mathbf{n}\cdot(\mathbf{D}_2-\mathbf{D}_1)=\sigma_{\mathrm{f}}$")
label(130, 79, r"$\mathbf{n}\times(\mathbf{E}_2-\mathbf{E}_1)=\mathbf{0}$")
label(80, 86, "泊松简式限均匀区，势积分取无限均匀介质、有限源及无穷远零位。导体储能取全场，电容储能简式限两端。", 13)
fig.canvas.draw()
for i, item in enumerate(labels):
    bounds = item.get_window_extent()
    assert fig.bbox.contains(*bounds.min) and fig.bbox.contains(*bounds.max)
    assert all(not bounds.overlaps(other.get_window_extent()) for other in labels[:i])

target = Path(__file__).resolve().parents[1] / "docs/public/images/electromagnetics"
fig.savefig(target / "ch01-quantities-map.png", dpi=240, facecolor="white")
