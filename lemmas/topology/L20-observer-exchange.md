# L20 · Simultaneous interception during observer exchange

Status: Proof draft

Depends on: L19

When two interior observers exchange places, some chord of any weak crossing contains both observers at a common exchange time.

## Statement and proof

Use the closed cylinder and weak crossing of [L19](L19-exterior-separation.md), with counterclockwise boundary. Let $O_+,O_-:[0,1]\to\Omega$ be continuous paths with $O_+(1)=O_-(0)$ and $O_-(1)=O_+(0)$. At a chord $(t,u)$ let $\Delta_O$ be the real change in argument of $\gamma(t+vu)-O$ over $0\le v\le1$. This is continuous jointly in the chord and the interior point $O$, by local continuous lifting of the direction paths. It equals $0$ and $2\pi$ on the lower and upper circles.

For a chord with no exchange time $s$ giving $\Delta_{O_+(s)}=\Delta_{O_-(s)}=\pi$, put

$$
f(s)=\Delta_{O_+(s)}-\pi,\qquad h(s)=\Delta_{O_-(s)}-\pi.
$$

The nonzero path $(f+h,f-h)$ ends at the reflection of its starting point across the horizontal axis. For a continuous argument $\psi$ along it, $\psi(0)+\psi(1)=2\pi N$ with $N$ integral. Changing the lift changes $N$ by an even number. Its parity is locally constant in the chord, because the whole path stays a positive distance from zero and nearby arguments can be chosen continuously.

On the lower circle the vector is constantly $(-2\pi,0)$, giving odd parity. On the upper circle it is $(2\pi,0)$, giving even parity. Connectedness forces the simultaneous event somewhere on the crossing. Neither end circle qualifies. At that time $s$, the directions to $P$ and $Q$ are opposite from each of $O_+(s)$ and $O_-(s)$, so both interior points lie on the same open segment $PQ$.

## Consequence and control

If the observer separation at every exchange time is at least $D/\sqrt2$ for $D=\operatorname{diam}\Gamma$, this is impossible. The base would be strictly longer than $D/\sqrt2$, and its square would have a diagonal longer than $D$. All vertices lie in $\overline\Omega$, which lies in the convex hull of $\Gamma$ and has diameter $D$.

The event uses one chord and one exchange time, with no prescribed synchronization. The [examples in §5](../../experiments/square-peg/traversal/L12_boundary.md) include a spiral family that passes every exchange test while staying away from one end. Passing the test is insufficient for a crossing.
