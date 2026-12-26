# Which missing corners actually block a passage?

Status: Experimental

Run from this directory with Python 3.10 or later.

~~~sh
python3 collarphase.py examples/collarphase.json --details
python3 collarbarrier.py examples/collarphase.json --details
python3 collarbarrier.py examples/collarphase.json --target 1/4
python3 collarablation.py --check
python3 -m unittest test_collarphase test_collarbarrier test_collarablation
~~~

## Results on the registered controls

**The strong prediction failed.** The [preregistration](notes/collar-prereg.md)
at commit `74ddced` predicted 12 clearances and six barriers under the full
rule. These are the observed counts out of 18 at the primary grid of
$16\times16$ and threshold $A/16$.

| Rule | Clear | Barrier by registered witness | Unresolved | Full clearances lost |
|---|---:|---:|---:|---:|
| Full | 2 | 6 | 10 | — |
| Geometry only | 0 | 18 | 0 | 2 |
| Frozen anchor | 2 | 12 | 4 | 0 |

Both paths were straight, with zero prefix discrepancy. Both clearances
were on base triangles, $(9,6)$ and $(8,7)$. The six late detours met
the registered barrier criterion. The four other base triangles and all
six early detours were unresolved under the full rule. With the anchor
frozen the early detours also met that barrier criterion. Every sensitivity
run gave the same case decisions, at 8, 16 and 32 cells per axis and at
$A/16$ and $A/8$. The [324 rows](collarablation.csv) include the rational
paths, grid counts and witness gaps. Use `--write` instead of `--check`
to regenerate them. The 18 constructed cases recur in each comparison.

**Separate follow-up.** [Explicit continuous families](notes/collar-witnesses.md)
settle the ten unresolved full cases as barriers, leaving the original scores
intact. The grid-independent computation below agrees on all 18. Two points
on the hypotenuse supply the unexpected barriers on base triangles.
On the early detours a different triple gives a large gap at the very same
missing corner. In fact, using both walls gives a barrier even with an
arbitrary anchor at the primary threshold. These controls demonstrate the
importance of keeping all completing triples. They do not establish that
one can generally drop the anchor or that the barriers persist toward a
rough point of a limiting curve.

## Input and passage certificates

Use a simple counterclockwise `polygon`, a closed trace-disjoint
`band` of the form `[[x0,x1],[y0,y1]]`, a primitive value `f0` at the
lower left and a positive threshold `h`. Use integers or rational strings.
Along the polygon integrate $\lambda=(x\,dy-y\,dx)/2$ from vertex zero to
get $f$, with period the enclosed area $A$. For each ordered triple
$Z-Y=i(Y-X)$ consider
$$
 W=X+Z-Y,\qquad g=f(X)+f(Z)-f(Y),\qquad
 H(x,y)=f_0+x_0(y-y_0)/2-y(x-x_0)/2.
$$
Mark $W$ when **some** such triple has $d_A(g-H(W))\ge h$, where
$d_A$ is distance to $A\mathbb Z$. The choice of $f_0$ belongs to the
input. The tools do not certify how the anchor was reached.

`collarphase.py` clips every triple slice to closed cells of the optional
`grid` (default $16\times16$), including contacts in both neighbors.
The two real triangle equations are affine in three edge parameters.
Each feasible slice is a point, a segment or a convex polygon. Since the
phase is affine at fixed $x$, its extrema occur on the boundary, where
only univariate quadratics are needed. The continuous image is an interval
so its maximum distance to $A\mathbb Z$ is exact. A clear route joins
centers of face-adjacent free cells and extends to the two sides.
`path_gap_bound` bounds gaps on the whole route. The maximum absolute
prefix discrepancy is computed separately by integrating
$\lambda-dH=(x-x_0)\,dy$ on each straight step. The registration adds
its own $h/2$ bound. Failure to find a grid route gives `undecided`.

In the [unit square example](examples/collarphase.json), 40 cells meet
the unfiltered set. At $h=3/8$ just 23 remain marked. The returned route
has gap at most $337/900$ and maximum discrepancy $22/375$.

## Exact barrier threshold without a grid

`collarbarrier.py` returns the greatest $h$ allowing a connected
bottom-to-top crossing of marks, including equality. If even the raw
geometry has no crossing, the threshold is null. `critical_path` is a
witness at the **critical** value, which may lie below the requested $h$.
For the example the answer is $33/100$. With `--target` set to
$0\le\tau\le A/2$, the tool instead minimizes the tolerance $e$ giving a
crossing under $|d_A(g-H)-\tau|\le e$. This ignores `h`. The default
uses $\tau=A/2$, for which $h=A/2-e$. Even an exact absence of a barrier
leaves the prefix discrepancy of an avoiding path to be checked separately.

1. **Project to segments.** On each affine slice $g$ is affine and
   $dg=\lambda_W$. Indeed the linear square rotation from the opposite
   pair $X,Z$ to $Y,W$ preserves the sum of the two symmetric primitives.
   Differentiating gives $W^*(dx\wedge dy)=0$, so the affine image has
   rank at most one, even for a two-dimensional slice. At fixed $W$ the
   primitive $g$ is constant on that slice. For two projected points
   $p,q$ of the slice, $g(q)-g(p)=\det(p,q)/2$.
2. **Split the segments** clipped to the band at every intersection and
   overlap endpoint. Each elementary segment has a fixed set of lifts
   over its open part, all extending to its endpoints. Keep all their
   starting residues $c_i=g_i(p)-H(p)$ modulo $A$.
3. **Price a whole edge.** On $[p,q]$ every lift changes relative to $H$
   by the same monotone increment $u$, since $d(g-H)=(x-x_0)\,dy$.
   It ranges between zero and
   $((p_x+q_x)/2-x_0)(q_y-p_y)$. The least tolerance at increment $u$
   is the circular distance from $u$ to the nearest of
   $\pm\tau-c_i$. Its maximum along the segment occurs at an interval
   endpoint or a translated midpoint between consecutive circular
   centers. This handles a constant increment and arbitrarily many
   periods without rounding or solving for irrational breakpoints.
   The realizing triple can switch within an edge.
4. **Minimize the largest edge cost** on a bottom-to-top path by the
   minimax form of Dijkstra's algorithm. Wholly covered edges suffice.
   A partially covered edge has an open gap in its interior since its
   finitely many active lifts give closed marks. Extra lifts just at
   endpoints or isolated points cannot fill the gap. Cut each such
   edge at a missing point. The remaining partial edges cannot connect
   distinct vertices. This finite graph therefore has a crossing exactly
   when the fully covered edges do. A segment lying along a horizontal
   side already has both endpoints on that side.

The enumeration uses cubically many edge triples and potentially
quadratically many pairs of projected segments. Use small polygons first.
