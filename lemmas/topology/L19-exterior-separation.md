# L19 · Exterior separation on the chord cylinder

Status: Proof draft

Depends on: L1

An exterior loop winding once is an exact certificate for the absence of a connected weak crossing.

## Statement

Let $\gamma$ be a Jordan parametrization with interior $\Omega$. On the compact cylinder $A=(\mathbb R/\mathbb Z)\times[0,1]$ take $P=\gamma(t)$, $Q=\gamma(t+u)$ and the [L1](../geometry/L01-square-completion.md) corners $R,S$. The closed set

$$
K=\{(t,u)\in A:R,S\in\overline\Omega\}
$$

includes both collapsed circles $u=0,1$. A weak crossing is a connected subset of $K$ meeting both circles. No weak crossing exists if and only if $A\setminus K$ contains a closed loop of winding one around the cylinder. One may take a simple polygonal loop in the parameter coordinates. At each point of the loop at least one added corner is strictly exterior.

## Proof

Embed the cylinder as the annulus of radii 1 and 2 by $(t,u)\mapsto(1+u)e^{2\pi it}$. A loop of winding one in its open interior has winding one about points of the inner circle and zero about points of the outer circle. Winding is constant on connected subsets of the complement. A weak crossing would contradict these two values.

Conversely assume no weak crossing. In $K$ mark the points reachable from the lower circle by finite chains with jumps less than $1/n$. These sets are both closed and open relative to $K$, since one more short jump preserves membership in a chain class. They are nested and their intersection is connected. Indeed, a separation of that intersection into two compact pieces gives neighborhoods of positive mutual distance. Compactness eventually confines the chain class to their union, making a chain between the pieces impossible. The intersection therefore misses the upper circle. By compactness some class $K_0$ already misses it. Put $K_1=K\setminus K_0$.

The continuous function $\operatorname{dist}(\cdot,K_0)-\operatorname{dist}(\cdot,K_1)$ on $A$ has opposite signs on the two sets with margin at least their positive separation. Approximate it on a fine periodic triangulation by a piecewise linear function, perturbing vertex values to avoid zero while retaining both signs on $K$. Its zero set consists of finitely many disjoint simple polygonal loops outside $K$. Each cut triangle contributes a single segment and none ends on the cylinder boundary.

A generic meridian crosses the zero set oddly since its endpoint signs differ. Some simple loop has odd crossing parity. In the annulus a simple loop has winding $0$ or $\pm1$, and its parity equals the crossing parity with a radial cut. Orient that loop to have winding one.

## Scope and control

The closure of a strict end-to-end path would be a weak crossing. The reverse implication is not assumed. The loop may fold over the first coordinate. A finite search failing to find a loop at one resolution is inconclusive. See the [continuous barrier and proof, §§4–5](../../experiments/square-peg/traversal/L12_boundary.md) and the [more restrictive graph test](../../experiments/square-peg/traversal/L12_coupling.md).
