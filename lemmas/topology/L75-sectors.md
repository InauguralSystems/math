# L75 · Endpoint sectors and cancellation of local square counts

Status: Proof draft

Depends on: L5

## Statement

Suppose the parameter circle of a Jordan traversal $\gamma$ is covered by the interiors of finitely many proper closed intervals. From each endpoint of each interval its entire arc lies in a closed sector of aperture at most $90^\circ$. The two sectors may point in different directions.

Let $\tau$ be the smallest cyclic gap between distinct endpoint parameters, in laps. There is a traversal-ordered square with side at least
$$
 \frac{1}{\sqrt2}\min_{d(s,t)\ge\tau}|\gamma(s)-\gamma(t)|,
$$
where $d$ is circular distance. If the curve lies inside a closed rectangle and passes through three corners, one can find a square with a vertex on each of the three closed arcs between them.

## Argument

Extend a polygonal arc satisfying the endpoint conditions along its exterior chord rays. No strictly exterior point can have two perpendicular neighbor vectors. Closing at a large rectangle and comparing the large squares with the straight closure gives even local degree for the arc when endpoint squares are absent. Use simultaneous polygonal approximations respecting all endpoint sectors. If every square were confined to a span shorter than $\tau$, the degrees for the components of the intersections of cover intervals would count each square an odd number of times. Their even sum contradicts global odd parity.

## Scope

A variant only compares angles at distances within a factor $\sqrt2$ and separately checks projection bounds. Existence of these covers for arbitrary Jordan curves is not established.

[Full argument, A52](../../experiments/square-peg/lab/notes/sectors.md) · [Exact sector and separation tests](../../experiments/square-peg/lab/SECTORS.md)
