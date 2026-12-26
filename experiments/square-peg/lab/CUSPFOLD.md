# Inverse sets at a generated point

Status: Proof draft

Run `python3 cuspfold.py examples/cuspfold.json --details` in the lab. Each case contains [graph rows](CUSPRAY.md), positive rational height scales at most one, and probes $[s,Y]$. The checker requires the lower graph to be 1-Lipschitz and the largest lower downward slope magnitude times the largest upper upward slope magnitude to be at most one.

For each probe solve
$$
 h=Y-f(z),\quad q=s+h,\quad x=z+h,\qquad
             f(x)-f(z)=b(q)-Y=z-s.
$$
Use the scaled functions in these equations. Subdivide the $z$ interval at lower knots, at zero height and at preimages of knots under both $q,x$. The two residuals are affine on each piece. Include all their zeros, retain common solutions inside the chart with $h\ge0$, and merge adjacent pieces. This tests the algebra of [L190 §3](notes/cuspfold.md) without filtering points by whether they lie strictly below the upper graph.

The example has lower downward bound $1/2$ and upper upward bound $2$, with upper slope as low as $-5$. At the original scale, $(4,4)$ has the full fiber $4\le z\le6$, from $(q,x)=(8,8)$ to $(9,11)$. At scales $3/4$ and $99/100$ respectively the last two probes supply singletons $51/16$ and $6$. A fixed probe can also lose all its preimages during contraction. The proof preserves a degree over a band, which does not require preserving any particular probe.
