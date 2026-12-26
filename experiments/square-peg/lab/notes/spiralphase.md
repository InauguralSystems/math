# A square-free pair of spiral arms with aligned progressions

Status: Proof draft

## 1. Local square exclusion

The obstruction of [the rotating cut example](spiralcut.md) persists
when **the whole arc formed by the two spiral arms contains no square
of positive side in any vertex order**. The closing arc is separate.
It can keep the explicit unit square of that example.

In particular there is a Jordan curve with a neighborhood of one tip
free of inscribed squares, yet with a continuous family of transverse
all-good three-step configurations shrinking to that tip. Each member
has local reading $+1$ at its own forward span in the convention of
[L201](stepgap.md). Every continuous rotating cut with the opposite
end signs of [the example, §1](spiralcut.md) on a sufficiently small
band encounters a member aligned with the projection normal. The
claim concerns one branch. It gives no nonzero **total** signed count
in the neighborhood.

We first show that squares can be excluded by the choice of rate and
relative phase. We then keep the progression branch while varying both
parameters.

## 2. A single arm

For $\omega>0$ define
$$
 P(t)=\exp((1+i\omega)t),\qquad
 F_\omega(z)=\arg z-\omega\log|z|\pmod{2\pi},\qquad z\ne0.
$$
A full arm of phase $\psi$ is $e^{i\psi}P(\mathbb R)$, the level
$F_\omega=\psi$. It has one point at each positive radius. We use
full arms to avoid restrictions on normalizing similarities.
The origin will be treated separately.

Only countably many rates permit a square on a single full arm.
In fact divide the four points in positive geometric order by the
first one. This preserves shape and puts them on the zero phase arm.
They now have the form
$$
 Z_j=1+c_j z,\qquad (c_0,c_1,c_2,c_3)=(0,1,1+i,i),\qquad z\ne0 .
$$
All $Z_j$ are nonzero and their moduli are pairwise distinct.
Use the three equations $F_\omega(Z_j)=0$ for $j=1,2,3$ in
$(\operatorname{Re}z,\operatorname{Im}z,\omega)$, using real lifts
locally.

First suppose the circumcircle misses zero. The reciprocal points
$1/Z_j$ lie on a circle and are noncollinear. The first two columns
of the Jacobian have rank two. Indeed their action on a complex
variation $u$ is
$$
 \operatorname{Im}\left((1-i\omega)(1-1/Z_j)u/z\right),
$$
so the rows in these two columns are an invertible real linear image
of the vectors $1-1/Z_j$. Put $x_j=|Z_j|^2$. The weights
$(-1)^j x_j$ give an affine relation on the reciprocal points since
$$
 \sum_{j=0}^3(-1)^j x_j=0,\qquad
 \sum_{j=0}^3(-1)^j x_j/Z_j=\sum_{j=0}^3(-1)^j\overline{Z_j}=0 .
$$
The first identity is equality of the opposite squared sums in a
rectangle. Thus the last three weights annihilate the first two
columns, as the omitted row at $Z_0=1$ is zero. Their pairing with
the third column is
$$
                  -\tfrac12\sum_{j=0}^3(-1)^j x_j\log x_j\ne0 .
$$
Indeed the two pairs have the same sum and distinct entries across
the pairs. At fixed sum the sum of $x\log x$ over a pair strictly
increases with the absolute difference by strict convexity.
The Jacobian is invertible. These solutions are isolated in three
real variables, hence countable by second countability.

If the circle passes through zero, the inscribed angle theorem at
zero makes each direction from zero to $Z_j$ a multiple of $\pi/4$
relative to $Z_0=1$. Thus $x_j=\exp(2b_j/\omega)$ for distinct
$b_j\in(\pi/4)\mathbb Z$, with $b_0=0$. For each such tuple the
opposite squared sums give a nonzero polynomial equation in
$\exp(\pi/(2\omega))$ after clearing negative powers. The powers are
distinct, so this contributes at most countably many rates as well.

## 3. Two arms and the common tip

Take the union of the origin and two arms with distinct phases.
A square using zero has three nonzero vertices, so two lie on the
same arm. Their ratio belongs to a finite list obtained from a square
with one vertex at the origin. A unit-modulus ratio of distinct points
on one arm is impossible. Each other ratio $z$ satisfies
$F_\omega(z)=0$ for at most countably many rates. Exclude those rates
and the exceptional rates in §2.

At every remaining rate, **only countably many phase differences**
permit a square on the union. For a square meeting both arms and
missing zero, choose an arm carrying at least two vertices, taking
the one with three in the three-one case. Divide by one of its
vertices. A second on that arm is $P(t)$ with $t\ne0$. The other two
are
$$
       Z_k(t)=1+k(P(t)-1),\qquad Z_l(t)=1+l(P(t)-1),
$$
where $k,l$ are distinct and neither is zero or one. There are only
finitely many choices, by assigning the first two vertices to an
ordered pair of corners of a model square.

If three vertices lie on the chosen arm, arrange $Z_k$ to be the
third. Then $F_\omega(Z_k)=0$. If two lie on each arm, we have
$F_\omega(Z_k/Z_l)=0$. Either condition holds at only countably many
$t$ with $Z_k,Z_l\ne0$. To see this, the respective derivatives of the
local lifts are $1+\omega^2$ times the imaginary parts of
$$
             kP/Z_k,\qquad kP/Z_k-lP/Z_l .
$$
Neither imaginary part can vanish identically on an interval. After
multiplication by $|Z_k|^2|Z_l|^2$ the expressions are real analytic
on the entire real line. As $t\to-\infty$ the original expressions
inside the imaginary parts have expansions $CP+O(|P|^2)$ with
$$
          C=\frac{k}{1-k}
          \quad\text{or}\quad
          C=\frac{k}{1-k}-\frac{l}{1-l},
$$
both nonzero. The argument of $P$ sweeps every direction repeatedly,
giving nonzero imaginary parts arbitrarily far down the arm.
The real analytic identity theorem therefore excludes a constant
lift on any interval. Each indicated zero modulo $2\pi$ is locally
isolated. Each such $t$ fixes the other arm's phase relative to the
chosen one, with at most a sign change for the naming of the arms.
This proves the countability claim.

## 4. Keeping a transverse progression

Use the configuration and the two arms of
[the rotating cut example, §§2–5](spiralcut.md). Rotate the picture
once so that the outgoing arm has phase zero. In these coordinates
the incoming and outgoing arms at radius $0<r\le2$ are respectively
$$
             e^{i\Delta}r e^{i\omega\log r},
             \qquad r e^{i\omega\log r}.
$$
The original parameters satisfy $5.78<\omega<5.84$ and
$1.95<\Delta<2.05$. The traversal goes inward to zero on the first
arm, outward on the second and then counterclockwise through the
angle $\Delta$ at radius two, with the same outward detour of the
example in the middle of the closing arc. This remains a positive
Jordan traversal for nearby parameters. In particular the arms are
disjoint at every positive radius and the detour still fits strictly
inside the available sector.

Fix the original forward clock span from $V$ to $R$, keeping the
same positive amount of clock per unit radius on the two arms.
At variable first clock $p$ and angle $\delta$ put
$$
 w=R-V,\qquad S=V-e^{i\delta}w,\qquad Q=R+e^{-i\delta}w .
$$
Here $V$ is on the incoming arm and $R$ on the outgoing one.
Use the two equations putting $S,Q$ on the outgoing arm near their
original positions. They are smooth in $(p,\delta,\omega,\Delta)$
there. For instance take the local lift of $F_\omega$ vanishing at
each original target. Its gradient is
$i(1+i\omega)Z/|Z|^2$ in complex coordinates at $Z$, a positive
multiple of the inward unit normal on the outgoing arm.

The determinant in $(p,\delta)$ is strictly positive by
[the normal derivative calculation, §5](spiralcut.md). The coordinate
$\log(|R|/|V|)$ there increases strictly with positive derivative in
$p$ at fixed span. Thus the implicit function theorem gives a
progression for **every** pair $(\omega,\Delta)$ in an open rectangle
about the original parameters. Shrink it to keep the determinant
positive, $0<\delta<\pi/2$ and $0<|S|<|Q|<|R|<2$. The four points
stay in clock order $V,S,Q,R$. The four good tests persist by the
continuous lifted differences on the arcs avoiding each pole, starting
from the eight zero windings in [§3 of the example](spiralcut.md).
Using $-\delta$ instead of $\delta$ reverses the degree sign and L201
negates that degree, so the reading is $+1$.

Choose a rate in this rectangle outside the two countable sets of
exceptional rates. Then choose a phase difference there outside the
countable set for that rate. By §§2–3 even the full arms together
with zero contain no square. In particular the entire compact arc
formed by truncating both arms at radius two is square-free. This is
an existence argument and does not certify any specific rounded
parameter pair.

## 5. What a rotating cut encounters

For $0<t\le1$ multiply all four points by
$B(t)=t e^{i\omega\log t}$. The arms are preserved toward the tip.
Order and the good labels persist along the family by continuity.
The change rescales the clock distances from the tip by $t$ and is a
direct similarity, preserving transversality and the local sign. If
the initial clock and span with clock zero at the tip are $p_0,g_0$,
the new pair is $p(t)=t p_0$, $g(t)=t g_0$. Write $w(t)=B(t)w$.

For a continuous cut $H(n,p,g)$ with opposite strict signs at
$0<g_1<g_2\le g_0$ on this family for every unit normal $n$, take
$n(t)=w(t)/|w(t)|$. At some $t$ between $g_1/g_0$ and $g_2/g_0$,
$$
                          H(n(t),p(t),g(t))=0 .
$$
The projections of $S,Q$ extend strictly beyond those of $V,R$ by
$|w(t)|\cos\delta$ at both ends. Neither base endpoint supports the
forward span in this normal. Taking $g_2$ small confines the entire
span to any prescribed neighborhood of the tip.

The closing detour retains its unit square. The construction defeats
an argument using only square exclusion on the two arms and the
existence of this branch. A proof using a global signed count might
still control other branches or cancellations.

[An odd total local count on a different square-free spiral arc](spiraljump.md)
