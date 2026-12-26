# A neighborhood of independent errors in the square equations

Status: Proof draft

## 1. A test allowing two different errors

For four points in the plane let
$$
  m=(P+R)/2,\quad w=(P-R)/2,\quad
  E(P,Q,R,S)=(Q-m-iw,\ S-m+iw)\in\mathbb C^2.                 \tag{1}
$$
Use the maximum of the two Euclidean norms for errors. A zero is a
square or the full diagonal. The four inputs need not be distinct
and there is no constraint on their traversal order.

**Claim.** For any Jordan curve $\Gamma$, the set $E(\Gamma^4)$
contains a neighborhood of zero in **four real dimensions**.

If $\Gamma$ is square-free, the following stronger statements hold.
Use a fixed circle clock of period one. Fix any $0<\delta<1/2$ and
call a tuple short if its four clocks lie in a single interval of
length at most $\delta$.

1. The errors of short tuples alone contain a neighborhood of zero.
2. There is a constant $h>0$ independent of $\delta$ with the
   following property. Retain only short tuples on the original
   curve whose six chord windings are absolutely integrable, and
   for which either the three pairs at a vertex or all four side
   pairs have absolute signed chord area at least $h$. The
   **closure** of their errors contains a neighborhood of zero.
3. On every sufficiently late member of any one approximating
   sequence as in [L209](squarephase.md), these retained tuples
   cover an entire neighborhood of zero **without taking a
   closure**. The neighborhood can be fixed throughout the tail.
   In fact the large areas can be required to have distance at
   least $h$ from multiples of the member's enclosed area.

Here the side pairs are $PQ,QR,RS,SP$ by label alone. To measure
area use the path in the short interval from the first named point
to the second, closed by the straight return. For coincident endpoints
use a point. The neighborhoods can shrink as $\delta\downarrow0$.

For example, it would suffice for a square to find **one** clock
scale and one sequence of polygonal approximants on which arbitrarily
small errors are missing from the short tuples along a subsequence.
One can ignore areas altogether in this sufficient condition. To
use the stronger test discarding tuples that fail the area condition,
one needs the obstruction for arbitrarily small positive thresholds.

## 2. Stability under translation on the product

For a trace of positive area the first claim follows from continuity
of translations in measure. For all small $u,v$ the trace has
nonempty intersection with its translates by $-u,-v$. Take $P=R$
in the intersection and $Q=P+u,S=P+v$. This case already gives
squares by applying the same argument to the four square offsets.

Now suppose the trace is null and orient it positively. Write $A$
for its enclosed area and $A_j$ for that of an approximant.
Use the nonzero number $\sigma$ of L209. With $f_j$ the primitive of
$(x\,dy-y\,dx)/2$ starting at a common clock, put
$$
 B_j=f_j(Q)-f_j(P)+f_j(S)-f_j(R),\qquad
 g_j=\operatorname{dist}(B_j,A_j\mathbb Z)/A_j.
$$
Fix a coordinate origin. Changing this origin changes $B_j$ by a
linear expression in the sum of the two errors, hence by $o(1)$
as the errors tend to zero.

For any sequence $e_j\to0$ of prescribed errors and any sequence
of approximants from L209, one can choose tuples on all late members
with
$$
                         E=e_j,\qquad g_j\to\sigma .             \tag{2}
$$
This is a perturbation of the argument in L209 §§2–5. Here are the
additional details.

First use smooth approximants and normalize each area to $\pi$ as
in L209. Multiply the prescribed displacement by the same factor
$\sqrt{\pi/A_j}$. Order the factors as in the rotation being used,
so the displacements go to the targets $m+iw$ and $m-iw$ respectively.
A swap of output labels leaves the product and the sum of its
primitives unchanged.

Use a time-one Hamiltonian map $\psi_j$ of $\mathbb C^2$ which is
this translation on a fixed large ball containing all the rotated
products. Multiply a linear Hamiltonian generating the translation
by a fixed smooth compactly supported function equal to one on a
larger ball containing all unit-time trajectories from the first
ball. Both the Hamiltonian and its first derivatives are uniformly
$O(|e_j|)$. In particular the displacement is uniformly $O(|e_j|)$,
and the change in the translation coordinate of its contact lift in
the symmetric gauge is $O(|e_j|)$ on the relevant region. Indeed
the absolute contact speed is at most the absolute Hamiltonian plus
the absolute value of the primitive on its velocity field.

By [Asano and Ike, version 5, §2.3, p. 9](https://arxiv.org/pdf/2412.21057v5),
the kernels $K(\psi_j)$ converge to the identity kernel in interleaving
distance. The fixed compact support is important for the stated
$C^0$ estimate. Convolution with an object preserves interleaving
maps and their translation identities. Thus in the notation of L209
we still have
$$
 \ell^!q_*\operatorname{Hom}^{\star}
      (F_j,K(\psi_j)\mathcal R_{\pi/2}F_j)
              \longrightarrow V(F).
$$
Indeed one can first interleave the second argument with the
unperturbed one using the kernels and then use L209 §3. Common
translations of $F_j$ cancel as before.

The positive microsupport point of $V(F)$ forces nearby smooth
intersections just as in L209. The spatial equations of the
intersections give (1) with exactly the prescribed errors.
The translation coordinate gives the normalized alternating
primitive sum up to sign, a period and the $O(|e_j|)$ correction.
Taking normalized distances proves (2).

For a fixed member with corners, smooth it as in L209 §5, keeping
its prescribed error fixed in the unscaled coordinates. Compactness
and uniform convergence of the primitives imply that a missing
closed window of phase distances persists on a slightly smaller
window under sufficiently fine smoothing. Coincident corners are
allowed here, so there is no need to exclude partial collisions.
Choosing one such smoothing per offending index would contradict
(2) in the smooth case.

## 3. The quantifiers and the short arcs

Given any open window containing $\sigma$, all errors of norm
below some $\epsilon>0$ have realizations with $g_j$ in this window
on **each** sufficiently late approximant. Otherwise choose offending
errors of norm below $1/k$ at strictly increasing indices. This
contradicts (2) on the subsequence. For fixed $e$ in this ball
take limits of realizing clocks to get $E=e$ on $\Gamma$. There
always exists an approximating sequence, for instance the inner
contours of [L51](depth.md). This proves the first claim.

Suppose now that $\Gamma$ is square-free. In (2) the four clocks
coalesce by compactness and injectivity. In fact every subsequential
limit of the four clocks must give a zero of (1), necessarily on
the diagonal. The images of intervals of vanishing clock length
have uniformly vanishing diameters. Thus along this sequence choose
a common clock interval shorter than $\delta/2$ spanning the four
clocks. Use real primitive values $f_U$ lifted in that interval.
For the six signed chord areas on the approximant we have
$$
                   H_j(U,V)= f_V-f_U+o(1).                       \tag{3}
$$
The error is the straight chord contribution, vanishing by boundedness
of the positions and coalescence. There is no estimate here on the
individual primitive differences.

Take $h=\sigma A/64$. Join two labels when the distance of their
signed chord area to $A_j\mathbb Z$ is less than $2h$. By (3), on
each edge the primitive difference is within $3h$ of a multiple of
$A_j$ eventually. A connected graph puts each of the four values
within $9h$ of one value modulo $A_j$. This puts $B_j$ within
$36h<\sigma A$ of a multiple, impossible by (2) for large $j$.
An isolated vertex gives a star of large gaps. Without one the two
components must be pairs. If they are opposite sides then $B_j$
is within $6h$ of a multiple, again impossible. Hence they are
the diagonals and all four side gaps are large.

The same offending-subsequence argument as above now gives a fixed
ball of errors, covered on every sufficiently late approximant
by tuples of span less than $\delta/2$ with thresholds $2h$.
This proves assertion 3. Limits of clocks suffice for assertion 1.

To prove assertion 2 choose the inner contours of L51 as the
approximating sequence. For each fixed error in the resulting ball,
move all four points back by the short bridges of L51. The new
clocks lie in an interval of length at most $\delta$ for large indices.
Their errors converge to the prescribed one by linearity. By L51
§3 every one of the six windings is absolutely integrable and
the signed areas change by $o(1)$, including when an orientation
reverses or two bridge endpoints coincide. For identical contour
points use identical bridges. Thus the absolute areas on the
indicated pairs are at least $h$ on $\Gamma$ for late indices.
Passing only to the closure of the error set gives the claim.
Passing the area condition to a limiting tuple would require a
separate continuity argument.

## 4. A two-dimensional slice

Take errors $(u,-u)$. Then $P+R=Q+S$, so with $X=Q-P$ and $Y=S-P$
the points are $P,P+X,P+X+Y,P+Y$ and
$$
                           iX-Y=(1+i)u .                        \tag{4}
$$
Thus every sufficiently small vector occurs as $iX-Y$ for a
parallelogram on the curve, allowing degeneracies. For a putative
square-free curve this holds on short arcs, and on late approximants
one can require the phase window in §3 away from zero. There $X,Y$
cannot vanish, since either vanishing would cancel the primitive
sum exactly. This does not preclude collinearity or a collapsed
diagonal.

For approximation tests the uniformity matters. To refute square
exclusion it is enough to find errors tending to zero missed by
the short tuples on a subsequence. There is no need for a missing
direction on a whole ray. Conversely, coverage for one fixed
polygon or at one positive box size does not answer the limit
question.

[Exact tests of error boxes](../DEFECT.md)

## 5. When distinctness is automatic

On a fixed piecewise smooth approximant the errors coming from
a tuple with a repeated corner form a null set in $\mathbb R^4$.
For each of the six equalities this is the Lipschitz image of
three compact intervals, taking a finite union over the pieces.
The union of the exceptional sets over a sequence is still null.
Thus almost every error in the fixed ball of assertion 3 gives
**four distinct points on every late approximant** with the stated
area condition.

On the original curve the same distinctness conclusion for assertion 1
holds for almost every error if the trace has upper box dimension
below $4/3$. Indeed choose $s$ strictly between the dimension and
$4/3$. A cover at scale $r$ by at most $r^{-s}$ sets gives at most
$6r^{-3s}$ sets of diameter $O(r)$ covering the collision errors.
Their total four-dimensional volume bound tends to zero. This
argument says nothing about the particular error zero.
