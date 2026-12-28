# L271 · Half-area equality at a controlled point or a tangent point

Status: Proof draft

Depends on: L51, L209, L234, L236, L247, L251, L255, L260

## Statement

Let $\Gamma$ be a null Jordan curve of enclosed area $\pi$ with Asano–Ike quarter-turn action $\pi/2$. A point $P$ is a vertex of a positive square if either of the following holds.

* Write $P=\gamma(t_0)$ in a positive parametrization of $\Gamma$ and lift $t_0$ to the real line. For some smooth regular positive area-$\pi$ approximations converging uniformly to $\gamma$ as parametrizations, the oscillations of their real symmetric primitives on one fixed parameter interval about $t_0$ have limsup below $\pi/4$. This includes every point of the controlled open set of L260.
* The two arms at $P$ have opposite limiting unit secants based at $P$.

## Argument

If no square uses $P$, a small positive Hamiltonian equal to one at all matches of the selected level increases that level at unit speed. Under the primitive bound a model disk bump dominates such a Hamiltonian. The product comparison of L255 forbids the increase at equality.

At a tangent point stretch a tiny straight segment to radius $r$ by an area-preserving motion of cost $o(r^2)$ in a thin strip. An output perturbation of time $\kappa r^2$ still forces every selected match away from the central part of the segment. Its comparison against the unrotated product reduces to a normal shear with one positive maximum, again contradicting L255.

## Scope

The tangent test permits backtracking on each arm. Neither local hypothesis forces the action to equal half the area. If a point of either kind belongs to no positive square, the action is strictly smaller.

[Proof, A242](../../experiments/square-peg/lab/notes/halftangent.md)
