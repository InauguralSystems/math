# A78 · The obstruction to crossing a boundary arc

Status: Proof draft

Let $p$ be a positive Jordan traversal with trace $\Gamma$, interior $\Omega$ and exterior $E$. For a nonreal number $\lambda$ use
$$
       B=p(s),\qquad T=p(t),\qquad L=B+\lambda(T-B).
$$
As in [A67](observer.md), on each component of the open set of pairs with $L\in\Omega$ the map to $L$ is proper. Call a component **charged** if this map has nonzero degree. Its first projection consists of its $s$ values, without taking the closure.

**Arc criterion.** Fix real times $a<b<a+1$. There is a continuous path of $(s,L)$ from the slice $s=a$ to the slice $s=b$ with
$$
         a\le s\le b,\qquad L\in\Omega,\qquad
         T=B+(L-B)/\lambda\ \notin\Gamma                          \tag{1}
$$
if and only if **no charged component has first projection contained in the open arc $(a,b)$** modulo one. The clock may move in either direction. On such a path $T$ stays either inside or outside, with no advance choice of the side.

Both choices of side are available if and only if some single component of the surface $T\in\Gamma$ in $\mathbb R\times\Omega$ meets both slices. For this last test the component may have zero degree downstairs. None of these assertions requires a square hypothesis.

## 1. The tree in the real clock

Use the coordinates $(s,L)$ on $\mathbb R\times\Omega$. As in A67 §2 the locus $S$ of $T\in\Gamma$ is closed, locally flat and two-sided, with a locally finite family of connected surfaces. Indeed $(s,T)$ gives a product chart in an open set and the boundary has a Jordan collar. Make a graph with vertices the complementary regions and one edge per surface component, between the two incident regions. Each vertex has one of the two colors $\Omega,E$ of $T$.

The graph is a tree. Paths can be perturbed to have finitely many crossings by working in finitely many such charts. Every finite graph walk can also be realized with the specified crossings, using paths in the regions. A cycle would give a loop meeting some one two-sided surface just once. Algebraic intersection is zero on a null-homotopic loop, and the ambient product is simply connected. This also proves that deleting an edge separates the two sides of its surface.

The regions and surfaces meeting a slice form a connected subtree. The slice is open in $T$ coordinates at each of its points, so it meets both regions incident to each edge it meets. The finite crossing argument works within a slice. The two slice subtrees share a vertex exactly when there is a path (1). Indeed a path joining points of that region can be trimmed after its last visit to $a$ before its first visit to $b$. If they have vertices of both colors in common then they share an edge by uniqueness of paths in a tree. Conversely a common edge supplies vertices of both colors.

Suppose the two subtrees are disjoint. Take a separating edge between them, in neither subtree, for instance one on a shortest connecting path. Its surface misses both slices and must meet the intervening slab, since it separates the slices. By connectedness its entire projection lies in $(a,b)$. This surface projects homeomorphically to a full connected component downstairs in $S^1\times\Omega$. Injectivity follows from $b-a<1$, and surjectivity onto that component follows by lifting paths.

A generator from $(a,O)$ to $(a+1,O)$, $O\in\Omega$, crosses the surface algebraically once up to sign. Indeed it separates the two end slices, since the part after $b$ can stay on the same side. There are no other translates over this lap. As in A67 §3, intersection with this surface downstairs is the degree of the corresponding component up to sign. One can see this by intersecting with the circle at fixed $L=O$, which computes the local degrees of projection with the surface orientation. This argument uses topological intersection and does not require regular values. The component is charged.

Conversely extend any path (1) to the next lift of its start over the complementary closed arc, joining the two $L$ values in $\Omega$. This produces a generator missing every component with first projection contained in $(a,b)$. All those components have degree zero.

## 2. Two nonzero counts at a buried vertex

Assume now that there is no inscribed square in any order. Use any refined class of [A74](bridge.md) on which one vertex $B$ of the boundary triangle is confined to a fixed open arc $J=(a,b)$ of length less than one. The refinement can itself specify a component of the nonsupport locus when that vertex cannot attain a support. Such a label is locally constant on actual contacts and isolated as in A74 §3 on compact truncations.

Name the other two boundary vertices $V,X$. Take the fixed multiplier $\lambda$ for which $V=B+\lambda(X-B)$ in the physical triangle. Use the counts of the three directed gaps, naming a gap by its endpoints irrespective of the direction used for its test.

**Localization.** If both the opposite count at $VX$ and the incident count at $BV$ are nonzero on this class, some charged component for this $\lambda$ has first projection contained in $J$.

To see this, take a path (1) if possible and extend the clock through the complementary arc as in §1. The resulting circle map has degree one. Pull the triangle domain back in the time of $B$ as in [A76](rightloop.md). All retained zero-width contacts have clock in $J$, so the comparison points are defined at all of them. On each compact truncation they are defined on a neighborhood of the relevant clock values in the pulled-back domain. No continuation of the observers around the complementary arc is needed.

Match $V$ with $L$ and $X$ with $T$. In chronological order $B,V_1,V_2$ use the integer of [A64](circuit.md) §1, with the matches permuted along with the names. Its three end values in order are $r-l,-l,0$, where $r,l$ are the inside indicators of the matches to $V_1,V_2$. The path is compact and clearance is positive, so the values are uniform as in A76.

For $T$ inside, the opposite end is isolated. For $T$ outside, the isolated end is $BV$ in either chronological order. Restrict at zero collar width by the integer first and transfer the separated parts to small positive widths. The degree-one pullback preserves the face count before this restriction, so boundary degree as in A76 kills the isolated count. Both possibilities contradict the hypothesis. Now §1 gives the claim.

There is a further necessary condition even when only the two incident counts are nonzero. For this choice of $\lambda$ no lifted surface component can meet both end slices, since otherwise an exterior path would kill the $BV$ count. The same exclusion applies after swapping $V,X$ and inverting $\lambda$.

## 3. The right angle and the origin parity

Use the triangle $U,P,Q$ and fourth point $R$ of A74. Put $B=P$ and take a class failing $G$, the equality $n=a_0=c+g$ where $a_0$ denotes A74's first angular defect. The right vertex is buried by A74 (7). Refine by the open nonsupport arc $J$ of this vertex. Use the side lists of [A71](balance.md) with $T=P+\sigma i(L-P)$, so $\lambda=-\sigma i$. On each such class the following implications hold.
$$
 \begin{array}{c|c|c|c}
 \text{nonzero counts}& V&X&\text{sign charged over }J\\\hline
 y,x&U&Q&-1\\
 y,z&Q&U&+1
 \end{array}
$$
Indeed $U-P=i(Q-P)$. A nonzero $y$ requires at least one of these rows by the three-end relation.

In particular suppose the first projection of **every charged side component of both signs** contains some supported point. Then $y[\neg G]=0$ over the integers. There are only finitely many contributing refinements, by isolation at a fixed gap and sufficiently small positive width as in A72. Since total $y=0$, A74 gives odd $x_0$. One fixed strict side component with all four defects zero supports spanning families at every continuous interior depth ratio. The same conclusion follows if there are no charged side components, in agreement with A76.

For a polygon the [exact test](../LOCALIZE.md) uses relative-open edges and single vertices to check the containment. On the polygon $(0,0),(8,1),(8,7),(5,3),(0,6)$ the arc from vertex 2 to vertex 4 contains two first projections of charge for sign $+1$ and none for sign $-1$. Cutting the arc short at vertex 3 removes both obstructions. The localization alone permits a nonzero pair $y,z$ over this arc.
