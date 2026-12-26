# L215 · Two paths of missing corners on a square-free spiral arc

Status: Proof draft

Depends on: L72, L207, L208, L214

## Statement

A square-free open arc can have odd local rectangle count and unbounded signed chord areas near one tip, together with simple paths of missing fourth corners on both sides converging to the same tip. On each path the three old vertices can be chosen continuously, and even the paths of missing points have shrinking subarcs with unbounded absolute signed area.

## Argument

Find a transverse right-isosceles triple on a single logarithmic arm. Scaling and rotating give paths on both sides. Under the L208 insertions on both arms, only one vertex at a time needs correction. Solve for the other two by local inversion. The map from the altered vertex to the fourth point preserves absolute area and transfers the large signed increments.

## Scope

The entire closed curve has a square elsewhere. The example tests a local attempt to combine the L214 obstruction with odd count and large winding. It does not test a fixed nonzero alternating phase on every approximation.

[Proof and estimates, A186](../../experiments/square-peg/lab/notes/spiralgates.md) · [Rational phase checker](../../experiments/square-peg/lab/SPIRALGATES.md)
