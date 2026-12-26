# L39 · A square test using circles at prescribed radii

Status: Proof draft

Depends on: L38

## Statement

Let $\Gamma$ be a Jordan curve of diameter $D$ and $r_k=2^{-k}D$. For each $p\in\Gamma$ choose a continuous angle of $q-p$ in turns on the punctured curve. Let $A(s)$ be the supremum over centers $p$ of the angular spread on the single circle $|q-p|=s$. If
$$
 \sum_{k\ge1} r_k^2 A(r_k)<\infty,
$$
then $\Gamma$ is Liouville regular and inscribes every rectangle shape, including a square. It suffices to bound the number of visits to each such circle by $O(r_k^{-c})$ uniformly in the center for any $c<2$.

## Argument

For a band $[a,2a]$ about $p$, shift the center to the first visit to distance $a$. Each full turn inside the band crosses the circle of radius $a$ about that new center. The angular change differs by less than half a turn under this shift. Thus angular oscillation on a contiguous visit is at most $A(a)+5/2$. To include all visits, compare both extreme readings to a fixed crossing via the two boundary circles. The resulting annular bound is $5A(a)+2A(2a)+15/2$, sufficient for L38.

Consecutive visits to a circle differ by at most $3/2$ turns, by closing the intervening subarc with a shorter circular arc. This gives the count criterion.

## Scope

The center varies over the entire curve. On the [comb control](../../experiments/square-peg/lab/examples/circles.json), checking vertices alone misses the largest count. The full argument also gives an integral version of the condition. None of these estimates rules out large spread on a general curve.

[Full argument, A16](../../experiments/square-peg/lab/notes/circles.md) · [Exact polygon tool](../../experiments/square-peg/lab/CIRCLES.md)
