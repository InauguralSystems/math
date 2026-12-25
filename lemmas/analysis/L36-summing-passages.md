# L36 · Summing passage costs against radial variation

Status: Proof draft

Depends on: L34, L35

## Statement

Let $z$ be a Jordan arc starting at zero, $r=|z|^2$ with maximum one, and $\phi$ its angular lift in turns on positive times. Use the return bound $C(q)$ and first-hit time $T(q)$ of L34. Suppose
$$
 C(q)=O(q^{-a}),\qquad r^{1-a}\text{ has bounded variation},\qquad 0\le a<1 .
$$
If the arc contains no square, then $\phi(T(q))$ is absolutely integrable in $q$, $r\phi\to0$ at zero and the arc is Liouville regular. Finite cyclic concatenations of these arcs and Liouville regular arcs forming Jordan curves inscribe a square.

## Argument

At a small squared radius $u$, repeatedly subdivide the next one percent into eight pieces. If separated children both have high oscillation, repeated use of L34 propagates it to an outer band. Otherwise enough oscillation is concentrated in a narrow interval to apply L35, up to an additive error controlled by the outer band. The resulting upper bound on the local oscillation has a term proportional to $u^{-a}$ times the count of passages across $[0.65u,0.85u]$. Weighting by $u$ lets us sum this term on geometric scales by bounded variation. The other term is summable since $a<1$.

Now split $\phi(t)$ into the lift at the first hit of $r(t)$ and an error. Against signed $dr$ the first term cancels on completed excursions, and the error is absolutely integrable against $|dr|$. This gives the continuity at zero needed in L34.

## Scope

The variation assumption strengthens with $a$. The proof gives a more general weighted criterion, but supplies no such bound for arbitrary arcs. The finite tool tests only the local comparisons.

[Full argument, A13](../../experiments/square-peg/lab/notes/summation.md) · [Checker and controls](../../experiments/square-peg/lab/RADIAL.md#locating-a-burst)
