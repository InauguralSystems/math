# L199 · A turn bound at comparable distances from a tip

Status: Proof draft

Depends on: L183, L187, L188, L189, L190

## Statement

At an inward tip between two continuous graphs $f<b$ over the same positive ray, suppose $f(x),b(x)=o(x)$ at zero. Assume $f$ is 1-Lipschitz and
$$
  \arctan f'(x)-\arctan f'(y)\le\pi/4
  \qquad\text{for almost every pair }0<y<x<2y
$$
sufficiently near zero. Under exclusion of all-good squares, every sufficiently short contact arc strictly containing the tip has value zero. Reflection and reversal give the test on $-b$.

## Argument

Use the lower equation of L188 and the approximation in L190. A repeated point of the generated path would put the two preimages at comparable distances from the tip. Between them the lower equation at fixed generated height has a strictly increasing horizontal coordinate by the local angle bound after contraction. This gives a simple path. The common tangent also permits a stopping level minimizing $b(r)+r/4$. There the signed action of L189 is strictly positive, contradicting its decrease from collapse.

## Scope

Upward turns across widely separated scales may exceed $45^\circ$. There is no slope restriction on the upper graph. Coincident tangent rays alone do not supply the hypotheses. The result excludes a class of possible limiting points in L183.

[Proof and example, A170](../../experiments/square-peg/lab/notes/localturn.md)
