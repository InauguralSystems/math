# Square peg definitions

A **Jordan curve** $\Gamma$ is the image of a continuous injective map $\gamma:\mathbb R/\mathbb Z\to\mathbb R^2$. Use a counterclockwise traversal unless a note says otherwise. Its bounded complementary region is $\Omega$.

## Standard terminology

| Term in the notes | Standard term | Meaning in context |
|---|---|---|
| Observer | Interior point | $O\in\Omega$ when the hypothesis places $O$ inside the curve. |
| Observer | Base point | The point $O$ relative to which a direction, winding number or distance is measured. If the hypothesis only requires $O\notin\Gamma$, it may also lie outside. |
| Clock (one value) | Parameter | In $P=\gamma(t)$ the parameter is $t\in\mathbb R/\mathbb Z$. A pair of endpoint parameters $(s,t)$ specifies the chord from $\gamma(s)$ to $\gamma(t)$. |
| Clock (the whole map) | Parametrization | The map $\gamma$ assigns a boundary point to each parameter. Changing the parametrization can change the parameter gap between two fixed points. |
| Conformal clock | Conformal boundary parametrization | For an interior base point $O$, choose a Riemann map $f:\mathbb D\to\Omega$ with $f(0)=O$. Its boundary extension gives $\gamma(t)=f(e^{2\pi i t})$. |
| Exterior conformal clock | Exterior conformal boundary parametrization | Use the same boundary formula with a conformal map from the exterior of the unit disk onto the exterior of $\Gamma$ fixing $\infty$. |

For a fixed base point the conformal parametrization is unique up to a shift of the parameter. The gap from $s$ to $t$ in the forward direction is $(t-s)\bmod 1$ in turns. This differs in general from both the shorter circular distance and the arclength along $\Gamma$.

## What counts as a square

Set $J(x,y)=(-y,x)$. Given a directed side from $A$ to $B$, complete to the left by setting $D=A+J(B-A)$ and $C=B+J(B-A)$. The square is nondegenerate if $A\ne B$. The four vertices must lie on $\Gamma$. The sides can leave $\Omega$.

A residual used in the experiments is

$$
\Phi(A,B,C,D)=(A+C-B-D,\ J(B-A)-(D-A)).
$$

Its zeros include total collapse. Require a separate noncollapse condition. A square in **geometric order** is labeled counterclockwise. A square in **traversal order** has that order also on the curve. Count each square once under the four cyclic choices of starting vertex. A restriction to ordered squares must be stated explicitly.

## Three measurements in a traversal clock

For boundary times $t_i$ let $d_{ij}=\min_{m\in\mathbb Z}\lvert t_i-t_j-m\rvert$ in units of one complete lap.

| Symbol here | Measurement | Historical usage |
|---|---|---|
| $g$ | Minimum of all six $d_{ij}$ | Called $H$ in the early limit discussion. |
| $h$ | $\min(d_{13},d_{24})$ | Smaller diagonal gap in the conformal arguments. |
| $H$ | $\max(d_{13},d_{24})$ | Larger diagonal gap in the tracking and clock data. |

Then $g\le h\le H$. A subscript “max” means supremum over eligible nondegenerate squares, with zero for the empty set. [L3](../lemmas/analysis/L03-time-separation.md) transfers positivity along a subsequence for uniform convergence to an injective traversal. Numerical bounds on these statistics need separate proofs. Compare [the perimeter counterexample](../experiments/square-peg/clocks/other/perimeter.md).

In [L191 and the conformal clock study](../experiments/square-peg/conformal/README.md), $m=g$ in the fixed source clock and $H$ locally denotes a hyperbolic quantity. It is the minimum over pairs of $\sinh(d_{\mathbb D}(z_i,z_j)/2)$ for the curvature $-1$ disk distance. On $|z|=r$ it equals $2r\sin(\pi m)/(1-r^2)$. This $H$ can diverge even when all four marks approach one point.

## The observer and its measurements

- An observer $O$ has clearance $d_O=\operatorname{dist}(O,\Gamma)$. It has inside bit $b=1$ on $\Omega$ and $b=0$ outside the closure. Boundary observers need separate treatment.
- A **circumdisk** covers $O$ when $O$ lies inside the disk through the square's four corners. A **filled square** covers it when $O$ lies in the square's interior. A contact on the corresponding boundary is handled separately. One region contains the other, but the two counts can differ modulo two.
- A directed chord $PQ$ is **eligible** if $P\ne Q$ lie on $\Gamma$ and $P+J(Q-P)$ and $Q+J(Q-P)$ both lie strictly in $\Omega$. The chord may cross the exterior. A missed observer is an interior point on no eligible chord.
- $\oplus$ denotes addition modulo two. An odd finite count guarantees a witness. A zero bit can mean zero or a positive even number. For a continuous family, a degree requires an isolating region and boundary control. Counting infinitely many points modulo two is undefined.

## Chord families and connectors

In L12 and L14–L23 write $P=\gamma(t)$, $Q=\gamma(t+u)$, $0<u<1$. Their **forward gap** $u$ is measured in laps, so it retains direction. The traversal archive often calls it $g$, distinct from the four-time minimum above. The added corners are $R=P+J(Q-P)$ and $S=Q+J(Q-P)$, in geometric order $P,Q,S,R$. In the arrowhead notes these are $D,A,C,B$ respectively.

- A **strict** chord is eligible. A **weak** chord permits $R,S$ anywhere in $\overline\Omega$. The closed cylinder used in L19 also includes the two copies of collapse at $u=0,1$.
- A **strict sweep** is one continuous path of strict chords with gap tending to 0 and 1 at opposite ends. A **weak crossing** in L19 is a connected set touching both end circles. Coverage of all gaps by a union of components is weaker still.
- A **connector** joins $P$ to $Q$. For a fixed normalized path $K$ from 0 to 1 use $P+(Q-P)K$ in complex coordinates. L21 also allows continuously varying paths shrinking at both ends. Always state which class is tested and whether the observer must be missed by every chord or just one family.

See the [lemma index](../lemmas/README.md) for the separate definitions of the two triple-contact degrees.
