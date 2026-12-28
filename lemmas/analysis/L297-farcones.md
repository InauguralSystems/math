# L297 · A rotating direction and the two far corners

Status: Proof draft

Depends on: L174, L175, L176, L177, L178, L294

## Statement

Let $\Omega$ be the interior of a Jordan curve $\Gamma$. Take a continuous loop $z\mapsto(O_z,d_z)$ of interior points and unit directions such that $d_z$ has nonzero winding. Set $r_z=\operatorname{dist}(O_z,\Gamma)$ and $r=\min_z r_z>0$. For each $z$ take the open cone with vertex $O_z$, axis $d_z$ and half-angle $\pi/8$, restricted to distances greater than $(1+\sqrt2)r_z$ from $O_z$. If the points of $\Omega$ in this cone have transverse span at most $(1+1/\sqrt2)r_z$ for every $z$, there is a positive cyclic all-good square of side at least $\sqrt2 r$. The same test works on the boundary alone.

## Argument

Move the observer incidence angle from $\pi$ to $5\pi/4$. Prescribe the bisector of the two far corners by appending the loop coordinate. The degree is multiplied up to sign by the nonzero winding and survives moving the observer. Perturbing both signed distances inwards allows the open-domain test. The two far corners have angle strictly less than $\pi/4$ and exceed the stated transverse separation.

## Scope

A disk with seven thin arms satisfies the test even when L294 is inconclusive. A general construction of a suitable loop is missing.

[Proof, A268](../../experiments/square-peg/lab/notes/farcones.md)
