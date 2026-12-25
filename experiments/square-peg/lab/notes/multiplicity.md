# A5 · A multiplicity test for half-turn invariance

Status: Proof draft

This concerns the separating components of [L8](https://github.com/InauguralSystems/math/blob/main/lemmas/topology/L08-separating-families.md). It gives a condition for the half-turn invariance discussed in [the annulus note](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/spiral/annulus.md). It assumes a component of actual positive squares, so it cannot supply the first square on a Jordan curve.

## The test

Let $\Gamma$ be a Jordan curve. Represent a square by its directed first side in counterclockwise geometric order. Let $E$ be a compact connected component of these solutions that separates the ends of the open directed-chord cylinder. Write $R$ for advancing the labels by one corner.

If $R^2E\ne E$, then there is a constant $b>0$ such that **every** point of $\Gamma$ lies on at least four geometrically distinct squares of side at least $b$ as a vertex. At each exposed point of the convex hull, at least three of these four squares have a vertex strictly inside the convex hull. Consequently either of the following conditions suffices to give $R^2E=E$.

1. At some point of $\Gamma$ there are at most three distinct inscribed squares having it as a vertex.
2. At some exposed point there are at most two such squares having another vertex strictly inside the convex hull.

In particular, the second test applies to every convex Jordan curve. A point is exposed if some line supports the convex hull there and meets it nowhere else.

## Proof

$R$ is a homeomorphism on the solution set by continuous completion of a square and the continuous inverse of the Jordan parametrization, with $R^4$ the identity. If $R^2E\ne E$, the four translates $R^jE$, $0\le j<4$, are pairwise disjoint components. Indeed an intersection gives equality of two components, and any nonzero shift modulo four generates a subgroup containing the half turn.

By L8 every vertex label on $E$ covers all of $\Gamma$. Only this part of L8 is used. In brief, the first vertex cannot miss a boundary value since that would leave a whole meridian of the cylinder free. For any other vertex that missed a point, its circle parameter would lift to a real function on $E$. Subtracting the continuous forward gap from the first vertex to that vertex would then lift the first parameter too. Such a lift is impossible on a compact separator, as detailed in L8.

It follows that each $R^j E$ contains a square starting at the same chosen point $A$. A geometric square with first corner $A$ has a unique counterclockwise labeling starting there, so these four squares are different. Their side lengths are bounded below by the positive minimum on $E$, since relabeling does not change length.

For the exposed-point assertion take $A=0$ and write each square as
$$
 0,\quad z,\quad (1+i)z,\quad iz.
$$
The two rays through $z$ and $iz$ lie in the same open half-plane bounded by the exposing line. Consequently any two first-side directions differ by strictly less than $\pi/2$. We claim that among any two different such squares one has a vertex strictly inside the other square.

If the directions agree, the smaller square's opposite vertex is strictly inside the larger. Otherwise rotate and scale so the first square is the unit square and the second has first side $s e^{i\theta}$ with $s>0$ and $0<\theta<\pi/2$, exchanging the two squares if needed. Put $m=\max(\sin\theta,\cos\theta)<1$. If $s m<1$, the second square's first-side endpoint has both coordinates in $(0,1)$. If $s m\ge1$, the vertex $i$ of the first square in the second square's coordinates is
$$
 \frac{i}{s e^{i\theta}}=\frac{\sin\theta+i\cos\theta}{s}.
$$
Both coordinates are positive and at most $m/s\le m^2<1$. This proves the claim in all cases. Since each filled square lies in the convex hull, no two of the four can have all vertices on its boundary.

## Limitations

The conclusion makes no assertion about components on which four or more squares occur through every point. A finite search for isolated squares on approximating polygons cannot certify either low multiplicity on the limit curve or separation of a component on it. For a genuinely finite solution set the separation hypothesis itself fails.
