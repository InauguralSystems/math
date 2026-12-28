# L13 · Filled-square observer parity

Status: Proof draft

Depends on: L5, L9

The draft predicts a square whose closed convex hull covers a missed interior observer. Its edges may leave the Jordan domain.

## Claim and setup

Choose a base point off the Jordan curve and take it as the origin. Let $f$ be signed distance, negative inside, $b=\mathbf1_{f(0)<0}$. A square with zero on its side already gives coverage. Otherwise let $P_{\rm hull}$ be the mod-2 degree for squares containing zero in their open interiors, taking orientation modulo a quarter turn.

For a unit vector $e$, $a,u>0$ and positive quarter turn $J$, set

$$
P=ae,\quad Q=-ue,\quad R=P+J(Q-P),\quad S=Q+J(Q-P).
$$

Let $W_{\rm edge}$ be the mod-2 degree of $(f(P),f(Q),f(R))$ where $f(S)<0$. The proposed identity is

$$
P_{\rm hull}\oplus W_{\rm edge}=b.
$$

## Proof sketch and consequence

The [full proof draft](../../experiments/square-peg/hull/Filled_Square_Draft.md) uses [L5](L05-isolated-parity.md) on two coupled counts. Interpolate the same scalar function to a positive constant for $b=0$ or the centered ellipse equation with semiaxes $1,1.1$ for $b=1$. Uniform sign margins near zero and at infinity keep contacts in compact ranges away from collapse. After simultaneous transverse perturbation, every extra boundary event of the four-corner count has one directed edge through zero with the square on its left. These are precisely the extra endpoints of the triple count. Adding the two boundary parities cancels them. At the constant there are no contacts. At the ellipse there is one transverse square and no triple, since $|R|\ge\sqrt5$ at possible $P,Q$ contacts.

Suppose $b=1$ and no directed boundary chord through zero completes to two strictly interior vertices. When $f(P)=f(Q)=0$ and $f(S)<0$, necessarily $f(R)\ge0$. Adding a small positive constant to the third equation removes all triple zeros without crossing the excluded side event, by compactness. Thus $W_{\rm edge}=0$ and the proposed identity forces coverage. The filled square lies in its circumdisk, so [L9](../geometry/L09-circumdisk-clearance.md) gives side at least $\sqrt2\operatorname{dist}(0,\Gamma)$.

## Review and stronger condition

The [second proof draft and audit](../../experiments/square-peg/hull/Review.md) attach a collar to the space of closed squares containing zero. This puts edge events in the same space as interior solutions. If an interior observer has no covering square, the argument would force a connected family of directed chords through it. The added corners stay in the closed domain. One is on the boundary at each end, with the roles exchanged. Among strictly interior completions, every ratio $d_R/(d_R+d_S)$ in $(0,1)$ occurs, where $d_X$ is distance to the curve.

Thus excluding even the single ratio $1/2$ would suffice for coverage and the same size bound. The [triangle](../../experiments/square-peg/hull/Triangle.md) separates this test from the original one. The [notched polygon](../../experiments/square-peg/hull/Notch.md) shows the family need not be unique. This review leaves the proof status open.

## Control and scope

The [exact comparison](../../experiments/square-peg/hull/test_hull.py) matched 500 reused placements. Filled and disk parities differed in 167, so the [circumdisk test](L10-circumdisk-parity.md) does not substitute for this one. This derivation is independent of [L12](L12-eligible-chord-sweep.md). The finite comparison does not validate the general proof or establish that all curves admit a missed observer.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
