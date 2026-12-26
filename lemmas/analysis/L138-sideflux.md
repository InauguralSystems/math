# L138 · Counting strict inside and outside pairs by area

Status: Proof draft

Depends on: L134, L137

## Statement

Put $X,Y$ on a positively traversed Jordan curve. Compute $R=X+i(Y-X)$, $H=Y+i(Y-X)$ and $W=X+t(R-X)$, $0<t<1$. Take an interior observer region with compact closure inside and off the sides of inscribed squares. Select a fixed angle class of L134.

The signed count with $H$ on the curve, $R$ outside and $W$ at an observer equals minus the degree of
$$
  (x,y,t)\longmapsto\left(\frac{\delta(H)}{\delta(H)-\delta(R)},W\right)
$$
at **every** balance in $(0,1)$ and the same observer. Here $x,y$ are the boundary clocks and $\delta$ is signed distance positive inside. The latter degree uses $H$ strictly inside and $R$ strictly outside. A volume integral over two copies of the interior and the time interval computes it on arbitrarily narrow balance bands with the observer weight fixed.

## Argument

At balance zero eliminate the clock of $H$ in a Jordan collar. Continue the degree over the open interval. Apply Green twice as in L137 to the pullback of a smooth density supported in the chosen band and observer region, using a smooth approximation of the balance. For almost every observer the count is also a finite sum of two-clock area integrals. An odd sum forces a crossing of the curve and a similar copy in the band.

## Scope

The formulas require only local exclusion of square edges at the observers. Under global square exclusion L134 identifies the two angle classes modulo two with $S,D$. The two integrals still need an independent comparison.

[Full proof, A115](../../experiments/square-peg/lab/notes/sideflux.md) · [Signed face and area checks](../../experiments/square-peg/lab/SIDEFLUX.md)
