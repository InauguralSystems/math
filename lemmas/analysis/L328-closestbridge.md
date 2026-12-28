# L328 · One new vertex on a closest bridge

Status: Proof draft

Depends on: L69, L70, L72, L73, L209, L212, L327

## Statement

Suppose a square-free Jordan loop is locally rectifiable except at one tip. On a fixed small arc about the tip, trim both arms a little, take any closest pair on the two remaining compact arms and trim further to that pair. Join the pair by a straight bridge. The two initial cuts may approach the tip independently.

For all sufficiently deep cuts the replacement loop is simple and rectifiable. **Every square on it has exactly one vertex in the open bridge.** Its other three vertices are on the retained arms. There must be such squares whose alternating primitive sums stay bounded away from zero, even in distance from the period lattice of the replacement loop.

## Argument

Two vertices in the open bridge would have to be adjacent or opposite. In the opposite case the other vertices are closer than the bridge length to both ends. In the adjacent case the other vertices must lie on opposite arms at less than the minimum distance. Both cases are impossible. L212 gives the local lower bound via L327. L209 gives a phase modulo the replacement area.

## Scope

[L217](L217-tipcircle.md) tests crosscuts against triples from the whole trace. Here all three old points must survive the cut. A closest bridge may meet discarded pieces. No argument guarantees a successful cut for an arbitrary pair of arms.

The controls in A299 give a square-free two-armed arc with an L70 approach and a specially designed return. One admissible sequence is square-free. Another has shrinking squares using both arms with arbitrarily large real alternating sums. The arc can be closed with exactly one square elsewhere.

[Bridge proof and controls, A299](../../experiments/square-peg/lab/notes/closestbridge.md)

[L335](L335-returnturns.md) computes the lifted turns on the shrinking-square control.
