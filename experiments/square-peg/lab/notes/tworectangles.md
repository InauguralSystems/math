# Two different rectangles at a prescribed scale on polygonal approximations

Status: Proof draft

## 1. An area interval with two ends

Let $\Gamma$ be a null Jordan curve of enclosed area $\pi$, $a$ the reference action of [L234](selector.md) and $\Theta=\pi/2$. Take **any** sequence of positively oriented simple polygons $P_n$ of enclosed area $\pi$ converging uniformly as traversals to $\Gamma$. Denote the largest squared half-diagonal of their squares by $s_n$. Use the clockwise convention
$$
 X=m+v,\quad Z=m-v,\quad W=m+e^{-i\beta}v,\quad Y=m-e^{-i\beta}v,
 \qquad J=|v|^2,\qquad B=f(W)+f(Y)-f(X)-f(Z),
$$
where $df=(x\,dy-y\,dx)/2$ on the polygon, with values modulo $\pi$.

**Claim.** There is $r_0>0$ such that for all late $n$ there are two continuous nonincreasing $\Theta$-Lipschitz functions $L_n,U_n$ on $[0,r_0]$ satisfying
$$
    L_n(0)\to a,\qquad U_n(0)\to\pi-a,\qquad
                    0<L_n\le U_n<\pi .
$$
For **every** $s_n<r<r_0$ both values occur as
$$
                   -B-r\beta\pmod\pi,\quad
                  J=r,\qquad 0<\beta<\Theta .                  \tag{1}
$$
Moreover $L_n(r)<U_n(r)$ except possibly at a **finite** set depending on this polygon. Thus at every other such $r$ at least two geometrically different rectangles occur. Indeed on a nonsquare rectangle the smaller clockwise angle determines which opposite pair is the input. Simultaneously reversing the two diagonals leaves (1) unchanged.

For a hypothetical square-free $\Gamma$ we have $s_n\to0$. If $a<\pi/2$ then the separation can be taken **uniform** on a smaller interval, with no exceptions. In this case both residues stay uniformly apart even on the circle of residues. On shrinking scales with $s_n<r_n\to0$ the two signed primitive residues tend respectively to $-a,+a$.

We make no claim that a pair of rectangles so obtained has two distinct limits on the original curve. The interval may be empty when $\Gamma$ has squares. The proof uses the product of [L251](twosided.md), including its equality case.

## 2. A controlled chart for each fixed polygon

We describe the model needed to read a sharp cutoff at a polygon. Write AI for Asano and Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), D for [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

A positive simple polygon can be carried from the circle by a compactly supported area chart approximated by smooth Hamiltonian charts with convergent **real contact increments**, uniformly on compact sets, also for the inverse charts. To see this, choose disjoint small rectangles about the corners in rotated coordinates where the two incident pieces form a continuous graph. Smooth each graph inside its box, agreeing on collars of the ends, correcting the signed integral by a small smooth bump. This is possible by first taking the smoothing error sufficiently small in a strictly smaller interval. Each change preserves the area, so the smooth curve admits the usual smooth area chart. On a neighborhood of the changed graph restore the corner by the vertical shear with offset the difference of the two graphs. The primitive of this offset is compactly supported by the integral constraint. Use it with appropriate sign as the Hamiltonian, cut off in height outside the swept region in the box. The offset is Lipschitz. Smooth compact approximations of the Hamiltonian converge in $C^1$ with a common Lipschitz bound on their gradients. The trajectories converge uniformly in both time directions, and so do the increments by the integral in L234 §5. Composition gives the claimed charts. The lift over the polygon is consequently the graph of its primitive plus a constant modulo $\pi$ on each factor, with the two coordinates added, by integrating along its straight edges or taking limits of the shear formulas. In particular, restoring the inverse chart subtracts the same correction at an output point.

Write $E_n$ for the corresponding product object with translation chosen so $E_n\to F$ in interleaving distance. This follows also for these polygonal inputs by approximating each fixed chart by the smooth charts just described, using AI §2.3 for chart convergence and AI Proposition 5.1 for a diagonal sequence of smooth approximations.

## 3. The two readings at the same transition

Use the cutoff of [L236 §2](realdiam.md), on one sufficiently large ball with a common spatial cutoff beyond it. Write
$$
           h_r(J)=-\Theta\min(J,r),\qquad G_{n,r}=K_{h_r} R E_n
$$
where $R$ is the quarter turn and the kernel at the continuous Hamiltonian is an interleaving limit of the averaged smooth cutoffs of L236. It exists by D Theorem 5.11 and Corollary 4.5. Choose $r_0$ sufficiently small for L251, so the distances to the unperturbed objects are below $p$ there for late $n$. Define
$$
             L_n(r)=c(E_n,G_{n,r}),\qquad
             U_n(r)=\pi-d(G_{n,r},R^2E_n).
$$
The estimates and order follow from L251. More explicitly, the signed comparison legs for $r<r'$ have cost arbitrarily close to zero from $G_{n,r'}$ to $G_{n,r}$ and at most $\Theta(r'-r)$ plus arbitrarily small error in reverse, by L234 (3) and its proof, composing with small interleavings for the limits. These are used by postcomposition on the left and precomposition on the right. The opposite signs for $c,d$ give the same monotonicity for $L_n,U_n$. The initial limits are L251 §2.

Work now at fixed $n$ and $s_n<r<r_0$, conjugating all three objects by the inverse polygon chart, with the common translation undone. The extreme objects become $F_0,F_0[1]$. For the left witness at its threshold the two normalized microsupports in L251 (2) must intersect by the endpoint argument of L235 §2. The same holds for the right witness between the conjugated $G_{n,r}$ and $T_{-d}F_0[1]$. Indeed their positive reduced microsupports are compact by the smooth chart estimates below. For the right intersection the intermediate lift minus the circle lift is $-d$ modulo $\pi$, precisely $U_n(r)$.

To read either difference approximate the fixed chart and the fixed sharp step simultaneously by the smooth models of §2 and L236. The resulting conjugated objects converge by interleaving, including inverse chart actions. AI Proposition 2.3 puts the limiting normalized microsupport inside the upper limit of the smooth lifts. Spatial projections are in a common compact set by uniform chart convergence and norm preservation under rotation on the working ball. The input pair is on the polygon in the limit. The output pair is on it too because of the circle lift in the intersection. Below the shrinking band the total map is the identity with zero increment, so the difference is zero. Above the band one gets a square of $J\ge r$, impossible. In the band the increment is $-r\beta+o(1)$, with $0\le\beta\le\Theta$, by L236 (3). The uniform convergence of the chart increments, including at the output **before** passing to the limit, now gives precisely (1). Angle zero would give zero residue, and the other endpoint is excluded by $s_n<r$. The same argument covers every point of the matching set (2) in L251.

## 4. When the action determines the angle

For this fixed polygon omit finitely many scales. At any remaining $r$, for **every** value of (1) all its realizing tuples have the same $\beta$. We detail this step because forgetting the input pair can otherwise connect different pieces of a compact set.

The rectangle set in edge clocks with angle represented by cosine and sine is semialgebraic. Use cylindrical decomposition over $J$, refining for smooth sections and for the edge assignments as in [L236 §4](realdiam.md). On a fixed-$J$ cell fiber the action (1) is constant modulo $\pi$. This follows by piecewise smooth paths and the identity
$$
                    dB=-J\,d\beta,\qquad
                    d(-B-J\beta)=-\beta\,dJ .
$$
To see also that the angle is constant on these fibers away from finitely many scales, take semialgebraic sections for the supremum and infimum of the angle on the fiber **closure** using the sine coordinate in $[0,1]$. The endpoints in the closure still have that action by continuity. Work on the finitely many open intervals where both sections are smooth, allowing a constant endpoint angle separately. Differentiate the two equal actions modulo $\pi$ there. The displayed identity forces the two angles to agree.

There remain only finitely many section formulas on each interval. For each pair subdivide at the finitely many changes of comparison between their semialgebraic sines. Where the angles differ, their action difference on real lifts is strictly monotone with bounded derivative. Thus equality modulo the period occurs only finitely many times there. Where the angles agree there is nothing to exclude. This proves the assertion without assuming isolated rectangles.

## 5. Excluding equality

For every late polygon and all $0<J<r_0$ shrink $r_0$ once so that [L244 §2](pointangles.md) applies with clock mesh $1/8$. The choice can be made uniform. Take finite nets of interior and exterior disk contacts on the limit with strict slack in the mesh. Each center can first be moved partway toward the chosen contact, giving a unique nearest point by the strict triangle inequality off that ray. For large $n$ the centers remain on their respective sides by winding. Nearest points on the polygons converge in clock to the chosen ones by compactness, and radii stay uniformly positive. The short-clock and physical diameter estimates in L244 are uniform by convergence to an injective traversal. This proves the claimed uniformity.

Suppose $L_n(r)=U_n(r)$ at a scale retained in §4. By §3 the matching set $K$ of L251 is contained, in polygon coordinates, in the projection to $(W,Y)$ of the compact set of tuples at this action and scale. Compactness follows also with the angle endpoints included, since neither endpoint occurs. By §4 the angle is fixed. Thus the projection is one-to-one, as the inverse rotation recovers the input pair. In particular the finite relatively clopen pieces given by L244 still have disjoint compact images on the torus of the two output clocks. Each image lies in a product of two proper open clock intervals. Changing from the traversal clocks to chart clocks preserves that property.

This already contradicts L251, even though the open rectangles containing the pieces might overlap. Indeed intersect the pieces with $K$ and take disjoint open neighborhoods of these compact parts inside the respective open rectangles. By excision a degree-one class supported on $K$ comes from a sum of classes supported on the individual parts. Each maps to zero in ordinary degree-one cohomology, by enclosing that compact part in a disk in its rectangle and using the disk argument of L251 §4. The sum of the circle generators cannot be supported there. This proves strictness.

Finally $s_n\to0$ in the square-free case by compactness. When $a<\pi/2$, uniform separation on a smaller interval follows from the initial limits and the common Lipschitz bound, keeping both values bounded away from $0,\pi$. The two signed residues in §1 follow by letting $r_n\to0$ in (1).

### What is lost on passing to the limit

On the original curve the left action is the one of L236. The upper action also has a uniform limit by L251 and the uniform approximation estimates. If the limits coincide at an interior point of differentiability, their derivatives agree by the inequality. Two distinct approximating phases could then converge together. Even a fixed positive separation of phases does not by itself separate the limiting vertices when the approximating primitives fail to converge. The conclusion above is about two geometrically different rectangles on the **same polygon** at the **same** positive diameter.
