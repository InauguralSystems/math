# A6 · A directional test for a square around a hole

Status: Proof draft

Let $K$ be any compact plane set with the origin in a bounded component of its complement. Write $m=\operatorname{dist}(0,K)>0$. For direction $\theta$ let $L(\theta),U(\theta)$ be the least and greatest radius of a point of $K$ on that ray. Both exist because every ray meets $K$. Subscripts $j$ denote evaluation at $\theta+j\pi/4$.

**Claim.** Suppose at every angle at least one of the following holds.
$$
 U_1\le\sqrt2 L_0+L_3,\qquad
 U_2\le L_0+\sqrt2 L_3. \tag{1}
$$
Then $K$ contains a square whose **closed circumdisk contains the origin**, of side at least $\sqrt2 m$.

For example, it suffices that in every pair of perpendicular directions the largest radius in either direction is at most $1+\sqrt2$ times the smallest in the other. Strict failure of both inequalities would give
$$
 (U_1/L_3-1)(U_2/L_0-1)>2.
$$
In particular, let $N$ be continuous, positive off zero, positively homogeneous and invariant under quarter turns. Whenever $a\le N(x)\le(1+\sqrt2)a$ throughout $K$, for $a>0$, the claim applies. This allows arbitrarily different Euclidean radii in directions other than quarter-turn multiples. No triangle inequality for $N$ is needed.

For the square shell $a\le \max(|x|,|y|)\le b$ this gives a side bound $\sqrt2 a$ if $b/a\le1+\sqrt2$. For example, any continuous closed path at coordinate error at most $(\sqrt2-1)/2$ from a once-around unit square in matching time has a square of side at least $\sqrt2-1$. Its winding about the center is unchanged by straight interpolation and the half-widths are $1/2$ minus and plus the error. The shell result also works without a matching clock whenever the path stays in the shell and separates the center from infinity.

## Proof for a loop winding once

First let $K$ be the trace of a continuous loop winding once around zero. A square with the origin on its circumcircle has the following form, starting at the first vertex counterclockwise after zero on that circle. Its rays advance by $\pi/4$ and its radii are
$$
 a,\quad \sqrt2a+d,\quad a+\sqrt2d,\quad d,\qquad a,d>0 .
$$
This follows from the inscribed-angle theorem and square completion as in [the observer calculation](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/observer/parity.md). In coordinates let $A=a e^{i\theta}$ and $D=d e^{i(\theta+3\pi/4)}$. Then $B=A+i(A-D)$ and $C=D+i(A-D)$ have exactly the indicated directions and lengths.

If the original loop has a boundary square of this type, use it. Otherwise deform all radii linearly to a common positive value while keeping directions fixed. At every strictly positive deformation time at least one inequality in (1) becomes strict for each angle. The radial extrema interpolate with the same common value and the sums of coefficients on the right exceed one. Thus no zero of the square equations passes through the circumcircle event. Once the radii agree, deform the angular lift linearly to a uniform turn. The angular lift exists on a real interval with endpoint increment $2\pi$. This second deformation stays on a centered circle and has no circumcircle event either. Intermediate curves may intersect themselves.

In the product of four time circles put
$$
 F=(A-B+C-D,\ B-D-i(A-C)).
$$
A zero is a counterclockwise square or total collapse. Put $M=(A+B+C+D)/4$ and define $r$ as half the maximum of the two diagonal lengths. At zeros this is the circumradius. Select zeros with $|M|<r$. At all stages the radii of points on the loop have a common positive lower bound. Total collapse cannot approach this selection. Neither can a partial collision, since a repeated position at a zero forces total collapse. There is no boundary event and the selected set is compact over the deformation.

In the distinct-time region, cyclic relabeling acts freely and transforms $F$ by $(u,v)\mapsto(-u,-iv)$. The mod-two zero count on the quotient is invariant by [local degree](https://github.com/InauguralSystems/math/blob/main/lemmas/topology/L05-isolated-parity.md). Indeed take a relatively compact isolating neighborhood in the joint quotient and perturb its rank-four section transversely there and on the two end slices. The compact one-dimensional zero manifold has even total boundary cardinality. The neighborhood exists by compactness and strict separation from the excluded zeros. This counts time orbits and requires no injectivity of the intermediate traversals.

The once-around circle gives odd count. Slightly deform it to a centered noncircular ellipse, preserving strict (1). Any square on that ellipse is centered, since an inverse affine map gives a parallelogram on a circle. With the center fixed, the two orthogonal radius directions must have equal quadratic-form values. Their difference is a nonzero multiple of $\cos(2\alpha)$, where $\alpha$ is the angle of the first radius from a principal axis. Thus there is one orbit. Check transversality in placement coordinates by subtracting opposite ellipse equations to fix the center, using the simple angular root and using one radial equation for size. This is equivalent to transversality of the time equations since the four ellipse equations define the product of four smooth curves and the linear square equations define the four-dimensional placement subspace. Consequently the original loop has a square with the required coverage.

For a square of circumradius $r$ and $|M|=s\le r$, some vertex has squared distance from zero at most $r^2+s^2-\sqrt2 r s\le r^2$, by choosing the nearest of the four radius directions to $-M$. Thus $r\ge m$, proving the side bound.

## From loops to compact sets

Every sufficiently small neighborhood of $K$ contains a polygonal loop of winding one around zero. Indeed take all closed cells of a sufficiently fine square grid meeting $K$, with zero in the interior of a grid cell. The union stays away from zero and within the prescribed neighborhood. The unoccupied cells reachable from the origin cell through shared edges are finite, since their interiors can be connected to zero in the complement of $K$. Orient each reachable cell boundary counterclockwise and cancel common edges. The remaining edges border occupied cells. They lie in the neighborhood and split into simple polygonal cycles by cutting closed walks at repeated vertices. The total winding is one by cancellation. A simple cycle of nonzero winding can be oriented positively.

A weak inequality in (1) need not persist under approximation. First apply the radial map $r\mapsto (1-\epsilon)r+\epsilon m$ to $K$ with $0<\epsilon<1$. On the radial range of $K$ this is the restriction of an increasing homeomorphism of $[0,\infty)$ fixing zero, by using the identity below $m$. The image $K_\epsilon$ still separates zero and infinity, stays at least $m$ away, and satisfies (1) with strict margin at least $\sqrt2\,\epsilon m$ in one of the two tests at every angle. This strict disjunction persists for loops winding once contained in a sufficiently small neighborhood of $K_\epsilon$. Otherwise take a convergent subsequence of offending angles and four witnesses for the two maxima and two minima. Their limits in $K_\epsilon$ contradict strictness at that one limiting angle. No continuity of the extremal radii is presumed.

Apply the loop result on increasingly close approximating cycles. Compactness gives a limiting square on $K_\epsilon$ with closed disk coverage and side at least $\sqrt2 m$. Finally take $\epsilon\to0$. The sets converge to $K$ in Hausdorff distance, so another subsequence gives the result.

## Scope

The angular chart and the Euclidean annulus threshold have precedents in [the observer notes](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/observer/parity.md) and [Matschke, Theorem 1.3](https://arxiv.org/abs/1001.0186). The test above compares four directional ranges and allows non-strict equality by radial deformation. It supplies no reason why an arbitrary Jordan curve must have a suitable observer. Failure of (1) at one angle is not evidence that a square is absent.
