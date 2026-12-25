# L49 · Integrating changes of height on parallel lines

Status: Proof draft

Depends on: none

## Statement

On a Jordan arc $c=(X,Y)$ let $V(s)$ denote the total variation of $Y$ restricted to the ordered set of times with $X=s$. Use zero for fewer than two visits. If $V$ is Lebesgue integrable then $c$ is Liouville regular. For some Liouville primitive $f$ of $y\,dx$, each return $X(u)=X(v)$ satisfies
$$
 |f(v)-f(u)|\le\int_{X([u,v])}V(s)\,ds \qquad(u<v).
$$
In particular monotone vertical order on almost every line suffices, regardless of visit count. Finite cyclic concatenations with independently chosen frames and other Liouville regular pieces inscribe rectangles of every similarity class.

## Argument

Choose one level in each small horizontal cell with variation at most slightly above its cell average. Construct polygonal walks crossing these levels at actual visits in the original order. Erasing closed subwalks preserves a subsequence of the visits. Stretch a small neighborhood of each chosen level over almost the whole cell. These horizontal homeomorphisms tend uniformly to the identity. On any subarc pair consecutive crossings at each level to control the signed integral. The area estimates give uniformly equicontinuous primitives. Pass to a subsequence, smooth and apply the results of Asano and Ike.

## Scope

The example in A26 has finite integrated variation of visits and divergent sums of hull areas even on intervals meeting one common line. The criterion still takes absolute changes in height and can lose cancellations.

[Full argument, A26](../../experiments/square-peg/lab/notes/slices.md) · [Exact polygon test](../../experiments/square-peg/lab/SLICES.md)
