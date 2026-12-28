# A299 · Closest bridges and the return from an L70 spiral

Status: Proof draft

Based on the supplied draft *L70_Two_Arms.md*, 28 December 2026.
The bridge test concerns a **fixed** pair of arms. The controls below
choose the return arm and explain why that freedom matters.

## 1. Exactly one new vertex

Suppose a Jordan loop $\gamma$ has no square of positive side in any
order and is locally rectifiable off $p=\gamma(0)$. Use a positive
traversal of period one and fix $0<a<1/2$. Trim the two arms to
$$
 L=\gamma([-a,-u]),\qquad R=\gamma([v,a]),\qquad 0<u,v<a .
$$
Choose **any** minimizing pair $A\in L$, $B\in R$ for their distance
$D>0$. Keep the part of $L$ ending at $A$ and the part of $R$
starting at $B$. Replace the entire intervening arc through $p$ by
the segment $AB$.

As $u,v\to0$ independently, $D\to0$ by comparison with the two cut
points. Any common limit of $A,B$ belongs to the intersection of
the original closed arms, namely $\{p\}$. The open segment misses
$L\cup R$ by minimality and eventually misses the rest of the loop
by compact separation. Thus the new loop is simple and rectifiable.
This gives convergence of traversals on assigning the segment the
discarded parameter interval, which shrinks to zero by injectivity.

Every square on the replacement loop uses an open-segment point,
since otherwise all four vertices are old. Every such square shrinks
to $p$ as the cuts deepen. Indeed a subsequence with side bounded
below would yield a square on the original loop by compactness.
Consequently all old vertices are on the two **retained** portions
of the arms for all sufficiently small $u,v$.

At most two vertices lie in the open segment. In coordinates with
$A=(0,0)$, $B=(D,0)$, suppose two have abscissas $0<x<y<D$.

* If they are opposite, the other two have squared distances
  $(x^2+y^2)/2$ from $A$ and $((D-x)^2+(D-y)^2)/2$ from $B$.
  Both distances are less than $D$. Neither arm can contain either
  vertex.
* If they are adjacent, the other two have coordinates
  $(x,\pm(y-x))$ and $(y,\pm(y-x))$ with the same sign. The first
  has squared distance $x^2+(y-x)^2<y^2<D^2$ from $A$, so belongs
  to $L$. The second belongs to $R$ by reflection. Their mutual
  distance $y-x<D$ contradicts minimality.

Thus exactly one vertex is in the open bridge. The endpoints count
as old. This argument imposes no traversal order on the three old
points.

## 2. Testing the retained triples

On the new arc from $\gamma(-a)$ to $\gamma(a)$ take a real
primitive $F$ of $\lambda=(x\,dy-y\,dx)/2$. For a square with
vertices $X,Y,Z,W$ in geometric order and $W$ in the open bridge,
put
$$
 \Phi=F(Y)-F(X)+F(W)-F(Z),\qquad W=X+Z-Y .
$$
Write $M$ for the supremum of $|\Phi|$ over these squares, zero if
there are none. With $h=\sigma\mathcal A/128$ as in
[L212](localdefect.md), where $\mathcal A$ is the original enclosed
area, one has
$$
                    \liminf_{u,v\to0} M\ge16h .                 \tag{1}
$$
This is the [calm-tail test](calmtails.md) with a straight tail.
Indeed a sequence with $M\le16h-\eta$ for some $\eta>0$ would,
on each fixed rectifiable arc, admit simple polygonal approximants
with uniform position and primitive convergence by L212 §5. Every
sufficiently close member of that sequence of approximants has all
its squares below $16h-\eta/2$ in absolute sum. Otherwise a limit
on the fixed arc is either a forbidden square or a collapsed tuple
with zero sum. Here we used §1 to count **all** squares on that arc.
Choose one such polygon per cut with both errors tending to zero.
Away from $p$ the rectifiable arcs eventually agree locally with the
original. This gives admissibility at every other parameter by the
diameter-times-length estimate and primitive convergence. The
resulting sequence misses the zero error at the threshold of L212
§1, a contradiction.

One can also keep the period information. Write $\mathcal A'$ for
the replacement loop's enclosed area. For every sequence of these
cuts there are squares on all sufficiently late replacement loops
with
$$
              \operatorname{dist}(\Phi,\mathcal A'\mathbb Z)
                       \longrightarrow\sigma\mathcal A>0.        \tag{2}
$$
To see this, apply [L209](squarephase.md) to simple polygonal
approximations of the **whole** replacement loops. The original trace
is null by local rectifiability and a single exceptional point.
The replacement areas converge to $\mathcal A$ by convergence of
winding off that trace. For each fixed replacement use the
approximation argument of L212 §5 on the full loop, keeping the
period as the integral over a lap. If desired, cut at a point on an
unchanged smooth subarc for the one-smooth-exception case. In the
general rectifiable case, take fine closed secant walks in general
position, converging as traversals with uniformly bounded length.
At each self-intersection delete the shorter parameter interval
between the coincident points, retaining the complementary closed
walk with a pause. All such deleted intervals, including merged
ones, have uniformly vanishing parameter span. Indeed their
endpoints are coincident on the initial walk, so by inverse
continuity the shorter circular span is uniformly small. A merged
pause has span at most the new shorter interval plus two previous
small spans, and its endpoints still coincide, so by induction it
too has small span. Split the finitely many edges at crossings
before deleting. Each deletion reduces the number of surviving
edges. The resulting simple polygon still converges uniformly after
removing the pauses by an arbitrarily close reparametrization.
The same integration by parts as in L212 gives uniform primitive
convergence.

If (2) failed on a subsequence with a fixed positive tolerance,
choose one polygon per loop with position error tending to zero
and still missing half that tolerance. This choice follows by
compactness on each fixed loop as above, now using phase distance
modulo the converging periods. Collapsed limits have zero phase
distance even across the traversal seam. Take the tolerance
smaller than $\sigma\mathcal A/2$. L209 contradicts this choice.
The phase of a square on the new loop can be read on the local arc
by §1, since changing the start of integration only changes the
sum by an integer number of periods.

A single sequence of closest bridges missing every such completion
would suffice to contradict square exclusion. Even vanishing
alternating sums suffice. [L217](tipcircle.md) allows the three
old points anywhere on the original loop, including discarded
pieces. Conversely its crosscuts must avoid the whole original
trace in their interiors. A closest bridge need only avoid what
is kept.
