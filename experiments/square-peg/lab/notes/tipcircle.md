# Every small circle at one isolated tip

Status: Proof draft

## 1. Testing an arbitrary crosscut

Suppose a Jordan curve is locally a continuous graph in some frame
except at finitely many specified tips. Assume it contains no square.
At one of those tips $p$ the following holds. Use the phase $\tau>0$,
primitive $f$, lift relation $\mathcal G$ and distance $d_A$ of
[L216](collarphase.md). Call the two punctured arcs adjacent to
$p$ its arms. They can be shortened at will.

Let $\alpha$ be any simple arc joining the two arms, smooth and
regular up to its endpoints,
its interior disjoint from the trace, directed from the earlier arm
to the later in the local traversal. Write $a,b$ for its ends.
As $\alpha$ shrinks to $p$, there must be an **interior** point $Q$
of $\alpha$ and $g\in\mathcal G(Q)$ such that
$$
        d_A\left(g-f(a)-\int_{\alpha[a,Q]}\lambda\right)
                                \ \longrightarrow\ \tau .      \tag{1}
$$
This is uniform over the choice of shrinking arcs, on either side.
More precisely, for every positive tolerance all such arcs contained
in a sufficiently small ball centered at $p$ have a hit within that
tolerance. There is no bound on the lengths of the crosscuts.

In particular, take a circle of **any sufficiently small radius**
$r$ centered at $p$. Every open gap in its intersection with the
curve whose ends belong to different arms supplies a hit. There are
at least two such gaps. Indeed the traces of the two arms on this
circle are disjoint nonempty compact sets exhausting the intersection,
by taking a small enough circle and using compactness away from the
tip. Traveling in either direction from one set toward the other
gives a gap. In coordinates centered at $p$ the absolute primitive
of a circular prefix is at most $\pi r^2$, so
$$
                           d_A(g-f(a))\longrightarrow\tau.     \tag{2}
$$
Translation of the origin adds an exact linear differential. The
changes in the three old values combine to its value at $Q$ up to
the same anchor constant as for $f$, since $X+Z-Y=Q$. Thus (1)
is invariant and the effect on (2) is $O(r)$.

## 2. Passing to the crosscut

Use disjoint collar bases each containing just one specified tip,
with endpoints in graph charts. Take the base selected by L216.
Write $c,d$ for its left and right ends. In a neighborhood of the
tip the two closed rectangles together contain a neighborhood in
the plane, by the local collar construction. A sufficiently small
crosscut is in the rectangle on its side.

Suppose a sequence $\alpha_j$ fails (1) at tolerance $\epsilon>0$.
Replace each crosscut by a passage from the left to the right end
of the rectangle, following the two arms closely outside the
crosscut and following the crosscut itself between them. There are
two limits here. For **fixed** $j$ the intervening arc
$$
     \gamma[c,a_j]\ \cup\ \alpha_j\ \cup\ \gamma[b_j,d]          \tag{3}
$$
is simple and compact. It avoids the tip. On its two boundary
portions we use the ordinary graph increments, by subdivision.
There are smooth passages converging uniformly to (3) as traversals,
whose anchored primitives converge uniformly to the primitive of
this concatenation.

Here are construction details for the last assertion. Cover each
of the two compact boundary portions by finitely many slightly
extended graph charts, with the prescribed end charts at $c,d$.
Approximate on the chosen open side with offsets tending to zero
in each chart. One may take smooth graphs strictly on that side
by uniform approximation followed by a constant shift. Near $c,d$
use a short horizontal end piece in the corresponding frame, by
flattening in a window of oscillation much smaller than the offset.
These pieces are normal to the transverse ends. At an internal
subdivision use the same-side joins and trimming of [L214 §4](twogates.md).
For the joins to $\alpha_j$ choose points of its interior tending to
$a_j,b_j$. In a graph frame connect the offset endpoint and the
chosen point on the same side by at most three short segments, using
a height just beyond the graph over their abscissae. Trim at contacts
with the two arcs to be joined, or trim directly at their first mutual
intersection. The same shrinking-window argument applies because
(3) is an embedding. The two endpoint windows are disjoint for
fixed $j$. Smooth all joins on the open side, making the altered
lengths arbitrarily small at each finite stage. The constructions
can be made transverse before trimming as in L214. The graph formula
gives convergence of every prefix increment in each chart and the
discarded portions of the fixed smooth arc have vanishing lengths.
This proves the assertion.

The primitive along (3) on its initial portion is $f$ modulo $A$.
On the last portion it differs from $f$ by the constant
$$
                f(a_j)+\int_{\alpha_j}\lambda-f(b_j)\pmod A .
$$
This constant tends to zero. The boundary arc from $a_j$ through
$p$ to $b_j$ also has diameter tending to zero by continuity of the
inverse traversal. Together with the reversed crosscut it bounds a
Jordan disk of vanishing area. Its signed area gives the difference
up to sign by the winding formula of L216 §1 and chord cancellation.

For fixed $j$ any triple limiting to a hit on the boundary portions
of (3), including their endpoints, must collapse there by square
exclusion. All fibers are singletons there, so the limiting distance
is zero or the distance of the last constant to zero. For a hit on
the interior of $\alpha_j$ use the failure at tolerance $\epsilon$.
By compactness of the lifted triple relation and uniform prefix
convergence, for every sufficiently large $j$ a sufficiently close
passage therefore misses the target at tolerance
$\min(\tau,\epsilon)/3$. Take passage errors in position tending
to zero. Their maximum depths tend to zero since (3) approaches
the boundary in distance. This contradicts L216 on that base.
