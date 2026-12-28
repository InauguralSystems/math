# L213 · A barrier formed by missing fourth corners on each side

Status: Proof draft

Depends on: L1, L83, L131, L209, L211, L212, L329

## Statement

For any hypothetical square-free Jordan curve, the missing fourth corners of squares with three vertices on the curve form connected barriers on both sides. In arbitrarily thin collars on either side there is a compact continuum reaching from the trace to positive distance, every point off the trace being an actual missing corner from one connected family of triples on that side. With a smooth regular patch there is also a test by equal-area curves crossing it twice, under the hypotheses of A184 §1.

## Argument

**Barrier.** [L83](../topology/L83-orders.md) gives odd interior degree for a fixed traversal order. The [L131](../topology/L131-outside.md) comparison gives the opposite signed degree outside. [L329](../topology/L329-triplegate.md) continues the triples and takes limits of the missing corners at small gaps. No graph patch enters this proof.

**Two crossings and the original barrier argument.** Two smooth equal-area curves intersecting twice are a simultaneous area-preserving image of two translated circles. Move just one factor of the unrotated product by a conjugated translation. The small crescent area controls the interleaving distance and also the lift difference at both crossings. An avoiding test curve would force all intersections to have vanishing phase, contrary to L209. Planar separation converts the test to a continuum on each side. With a graph patch one can control the lifts on the short balancing arc by integrating against the horizontal coordinate.

## Scope

With just one possible failure of local regularity, each sufficiently small crosscut between the arms is hit by the family on its side. Connectedness supplies no continuous choice of the other three vertices. The two-crossing test retains its smoothness and area hypotheses.

[Barrier from contact degrees, A300](../../experiments/square-peg/lab/notes/triplegate.md) · [Two crossings and graph extension, A184](../../experiments/square-peg/lab/notes/completiongate.md) · [Exact segment checker](../../experiments/square-peg/lab/COMPLETIONGATE.md)
