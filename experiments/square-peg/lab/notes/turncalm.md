# A305 · Turn-calm tails at one exceptional point

Status: Proof draft

## 1. Count only the candidates

Use the local patch $I$ and the shrinking simple rectifiable
replacements of [A298](calmtails.md). Give the original Jordan
curve positive orientation. The capped loops converge uniformly
to it, have positive orientation eventually by winding at a fixed
interior point, and enclose areas $P_j\to P>0$. Indeed the original
trace has area zero by local rectifiability off the tip, and the
indicators converge off it. Use $P_j$, the area of the **whole
capped loop**, even for a square confined to the patch.

On the patch take the real primitive $df=(x\,dy-y\,dx)/2$.
Use real lifted directions of travel $\alpha$ on that same traversal.
At a piecewise regular join with nonopposite one-sided tangents,
include the whole closed interval of the signed turn of magnitude
less than $\pi$. Section 3 covers general finite-length tails.

For a geometric square try both choices of input diagonal. In
counterclockwise order $X,Y,Z,W$ let $(X,Z)$ rotate clockwise
about the midpoint to $(W,Y)$. Write
$$
  [u]=u(W)+u(Y)-u(X)-u(Z),\quad
  B=[f],\qquad T=[\alpha],\qquad
  R=\tfrac12\begin{pmatrix}1-i&1+i\\1+i&1-i\end{pmatrix}.
$$
Let $U,V$ be the diagonal matrices of unit directions $e^{i\alpha}$
at the inputs and outputs in the indicated orders. Retain a square
if for some labeling, the **same four directions** and some integer
$k$ give
$$
  0<q=k-B/P_j<1,\qquad
  |T+\pi/2-2\pi k|\le\pi,\qquad
  \det\operatorname{Im}(V^*RU)\le0 .                          \tag{1}
$$
Take imaginary parts entrywise. This is [L247 §§1, 6](graded.md)
with $q=c/\pi$. Use the full open action range. The actions along
a sequence can approach $1/2$ from above. When $B/P_j$ is nonintegral,
$k=\lceil B/P_j\rceil$. It cannot be chosen again to fit the turn.
On smooth loops and polygons, adding a lap at one vertex changes the primitive by $P_j$ and the
angle by $2\pi$ together. The test is unchanged. For measuring the
**size** $|B|$ we nevertheless use a single lift across the local
patch, as in A298.

A sequence is **turn-calm** if the supremum of $|B|$ over new
squares passing (1) on the capped patch tends to zero. An empty
supremum counts as zero. A new square uses the open replacement.
There is no restriction on the order of the four parameters.
Passing (1) only gives a candidate. We never identify its $q$
with the selector on that basis.

In a control involving just an open patch we specify the orientation
and supply an area or an area range for the test. A useful necessary
condition follows from the first two tests,
$$
                 |T|\le 2\pi |B|/P_j+7\pi/2 .                 \tag{2}
$$
If $P_j$ is bounded below, $|T|\to\infty$ and $B=o(|T|)$ exclude
the square for either input diagonal and either orientation, even
when $|B|$ diverges.

## 2. The closed-loop consequence

**One turn-calm sequence implies a square on the original loop.**
More precisely, if the original loop were square-free, write
$q_*=a/\pi\in(0,1/2]$ for the normalized reference action of
[L247](graded.md). Each sufficiently late cap would have a new
candidate on $I$, and they could be chosen with
$$
       q_j\longrightarrow q_*,\qquad
       \operatorname{dist}(B_j,P_j\mathbb Z)
              = P_j\min(q_j,1-q_j)\longrightarrow Pq_*>0 .
$$
In particular taking a real sum instead of a residue is safe.

For smooth capped loops and for polygons this is the common-reference
conclusion of L247. All squares must use a new vertex, since the
original loop has none. They collapse uniformly to the tip. Otherwise
a subsequence would give a positive limiting square with a tip
vertex. By inverse continuity all their parameters are eventually
in the interior of $I$. Use this same local parameter lift for all
four vertices, changing $k$ consistently if necessary. There is
no need to deduce a turn statement from L212.

Here is the limiting argument for the other caps. For each **fixed**
cap take the closed polygonal approximations in §3 with positions
and primitives converging uniformly. If the assertion fails there
is a fixed closed interval around $q_*$, contained in $(0,1)$
with $q_*$ in its interior, missed on infinitely many caps.
Indeed otherwise take successively narrower intervals and
diagonalize. On each sufficiently late offending cap, all sufficiently
fine polygons must miss that interval too. If not, take a converging
subsequence of four parameters on the fixed loop and of $q$ in
the interval. Collapse is impossible since the distance to the
period lattice stays positive, including at the traversal seam.
Thus the limit is a positive square on the cap, necessarily new
and in the interior of $I$. On the local lift $B$ converges, so
$k$ is bounded and may be fixed on a subsequence. Section 3 passes
the direction and turn restrictions simultaneously. The limiting
square would pass (1) in the missed interval.

Taking one fine polygon per offending cap now gives polygons
converging to the original traversal yet missing the interval.
This contradicts L247 §6. As with L327 there is no length bound
uniform in the cap index.

## 3. Lifts on a finite-length cap

A rectifiable arc need not have a tangent everywhere. The following
conservative convention agrees with L247 on polygons and the usual
test on regular pieces. On the local ordered triangle $s<t$ take a
continuous real argument of
$$
                       \eta(t)-\eta(s).
$$
It exists by simple connectivity and injectivity. At a point with an oriented regular
$C^1$ parametrization on a neighborhood its diagonal limit is the lifted direction of travel.
At a join of two regular pieces with nonopposite one-sided
tangents use the closed interval between the two one-sided limits.
The limits use the **same** lift. Indeed nearby secants are sums of
vectors in the two narrow forward cones. They lie in a common
sector of opening less than $\pi$, shrinking to the sector between
the two directions. A different choice of starting argument adds
one common multiple of $2\pi$ to all angles.

At any other point allow any real angle, still using its exponential
for the determinant. This enlarges the test at uncontrolled points.
One cannot assign an ordinary tangent or a finite corner turn at
an arbitrary point of an arbitrary rectifiable tail. The convention
is only a sufficient test there.

For completeness, use [A299 §2](closestbridge.md) on each fixed
rectifiable cap. Take fine secants, perturb the vertices into general
position and erase loops as there, keeping traversal order. Make the
perturbations small enough that every secant direction changes by
less than the reciprocal of the mesh index and that the added length
tends to zero. All surviving pieces have their original directed
edge angles. The erased parameter spans tend uniformly to zero,
and reparametrization changes parameters by $o(1)$. Thus all
nearby surviving directions at a regular point, or one of the
specified joins, obey the same limiting cone restriction. The
intermediate directions in polygonal corner turns do too. Positions
and primitives converge as in A299.

Anchor polygon secant lifts at one fixed off-diagonal pair.
Uniform convergence and injectivity give convergence of these lifts
on compact subsets of $s<t$ by continuation from the anchor.
In a small local triangle at a controlled point all the polygonal
secants are in one sector of opening less than $\pi$, by the
preceding edge bound. Comparing at one fixed pair there places the
polygonal directions in the correct **real** sector, even if the
traversal turned many times elsewhere. This also proves that the
secant convention agrees with accumulating the short signed turns
on a polygon.

Extract limits of the four unit directions and of the bounded real
alternating turn in §2. At controlled vertices use the limiting
real lifts just obtained. If any uncontrolled vertex remains, take
arbitrary arguments of its limiting unit direction and those of
the other uncontrolled vertices. The exponential of the desired
alternating sum is the product of the limiting directions with
the alternating exponents. Hence altering one uncontrolled
argument by a multiple of $2\pi$ realizes the required sum exactly.
The closed turn inequality and the determinant sign now hold
for the same choices. This avoids any separate assumption of
bounded total turning.
