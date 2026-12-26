# Count the fourth corner on a supporting line

Status: Proof draft

[Proof, A147](notes/lidjump.md) · [Example](examples/lidjump.json)

Run from the lab directory.

```sh
python3 lidjump.py examples/lidjump.json --details
python3 -B -m unittest test_lidjump
python3 review.py --lidjumps lidjumps.pdf
```

Use a positive simple polygon with rational coordinates and a pair `gap` of zero-based vertex indices bounding one whole nonsupport gap in traversal order. The gap may wrap through vertex zero. Each edge takes one unit of time, starting at the first gap endpoint. The line coordinate `position` is zero at that endpoint and one at the second.

The two calculations are independent.

* Fix $P$ at each endpoint. Intersect the two transformed edge systems for $S,Q$ to find poles $R$ in the open pocket. Read both windings and the oriented degree as in [A134](POCKET.md).
* Use three edge clocks for $S,Q,R$ and solve $R=Q+i(Q-S)$. Intersect the remaining parameter interval with the equation putting $P=S+i(Q-S)$ on the supporting line. Compute the sign from the Jacobian of the two inward normal components in the positive gap clock and increasing line coordinate. The first label $k$ is the winding about $R$ of a path from $B$ to $S$ avoiding $R$, then straight to $P$ and back to $B$. The second is the defect from $S$ to $Q$ at $R$.

Each row compares the endpoint prediction with the three direct signed counts. A `null` entry is an omitted class in A147 (1), distinct from a degree of zero. The example has six selected line contacts. The two on the open chord have positions $39/54380$ and $166/171$.

Singular systems, selected vertex hits and endpoint squares can require perturbation. The tool reports these limitations. It tests a local identity and does not require the curve to have no squares elsewhere.
