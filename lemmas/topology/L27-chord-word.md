# L27 · A free-group restriction on spanning chord families

Status: Proof draft

Depends on: L14, L16, L22

The order of turns about two punctures can obstruct a spanning family of chords even when all four winding numbers vanish.

## Statement

Use a counterclockwise Jordan traversal. A directed boundary chord $PQ$ is weak if its two left square completions $R,S$ belong to the closed Jordan domain. For a connected family of such chords suppose the forward time gaps have infimum zero and supremum one.

Normalize $P,Q$ to $0,1$ by an orientation-preserving similarity, so $R,S$ go to $i,1+i$. Join $R$ to $S$ by a path whose open part lies in the domain interior, then return along the straight segment. The normalized loop based at $i$ has a constant class $w$ in the plane punctured at $0,1$. For positive meridians $a,b$ reached by straight approaches to the respective punctures,
$$
 w\in\langle a\rangle\cup\langle b\rangle.
$$
If both puncture winding numbers vanish then $w$ is trivial.

## Proof sketch and control

In a closed disk chart, interpolate interior paths to obtain independence of choice and a continuous choice in the chord parameters. Normalized loops avoid both punctures, so the word is locally constant. Choose three distinct support points. If both endpoints always missed all three, the count on the open forward boundary arc would be constant. Small gaps allow at most one and gaps near a full lap require at least two. Thus some endpoint reaches a support line. The whole loop then lies in a half-plane based at the corresponding puncture. Pushing slightly inside, with a short return to the basepoint, leaves at most the meridian of the other puncture.

The [commutator control](../../experiments/square-peg/lab/WORD.md) has zero exponent sums and a nontrivial word. The full argument compares this obstruction to L14, L16 and L22. Computing a word alone cannot prove that the chosen connecting path lies inside the domain.

[Full argument and scope, A4](../../experiments/square-peg/lab/notes/free-group.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
