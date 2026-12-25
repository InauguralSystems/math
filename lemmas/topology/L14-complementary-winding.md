# L14 · Complementary winding

Status: Proof draft

Depends on: L1

The two ways around a Jordan curve give complementary integer readings at each interior observer off the base.

## Statement and proof

Use a counterclockwise Jordan parametrization $\gamma$ with interior $\Omega$. Write $P=\gamma(t)$ and $Q=\gamma(t+u)$ where $0<u<1$ is the forward gap in laps. This $u$ is called $g$ in the traversal notes. Close the forward boundary arc by the straight segment $Q\to P$ to get $C$. Close the remaining forward arc by $P\to Q$ to get $C'$.

For $X\in\Omega\setminus[P,Q]$ the two loops avoid $X$. The changes of argument on their straight segments cancel. The changes on the two boundary arcs sum to $2\pi$, so

$$
\operatorname{wind}(C',X)=1-\operatorname{wind}(C,X).
$$

For the [L1](../geometry/L01-square-completion.md) completion put $d=Q-P$, $R=P+id$, $S=Q+id$. A strict chord has $R,S\in\Omega$. Both corners have distance $|d|$ from the base. In coordinates sending $P,Q$ to $0,1$, the corners are $i,1+i$. The return segment $1\to0$ turns through $-\pi/4$ about either one. For $X=R,S$ and the real change of argument $\Delta_X$ on the forward boundary arc,

$$
k_X=\operatorname{wind}(C,X)=\frac{\Delta_X-\pi/4}{2\pi}.
$$

The loops and corners vary continuously on strict chords. Winding is locally constant there, so each $k_X$ is constant on every connected strict family.

## Scope and control

The loops may cross themselves. The integers need not be reduced modulo two. The [capped spiral, §§2–5](../../experiments/square-peg/traversal/L12_Notes.md) realizes the same pair $(0,0)$ over all gaps by using separate families. Equal readings alone cannot join those families. [L16](L16-contact-winding.md) specifies the interior convention at a contact.
