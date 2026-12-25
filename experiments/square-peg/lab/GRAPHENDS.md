# Checking the two collapsing ends

Status: Proof draft A121 / L144

[Argument](notes/graphends.md) · [L144](../../../lemmas/topology/L144-graphends.md) · [Example](examples/graphends.json)

Run in the lab directory.

```sh
python3 graphends.py examples/graphends.json --details
python3 graphends.py examples/graphends.json --gap 8/29 --details
python3 graphends.py examples/graphends.json --gap 13/29 --details
python3 -m unittest -v test_graphends
python3 review.py --graphends graphends.pdf
```

Supply a simple counterclockwise `polygon` with rational coordinates and optional `gap` $h$ in laps. The clock takes one unit per edge, normalized to period one. The command line overrides the file gap. By default use the common certified upper bound. Optionally supply three `supports` as in [A81](ROUTE.md) for comparison with that loop.

## Two independent checks

The certificate gives bounds for **all** positive $h$ up to the indicated thresholds, including the thresholds. It excludes selected contacts for $S$ at $1-h$ and for $D$ at $h$ by the local argument in A121. It remains valid even if some other contact fails transversality.

The sample calculation separately intersects the completed vertex path with every polygon edge in exact rational arithmetic. It keeps only contacts with $R$ strictly inside. A vertex hit, breakpoint, overlap, stationary contact or square on that loop yields `regular: false` for the affected sample. It gives no sample degree in that case. A supplied gap beyond the bound is still tested and is flagged by `covered: false`.

Details show times in edge units, corners in order $U,P,Q,R$ and the entry signs. The two lifted changes at $P$, from $Q$ to $R$ and from $R$ to $U$, are in units of $\pi/4$. For the side loop the winding pair at $Q,R$ is computed both from the forward arc and from the endpoint angles. The complementary readings use the same inward sample at $Q$. For each covered diagonal contact the tool also checks the graph coordinates of all four points.

## Interval certificate for a polygon with $n$ edges

For $S$ the complementary arc of length $nh\le1$ uses at most two incident edges. They have a common strictly increasing projection by simplicity. The width argument therefore gives $h_S=1/n$.

For $D$ take a chart at each vertex $i$ whose incoming and outgoing vectors are $u,v$. The horizontal vector is $e=\operatorname{sign}(\det(u,v))\,i(u-v)$ using $i$ here for the positive quarter-turn. In the collinear case take $e=u$. Both projections are positive. Use the oriented similarity $z\mapsto(e\cdot z,\det(e,z))$.

Write the two transformed directions as $(a,b),(c,d)$. On the graph over edge times within $7/8$ of the vertex, take the smallest vertical clearance $H$ from nonincident edges. On each common horizontal interval, the difference of two affine heights has fixed sign and attains minimum magnitude at an endpoint. For a vertical edge check both endpoints. The remaining chain joins the two outer endpoints of the incident edges, so the comparison is nonempty. Simplicity gives $H>0$.

Put $V=\max(a,c,|b|,|d|)$ and $L=\max(|b|/a,|d|/c)$. Use the least over vertices of
$$
       h_D(i)=\frac1n\min\left\{\frac12,\frac{\min(a,c)}{16V},
                        \frac{H}{2V(1+L)}\right\}.
$$
For $h\le h_D$ choose the vertex nearest the midpoint of the forward time interval. Both endpoint times are within $3/4$ of that vertex. In either coordinate the changes from $U$ to $Q,P,R$ are bounded by $Vnh$, using the two half-sums for the diagonal completion. This leaves positive horizontal margin inside the $7/8$ graph interval. The vertical difference from the graph is at most $(1+L)Vnh\le H/2$. The entire contact is in the graph strip. This is a conservative bound.

## Controls

The six-vertex example is the A81 polygon. The bounds in laps are $1/6$ and $53/913344$. At the default gap there are two side contacts and ten diagonal contacts, with no selected contacts on either loop. At $8/29$ two selected diagonal contacts have opposite signs and both turn through $-7\pi/4$ on the second leg. At $13/29$ the side count is $+1$. The support loop has $S=0,D=1$ throughout. The polygon has squares, so the homotopy comparison in A81 does not apply across arbitrary gaps.
