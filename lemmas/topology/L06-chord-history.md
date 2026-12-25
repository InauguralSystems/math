# L6 · Chord history and local orientation

Status: Proof draft

Depends on: L1

An extra-turn count survives continuous motion of a marked square. It supplies no length scale.

## Hypotheses and proof sketch

On a counterclockwise Jordan traversal take a geometrically counterclockwise square in traversal order $a<b<c<d<a+1$. Move the chord $AC$ to $BD$ by moving $A$ to $B$, then $C$ to $D$. The endpoints never coincide. By [L1](../geometry/L01-square-completion.md) the net angle is $\pi/2+2\pi k$. Its integer $k$ is locally constant on labeled, noncollapsed ordered families by continuity of the lifted angle.

Lift the argument of $\gamma(t)-\gamma(s)$ to $\alpha(s,t)$ on $s<t<s+1$. Chord direction has degree one by deformation from a circle through embeddings. Reversal twice adds $2\pi$, so $\alpha(t,s+1)=\alpha(s,t)+\pi$. Shifting labels replaces $\alpha(b,d)-\alpha(a,c)$ by $\pi$ minus itself. Thus $k$ changes sign, while $|k|$ and parity survive.

Separately, for an isolated labeled root use the signed local degree of $\Phi$ in four time coordinates. A cyclic shift changes the complex residual by $(u,v)\mapsto(-u,iu-iv)$, preserving real orientation. The four-cycle reverses input orientation, reversing the degree.

## Control and sources

The [fixed twisted curve](../../experiments/square-peg/history/fixed.md) exhibits all combinations of the two history parities, two signs and two strict disk readings arbitrarily close to a tip on the boundary. Clearance there is zero. See the [history calculation](../../experiments/square-peg/history/history.md) and [shrinking-square check](../../experiments/square-peg/history/shrink.py). Cyclic invariance of the history parity was derived for ordered squares only.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
