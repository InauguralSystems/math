# L138 · Counting strict inside and outside pairs by area

Status: Proof draft

Depends on: L134, L137

## Statement

Let $\gamma$ positively parametrize a Jordan curve with interior $\Omega$. Put $X=\gamma(x)$, $Y=\gamma(y)$ and compute $R=X+i(Y-X)$, $H=Y+i(Y-X)$ and $W=X+t(R-X)$, $0<t<1$. Choose a connected open set $U$ whose closure is compact in $\Omega$ and disjoint from every side of every inscribed square. Select a fixed angle class of L134.

For each interior point $O\in U$, the signed count with $H$ on the curve, $R$ outside and $W=O$ equals minus the degree of
$$
  (x,y,t)\longmapsto\left(\frac{\delta(H)}{\delta(H)-\delta(R)},W\right)
$$
at $(\tau,O)$ for **every** balance $\tau\in(0,1)$. Here $x,y$ are boundary parameters and $\delta$ is signed distance positive inside. The latter degree uses $H$ strictly inside and $R$ strictly outside. A volume integral over two copies of the interior and the time interval computes it on arbitrarily narrow balance bands with the weight function on $U$ held fixed.

## Argument

At balance zero eliminate the clock of $H$ in a Jordan collar. Continue the degree over the open interval. Apply Green twice as in L137 to the pullback of a smooth density supported in the chosen band and observer region, using a smooth approximation of the balance. For almost every observer the count is also a finite sum of two-clock area integrals. An odd sum forces a crossing of the curve and a similar copy in the band.

## Scope

The formulas require only local exclusion of square edges at the observers. Under global square exclusion L134 identifies the two angle classes modulo two with $S,D$. The two integrals still need an independent comparison.

[Full proof, A115](../../experiments/square-peg/lab/notes/sideflux.md) · [Signed face and area checks](../../experiments/square-peg/lab/SIDEFLUX.md)
