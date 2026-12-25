# L8 · Separating families of actual squares

Status: Proof draft

Depends on: none

A family that blocks every crossing of the directed-side cylinder must visit every boundary point and every side direction.

## Hypotheses and proof sketch

On a counterclockwise Jordan traversal represent a geometrically counterclockwise square by its first directed side $(t,t+u)$, with $0<u<1$ in laps. Suppose a compact connected set of such exact solutions separates the cylinder ends.

The first-coordinate map has no continuous real lift on this set. A lift would extend to a neighborhood, but arbitrarily small polygonal neighborhoods contain an essential closed walk by separation. The side-direction map also has no lift because it has degree one on the cylinder by deformation from a circle. Each map must therefore be onto. Every other vertex time differs from the first by a continuous forward gap, hence is onto too.

For any triple in traversal order, use lifted chord arguments to form the three signed angles summing to $\pi$. Each vertex can visit a support line, where its outgoing chords lie in a half-plane. The corresponding lifted angle is then strictly between $-\pi$ and $\pi$ by noncollinearity. It stays there by connectedness. All three sines have the same sign, forcing the angles positive. Thus traversal and geometric order agree. See the [full lifted-angle argument](../../experiments/square-peg/spiral/annulus.md).

## Control and scope

The unit circle gives the separating family $u=1/4$. A noncircular ellipse has an isolated geometric square and no such separating family. [The diagonal argument, §8](../../experiments/square-peg/diagonals/conformal-barrier.md) gives uniqueness and quarter-turn invariance **if** a compact solution component invariant under a half turn exists. Separation alone has not established that invariance.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
