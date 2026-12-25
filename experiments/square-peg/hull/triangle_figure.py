"""Draw the two exact witnesses in review_checks.py. Optional Matplotlib dependency."""
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon
from review_checks import T, O, P, Q, R, S, TILTED

ink, amber, teal, red = "#172f42", "#a8520e", "#00766b", "#b32f55"
fig, axes = plt.subplots(1, 2, figsize=(9, 5.3))
fig.subplots_adjust(wspace=0.06, top=0.86, bottom=0.12, left=0.025, right=0.975)
for j, ax in enumerate(axes):
    ax.set_aspect("equal")
    ax.set_xlim(-.84, 6.84)
    ax.set_ylim(-.48, 8.4)
    ax.axis("off")
    ax.add_patch(Polygon(T, facecolor="#f1f5f7", edgecolor=ink, lw=1.8))
    label = ["A chord through O", "A square containing O"][j]
    ax.set_title(label, fontsize=14, fontweight="bold", color=ink)
    for point, off, name in zip(T, [(-3,-13),(-8,-13),(-19,2)], ["0","6","8"]):
        ax.annotate(name, point, off, textcoords="offset points", fontsize=10, color=ink)
    points = [P,Q,S,R] if j == 0 else TILTED
    color = amber if j == 0 else teal
    fill = "#ffe0ba" if j == 0 else "#b8ebe4"
    ax.add_patch(Polygon(points, color=fill))
    ax.add_patch(Polygon(points, fill=False, edgecolor=color, lw=2.1))
    for corner in points:
        ax.scatter(*corner, color=color, s=26, zorder=3)
    ax.scatter(*O, color=red, edgecolor="white", linewidth=1, s=52, zorder=5)
    ax.annotate("O", O, (-12,9) if j == 0 else (1,11), textcoords="offset points",
                color=red, weight="bold", fontsize=12)
    if j == 0:
        for point, off, name in zip(points, [(6,5),(-14,-1),(-12,-2),(8,-4)], "PQSR"):
            ax.annotate(name, point, off, textcoords="offset points", fontsize=11,
                        color=color, weight="bold")
        ax.annotate("", xy=(.56,3.28), xytext=(1.2,3.6),
                    arrowprops=dict(arrowstyle="-|>", lw=2.2, color=color, mutation_scale=15))
        ax.plot([float(S[0])]*2, [0,float(S[1])], color=ink, lw=1.2, ls="--")
        ax.plot([float(R[0]),float(R[0]+24/55)], [float(R[1]),float(R[1]+18/55)],
                color=ink, lw=1.2, ls="--")
    ax.text(.5,-.06,["Interior depths   6/11  and  3/11", "Side length   120/37"][j],
            ha="center", transform=ax.transAxes, color=color, fontsize=11, weight="bold")
fig.savefig("triangle.png", dpi=150, facecolor="white")
