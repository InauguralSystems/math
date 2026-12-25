# Matching equal-width secants

Status: Proof draft

[Argument A75](notes/secant.md) · [L98](../../../lemmas/geometry/L98-secant.md) · [Example](examples/secant.json)

Run from the square peg lab directory.

```sh
python3 secant.py examples/secant.json --witness
python3 secant.py - < examples/secant.json
python3 -m unittest -v test_secant
```

Use the [A66 inputs](TIPS.md). Give a simple polygon under `polygon` or `xy`, two zero-based vertex indices under `tips` and optionally a list of `probes` in edge units. If omitted, every nontip vertex is probed. A repeated closing vertex is allowed. Integers, decimals and rational strings work. Each arm must lie strictly to one side of the chord away from the tips and the two sides must differ. Both tips must satisfy the sector and equal-radius conditions of A66.

## Reading a match

The two arm names refer to the original normalized chord. The test reads each arm from the tip under consideration, regardless of original clock direction. With the probe $A$ on the lower arm, exchange the roles of the arms in A75. Each returned point gives a directed edge or partial edge in input times, a fraction along it, and its horizontal distance and absolute height in units of the tip separation.

The field `match` gives one solution of A75 (1) or null if none is possible. The reported `excess` must be strictly positive. A tip is excluded by any failed match. Both exclusions imply a positive cyclic square, which `--witness` also seeks by [exact enumeration](COMPONENTS.md). The field `earlier_failures` reproduces A66's tests at this probe for comparison only. A feasible pair of secants need not give the required contact winding. Both conclusions return code 0. Invalid input returns code 2.

## Exact feasibility

Choose one edge for $D$ in the prefix ending at $A$ and edges for $B,Z$ on the other arm. The edge for $Z$ precedes that for $B$, or the two coincide with horizontal distance strictly increasing along that edge. In the latter case the width equation itself orders the parameters. Write $u$ for the probe height at distance $r$ and $v$ for the height at $B$. The four affine equations are
$$
 r_D=r-u-v,\qquad u_D=u+r-r_B,\qquad
 r_Z=r_B-u-v,\qquad v_Z=v+r_B-r+Mm .
$$
Use the three local edge parameters and $m$ in the closed unit cube. The constant $M=2+2\max v$ on the opposite arm bounds any feasible positive excess. Enumerate vertices of this affine section by the lab's four-variable solver and test their average for strictly positive $m$ and three strictly positive heights. These four quantities are nonnegative throughout the section, so each is positive at the average if it is positive anywhere. This includes rank-deficient equations. The positive width excludes $D=A$.

## Example

In the folded example $r_A=1/2$, $u=1/10$. The upper segment forces $k=w/5$ and the middle lower segment forces $w=13/100$ from either tip. At distance $99/250$ the opposite arm would need depth **greater** than $7/125$ but has only $3/100$. The optional search gives a square of squared side $210600/3481$ in input units. The tests also compare depth exactly at the threshold with a feasible depth $1/10000$ above it.
