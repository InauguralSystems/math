# L15 · Ordered recurrence

Status: Proof draft

Depends on: L14

In a strict sweep, the base must pass through each location of a given added corner at another time. The winding of that corner fixes the direction in time.

## Statement and proof

Use [L14](L14-complementary-winding.md) on a continuous path of strict chords indexed by $0<s<1$. The forward gap $u(s)$ tends to 0 at the start and 1 at the finish. Allow backtracking. Fix $X=R$ or $S$, a time $s_0$ and the fixed interior point $O=X(s_0)$.

An argument lift of $\gamma(t)-O$ along the real line has the form $2\pi t+h(t)$ with $h$ continuous and periodic. The argument change $\Delta_O$ along each forward arc equals

$$
2\pi u+h(t+u)-h(t).
$$

It is continuous on the chord cylinder and tends to $0$ and $2\pi$ uniformly in $t$ at the two ends. At $s_0$ it equals $\pi/4+2\pi k_X$.

- If $k_X\le0$, the value crosses $\pi$ at some $s_1>s_0$.
- If $k_X\ge1$, it crosses $\pi$ at some $s_1<s_0$.

At equality the directions to $P(s_1),Q(s_1)$ are opposite, so $O$ lies on the open base. Apply the same argument at $s_1$ with $O=X(s_1)$. The index is constant by L14, so iteration produces a strictly monotone sequence of times. A limit $s_*$ in $(0,1)$ would put $X(s_*)$ on its own closed base by continuity. The positive side length forbids this. Thus the sequence tends to 1 in the first case and 0 in the second.

## Scope and control

The two corners can have different indices. The repeated events are interceptions of earlier or later positions, with no lower bound on side length. A strictly interior point on a base need not be a boundary contact. See the [ordered chain and local graph exclusion, §§2–3](../../experiments/square-peg/traversal/L12_Notes.md).
