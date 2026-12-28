# L23 · Two-observer reconstruction

Status: Proof draft

Depends on: none

Two simultaneous coordinates recover a directed chord. After identifying the two kinds of collapse, a loop with nonzero phase winding detects a genuine end-to-end path.

## Statement and reconstruction

Fix distinct interior points $z,y$ of a counterclockwise Jordan curve $\gamma$. For $P=\gamma(t)$ and $Q=\gamma(t+u)$ with $0<u<1$, record

$$
w_a=\frac{a-P}{Q-P},\qquad W=(w_z,w_y).
$$

For any set $E$ of these ordered chords form $D_E=W(E)\cup\{\ast\}$ in the product of two Riemann spheres, where $\ast=(\infty,\infty)$. Include only the stated extra point. The inverse on finite readings follows by subtraction,

$$
d=\frac{y-z}{w_y-w_z},\qquad P=z-dw_z,\qquad Q=P+d .
$$

It is continuous. The inverse Jordan parametrization gives the unique forward gap continuously at distinct endpoints. Since the fixed interior points $z,y$ both have positive distance from the compact boundary, $W\to\ast$ exactly when $|d|\to0$, equivalently $\min(u,1-u)\to0$.

## Exact path criterion

There is a continuous path in $E$ with forward gap tending to 0 and 1 at opposite ends if and only if $D_E$ contains a continuous closed path for which the following function winds nontrivially about zero,

$$
L(w_z)=\frac{w_z-1}{w_z}=\frac{z-Q}{z-P},\qquad L(\infty)=1 .
$$

Indeed a real lift of the argument of $\gamma(t)-z$ is $2\pi t+h(t)$ with $h$ continuous and periodic. The phase of $L$ on finite readings has the continuous argument $\Delta_z=2\pi u+h(t+u)-h(t)$. It tends uniformly to $0,2\pi$ at the respective ends. An end-to-end path thus gives a closed path through $\ast$ of winding one.

Conversely, a loop avoiding $\ast$ has the global argument $\Delta_z$, hence zero winding. Start a nonzero-winding loop at $\ast$ and lift its phase continuously over $[0,1]$. At every visit to $\ast$ the lift lies in $2\pi\mathbb Z$. Some open interval between visits has unequal endpoint values. Otherwise extend the lift on the closed visit set constantly across each complementary interval. This extension is continuous since, near any visit, a point in a complementary interval has an intervening endpoint at least as close to that visit. A continuous function into $2\pi\mathbb Z$ would be constant, contradicting the total winding.

On the chosen interval the inverse formula gives a continuous chord path in $E$. Near each endpoint its gap avoids $1/2$ and by continuity stays on one side, hence tends to a single gap end. Its lift differs from $\Delta_z$ by a constant multiple of $2\pi$ throughout. Unequal endpoint lifts force opposite gap ends. Reverse the path if necessary.

## Scope and control

The readings must occur at the same chord. Separate plots can mix unrelated stages. A connected set may lack paths, so the loop criterion concerns actual paths. See the [connected-set version, §4](../../experiments/square-peg/traversal/L12_joint.md) for the compact weak set and the [one-observer counterexample](../../experiments/square-peg/traversal/L12_bit.md) where even the total angle, base length and forward gap agree at a false join. The reconstruction gives a sufficient set of measurements without a minimality claim.
