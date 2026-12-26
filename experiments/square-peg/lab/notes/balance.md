# A71 · The quarter-turn surface and a balance law on strict diagonals

Status: Proof draft

This extends [A67](observer.md) using all three tests of [A64](circuit.md). Let $\Gamma=p(S^1)$ be a positive Jordan traversal with interior $\Omega$. Start with sign $+1$. Section 4 also uses the opposite sign. On $M=S^1\times\Omega$ put
$$
 U=p(s),\qquad D=U+i(P-U),\qquad Q=P+i(P-U).
$$
Thus $U,P,Q,D$ are in positive geometric square order. The only corner assumed interior on all of $M$ is $P$. There are two relevant surfaces, $Q\in\Gamma$ and $D\in\Gamma$. We consider their components separately and relate them under the hypothesis that there is **no distinguished square** in the sense of [A56](fiber.md). We assume absence of such a square through §2 unless otherwise indicated. Call a component *charged* if its degree is nonzero.

## 1. The two lists of components

Write $T_j$ for the components in A67. In coordinates $(U,Q)\in\Gamma^2$ these are the components where
$$
       P=(1+i)U/2+(1-i)Q/2\in\Omega .
$$
They are also the components of $Q\in\Gamma$ in $M$. Their oriented degrees over $P$ are $d_j$. As in A67, at least two are nonzero, each nonzero entry is $\pm1$, and the sum is zero even separately at each fixed angular index.

Use a second list $B_m$, this time of the components where
$$
          (U,D)\in\Gamma^2,\qquad P=U-i(D-U)\in\Omega .
$$
These are the components of $D\in\Gamma$ in $M$. Write $c_m$ for their degrees over $P$, in the coordinate orientation of $(U,D)$. The map is proper on each component by the compact torus argument of A67 §1.

**Dichotomy.** Exactly one of the following alternatives holds under the standing hypothesis.

* There are two components $B_m$ with degrees $+1,-1$, respectively, and the same real argument increment from $U$ to $D$ about $P$. In particular for **every** $O\in\Omega$ there are boundary pairs in each of these two fixed components satisfying
$$
                         D-O=(1-i)(U-O).                           \tag{1}
$$
* There is a loop of winding one in $s$ in $M$ with $D$ strictly inside. In particular every boundary point $U$ has two interior points $P,D$ on perpendicular rays at equal radius from $U$. Also every charged $T_j$ belongs to a group balanced by the strict diagonal test in §2. This last conclusion is stronger than the balance over all $T_j$ in A67.

The degree and graph argument of A67 applies unchanged to the second list. The change $(s,P)\mapsto(s,D)$ preserves orientation on each fiber and takes its surface into a product of two boundary circles. Each degree is $0$ or $\pm1$ by proper two-sided separation. Only finitely many are nonzero. The cancellation at each angular level follows from the cylinder test on
$$
 \big(\Delta_O(U,D),\log(|D-O|/|U-O|)\big)
    =\big(-\pi/4+2\pi k,\log\sqrt 2\big)
$$
using the forward arc increment. Indeed $P-O=-i(U-O)((D-O)/(U-O)-(1-i))$, so near the roots the local degrees agree up to a common sign. The two boundary circles have constant images $(0,0)$ and $(2\pi,0)$, allowing the same capping as in A67 §3. Hence a nonzero entry gives the first alternative. Otherwise every component separates, and the graph of regions of $D\notin\Gamma$ is a tree. By A67 §2 there must be a loop of nonzero winding in one of the regions. The exterior choice is ruled out by the quarter-turn test of A64. Conversely any loop of nonzero winding avoiding the side surface forces all its component degrees to vanish by intersection, so the alternatives are disjoint.

Here one can arrange winding **one** in a single interior region. For clarity, the fundamental group of $M$ is infinite cyclic. Every surface loop has zero winding, since the exterior collar pushes it into the forbidden exterior region. Thus each region with winding admits the following independent homomorphism on $H_1(M)$. On its closure use the map to the circle given by $s$, made constant on each adjacent surface using the real lifts there and thin collars. Take the same constant on all these surfaces and on the rest of the space. The tree makes the extension unambiguous and the locally finite collars make it continuous. This map has the original winding on loops of the region and zero on every other region. Two regions with winding are therefore impossible, since every nonzero homomorphism $\mathbb Z\to\mathbb Z$ is injective.

More explicitly, to make the map constant on a surface choose a real lift of $s$ there. On its collar lift $s$ continuing that lift and multiply the real function by a continuous cutoff equal to one off the inner part of the collar and zero at the surface. Reduce modulo one. On the open region this change is homotopic to the original map by linearly varying the cutoff. Use the same constant zero on every attached subtree. Finally the windings of loops in the individual regions generate $\mathbb Z$. To see this, subdivide a generator loop into finitely many transverse crossings and reduce the corresponding closed walk in the tree. An adjacent backtrack can be cut out by joining the two crossing points within the shared surface. Pushing the joining path to either side shows that the removed portion contributes a region-loop winding. Induction leaves a loop in a single region. Thus the unique region carrying winding carries a loop of winding one.

In particular any $U$ with $\Gamma$ in a sector of aperture at most $\pi/2$ rules out the second alternative. In this case the *same two* components in the first alternative must solve (1) over all observers. This strengthens the mere assertion that the two curves intersect at every observer.

## 2. Which pairs of charged components can communicate?

Given $(U,Q)\in T_j$, write $D=U+Q-P$. If $D\in\Omega$ then the transposed pair $(Q,U)$ belongs to some $T_k$, since its right vertex is $D$. In other words $U,Q$ are the ends of a diagonal with both of the other corners strictly inside.

At $U$ choose any continuous real argument $\phi_U(Y)$ of $Y-U$ on $\Omega$. Define
$$
         b_U=\frac{\phi_U(D)-\phi_U(P)-\pi/2}{2\pi}\in\mathbb Z .    \tag{2}
$$
This is independent of the initial lift. It is locally constant under the motions in question, for instance by joining $P$ and $D$ with an interior path in disk coordinates and measuring the change of argument along its image about $U$. Define a directed edge $j\to k$ if there is such a pair with $b_U=0$. When applying the following test, one may forget the directions or enlarge the edge set by omitting the integer test altogether. The larger graph gives a weaker obstruction.

**Balance.** In the second alternative of §1, for every connected component $H$ of the underlying undirected graph,
$$
                            \sum_{j\in H}d_j=0 .                    \tag{3}
$$
In fact there is a finitely supported integer matrix $(a_{jk})$ supported on directed edges such that
$$
                \sum_k a_{jk}=d_j,\qquad \sum_j a_{jk}=-d_k .         \tag{4}
$$
Thus a charged vertex needs both an outgoing and an incoming edge. An individual connected component of the strict-diagonal set cannot be invariant under interchange. Otherwise a path from $(U,Q)$ to $(Q,U)$ in that component followed by its swap would give an odd-winding loop of pairs, forbidden by A67 §1. Indeed in a lift $s<t<s+1$ the swap is $(s,t)\mapsto(t,s+1)$, whose square adds one to both coordinates. A possible self-edge of the graph on the larger $T_j$ must nevertheless be retained since the connecting path there need not keep both right vertices inside.

To prove (4), take a winding-one loop $\gamma=(s,P)$ with $D\in\Omega$. Its continuous $U$ coordinate covers every boundary point. At a support point all directions to interior points lie in an open semicircle, so the difference in (2) must be $\pi/2$. Thus $b_U=0$ throughout that loop.

By a small homotopy staying in the open set $D\in\Omega$, arrange finitely many topological transverse crossings of the surface $Q\in\Gamma$ as in A67 §2. Count a crossing positively when $Q$ enters $\Omega$. At each crossing record $j$ for $(U,Q)$ and $k$ for $(Q,U)$, and let $a_{jk}$ be the signed count. The row sum is $d_j$ by intersection with the surface of A67. Use the orientation convention of [A68 §1](itinerary.md), with an ordered surface frame followed by a positive normal. In $(s,Q)$ coordinates the frame is $(1,0),(0,p'(t))$ in the smooth model, and the determinant after appending the entering loop direction is $\det[p'(t),Q']>0$. In $(s,P)$ coordinates, appending the increasing generator $(1,0)$ to $(1,P_s),(0,P_t)$ gives $+\det[P_s,P_t]$. Thus both computations have the positive sign. For general Jordan charts the first sign uses the interior to the left, and the second is the oriented degree of the two $P$ coordinates since the generator direction moves past two coordinates. The coordinate change preserves orientation, so this argument needs no derivatives.

Now read the same loop by using $(s,D)$ in place of $(s,P)$ and sign $-1$ in A67. Indeed
$$
                           Q=D-i(D-U).
$$
The crossing coordinate $(s,Q)$, the crossing directions, and the loop winding are unchanged. Its component at the crossing has the degree computed on the transposed pair $(Q,U)$ with sign $+1$, with a minus sign because the two times are exchanged. Thus the column sums are $-d_k$. This proves (4) and then (3) by summing in a connected component. On each connected component of the bipartite graph with separate copies for rows and columns the sum of the row degrees plus the sum of the column degrees, both taken from the original list $d$, must also be zero.

There is an order restriction as well. Record the edges $(j,k)$ in the cyclic order of these crossings before taking totals. Projecting to the first index and cancelling adjacent equal labels cyclically gives the A67 cycle for the positive sign. Projecting to the second and doing the same gives the negative-sign cycle, with labels identified by transposition. Indeed these are the two winding-one readings of the very same loop, so the reduction in A67 §3 applies to each, as in A68 §1. The cancellations in the two projections can be different.

## 3. A one-observer implication

At a single interior $O$ compute the two lists of signed degrees by the two planar intersections in A67 and (1). If every $c_m=0$, a failure of (3) forces a distinguished square by contraposition. The same holds if a charged $T_j$ admits no outgoing edge or no incoming edge. For example, when all side degrees vanish, it suffices that no strict diagonal ever occurs in this particular $T_j$, even if there are many strict diagonals elsewhere. One can test these exclusions on supersets of candidate pairs, such as requiring $D$ only to belong to the interior of the convex hull when ruling out all strict diagonal incidences.

The degree data of the first alternative of §1 can coexist with opposite nonzero $d_j$ values, as on a right isosceles triangle. The second allows larger groups of strict-diagonal intersections. The argument alone gives no contradiction in the general case.

## 4. Both signs of the side map

There is a further compatibility test even without the strict-diagonal graph calculation. Define the analogous side degrees $c_m^-$ with $D'=U-i(P-U)$ and keep $c_m^+$ as above. Under the no-distinguished-square hypothesis,
$$
              (\forall m,\ c_m^+=0)\iff(\forall m,\ c_m^-=0).
$$
For the negative sign the sheet targets are $(\pi/4+2\pi k,\log\sqrt 2)$, using multiplier $1+i$. The graph proof still applies and A64 again excludes an exterior loop. Now the winding-one loop with $P,D\in\Omega$ from the second alternative also gives such a loop for sign $-1$, by interchanging $P$ and $D$ at the same $U$. It misses all sign-minus side surfaces. Every generator intersection against those surfaces is consequently zero. The reverse implication is identical. Thus either both signs have the second alternative, or every observer has the two opposite charges of (1) for **each** of the two multipliers $1-i$ and $1+i$, with the components fixed over the whole interior. If the lists have different vanishing behavior then a distinguished square is forced.

In fact, on **any** Jordan curve the side list for a given sign vanishes exactly when there is a nonzero-winding loop in $M$ with the corresponding $D$ always interior or always exterior. This is just the tree argument of §1 before excluding exterior loops. In particular if one list vanishes and the other does not, the vanishing sign has an exterior circuit of A64. An interior loop would be shared by both signs. If a list vanishes and the matrix test fails, there must again be an exterior circuit for that sign. Otherwise the winding-one argument of §1 works, and the proof of (4) and (6) needs only the resulting interior loop. The same reasoning applies to exclusion by a sector. Thus these implications detect cases of A64 without constructing a circuit.

## 5. An angular refinement of the matrix

Write $k_j$ for the A67 angular label of $T_j$ at sign $+1$. At a strict-diagonal pair as in §2 set
$$
 b_Q=\frac{\phi_Q(P)-\phi_Q(D)-\pi/2}{2\pi}.
$$
The functions $\phi_Q$ are chosen like $\phi_U$. At such a pair,
$$
                       k_j+k_k=2+b_U+b_Q.                           \tag{5}
$$
To check this, interpolate from $P$ to $D$ by a path in $\Omega$ and apply a continuous argument on the product of that path with the forward boundary arc $U\to Q$. Its opposite-edge increments give
$$
 \begin{aligned}
 \Delta_D(U,Q)-\Delta_P(U,Q)
    &=\phi_Q(D)-\phi_Q(P)-\phi_U(D)+\phi_U(P)\\
    &=-\pi-2\pi(b_U+b_Q).
 \end{aligned}
$$
On the other hand $\Delta_P(U,Q)=-\pi/2+2\pi k_j$, while $\Delta_D(U,Q)=2\pi-\Delta_D(Q,U)=5\pi/2-2\pi k_k$. This proves (5). For example an edge with $k_j+k_k\ne 2$ requires $Q$ strictly inside the convex hull, since at a supporting $Q$ its integer $b_Q$ vanishes.

In addition to (4) the same matrix satisfies
$$
                   \sum_{j,k:\ k_j+k_k=h}a_{jk}=0
                      \qquad(h\in\mathbb Z).                      \tag{6}
$$
Indeed (2) vanishes along the loop in §2. The definition of $b_Q$ still works with $Q$ anywhere in the exterior or on the boundary. One can measure the difference along an interior path from $D$ to $P$, continuously in a neighborhood of every parameter in the closed excursion. The geometric angle is always $\pi/2$ modulo $2\pi$, so this integer remains constant on every closed excursion of the loop with $Q$ exterior in its interior and $Q$ on the boundary at its ends. At the two end crossings (5) therefore gives the same $h$. One crossing enters and one leaves. Such pairs cancel separately, proving (6).

In particular a charged component must have a strict diagonal communicating with a **different** component. To see this, subtract the two equations (4) at the same index. The difference is $2d_j$, with self-entries cancelling. The linear obstructions may be tested using a larger directed edge set than the true one. A failure even on the larger set is sufficient.


The [exact checker](../BALANCE.md) computes both side lists, the diagonal list and the directed edges on a simple polygon. It tests (4) and (6) together over the integers. Compatibility alone does not realize a loop or verify its cyclic order.
