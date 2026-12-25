# L77 · Right triangles with prescribed suffix winding

Status: Proof draft

Depends on: L5, L76

## Statement

Let $p$ be a positively oriented Jordan traversal with no counterclockwise square in traversal order. For every prescribed forward gap $0<h<1$ there must be right-triangle contacts
$$
 a=p(s),\quad d=p(s+h),\quad b=a-i(d-a)=p(t),\qquad s<t<s+h .
$$
Close the subarc from $b$ to $d$ by its chord and take its winding about $c=d-i(d-a)$. There are a fixed odd and a fixed even winding value, each occurring with odd local degree at every gap. Each value occurs on a connected family spanning all gaps.

## Argument

Count the contacts together with intersections of the subarc from $b$ to $d$ with a ray from $c$. The resulting degree is the sum of the contact degrees weighted by the winding numbers. For smooth approximations, varying the gap from zero counts precisely the cyclic square labelings with short forward span. Under the hypothesis all squares on close approximations are confined to very short intervals. At a fixed small gap exactly one labeling per orbit contributes, giving odd degree by parity. The unweighted sum of contact degrees vanishes, forcing both classes. Compact separation gives connected families.

## Scope

A winding-one loop of chords missing the odd class suffices for a square. The draft gives a partition criterion using this observation, with local conditions only at the joins. Exclusion of such families on every Jordan traversal remains open.

[Full argument, A54](../../experiments/square-peg/lab/notes/suffix.md) · [Exact contacts and parity checks](../../experiments/square-peg/lab/SUFFIX.md)
