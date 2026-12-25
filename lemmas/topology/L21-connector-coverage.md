# L21 · Generalized connector coverage

Status: Proof draft

Depends on: none

Joining the two boundary points by a continuously varying path gives a sweep test even when the path bends or leaves the domain.

## Statement

For a counterclockwise Jordan parametrization $\gamma$ with interior $\Omega$ write $P=\gamma(t)$, $Q=\gamma(t+u)$. Let $A$ be a connected set of chords with $0<u<1$, $\inf_A u=0$ and $\sup_A u=1$. Assign each chord $a$ a path $B_a:[0,1]\to\mathbb C$ from $P$ to $Q$, continuously in the uniform metric. Require $\operatorname{diam} B_a\to0$ uniformly as the gap tends to either end within $A$.

Then $\bigcup_{a\in A}B_a([0,1])$ contains all of $\Omega$. In particular any fixed continuous $K:[0,1]\to\mathbb C$ from 0 to 1 gives such connectors by $B_a=P+(Q-P)K$. There is no assumption on the other two corners.

## Proof

If a fixed $z\in\Omega$ is missed, close the forward boundary arc by the reverse of $B_a$. Its winding about $z$ is an integer varying continuously on $A$, hence constant. Near gap zero the loop lies in a disk about $P$ of radius less than $\operatorname{dist}(z,\Gamma)$ by uniform continuity of $\gamma$ and the shrinking condition. Its winding is zero. Near gap one the complementary boundary arc followed by $B_a$ gives a small loop of winding zero by the same estimate. The two windings sum to one because the connectors cancel. The first winding is therefore one near that end, a contradiction.

For fixed $K$ the diameter is $|Q-P|\operatorname{diam}K$, which shrinks at both ends. The same proof works if $z$ varies continuously in a compact subset of $\Omega$. In that case at least one path meets its corresponding observer.

## Consequence and control

The straight connector gives the sweep argument in [L12](L12-eligible-chord-sweep.md). If a single choice of connectors on **all** strict chords misses a common interior point, no strict end-to-end path exists. With the square-free implication in L12 this suffices for square existence. Finding such a choice for every curve remains a separate question.

For the [capped spiral, §§1–2](../../experiments/square-peg/traversal/L12_joint.md) straight bases cover the interior, yet the bent connector through $P+i(Q-P)/2$ misses a certified observer. Conversely, if shrinking at gap one is omitted, taking the forward boundary arc itself as connector misses every interior point even on the whole open cylinder.
