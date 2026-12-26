# The rectangle and equal-step integers agree on every contact arc

Status: Proof draft

## 1. Claim and conventions

Suppose a positive Jordan traversal of period one has **no inscribed
square in either orientation or any clock order**. For every proper
positive arc $I$ between contacts with open interior disks,
$$
                          \mu(I)=\nu(I).                          \tag{1}
$$
Here $\mu$ is the rectangle reading of [L179 §2](arcflux.md), and
$\nu$ is the equal-step reading of [L201 §3](stepgap.md). In particular
the two families can use the **same** point and nested odd gaps of
[L183](capchain.md) and [L203](stepchain.md).

Write $V=\gamma(p)$, $R=\gamma(p+g)$, $w=R-V$, $0<g<1$.
Use the following two targets for $\pi/2\le\theta\le3\pi/2$ and
$\lambda\ge1$:
$$
 S=V+\lambda e^{-i\theta}w,\qquad Q=R-\lambda e^{i\theta}w.      \tag{2}
$$
Always impose the clock order $V,S,Q,R$. Specify all the lifted
direction differences at the four vertices by continuation in the
normalized shape $(V,R)=(0,1)$, starting with the principal differences
at the positive square. These differences are single valued on this
contractible parameter strip. All four positions are distinct even for
$\theta=\pi$, since $\cos\theta\le0$ gives
$Q-S=(1-2\lambda\cos\theta)w$. Compare the model differences with
the lifts through the punctured Jordan disk, as in L201 §2. On zeros
of the two signed-distance outputs these comparisons are locally
constant, including through flattening.

At $\theta=\pi/2$ this is the all-good rectangle selection. At
$\lambda=1$ this is L201 with $\delta=\pi-\theta$. At
$\theta=3\pi/2$ we call the selection the reverse rectangles.
For every path in the strip use **minus** the degree in $(p,t)$,
where $t$ increases along the path, with the two signed distances in
order $S,Q$ and positive inside.

## 2. The only difference is a reverse rectangle count

At a sufficiently short fixed gap no selected hit in the entire strip
can have $S$ equal to an endpoint $X$ of $I$. Indeed the complementary
turn about $S$ is the principal turn from $R-S$ to $V-S$, of absolute
value at most $\pi/4$. The bound follows from the right and left
components of $R-S$ in a frame along $V-S$: the parallel component
is at least $\lambda|w|$ and the transverse one at most $|w|$.
The principal determination agrees at the initial square and remains
continuous. By [L201 §3](stepgap.md), the turn about the center of the
contact disk is greater than $\pi$ for sufficiently short spans.
An intermediate point on the radius must lie on the open base $VR$,
with $S$ nearest. This is impossible by $|S-V|\ge|w|$ and $S\ne R$
as in that section.

Restrict $S$ to $I^\circ$. Start at $(\theta,\lambda)=(\pi/2,1)$,
turn at unit length to any $\theta_0\in[\pi/2,3\pi/2]$, then increase
$\lambda$ at that fixed angle. Truncate at a common large length
factor using the positive minimum of $|w|$ at the fixed gap.
For instance use the first half of the path parameter for the linear
angle change and the second for the linear length change.
The initial and terminal faces are clear by square exclusion and size.
The preceding cut exclusion gives homotopy invariance in $\theta_0$.
At $\theta_0=\pi/2$ the reading is $\mu(I)$. At $3\pi/2$ the join
is another square, so additivity gives
$$
                      \mu(I)=\nu(I)+W_S(I),                     \tag{3}
$$
where $W_S(I)$ counts the reverse path $\lambda=1+t$, $t>0$,
with the same restriction. We prove $W_S(I)=0$ without assuming there
are no reverse rectangles.

## 3. An interval with a supporting line at each end

Choose $0<g_0<1/2$ so that the cut exclusion in §2 holds throughout
$0<g\le g_0$. For each clock choose a ball centered at its image
and take the open interval between the first exits in the two clock
directions. Choose the radius so small that the interval has length
below $g_0/2$. This is possible by injectivity, for example by taking
the radius smaller than the two distances to the images at offsets
$\pm g_0/4$. The closed interval maps into the closed ball. At either
end the tangent to its circle supports the whole subarc.

Take a finite subcover of the clock circle. Every nonempty intersection
$J$ of members is an open interval of length below $g_0/2$, with the
same support property. Indeed unwrap at a common point. Each endpoint
is inherited from one of the intervals, and its ball contains the
whole closed intersection.

Retain $S\in I^\circ$ and restrict a reverse hit to have its entire
forward span $[p,p+g]$ inside $J$. There is no boundary hit when the
span is in $\overline J$ and $V$ or $R$ is the corresponding endpoint.
At $V$ the actual lifted change from the ray to $S$ to the ray to $R$
on the forward subarc $S$ to $R$ must be $3\pi/2$ by continuation
in (2). All directions on this subarc lie in a closed semicircle by
support at $V$, which makes this impossible. At $R$ use the subarc
$V$ to $Q$ and the same required change from the ray to $V$ to the
ray to $Q$. These subarcs compute the required differences because
they avoid their poles and lie in the punctured Jordan disk.

## 4. Vanishing by a finite cover

For each such $J$ at any positive gap $h<g_0$, the restricted count
is zero. Increase the gap from $h$ to $g_0$. The moving span restriction
has no boundary hit by §3 and the contact cuts stay clear by §2.
The base length has a positive lower bound on this compact gap band,
so one finite upper truncation works throughout. At $\lambda=1$
there is no hit by square exclusion. At the final gap the span does
not fit. Homotopy invariance now gives the result.

Choose $h$ smaller than a Lebesgue number of the finite cover, so
every closed forward span at $h$ lies in some member. On the compact
selected zero set, each span restriction is both open and closed by
§3. Thus ordinary degree additivity gives finite inclusion-exclusion
even for nonisolated zeros. One can partition by the exact list of
members containing a span and sum the degrees of these disjoint pieces.
All intersection counts vanish, so $W_S(I)=0$ at this gap. Homotopy
without the interval restrictions gives the same result for every
sufficiently short gap. Equation (3) proves (1).

In particular the rectangle gaps chosen in L183 already have odd
equal-step readings, so all the corresponding prescriptions of L203
apply there. This is an equality of integers. It gives no coincidence
of the two families of configurations at a fixed scale.

[Signed reverse counts on polygons](../STEPBALANCE.md)
