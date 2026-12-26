# L31 · Tangent restrictions on separating square families

Status: Proof draft

Depends on: L1, L8

If relabeling a separating component by half a turn produces a different component, certain tangent products must cancel.

## Statement

Let $\gamma$ be a counterclockwise Jordan parametrization, either regular $C^1$ or polygonal and piecewise affine with nonzero edge speeds. Let $E$ be a compact component of positive counterclockwise labeled squares separating the ends of the directed-side cylinder. Let $R$ advance the labels by one corner. Fix $k=1$ for sides or $k=2$ for diagonals.

Suppose a band $0<a\le(t-s)\bmod 1\le b<1$, with $a<b$, contains every pair of corner times $(t_j,t_{j+k})$ from $E$. Assume there is a single angle $\theta$ such that everywhere in this band where both derivatives exist,
$$
 \operatorname{Re}(e^{-i\theta}\overline{\gamma'(s)}\gamma'(t))>0 .
$$
Then $R^2 E=E$.

## Argument and limitation

Without this invariance the four translates are disjoint. L1 makes each pair projection injective. L8 and the continuous time gaps give separation for each projection. On an essential rectifiable cycle the four corners wind once together. Writing them as $M+i^j v$, equal self-integrals $\oint\overline A_j\,dA_j$ give $\oint\overline M\,dv=0$. Hence the cross-integrals for label difference $k$ agree. Green's theorem forces the integral of the tangent product between two projected cycles to vanish, contradicting the strict sign.

Polygonal components contain such a cycle by their finite polyhedral structure and separation. In the regular $C^1$ case the local solution lies on coordinate arcs unless the derivative of the square equations has rank two somewhere. At that exceptional square successive unoriented tangent lines differ by 45 degrees, yielding opposite product directions for either choice of $k$. These too contradict the sign. The full argument gives details and a separate area test for bi-Lipschitz curves.

The sign condition is additional. Separation alone remains open as a route to half-turn invariance.

[Full argument and scope, A8](../../experiments/square-peg/lab/notes/tangent.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
