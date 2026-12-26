# Preregistration — missing corners and the primitive

This file fixes the comparison before running the cohort. The design uses the
diagonal calculation below. These are constructed controls, not a random
sample of curves. All decisions concern one closed rectangular band. A
polygon is never being tested as a counterexample to the square peg problem.

## Cases and interventions

Use all six ordered pairs $(a,b)=(5,7),(7,5),(6,9),(9,6),(7,8),(8,7)$.
Start the counterclockwise triangle at the origin, traverse $(a,0),(0,b)$
and return to the origin. Make three versions of each.

* **Base** keeps the triangle.
* **Early** replaces the horizontal edge from $13/16$ to $15/16$ by a
  rectangular detour to $y=-ab$ and back.
* **Late** moves that detour to $[17/16,19/16]$.

The enclosed area $A$ is $ab/2$ on base and $5ab/8$ on either detour.
Use $B=[1,2]\times[5/4,7/4]$ throughout. Its lower left anchor is reached
by following the trace to $(1,0)$ and then going vertically. Integrate
$\lambda=(x\,dy-y\,dx)/2$ from the origin to get $f$ on the trace and
$f_0$ at that anchor. The latter is $5/8$ plus $ab/8$ on early only.
Set $H(x,y)=f_0+(y-5/4)/2-y(x-1)/2$.

Enumerate all ordered triples $X,Y,Z$ of trace points with $Z-Y=i(Y-X)$.
For $W=X+Z-Y\in B$ use the following rules.

1. **Full** marks $W$ when some such triple has
   $d_A(f(X)+f(Z)-f(Y)-H(W))\ge h$, with $d_A$ distance to $A\mathbb Z$.
2. **Geometry only** marks all these $W$ regardless of phase.
3. **Frozen anchor** repeats full with $f_0=5/8$ on all versions. Retain
   all detours in the three trace primitives. This deliberately breaks
   the transport to the anchor on early. Base and late should be unchanged.

Use $h=A/16$ primarily and $A/8$ for sensitivity. Use closed uniform
$16\times16$ arrays of rectangular cells primarily and $8\times8$
and $32\times32$ for resolution checks. Run every combination, including
ones whose outcome is analytically constrained. Reuse geometry-only counts
where they are identical.

## Outcomes and predictions

Use rational arithmetic, keep singular slices and treat cell boundary
contacts as hits on both sides. Record marked cell counts, passage
decisions and maximum absolute prefix discrepancy along returned paths.
A **clear** outcome requires a left-to-right route of face-adjacent
certified free cells and a path from their centers extended to the sides,
with $|\int\lambda+H(\mathrm{start})-H(\mathrm{current})|\le h/2$
on every prefix. Use breadth-first search from the left, bottom to top,
trying right, up, down, left. A **barrier** requires a verified connected
set of marks joining bottom to top. Use only the diagonal witness below
for this classification. All other outcomes are **unresolved**. A failed
search never proves a barrier. A conflict between a certificate and a
witness requires an audit before interpreting the experiment.

For $5/4\le t\le7/4$, take $X=(0,t),Y=0,Z=(t,0)$, so $W=(t,t)$.
The unfiltered barrier is automatic. Modulo $A$, the full expression is
$t^2/2-t$ on base and early and $ab/8+t^2/2-t$ on late. With the frozen
anchor early has the late expression. Since $0<t-t^2/2\le1/2$ throughout,
the detour expressions with the extra $ab/8$ force barriers
at both thresholds. A small diagonal gap alone gives no passage.

The primary prediction is six full clearances on base, six on early and
six barriers on late. Count the number of full clearances lost to each
ablation on these same cases, reporting every unresolved case. The strong
prediction passes only with all 18 primary outcomes as stated. Report
sensitivity separately, with no replacement cases or post hoc change
of the primary grid, threshold, witness or pass rule. Any subsequent
analytic resolution or alternative cohort belongs in a separate analysis.
