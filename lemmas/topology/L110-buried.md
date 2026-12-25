# L110 · Both arms at the support separating two buried vertices

Status: Proof draft

Depends on: L84, L91, L97, L104, L106

## Statement

For the hypothetical square-free traversal of L104 consider an isolated contributing class with two bad vertices in distinct nonsupport arcs. If an acute vertex has nonprincipal increment along its opposite arc, neither arm at the common support admits a monotone linear projection on any initial interval. The length of every prefix to an open-arm endpoint exceeds $1+\sqrt2$ times its chord.

## Argument

Read the clock so the nonprincipal vertex precedes the shared support and the other bad vertex follows. The two nonzero gap counts make every open-arm point available as the good vertex. Closing the opposite arc gives nonzero winding. On one arm this puts the nonprincipal vertex in a strict subarc hull. On the other it forces a chord crossing. The resulting two recurrences give the length and projection inequalities by iteration. A running extremum of a suitable projection rules out a graph on either arm.

## Scope

A nonprincipal right vertex gives a weaker length requirement. A single nonprincipal vertex already forces a subarc of each prescribed duration whose first endpoint is strictly inside the hull of a terminal subarc, using an appropriate clock direction. The results allow rough arms and do not prove the open parity equality.

[Full argument, A87](../../experiments/square-peg/lab/notes/buried.md) · [Exact checker](../../experiments/square-peg/lab/BURIED.md)
