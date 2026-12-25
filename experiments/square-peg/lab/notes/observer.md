# A67 · Two components covering the whole interior

Status: Proof draft

This uses the inside and diagonal circuits of [A64](circuit.md) simultaneously. It replaces the search for a circuit by an oriented component test at one interior point. The test allows disconnected fibers, including empty fibers at some boundary points. It can also be applied using only short paths between suitable pairs of quarter-turn intersections, without tracing an entire circuit.

## 1. The component condition

Let $p$ be a positive Jordan traversal with trace $\Gamma$, bounded domain $\Omega$ and exterior $E$. For a fixed sign $\sigma=1$ or $-1$, set
$$
 U=p(s),\qquad Q=p(t),\qquad
 P=P(s,t)=\tfrac12(1+\sigma i)U+\tfrac12(1-\sigma i)Q .
$$
Thus $Q=P+\sigma i(P-U)$, and $U=P+\sigma i(Q-P)$. Define the open part of the ordered pair torus
$$
             T=\{(s,t):P(s,t)\in\Omega\}.
$$
It misses the time diagonal. On each connected component $T_j$ the map $P:T_j\to\Omega$ is proper. Indeed its preimage of a compact subset is closed in the compact preimage on the full torus, since $T_j$ is relatively closed in $T$. Write
$$
                   d_j=\deg(P:T_j\to\Omega)
$$
in the orientation $(s,t)$ and the usual plane orientation. It can be evaluated at **any** one interior point $O$.

**Claim.** If there is no positive cyclic square on the distinguished lift of [A56](fiber.md), then the following hold for each sign.

1. Every loop in $T$ has zero winding in both time coordinates.
2. Each $d_j$ is $0$ or $\pm1$. Only finitely many are nonzero. There are at least two components of nonzero degree. Positive and negative degrees balance separately for each value of the real angular increment
$$
        \Delta_{P}(s,t)=-\sigma\pi/2+2\pi k,\qquad k\in\mathbb Z,
$$
where the arc runs forward from $s$ to $t$ in less than one lap.
3. In particular two **fixed disjoint components** each carry boundary pairs seeing every interior point as the specified right vertex. At a generic observer with finitely many transverse roots, each nonzero component contributes an odd number of them. Every loop of observers confined to a compact interior set can be studied with the same two components. This need not give a continuous choice of a pair over the loop.

Here $\Delta_P(s,t)$ is the change of real argument around $P$ along that forward arc. The first assertion follows by pushing the boundary point $Q$ slightly into the domain on a putative loop, calculating $P$ from the perturbed point and keeping $U$ fixed. The perturbed $P$ stays inside by compactness. One obtains an inside circuit of A64. The two time windings agree on the ordered pair cylinder.

## 2. Separating surfaces

Use the open solid torus $M=S^1\times\Omega$ with coordinates $(s,P)$, and put
$$
                   Q=(1+\sigma i)P-\sigma i p(s).
$$
The closed subset $S=\{Q\in\Gamma\}$ is a properly embedded two-sided surface, possibly disconnected. Indeed $(s,P)\mapsto(s,Q)$ is a homeomorphism onto an open subset of $S^1\times\mathbb C$, and $\Gamma$ is locally flat by Jordan–Schoenflies. This identifies $S$ with $T$ and each $S_j$ with $T_j$. The components form a locally finite family in $M$. Near a surface point choose a chart meeting only one component, and off the surface use the open complement. There is a collar on either side, obtained by taking a boundary collar of $\Gamma$ in the $Q$-coordinate and shrinking the available width locally to stay in the open set. The components are path connected.

By A64 every loop in either open set $Q\in\Omega$ or $Q\in E$ has zero winding in $s$. We show that **at least one** $S_j$ has connected complement in $M$.

For detail, form a graph with vertices the components of $M\setminus S$ and one edge for each $S_j$, joining the components on the two sides. The two sides are defined globally by $Q\in\Omega$ and $Q\in E$, and the connected collars ensure the incident components do not vary along a given $S_j$. A compact path can be replaced up to homotopy by one crossing only finitely many charts and making finitely many transverse crossings. To see this use a partition into subpaths in contractible boxes either missing $S$ or straightening $S$ to a coordinate plane. Choose nearby joints off $S$ in the overlaps and replace the pieces by straight segments in the boxes. This also applies to loops and shows the graph is connected. If every $S_j$ separates $M$, each graph edge is a bridge. A route around it would give a path in $M\setminus S_j$ between its two sides. Hence the graph would be a tree.

On each complementary component lift the $s$ coordinate to a real function, possible because all its loops have zero winding. The lift extends to the adjacent surfaces from that side by the collar. The difference of two incident lifts along a connected surface is a single integer. On a tree one can change the lifts by integer constants, starting at a root and proceeding along the unique finite path to each vertex, to make every such difference zero. The resulting continuous lift on $M$ is impossible on the loop $s\mapsto(s,O)$ with $O\in\Omega$ fixed. This proves the assertion.

## 3. The degrees

Orient each $S_j$ by its parametrization $(s,t)$. Its algebraic intersection with the positive vertical loop $s\mapsto(s,O)$ is $d_j$ up to a fixed sign, by the definition of degree. Equivalently, use coordinates $(s,P)$ in a neighborhood of the loop. Intersection with the loop tests just $P-O=0$ on the surface, so the local degree calculation uses the same two coordinates. This holds without smoothness by local intersection degree. More explicitly the difference between a surface point and a loop point has the three coordinates $(s-s',P(s,t)-O)$ near each collision. Eliminating the $s'$ direction leaves the claimed degree up to the common sign. The entire intersection lies in a compact subset of the surface. Homotopies of compact loops preserve the signed number by degree on the product, or by the intersection pairing with a properly embedded cooriented surface.

For a separating component this intersection number is zero on every loop, by counting the changes of side. For a nonseparating component, join the two ends of a short transverse segment by a path missing that component. The resulting loop has intersection number $\pm1$. Every loop in $M$ is homotopic to an integer multiple of the vertical generator because $\Omega$ is contractible. Thus the generator itself has intersection number $\pm1$. This proves the degree bound and gives at least one nonzero $d_j$. Only finitely many components can have nonzero degree since every such component meets the compact loop over any fixed $O$.

To see the finer cancellation, choose the forward representative $s<t<s+1$. For fixed $O\in\Omega$, let $r(v)=|p(v)-O|$. The two equations
$$
 \Delta_O(s,t)=-\sigma\pi/2+2\pi k,\qquad
 \log(r(t)/r(s))=0
$$
test the solutions of $P(s,t)=O$ on a single angular sheet. Indeed $(Q-O)/(U-O)=-\sigma i$. At $t=s$ and $t=s+1$ the pair of left sides has constant values $(0,0)$ and $(2\pi,0)$. Hence its total degree at the specified target on the cylinder is zero, for instance by capping both boundary circles by constant maps. Near those zeros the logarithmic coordinates give the same local degree as $P-O$ up to a common sign. Indeed $P-O$ is a nonzero complex multiple of $(Q-O)/(U-O)+\sigma i$, and polar logarithmic coordinates in the stated order have a fixed orientation sign. The argument increment at $P(s,t)$ is continuous on $T$ with the displayed discrete set of values, so each component has one integer $k$. This proves $\sum_{j:k_j=k}d_j=0$ and supplies the opposite sign in the same angular class.

### The nonzero components occur on one cycle

There is a further restriction on their arrangement. In the graph of §2, any finite closed walk is represented by a loop in $M$ passing through the indicated components. Use one small crossing segment per edge and join within each complementary region. The list of oriented crossing totals is therefore a multiple of the list for the generator, since intersection numbers are homotopy invariant. In particular the graph has at most one simple cycle up to reversal, allowing two parallel edges as a cycle. Two different simple cycles would yield linearly independent crossing totals, by an edge in one and not the other.

There is such a cycle. Otherwise the graph would be a tree and the lifting argument of §2 would give a contradiction. Its edges are exactly the nonzero components, by the intersection calculation and the fact that a cycle traversal crosses each edge once. Up to a global sign their degrees alternate along this cycle. Indeed the graph is bipartite by inside and exterior, and the orientations $(s,t)$ give the same coorientation convention along every surface. This last point follows in the $(s,Q)$ coordinates, where all crossings compare the forward boundary orientation of the same $\Gamma$ with passage between its two sides. The coordinate change from $(s,P)$ preserves orientation, being a continuous translation followed on each fiber by a complex similarity.

In particular there is a way to read the cycle at a regular observer. List the component labels at the crossings in the order of increasing $s$. Cancel consecutive identical labels, also across the ends of the list. Each such pair traverses an edge and returns. A nonempty cyclically reduced list can only run around the unique cycle, since entering an attached tree would force a return. Each cycle edge has intersection number of absolute value one with the generator. The reduced list therefore runs around the cycle exactly once. Its order up to cyclic shift is independent of the regular observer, by the oriented signs of the crossings.

### Exact relation to two of the circuit tests

In particular the following equivalence holds on **every** Jordan curve. All component degrees vanish if and only if there is an inside or diagonal circuit of A64 for the specified sign. Indeed if there is no such circuit, the proof of §2 gives a nonseparating component and hence a nonzero degree. Conversely any loop in either complementary open set misses every surface. Its winding multiplied by each generator intersection number is therefore zero. A loop of nonzero winding forces all degrees to vanish. The bounds on individual degrees and the angular balance in §3 did not use absence of squares. Interchanging $s,t$ also changes $\sigma$ to $-\sigma$ and reverses the time orientation. Thus the existence of at least one of these two types of circuit is unchanged by reversing the sign, even though the successful type may change.

## 4. Testing at a single observer

Translate an interior $O$ to zero. A root is precisely an intersection of the two plane curves $\Gamma$ and $\sigma i\Gamma$, written $U=\sigma i Q$. For an arbitrary pair the right vertex satisfies
$$
                P=\tfrac12(1+\sigma i)(U-\sigma i Q).
$$
It follows that two roots belong to the same component of $T$ if one can join the two pairs continuously on $\Gamma\times\Gamma$ with
$$
           |U-\sigma i Q| < \sqrt2\,\operatorname{dist}(O,\Gamma)
$$
throughout. The full test $P\in\Omega$ is more permissive. If the roots at one observer can be grouped into sets of total local degree zero connected within $T$, all component degrees vanish and there is a distinguished square. It is enough to supply paths within each group. No relation between distinct groups is required. If exactly two transverse roots occur it suffices to join that one pair of roots. If the entire compact root set, even nonisolated, lies in one component, the same conclusion follows by the total degree zero.

Conversely in the absence of such a square, two fixed components of opposite signs and the same angular increment supply roots over **every** interior observer. At each observer any path of ordered boundary pairs between these components must take the right vertex outside the open Jordan domain. In particular the two quarter-rotated paths must separate at some stage by at least $\sqrt2\,\operatorname{dist}(O,\Gamma)$.

## 5. How many fibers may be empty?

Suppose now the curve has no square in any order. For a given sign and boundary point $U$, the set of $P\in\Omega$ satisfying $(1+\sigma i)P-\sigma i U\in\Omega$ is nonempty except at **at most two** boundary points.

For $\sigma=+1$ use [A60](orders.md) and its spanning family of contacts $A,B,D$ on the boundary with $C$ strictly inside, spanning the $AB$ gap in one of the two chronological orders. At $U=A$ the pair $(P,Q)=(B,C)$ satisfies the affine identity and at $U=B$ use $(P,Q)=(C,D)$. In each case one comparison point is interior, and moving the boundary one slightly inside moves the other continuously, so both may be made interior. The projections of $A,B$ together miss at most two boundary points by the connected gap argument of A55. Reflection and reversal give the other sign.

The interior-pair condition is equivalent to the nonemptiness of the $s$-fiber of $T$. One direction follows by a small perturbation at $Q\in\Gamma$. For the converse write the two requirements on $P$ as membership of $\Omega$ and of the image of $\Omega$ by the similarity centered at $U$ with multiplier $(1-\sigma i)/2$. The latter image cannot contain $\Omega$, by diameter. If it meets $\Omega$, connect a point of the intersection to an interior point of $\Omega$ outside the closed image. This crosses the image boundary in $\Omega$, as required.

Thus even when comparison pairs exist over almost the whole parameter circle, the missing step is topological. The two oppositely charged components above could in principle prevent their continuation around the circle. No exclusion of this possibility for arbitrary Jordan traversals has been proved here.

The [component checker](../OBSERVER.md) computes the degrees for polygons. For the pentagon of A64 one regular observer is $(7/2,9/4)$. Its four signs $-1,+1,+1,-1$ cancel in a single component, even though every loop of ordered pairs within that component has zero winding. A successful test at one observer is sufficient. A nonzero pair of components only verifies one necessary condition for the absence of a distinguished square.
