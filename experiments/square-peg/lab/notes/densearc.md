# A square-free arc passing every local test at fixed nonzero error

Status: Proof draft

## 1. What the example separates

There exists a simple arc $\gamma:[0,1]\to\mathbb C$ of upper box dimension
one with **no positive square**, with the following properties in every
nonempty open clock interval $I$. Use the errors $E$, norm $t=\|e\|$
and real primitive combination $B$ of [L269](circleshell.md).

* For some $t_I>0$, every $0<t\le t_I$ occurs as an error $E=e$ on
  four distinct points in $I$. Their mutual distances are comparable to $t$.
* For every $h>0$, the closure of the errors in $I$ with all six
  chord windings absolutely integrable and all six absolute signed
  chord areas greater than $h$ contains the same closed ball about zero.
* Fix **any** $0<\eta\le t_I$. On every sufficiently close simple
  polygonal approximation as a traversal, for every $\eta\le t\le t_I$
  and every $|b|\le c/t$ there is a tuple in $I$ with
  $E=e$ and $|B-b|\le C t^2$. Here $c,C$ are absolute constants.
  Uniform closeness on one compact subinterval of $I$ suffices.

Yet the entire arc admits **square-free simple polygonal approximations**.
In particular, the positive phase requirement at zero on every late
approximation in [L212](localdefect.md) would fail here. Even coverage of
all compact annuli in a punctured ball on all sufficiently close
approximations allows the threshold for closeness to deteriorate as
$\eta\downarrow0$. This example concerns a local test on arcs. Closing
the arc without creating squares is a separate problem.

## 2. The insertion

Start with a straight unit segment. In a straight piece use the following
replacement in coordinates along the traversal, with origin an interior
point of the piece. At centers $100\lambda_n$, where
$\lambda_n=2^{-n}\lambda_0$, $n=0,1,\dots$, put the translated and
dilated compact [L72](interleaved.md) modules in place of the axis
between their endpoints. Choose the turn counts at least as large as
required by L269. Either reflect the whole arrangement across the axis
or leave it as given. Use the old clock interval of each deleted
segment for the corresponding module. These replacements form one
simple arc accumulating at the origin, called its tip.

As in L72 §6, this arrangement together with the exterior straight rays
is square-free. For a square using two modules with largest scale
$\lambda$ the horizontal span would be at least $46\lambda$ while the
vertical span is at most $4\lambda$. For just one module L72 applies.
The same holds if all modules past any given index are omitted.

We can put this arrangement into an arbitrarily small neighborhood of
any interior smooth regular point of a square-free simple arc. First
flatten in tangent coordinates on a short interval by smoothly cutting
the graph height down to zero in a middle interval. The new graph has
slope less than $1/10$ on a fixed neighborhood for sufficiently small
edits, by the vanishing derivative at the point and a rescaled cutoff.
A positive limiting square is impossible by uniform convergence.
A new collapsing square would eventually lie in the graph neighborhood
and violate equality of horizontal and vertical spans. Use injectivity
and compactness to exclude unrelated strands. Next insert the modules
with $\lambda_0$ sufficiently small at fixed flattening. Again any new
squares along a sequence of scales decreasing to zero would collapse
there, hence eventually use only the arrangement and its straight rays.
This is the local compactness argument of [L208](spiralgraft.md).

Both edits fit inside a rectangular box of diameter $R$ as small as
desired. Choose the box so that both old and new portions are simple
crosscuts with the same ends, meeting the boundary only at the ends.
Use the graph abscissa as clock before inserting the modules, pulled
back to the original clock. We can take the box large compared with
$100\lambda_0$ and keep all inserted arcs in a fixed bounded region.

## 3. Countably many insertions

Enumerate triples $(I_j,b_j,\epsilon_j)$ of rational open subintervals
of $(0,1)$, rational targets and positive rational tolerances. At step
$j\ge1$ put an arrangement into $I_j$ as in §2, avoiding all earlier
tips and a finite set of protected clocks described below. At each
finite step the smooth regular points are dense. Outside the finitely
many tips there are locally just finitely many smooth pieces. At
each old tip a whole tail of its modules is still unchanged.

Here are the smallness choices.

1. Take $R_j<2^{-j}$ and $R_j<R_{j-1}/2$ when applicable. After
   each step require the total future uniform displacement small enough
   to retain separation of clocks at distance at least $1/j$ and absence
   of squares of side at least $1/j$. Both properties are open by
   compactness of the parameter products at that step.
2. In every new module keep the compact forward interval and positive
   traversal tolerance of L269. For each such interval require
   displacement at a later step $k$ there to be less than $2^{-k-2}$
   times its tolerance. This is possible even with infinitely many
   modules per arrangement. First choose a closed window for the edit
   avoiding all previous tips. It meets only finitely many earlier
   module intervals.
3. Keep future sums of $2R_k^2$ after step $j$ below $\epsilon_j/2$.
   This controls the change of signed area at protected clocks.

All tail requirements can be imposed by assigning to step $k$ at most
$2^{-k-2}$ of each applicable earlier budget. They only require smaller
edits. The uniform limit is a square-free embedding by item 1.

For a fixed insertion, the error shells of L269 cover
$0<t\le 2c\lambda_0$. On $t\ge\eta>0$ only finitely many shells are
needed. The final arc is within half each original tolerance on the
respective intervals. Thus every sufficiently close polygon satisfies
the third assertion of §1 there, since $c/t\le 1/\lambda_n$ and
$\lambda_n\le t/c$ for the appropriate shell. By taking limits on
one such interval we also get the first assertion on the arc, using
the distance bounds of L269 and the module diameter. We may use the
polygonal sequence in §6. Every $I$ contains an insertion window with
closure in $I$.

## 4. Size of the trace

At resolution $\delta>0$ the edits with $R_j<\delta$ have total
displacement less than $2\delta$. Up to that tail we may cover the
original segment and the new material at each step, even counting
pieces later deleted. The graph and straight parts added at step $j$
cost $O(1+R_j/\delta)$ balls by the graph bound. All modules of that
step with $\lambda_n<\delta$ lie within $102\delta$ of the tip.

A module of scale $\lambda\ge\delta$ costs at most
$$
 C\,\frac{\lambda}{\delta}
       \big(1+\log\log(e^2+\lambda/\delta)\big)
$$
balls, independently of its turn count. Indeed on either spiral the
part with radial excess above $\delta$ has angular length at most
$C(1+\log\log(e^2+\lambda/\delta))$ by the formula
$\lambda\exp(-100e^s)$ and its shifted version. Its length is bounded
by twice the scale times that angular length plus the radial variation.
The remaining turns are in a $\delta$ tube of one circle. The connector
costs $O(1+\lambda/\delta)$ balls. Summing the geometric scales within
each edit and then over the edits gives
$O(\delta^{-1}(1+\log\log(e^2+1/\delta)))$ balls of radius $O(\delta)$.
A nonconstant connected set has upper box dimension at least one.
In particular the trace is null.

## 5. Protected clocks and winding

Write $n_{s,t}$ for the winding of the subarc from $s$ to $t$ closed
by the straight return, reversing the orientation if needed. At clocks
with absolutely integrable prefix winding set
$$
 F(t)=\int_{\mathbb C} n_{0,t}\,dA+\tfrac12\det(\gamma(0),\gamma(t)).
$$
For two such clocks $s,t$ the chord winding is absolutely integrable
and its signed integral is
$F(t)-F(s)-\det(\gamma(s),\gamma(t))/2$. This is the triangle
identity for oriented returns. On any smooth piece with a defined
starting value, increments of $F$ are ordinary primitive increments.

At every finite stage all prefix windings are integrable. To see this,
a complete replacement changes a prefix passing through the whole box
in §2 by the difference of the two crosscuts. Close them by the same
boundary path. Their windings are signed indicators of Jordan domains
inside the box, giving a difference of $L^1$ norm at most $2R^2$.
On the inserted portion itself any prefix through the tip and up to
the start of a module consists of straight or smooth graph portions
and possibly a whole infinite tail. The tail between its axis ends
also has a simple common return with the straight segment, for
example by enclosing just that tail in a rectangle cutting the axis
in the adjoining gaps. A prefix ending inside one module adds a
finite piecewise smooth path. Triangle corrections have finite area.
This proves the assertion by induction, including the tip itself.

Now at step $j$ protect one clock in the inserted portion with
$|F(t)-b_j|<\epsilon_j/2$. The following choice avoids any dependence
on future edits. Fix the flattening first and consider $F$ at the
start of the largest module. As $\lambda_0\to0$ it approaches the
value at the tip, for either orientation, by the common return bound
on the whole smaller tail and the shrinking straight segments. If the
target equals the tip value use the tip itself. Otherwise take
$\lambda_0$ small and reflect if needed so the centered integral along
the forward spiral goes toward the target. Its magnitude at the end
is at least $\lambda_0^2(2\pi N-\pi)/2$ with translation correction
$O(\lambda_0)$. Increase the finite turn count as necessary and use
continuity within this spiral. The square exclusion argument of §2
is uniform in the turn counts. Neither the starting clock nor its
value depends on how many turns are put into this largest module.

All future supports avoid that clock. The prefix windings there are
Cauchy in $L^1$ by the common return estimate and item 3 in §3. Their
limit is the winding of the limiting prefix by uniform convergence
off the null trace and the closing chord. Thus $|F(t)-b_j|<\epsilon_j$
on the limit. Protect also the original endpoints throughout.
The graph of $F$ on the protected clocks is dense in $[0,1]\times
\mathbb R$. Approximate the four clocks of any tuple in $I$ by such
clocks, choosing four target values separated by more than $h$ plus
a bound on the determinant correction and a margin. All six areas
then meet the second test in §1. Continuity of $E$ gives the closure
claim, including zero by a diagonal tuple.

In fact at a residual set of clocks **every nontrivial subarc with that
endpoint has nonintegrable winding**. The function
$t\mapsto\|n_{0,t}\|_1$ is lower semicontinuous by Fatou off the
trace and the limiting return. Each strict integer superlevel is
dense by the protected clocks. At a clock in their intersection,
the infinite norm occurs in every neighborhood of $\gamma(t)$.
Indeed compare with a protected prefix ending arbitrarily near $t$,
so that their difference, except for an integrable triangle correction,
is supported in that neighborhood. For $s\ne t$ the prefix ending at
$s$ has finite norm on some neighborhood of $\gamma(t)$ by the same
comparison near $s$. Subtraction and the triangle identity prove
the assertion.

## 6. The zero error test

At a fixed finite stage cut off the tails of the finitely many
arrangements sufficiently far out, restoring axis segments. The
approximations are simple and uniformly close. If along truncations
tending to the original stage there were new positive squares they
would have to collapse at one of the tips. There, all sufficiently
small truncations use only the original modules, their gaps and
the restored axis, so §2 rules them out.

Each resulting arc has finitely many regular smooth pieces up to
their ends. No join has opposite one-sided traversal tangents.
The spiral tangents have nonzero angular component at the radial
joins, and the other joins are smooth or on the exterior rays.
Fine inscribed polygonal interpolations keeping the joins are
embedded by a common strictly increasing local projection near each
clock and compact separation of disjoint closed clock intervals.
They are square-free for sufficiently fine meshes. Otherwise squares
collapse to a smooth point or a join. On a single smooth side the
nearby secants lie in a narrow double cone, excluding perpendicular
sides. If both sides are used, the common projection bounds the
distances to the join by a constant times the diameter of the square,
since on each side all sufficiently short edges project with a
uniformly positive ratio. Center there and divide by the diameter.
The vertices would limit to a unit-diameter square on two rays with
a common origin. Two distinct supporting lines meeting at the origin
would have to carry two vertices each. Adjacent pairs require parallel
lines and opposite pairs require both rays to extend through the
center to both sides. Collinear rays also fail.

Take one such polygon arbitrarily close to each successive stage.
On these polygons $E=0$ requires a full diagonal and $B=0$ exactly.
Thus every clock is marked by the large-area rule of L212 for every
finite threshold, yet the zero error test fails even on the entire arc.
