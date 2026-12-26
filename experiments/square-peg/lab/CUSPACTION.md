# Action along the lower equation

Status: Proof draft

Run `python3 cuspaction.py examples/cuspaction.json --details` from the lab. Use a list `cases` of rational `banks` tables as in [the ray checker](CUSPRAY.md). Place the graph with constant $l\le1$ below and require the product of the two constants to be at most one.

The checker intersects the lower equation of [L189](notes/cuspaction.md) with each affine cell in $(q,x)$, allowing $h,s,z\ge0$. Each cell fixes the knot intervals of $q,x,z$. The zero set in that cell can be a point, a segment or a whole polygon. On every resulting edge it checks the signed action increment by integrating $Y$ linearly and integrating $b$ exactly across all crossed knots. In particular a reversed edge has an increase in $x$ but a decrease in $s$. Cell boundaries may share vertices and edges. The counts retain one copy of each identical edge.

At vertices with $B>0$ the program checks the strict square bound whenever $b(r)+lr$ is minimized at $s$ on $[s,q]$. This local interval suffices for the estimate. The examples give 13, 5, 12 and 11 edges, including 2, 2, 6 and 2 reversed ones. The second has constants $1/2,2$ and a record at $s=8$ with action $170/3$ and lower bound $242/45$. The fourth includes two entire zero cells and a zero lower bound with action 4.

These finite checks do not assume that the connected set exists or prove the limiting argument.
