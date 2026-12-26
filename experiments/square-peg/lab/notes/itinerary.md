# A68 · Reading the observer cycles along a moving side

Status: Proof draft

Use [A67](observer.md) on a positively oriented Jordan traversal $p$ with trace $\Gamma$, interior $\Omega$ and exterior $E$. For a moving side $A=p(a),B=p(b)$ with distinct ends put
$$
                    C=B+i(B-A),\qquad D=A+i(B-A).
$$
A side loop of winding one has both $a,b$ of degree one. It may vary the forward gap $b-a\bmod 1$ and need not be embedded.

**Claim.** On every such loop the hits of $C$ on $\Gamma$ realize the entire positive-sign cycle of A67 in its cyclic order, with the component labels understood by closure. The hits of $D$ do the same for the negative sign. This claim does not require absence of squares.

If there is no square in any order, the two lists can be read **together**. There is a single finite cyclically reduced word for all winding-one side loops. Each letter specifies

* the corner $C$ or $D$ hitting $\Gamma$, and on which of the two open arcs between $A,B$ it hits,
* whether the remaining corner is interior or exterior,
* one connected component of a set of ordered boundary pairs defined in §2.

The entry or exit sign belongs to a perturbed crossing. On the original loop there are contacts as specified, in weak cyclic order. Different components may touch at the same limiting pair. For each letter separately there is a connected family of the specified contacts spanning **all** forward gaps. The word has length at least $4|W|$ for the odd winding $W$ of [A60](orders.md). It also has length at least the sum of the two cycle lengths.

## 1. From the interior to a moving boundary point

Recall the surface of A67 in $M_\sigma=S^1\times\Omega$ with coordinates $(s,P)$. Put
$$
 U=p(s),\qquad Q=(1+\sigma i)P-\sigma iU,\qquad R=U+Q-P.
$$
The condition $Q=p(t)$ identifies the surface with the ordered pairs
$$
 T_\sigma=\{(s,t): P_\sigma(s,t)\in\Omega\},\qquad
 P_\sigma(s,t)=\tfrac12(1+\sigma i)p(s)+\tfrac12(1-\sigma i)p(t).
$$
On this surface $R=P_{-\sigma}(s,t)$. A crossing from $Q$ exterior to $Q$ interior has sign $+1$. Its signed total at each component on a generator of $M_\sigma$ is the degree in A67, with **this** sign. Indeed orient the surface by $(s,t)$. In $(s,Q)$ coordinates a vector pointing to the left of the positive $Q$-tangent gives the positive last normal. This is an orientation statement in Jordan charts. The change from $(s,P)$ preserves orientation. Intersection with the increasing $s$ loop over a fixed observer thus gives the degree in $(s,t)$ of the two remaining $P$ coordinates, since moving the $s$ direction through two places has positive sign.

Use the following limiting data, pushing $P$ slightly into $\Omega$ by a fixed disk collar before applying A67.
$$
\begin{array}{c|cccc}
 \sigma&U&P&Q&R\\\hline
 +& A&B&C&D\\
 -& B&A&D&C
\end{array}
$$
The pushed loops still have winding one. Perturb arbitrarily little in the open solid tori to obtain finite crossings in local boxes as in A67 §2. Read each cycle by removing inverse pairs of consecutive crossings, also across the cyclic join. This retains a subsequence of the original crossings. If there is no cycle all edge totals vanish and the graph is a tree, so the reduced list is empty.

Let the push and perturbations tend to zero. Use compactness to take simultaneous limits of the finitely many retained parameters for each cycle, allowing cyclic shifts. The side lengths have a positive minimum. Thus the limits are triangles with three distinct points on $\Gamma$, and the pair $(s,t)$ is in the closure of the indicated component of $T_\sigma$. This proves the first assertion. A family of isolated or transverse contacts on the actual curve is unnecessary.

## 2. Keeping the other corner and both lists

Assume the side loop misses squares. For $\sigma=\pm1$ and $V=\Omega$ or $E$ use the open sets
$$
           H_{\sigma,V}=\{(s,t)\in T_\sigma:P_{-\sigma}(s,t)\in V\}.
$$
At each perturbed hit record the sign of the table row (equivalently the corner), the arc containing $t$, the set $V$ containing $R$, and the connected component of $H_{\sigma,V}$. Give this letter exponent $+1$ at an entry and $-1$ at an exit. A label in the limit requires membership in the **closure** of the component, with the strict condition on the other corner retained. In particular for $V=\Omega$ this is a single component where **both** right vertices are interior before passage to the boundary.

For clarity, work in the product $M_+\times M_-$ with two independent first times $a,b$. Restrict to the open subset with $a\ne b$, with no simultaneous hits of $Q_+,Q_-$, and where at either hit the following hold.

1. Its time $t$ differs from both $a,b$.
2. The corresponding $R$ lies on the same strict side of $\Gamma$ as the other $Q$.

These restrictions are open by continuity and the closed hit conditions. On any compact homotopy of side loops avoiding squares, every sufficiently small inward push in both factors satisfies them. Indeed failure in a sequence tending to the limiting table would give either a collision of triangle vertices or a square. Use a fixed chart to push, so all sufficiently small positive pushes are homotopic there.

In this open subset the two hit surfaces times their opposite factors are disjoint, closed relative to the subset, two-sided and locally flat. The letters are locally constant on them, since the component sets are open in the hit coordinates. Read a finite crossing approximation in this product and cancel consecutive inverse letters cyclically. The resulting cyclic word is invariant under free homotopy within the open subset.

Here is one verification of invariance. Subdivide a compact homotopy into sufficiently small rectangles carried into boxes missing the walls or straightening just one wall of constant label. Move grid vertices slightly off the walls in the overlaps and join along grid edges by nearby finite crossing paths within all required boxes. This is possible by subdividing each edge into smaller chart pieces if needed. The word around any small face freely reduces to the identity, since its crossings of a single wall alternate. The boundary comparisons with already transverse paths can use the same grid construction, placing boundary subdivisions off hits. Cancelling internal paths gives conjugate boundary words, hence the same cyclic reduction. Equivalently these are words in a free group with one generator per label. The construction also compares any two sufficiently close finite crossing approximations by using short homotopies in the open set.

When the entire curve is square-free, all winding-one loops in the open cylinder of sides are freely homotopic through square-free loops. Thus the word is independent of the side loop. The same argument gives powers for multiple windings. On passing to the limit as in §1, a finite subsequence reading this word supplies the specified contacts. The two arc labels persist by noncollision. The strict side of the other corner persists by absence of a square. Coincident limiting parameters can only involve the same corner.

## 3. Two lower bounds and a separation test

Forgetting the opposite row and projecting each retained letter onto its $T_\sigma$ component, then reducing again, gives the corresponding A67 cycle. Indeed a deleted inverse pair either disappears or becomes an inverse pair also in this projection. This proves the length bound from the cycles.

For a second projection use the loop of signed distances $(\delta(Q_-),\delta(Q_+))$, positive inside. Its winding equals $W$ on all sufficiently close approximations. Each letter gives one step on the four quadrants in cyclic order, since the other sign is specified. Each inverse cancellation deletes an immediate return. The signed displacement in steps is $4W$. In particular there are at least $4|W|$ retained letters. The signed sums at $C$ hits with the other corner inside and at $D$ hits with the other corner inside are $W,-W$ respectively. Oddness in the square-free case is the input of A60. If the two cycles are nonempty, each individual component of nonzero degree must retain at least one letter with nonzero signed total, after refining by arc, other side and component of $H_{\sigma,V}$.

Fix any retained label, ignoring exponent. The set of side parameters realizing its limiting conditions is closed in the open cylinder. Indeed limits still give noncollapsed contacts in the specified closure, and switching arc or strict side would entail a collision or square. The set meets every winding-one loop. Hence in every compact gap band it contains a connected compact crossing between the two end circles. Otherwise annular separation gives a winding-one loop missing it, as in [A54 §4](suffix.md). Nested subcrossings and diagonal Hausdorff limits on expanding bands give the claimed connected spanning family. This step does not preserve a parametrized choice or simultaneous motion of all letters.

Consequently a test for a square is to rule out such spanning families for **all** components of $H_{+,\Omega}$, even allowing a different obstruction for each component. One can use either side if some cycle is nonempty and both choices of the other corner's side are tested. The argument gives no universal way to exclude these families. In particular $W$ can be nonzero even when the cycle projections are empty.

The [polygon tool](../ITINERARY.md) checks both projections and a coarser word. It keeps the two separate interior-component labels when both right vertices are interior. It does not compute the connected components of their intersection.
