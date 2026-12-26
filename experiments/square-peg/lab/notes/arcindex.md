# A84 · Locating a square from the split counts

Status: Proof draft

Use $n=2k+1$ marks, $k\ge1$, in positive order on a Jordan curve. Retain the exclusion condition of [A82](split.md) for each pair of marks $j,j+k$ with indices modulo $n$. Suppose there is no **split square**, meaning a square with a vertex at a mark and exactly one of its two neighbors on that mark's opposite arc. A neighbor at either end of the arc is already impossible by exclusion. Thus the split-contact degrees $d_j$ of A82 are defined, even allowing other squares on the curve.

**Location theorem.** Label the closed arc from mark $j$ to $j+1$ by $j$. Replace each vertex of an inscribed square by the corresponding point $\exp(2\pi i j/n)$ and join them in **geometric square order** by straight segments. If
$$
                            \sum_j d_j=0\pmod 2,
$$
some square gives a walk of winding $+1$ or $-1$ about the origin. The winding is independent of either choice of label at a mark. The walk never passes through zero because $n$ is odd.

For **three marks** such a square has a vertex on each of the three arcs, with **two neighboring square vertices on the same arc**. Indeed a winding walk on the three possible labels has three steps of the same sign and one stationary step. Conversely this pattern with the other two labels distinct has nonzero winding.

There is a size bound. Let $\eta$ be the shortest time gap between consecutive marks in a clock of period one. The square can be chosen with side at least
$$
           \frac1{\sqrt 2}\min_{\operatorname{dist}(s,t)\ge\eta}
                                            |p(s)-p(t)|>0,       \tag{1}
$$
using circular distance. Indeed at least three different labels are needed. If all pairwise distances were below $\eta\le1/3$, the times would lie in a single interval shorter than $\eta$. Lift them about one of the four times. The two extreme lifts differ by less than $2\eta\le1-\eta$, so their difference must be below $\eta$. Such an interval meets at most two closed arcs.


## 1. Counting on a smooth curve

First take a smooth regular positive embedding with finitely many transverse squares, none at a mark. Denote by $W$ the winding of the two signed distances of the completed corners on the staircase of A82 §3. The proof of that section gives
$$
                            W=\sum_j d_j\pmod 2 .
$$
It uses absence of squares only along the staircase, before invoking the global odd-winding result. A square there would have a marked vertex.

Call a directed side **short** if its ordered pair of times lies on the side of the staircase facing forward gap zero. In the open strip with first clock in arc $i$, the horizontal part of the staircase has second clock at mark $i+k+1$ on the next positive lift. Thus a side is short precisely when its second time follows its first within the same arc or is in one of the next $k$ arcs.

On a small positive constant-gap loop both completed corners are inside, by regularity and the inward normal. The winding there is zero. By planar degree between this loop and the staircase, $W$ modulo two counts the short directed sides of all squares, each square taken in positive geometric order. In detail, the two signed distances have a transverse common zero at a side of a transverse square. Local tangent-normal coordinates at the two completed corners eliminate their two free boundary times from the usual four square equations. The remaining normal equations are exactly the signed distances in the two base times. Thus each zero contributes one modulo two. Each square has four distinct choices of base.

Cut the clock at mark zero. For a directed edge with labels $i,j$ in $\{0,\dots,n-1\}$, the short indicator differs from the indicator of increasing real times exactly when $|j-i|>k$. On summing round the square, these discrepancies count its walk winding modulo two. Indeed for each step replace $j-i$ by its unique representative in $[-k,k]$. The sum of the uncorrected steps is zero, and the sum of the corrected steps divided by $n$ is the winding. Its absolute value is at most one since $4k<2n$.


A square has an odd number of increasing edges exactly when the traversal order is cyclic in one direction or the other. The number of squares in positive cyclic order is odd and the number in reverse cyclic order is even by the separate cyclic quotient parities of [L83 §4](orders.md). These parities for smooth curves are independent of any smallness assumption. Under regular isotopy to an ellipse the two quotient degrees persist separately. Compactness keeps squares off the time diagonal by uniform local monotonicity of a projection. We conclude
$$
    \#\{\text{squares of nonzero walk winding}\}
                         =1+\sum_j d_j\pmod 2 .                    \tag{2}
$$

## 2. Passing to the given Jordan curve

Use smooth positive embeddings converging uniformly in the given clock, as in [A54 §2](suffix.md). We may take transverse squares by arbitrarily small smooth perturbations. Indeed on distinct four-tuples independent perturbations near the four times give a submersion of the square equations. The uniform local projection bound for a sufficiently small $C^1$ perturbation of each individual smooth curve excludes collapse. Compactness then reduces transversality to finitely many perturbation parameters. Finiteness follows, and a small clock shift avoids the marks at every square.

The excluded chords stay excluded by compactness and stability of winding off the curve. In the rectangles defining each $d_j$ a limiting zero cannot lie on an end edge with the remaining corner in the closed disk, by exclusion. It cannot have the remaining corner on the boundary in the rectangle interior, by absence of split squares. Collapse is impossible since the moving point on the opposite arc stays apart from the pivot. Thus the same isolating neighborhoods compute all the split degrees for sufficiently close approximations. Homotopy of the residuals there preserves their values.

This argument allows a square of the original traversal at a mark with **both** neighbors on its opposite arc. Using the two signed distances directly on the original staircase in this case would encounter a zero. Instead apply (2) to the approximations. If the sum is even, take a convergent subsequence of witnessed four-tuples with fixed labels. The lower bound (1) persists by uniform convergence, so the limit is a genuine square with each time in the assigned closed arc.


## 3. Choices at marks and stability

At mark $j$ the two labels are $j-1$ and $j$. Changing from the former to the latter changes the winding calculation by a whole turn only for an incident step whose other label is $j+k$. Indeed only then can the signed step cross the cut between $k$ and $-k$. The endpoints of arc $j+k$ are excluded as neighbors. With no split square either both neighbors use that label or neither does. In the first case the two corrections cancel since the steps run into and out of the mark. This proves independence, even with more than one marked vertex. For three marks each label used only once must therefore occur in the interior of its arc, as reassignment would otherwise leave only two labels.

If a split square does occur, it already gives a witness with **some** choice of labels. Only one incident step changes across the cut, so the two possible winding values differ by one. The bound (1) applies in this case too. No parity of split contacts is asserted in the presence of a split square.

Here is a stronger reading of (2) when split squares are absent. On four distinct times, take the square residuals modulo cyclic shift as in [L64 §2](lifts.md). The zeros of nonzero walk winding form a compact isolated part on the quotient. In fact at a zero every possible assignment yields the same winding, and all assignments sufficiently near it are among these. The time separation in (1) excludes approach to collapse. Choose a relatively compact isolating neighborhood of this part within the open set of tuples where every assignment gives nonzero winding, staying away from physical collapse. For all sufficiently close smooth generic approximations it includes every nonzero-winding square, by the same subsequence argument. The mod-two degree there is $1+\sum_j d_j$ by (2) and homotopy invariance. When the sum is even, **every sufficiently close continuous map**, including a noninjective one, still has a nondegenerate square of nonzero walk winding. Use the same neighborhood and uniform closeness of the residuals on its compact closure.


## 4. A side description

The walk has nonzero winding exactly when some side, read in a suitable direction, has labels $a,a+h$ with $1\le h\le k$, and **both** remaining labels belong to
$$
                        a+k+1,\ldots,a+k+h \pmod n .
$$
Indeed a triangle on the discrete circle starting with that side has winding $+1$ exactly when its last label is in this list, by the step calculation. Split a quadrilateral of winding $+1$ along either diagonal. Each decomposition has one positive winding triangle and one zero winding triangle, since triangle windings have absolute value at most one. The positive triangles from the two decompositions share a side. Its direction is the same in both and it satisfies the displayed test. Conversely if that test holds, the triangle with either third label has positive winding. The triangle on the first label and the two remaining labels has winding zero, since the two remaining points lie on the same open semicircle from the first label and their shorter arc stays there. Thus the quadrilateral winds once. Reverse the walk for negative winding.

For the pentagon in the [exact checker](../ARCINDEX.md) both nonzero split contributions are at the third pivot, one on each leg. The total is even. Among fifteen square orbits, five have nonzero walk winding. Three have winding $+1$ and two have winding $-1$. The argument gives no general exclusion of an odd split sum.
