#!/usr/bin/env python3
"""Create the exam solution diagrams at print resolution."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "docs/public/images/digital-electronics/exams"
COLORS = ["#326b63", "#b47738", "#775b98", "#a94943"]
plt.rcParams.update({"font.size": 12, "mathtext.fontset": "stix", "font.family": "DejaVu Sans"})

def save(fig, name):
    destination = OUT.parent / "patterns" if name.startswith("sol-") else OUT
    destination.mkdir(exist_ok=True)
    fig.savefig(destination / f"{name}.png", dpi=240, bbox_inches="tight", pad_inches=.16, facecolor="white")
    plt.close(fig)

def kmap(name, rows, ones, dc, groups):
    fig, ax = plt.subplots(figsize=(6, 4 if len(rows)==4 else 2.8))
    cols = ["00","01","11","10"]
    for y,row in enumerate(rows):
        for x,col in enumerate(cols):
            n = int(row+col,2)
            ax.add_patch(Rectangle((x,y),1,1,fill=False,edgecolor="#55665b"))
            ax.text(x+.5,y+.53,"1" if n in ones and n not in dc else "×" if n in dc else "0",ha="center",va="center",fontsize=17)
            ax.text(x+.08,y+.19,str(n),fontsize=7,color="#666666")
    for x,col in enumerate(cols): ax.text(x+.5,-.2,col,ha="center")
    for y,row in enumerate(rows): ax.text(-.25,y+.5,row,ha="center")
    for i,(rects,label) in enumerate(groups):
        color=COLORS[i]
        for x,y,w,h in rects:
            inset=.08+i*.055
            ax.add_patch(FancyBboxPatch((x+inset,y+inset),w-2*inset,h-2*inset,boxstyle="round,pad=0,rounding_size=0.12",fill=False,ec=color,lw=2.2))
        ax.text(4.25,.5+i*.65,label,color=color,fontsize=15)
    ax.text(-.7,-.2,"AB / CD" if len(rows)==4 else "A / BC")
    ax.set(xlim=(-.85,6),ylim=(len(rows)+.1,-.5),aspect="equal")
    ax.axis("off")
    save(fig,name)

def wave(ax, signals, times=None):
    n=len(signals[0][1])
    times=np.arange(n+1) if times is None else times
    for i,(label,seq) in enumerate(signals):
        y=(len(signals)-i-1)*1.4
        ax.step(times,[*np.array(seq)+y,seq[-1]+y],where="post",lw=2,color=COLORS[i%3])
        ax.text(times[0]-.18,y+.4,label,ha="right",va="center")
    for x in times[1:-1]: ax.axvline(x,color="#b9b9b9",ls=":",lw=.75)
    ax.set(xlim=(times[0]-.6,times[-1]+.12),ylim=(-.3,len(signals)*1.4))
    ax.axis("off")

def state(ax, cycle, extras, extra_positions=None):
    xy={}
    for i,s in enumerate(cycle):
        angle=np.pi/2-2*np.pi*i/len(cycle)
        xy[s]=(1.35*np.cos(angle),1.35*np.sin(angle))
    for i,(s,_) in enumerate(extras):
        xy[s]=(-2.8,-.5+i*1.2) if extra_positions is None else extra_positions[s]
    edges=list(zip(cycle,cycle[1:]+cycle[:1]))+extras
    for s,(x,y) in xy.items():
        ax.add_patch(Circle((x,y),.29,fc="#f5f8ef",ec="#326b63",lw=1.6))
        ax.text(x,y,s,ha="center",va="center")
    for a,b in edges:
        ax.add_patch(FancyArrowPatch(xy[a],xy[b],arrowstyle="-|>",mutation_scale=13,shrinkA=23,shrinkB=23,color="#40554f",lw=1.5))
    ax.set(xlim=(-3.25,1.85),ylim=(min(-1.8, min(y for _,y in xy.values())-.4),1.8),aspect="equal")
    ax.axis("off")

def circuit(name, equations, gates):
    """Draw three JK flip-flops with explicit, named AND networks and shared CP."""
    fig,ax=plt.subplots(figsize=(10,4.8))
    for i,(j,k) in enumerate(equations):
        x=1.8+i*3.4
        ax.add_patch(Rectangle((x,.9),1.15,1.8,fc="#f2f5ee",ec="#326b63",lw=1.6))
        ax.text(x+.13,2.4,"J");ax.text(x+.13,1.15,"K")
        ax.text(x+.99,2.4,"Q",ha="right")
        ax.text(x+.99,1.15,r"$\overline{Q}$",ha="right")
        ax.text(x+.58,1.9,f"FF{i}",ha="center")
        for y,label in [(2.48,j),(1.23,k)]:
            ax.annotate("",xy=(x,y),xytext=(x-.55,y),arrowprops={"arrowstyle":"->"})
            ax.text(x-.62,y,label,ha="right",va="center",fontsize=11)
        for y,label in [(2.48,fr"$Q_{i}$"),(1.23,fr"$\overline{{Q_{i}}}$")]:
            ax.plot([x+1.15,x+1.45],[y,y],color="#333333")
            ax.text(x+1.45,y,label,va="center",ha="left")
        ax.plot([x+.58,x+.58],[.9,.35],color="#333333")
        ax.plot([x+.48,x+.58,x+.68],[.9,1.03,.9],color="#333333")
    ax.plot([.6,9.18],[.35,.35],color="#333333")
    ax.text(.55,.35,"CP",ha="right",va="center")
    for i,(left,right,output) in enumerate(gates):
        x=2.5+i*4.0
        y=3.8
        ax.add_patch(Rectangle((x,y-.32),.9,.64,fc="#eef3e9",ec="#326b63"))
        ax.text(x+.45,y,"AND",va="center",ha="center")
        for offset,label in [(.18,left),(-.18,right)]:
            ax.annotate("",xy=(x,y+offset),xytext=(x-.52,y+offset),arrowprops={"arrowstyle":"->"})
            ax.text(x-.6,y+offset,label,ha="right",va="center")
        ax.annotate("",xy=(x+1.5,y),xytext=(x+.9,y),arrowprops={"arrowstyle":"->"})
        ax.text(x+1.58,y,output,va="center")
    ax.text(5.4,4.48,"Identical labels refer to the same signal net.",ha="center",fontsize=10)
    ax.set(xlim=(-.05,11.1),ylim=(0,4.65),aspect="equal");ax.axis("off")
    save(fig,name)

def nand():
    fig,ax=plt.subplots(figsize=(8,3))
    nodes={"G1":(2,2.6), "G2":(2,.6), "G3":(4,2.6), "G4":(4,.6), "G5":(6,1.6)}
    for name,(x,y) in nodes.items():
        ax.add_patch(Rectangle((x-.42,y-.28),.84,.56,fc="#edf3ec",ec="#326b63"))
        ax.text(x,y,r"NAND",ha="center",va="center",fontsize=16)
        ax.text(x,y+.4,name,ha="center",fontsize=10)
    for a,b in [("G1","G4"),("G2","G4"),("G3","G5"),("G4","G5")]:
        x,y=nodes[a];u,v=nodes[b]
        ax.annotate("",(u-.43,v),(x+.43,y),arrowprops={"arrowstyle":"->","color":"#465b52"})
    for x,y,label in [(2,2.6,"A,A"),(2,.6,"B,B"),(4,2.6,"A,B")]:
        ax.text(x-.58,y+.1,label,ha="right",fontsize=11)
        ax.annotate("",(x-.42,y),(x-.58,y),arrowprops={"arrowstyle":"->"})
    ax.annotate("",(7,1.6),(6.42,1.6),arrowprops={"arrowstyle":"->"})
    ax.text(7.05,1.6,"F",va="center")
    ax.set(xlim=(.3,7.5),ylim=(0,3.2),aspect="equal");ax.axis("off")
    save(fig,"e30-sol-nand5")

def connection_diagram(name, devices, title, width=10, height=4):
    """Named nets identify electrical connections across blocks."""
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis("off")
    ax.text(width/2, height-.25, title, ha="center", fontsize=14, color=COLORS[0])
    for x, y, w, h, label, inputs, outputs in devices:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=.05",
                                   fc="#eef3e9", ec=COLORS[0], lw=1.5))
        ax.text(x+w/2, y+h/2, label, ha="center", va="center")
        for side, pins in [("in", inputs), ("out", outputs)]:
            for i, (pin, net) in enumerate(pins):
                py = y+h-(i+1)*h/(len(pins)+1)
                px = x if side == "in" else x+w
                direction = -1 if side == "in" else 1
                ax.plot([px, px+direction*.45], [py, py], color=COLORS[0], lw=1.4)
                ax.text(px-direction*.08, py, pin, ha="left" if side == "in" else "right", va="center", fontsize=10)
                ax.text(px+direction*.52, py, net, ha="right" if side == "in" else "left", va="center", fontsize=11)
    ax.text(width/2, .13, "Identical net labels are electrically connected.", ha="center", fontsize=9)
    save(fig, name)


def homework_diagrams():
    rows = ["00", "01", "11", "10"]
    kmap("sol-2-4-3-kmap", rows, {0,4,6,13,14,15}, {1,2,3,5,7,9,10,11}, [
        ([(0,0,4,2)], r"$\overline{A}$"),
        ([(2,0,2,4)], "$C$"),
        ([(1,0,2,4)], "$D$")])
    kmap("sol-4-2-1-kmap", rows, {2,3,5,7,11,13}, set(), [
        ([(2,0,2,1)], r"$\overline{A}\overline{B} C$"),
        ([(2,0,1,1),(2,3,1,1)], r"$\overline{B} CD$"),
        ([(1,1,1,2)], r"$B\overline{C} D$"),
        ([(2,0,1,2)], r"$\overline{A} CD$")])
    connection_diagram("sol-4-4-8-138", [
        (1.8,.55,2.2,3.0,"74HC138", [("A2","A"),("A1","B"),("A0","C"),("G1","1"),("/G2A","0"),("/G2B","0")],
         [(r"$\overline{Y}_0$", "N0"),(r"$\overline{Y}_4$", "N4"),(r"$\overline{Y}_6$", "N6"),(r"$\overline{Y}_7$", "N7")]),
        (6.6,1,1.9,2.05,"NAND", [("1","N0"),("2","N4"),("3","N6"),("4","N7")],[("Y","F")])],
        "Active-low decoder outputs", height=4.3)
    connection_diagram("sol-4-4-20-mux", [
        (1.55,.55,2.15,3.0,"4:1\n(a)", [("S1","A"),("S0","B"),("/E","0"),("D0","1"),("D1","0"),("D2","0"),("D3","1")],[("Y","L1")]),
        (6.55,.55,2.15,3.0,"4:1\n(b)", [("S1","A"),("S0","B"),("/E","0"),("D0","C"),("D1",r"$\overline{C}$"),("D2","0"),("D3","1")],[("Y","L2")])],
        "Non-inverting multiplexer outputs", height=4.3)
    devices = []
    for bank in range(2):
        for byte in range(2):
            devices.append((2.3+byte*5.9, .55+(1-bank)*2.7, 2.2, 2.3,
                            f"U{bank*2+byte}\n8K x 8",
                            [("A",r"$A_0-A_{12}$"),(r"$\overline{CE}$",r"$A_{13}$" if bank==0 else r"$\overline{A_{13}}$"),
                             (r"$\overline{OE}$",r"$\overline{OE}$"),(r"$\overline{WE}$",r"$\overline{WE}$")],
                            [("I/O",r"$D_0-D_7$" if byte==0 else r"$D_8-D_{15}$")]))
    connection_diagram("sol-7-2-5-sram", devices,
                       r"16K x 16 SRAM: $A_{13}$ and inverted $A_{13}$ select banks", width=12.5, height=6.3)


def main():
    kmap("e25-sol-kmap",["00","01","11","10"],{0,1,3,4,5,7,12},{6,9,11,14},[
        ([(1,0,2,2)],r"$\overline{A} D$"),
        ([(0,0,2,2)],r"$\overline{A}\overline{C}$"),
        ([(0,1,1,2),(3,1,1,2)],r"$B\overline{D}$")])
    kmap("e30-sol-kmap",["0","1"],{3,4},{5,6,7},[
        ([(0,1,4,1)],"$A$"), ([(2,0,1,2)],"$BC$")])
    fig,ax=plt.subplots(figsize=(8,3))
    a=[0,1,0,1,0,1,0,1,0];b=[1,1,0,0,1,1,0,0,1];c=[1,1,1,1,0,0,0,0,1]
    wave(ax,[("A",a),("B",b),("C",c),("F",[x^y for x,y in zip(a,c)])])
    save(fig,"e25-sol-mux-wave")
    fig,ax=plt.subplots(figsize=(7,4))
    state(ax,["000","001","010","011","100","101"],[("110","111"),("111","000")])
    save(fig,"e25-sol-async-state")
    fig,(ax,wx)=plt.subplots(2,1,figsize=(8,7),gridspec_kw={"height_ratios":[3,2]})
    cycle=["000","001","010","100","101","110"]
    state(ax,cycle,[("011","100"),("111","000")],
          extra_positions={"011":(-1.95,-1.55),"111":(-2.8,.7)})
    states=[cycle[i%6] for i in range(8)]
    wave(wx,[("CP",[0,1]*7+[0])]+[(f"Q{i}",[int(states[(j//2)][2-i]) for j in range(15)]) for i in range(3)])
    save(fig,"e30-sol-mod6-state-wave")
    circuit("e25-sol-mod6-circuit",[("$1$","$1$"),("$U$","$Q_0$"),("$V$","$Q_0$")],[(r"$\overline{Q_2}$","$Q_0$","$U$"),("$Q_1$","$Q_0$","$V$")])
    circuit("e30-sol-mod5-circuit",[(r"$\overline{Q_2}$","$1$"),("$Q_0$","$Q_0$"),("$V$","$1$")],[("$Q_1$","$Q_0$","$V$")])
    nand()
    homework_diagrams()

if __name__=="__main__":
    main()
