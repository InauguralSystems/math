# A60 · Interior contacts in a fixed traversal order

Status: Proof draft

A side of a square determines two further corners. We seek a side on a Jordan curve for which one further corner lies on the boundary and the other lies **strictly inside**. Under the hypothesis of no square, [the depth argument](../../traversal/Depth_directions.md) already gives spanning families of such contacts. We separate the two possible positions of the third boundary point in traversal order, compute signed degrees and compare them to the six orders of small squares on smooth approximations.

[A300](triplegate.md) uses this interior count and the [exterior count](outside.md) to obtain the [A184 barriers](completiongate.md) with connected families of triples.

## 1. The two orders

Use a positive Jordan traversal $p$ of period one. Use geometric labels $A,B,C,D$ in counterclockwise order, so
$$
 D=A+i(B-A),\qquad C=B+i(B-A).
$$
The unit model is $0,1,1+i,i$. A contact has $A,B,D$ on the boundary. The fourth corner is $C$. Write the three directed time gaps, each measured in the positive traversal, as follows.
$$
\begin{array}{c|ccc}
 \text{chronological order} & & &\\\hline
 ABD & x=AB & y=BD & z=DA\\
 ADB & x'=AD & y'=DB & z'=BA
\end{array}
$$
For a gap $e=PQ$ fixed at $h\in(0,1)$ let $P=p(s),Q=p(s+h)$, and let $t$ run forward from $s+h$ to $s+1$. The remaining vertex of the triangle is $T$. Write $T_*(P,Q),C_*(P,Q)$ for the positions required by the direct similarity from the unit model. Define $M_e(h)$ to be the **integer degree** in $(s,t)$ of
$$
                     p(t)-T_*(P,Q)
$$
restricted to $C_*(P,Q)$ in the bounded open Jordan domain. Use the standard complex orientation. This definition only requires that at the given gap no contact has $C$ on the curve. Multiple roots and connected sets of roots are counted on isolating neighborhoods.

Suppose now that the curve has no square in **any** order. All $M_e(h)$ are independent of $h$, by compactness on closed bands of gaps. Indeed at a triangle any collision would identify all three vertices, whereas the prescribed pair stays apart. The position of $C$ in the interior or exterior is locally constant on the compact triangle locus. Write $M_e$ for the constants. For $A=p(s),B=p(s+h)$ let
$$
 W=\operatorname{wind}_{s\in S^1}\big(\delta(D),\delta(C)\big)
$$
where $\delta$ is signed distance, positive inside. This winding is likewise independent of $h$.

**Claim.** The following signed identities hold, with $W$ odd.
$$
 \begin{aligned}
 M_x+M_{z'}&=-W,& M_z+M_{x'}&=W,\\
 M_x+M_y+M_z&=0,& M_{x'}+M_{y'}+M_{z'}&=0.
 \end{aligned}                                                     \tag{1}
$$
In particular $M_y=-M_{y'}$. For each of the two adjacent sides there is **exactly one** of the two orders with odd interior degree. That order works at every gap and on every odd-winding loop of directed chords. For example prescribe the forward gap from $A$ to $B$. In one fixed choice of the open arcs from $A$ to $B$ or from $B$ to $A$, there must be a hit of $D$ with $C$ interior. This statement also holds with the two added corners exchanged by reflecting the plane and reversing traversal.

Every nonzero degree gives a connected family spanning all gaps of the corresponding pair, by [A54 §4](suffix.md). Each odd class has a second gap coordinate of odd degree in its order by (1). The continua for the two projections may differ. No preferred lift of the interior as in [A58](chambers.md) is assumed.

## 2. Counting signed entries

Count crossings of the positive vertical axis for the signed-distance pair. A crossing with the first coordinate increasing contributes $-1$ to $W$. Its contact degree is $+1$. Indeed at a transverse smooth hit the determinant for the contact equation in $(s,t)$ is
$$
 \det(-D'(s),p'(t))=\det(p'(t),D'(s)).
$$
This has the sign of motion toward the interior, on the left of the positive tangent. The two possible locations of $t$ give $M_x$ and $M_{z'}$. Replacing $AB$ by $BA$ for the latter uses the complementary gap and translates the starting coordinate, preserving its orientation. This proves the first identity. For the second, use side $DA$ as the new base. Its added corners in the same convention are $C,B$. The crossing at the positive horizontal axis, with the second coordinate increasing, contributes $+1$ to winding. This proves the second identity.

At a fixed gap the two target corners cannot both approach the boundary arbitrarily closely by compactness. Approximate the traversal uniformly by smooth positive embeddings as in A54 §2. The signed distances converge uniformly on compact sets, by convergence of unsigned distances and stability of winding away from the trace. The target pair and contact equations preserve their degrees by isolation. For the smooth curve, translate the moving target under test by a sufficiently small generic vector to make all its boundary crossings transverse, using regular values of the two-variable difference map. No root crosses an end of the time ranges or reaches simultaneous contact. Thus the transverse calculation suffices. The two adjacent-sum formulas also hold at one specified base gap free of square hits, using the complementary threshold for the reversed order and measuring winding at the chosen gap.

The last two identities follow by applying the boundary degree calculation of A58 §3 to each order. Use the three chronological times as oriented coordinates. Cycling three entries preserves orientation. On a face $e=1-\epsilon$ the sign of the boundary orientation relative to $(s,t)$ is the same for each gap, since the chronological coordinates starting at $P$ are $(s,s+e,t)$. One may use the common equation $D-A-i(B-A)=0$ on all faces, since solving it for any third vertex changes the residual by a nonzero complex factor. The sum of the three degrees is zero over the integers. The loop version follows by deforming a loop of chords to repetitions of the standard gap circle, using an increasing split ratio on the complementary arc.

Oddness of $W$ is [Hugelmeyer's Lemma 1](https://arxiv.org/pdf/2301.01340#page=3), with the convention discussed in the depth argument. We give a second derivation that distinguishes the square orders omitted by a cyclic count.

## 3. A signed count of larger gaps

This computation works at one prescribed gap on a smooth regular embedding with no square hit on that face, even if squares occur elsewhere. The triangle order fixes the open arc $Q\to T\to P$ complementary to $e=PQ$. Count all labeled solutions with retained gap $e>h$, letting the time $\tau$ of $C$ range over the **whole** circle. The retained gap is measured after forgetting $C$, so $C$ may lie in that very gap. Use the square residuals
$$
 D-A-i(B-A),\qquad C-B-i(B-A)
$$
with four actual curve values and orient the domain by times in the order $Q,T,P,C$. The signed count equals $M_e(h)$.

To verify the formula, vary $e$ from $h$ to a value close enough to one that no contact remains. For such large $e$ all three times lie on an arbitrarily short arc of a regular embedding. Its secants in chronological order lie in a narrow cone, excluding right triangles. Use variables $(e,s,t,\tau,\rho)$ and equations
$$
 p(t)-T_*(P,Q)=0,\qquad p(\tau)-C_*(P,Q)-\rho V(P,Q)=0,
$$
where $V$ is the image of the vector $1+i$ under the linear part of the similarity to the contact frame. Use $0\le\rho\le R$ for $R$ large. This probe misses the other three vertices. On the starting gap face the signed degree in $(\tau,\rho)$ is the winding of the entire boundary about $C_*$, by outward ray intersection. Thus the product calculation of A54 §3 gives $M_e(h)$ in the coordinate orientation $(s,t,\tau,\rho)$. On the remaining contributing face $\rho=0$ the equations differ from the square residuals by an invertible complex linear transformation.

Both initial faces use the negative of the remaining coordinate orientation. Hence $M_e(h)$ is the negative of the square count in $(e,s,t,\tau)$. The permutation and shear to the times $(s+e,t,s,\tau)$ of $Q,T,P,C$ have determinant $-1$, proving the stated sign. Compactness and exclusion of the other faces justify the calculation by degree without a transversality requirement.

## 4. Six orders in a short interval

Assume again that the original curve has no square. Use a sufficiently close smooth conformal approximation as in A54 §2. Every square on it, in any order, has its parameters within some arc shorter than $1/4$. Otherwise a convergent subsequence would give a genuine square or collapse on the limiting curve, both impossible for such a sequence. Read the four times chronologically starting just after the unique long gap, and rotate the geometric labels to start that reading at $A$. Use the following signed degrees in this chronological coordinate order.
$$
\begin{array}{c|rrrrrr}
 \text{reading}&ABCD&ABDC&ACBD&ACDB&ADBC&ADCB\\\hline
 \text{degree}&P_0&u&v&w&q&N
\end{array}
$$
These are degrees on compact isolated parts of the labeled zero set. Each short square orbit has exactly one such labeling. Along a sufficiently close smooth approximation tail the six integers stabilize. On any compact subinterval of smooth stages there is uniform exclusion of collapse by the narrow secant cone and the long-gap choice cannot change along the zeros.

A54 §2 gives $P_0$ odd, by continuing the positive cyclic quotient count to a noncircular ellipse. The same argument gives $N$ even since the ellipse has no negatively ordered square. The labeled component with chronological cyclic order $A,C,B,D$ has total signed degree zero, also by continuation to the ellipse. Each noncyclic orbit has just one labeling in that component. Its four choices of starting position read $ACBD,ADBC,ACDB,ABDC$ after renaming. The signs alternate because rotating four time coordinates reverses orientation. Geometric relabeling preserves the target orientation since the two complex residuals transform by an invertible complex linear map. Thus
$$
 v-q+w-u=0.                                                         \tag{2}
$$

Evaluate the six contact degrees of the original curve at gap $1/2$. They agree with those on the close approximation by isolation. On the square face of §3 the condition $e>1/2$ means that the chronological triple after the long gap is $Q,T,P$. Insert $C$ into the four possible slots, numbered $j=0,1,2,3$ from the left. Each insertion contributes $(-1)^{3-j}$ times its chronological degree since the count of §3 places $C$ last. This gives
$$
\begin{array}{c|c|rrrr|l}
 e & QTP & 0&1&2&3&M_e\\\hline
 z  & ABD & -w& v&-P_0& u& -w+v-P_0+u\\
 x  & BDA & -q& P_0&-v& w& -q+P_0-v+w\\
 y  & DAB & -P_0& q&-u& P_0& q-u\\
 z' & ADB & -v& w&-N& q& -v+w-N+q\\
 x' & DBA & -u& N&-w& v& -u+N-w+v\\
 y' & BAD & -N& u&-q& N& u-q
\end{array}                                                         \tag{3}
$$
For example $CDAB$ and $DABC$ in the third row are different geometric labelings giving the same positive reading. Their contributions cancel. In particular
$$
 W=-P_0+N+2(v-w),\qquad W\equiv-P_0+N+2M_y\pmod4
$$
by (1)–(3). This proves the parity assertion independently and shows which signed contributions can change winding beyond its parity.

## 5. Polygonal comparison and the small-bend issue

The [exact checker](../ORDERS.md) compares the two sides of §3 for polygons. Here is why a gap close to one still gives zero interior degree, although it can have many triangle contacts.

At any gap the degree without the inside condition is zero. In the coordinate frame of the complementary chord $Q\to P$, the moving arc has ends 0 and 1 and is tested at a fixed nonreal point. Both boundary circles of the parameter cylinder have constant residual, so the degree vanishes. For a sufficiently short complementary arc a contact must be on two incident edges. All points involved, including the predicted $C$, lie in a neighborhood of the bend where only the incident edges matter. One can choose a common shortness bound since the polygon is finite.

Normalize the square to $0,1,1+i,i$ and write $L$ for the bend on the arc $Q,T,P$. Then
$$
 L=Q+\lambda(T-Q)\quad\text{or}\quad L=P+\lambda(T-P),\qquad \lambda\ge1 .
$$
In either case the signs of the two determinants testing the left sides of the incident lines are given by direct substitution.
$$
\begin{array}{c|rrrrrr}
 QTP & BDA & ABD & DAB & ADB & DBA & BAD\\\hline
 \det(L-Q,C-Q) & -&+&+&-&+&-\\
 \det(P-L,C-P) & +&-&+&+&-&-
\end{array}
$$
For the first three columns the bend is convex and the local interior is the intersection of the left half-planes. For the last three it is reflex and the interior is their union. Thus the inside indicator is constant for each column across all short contacts. Multiplying the unrestricted degree by that constant gives zero. The larger-gap prism therefore applies. In particular a short complementary arc need not exclude triangles individually.

For an isolated square in open edges the sign comes from a linear determinant. At vertices the incident parameter orthants can give several contributions or none. Split at the vertices, displace the four-dimensional residual target slightly in a generic direction, and sum signed preimages in the resulting cones with the original parameter orientations. This computes the local degree by additivity and invariance under small target changes. The guide describes how the checker selects a regular rational direction and when it leaves the comparison inconclusive.

The five-edge example at forward $AB$ gap $13/20$ gives interior degree $+1$ in **both** orders. Its larger-gap contributions involve noncyclic squares. On a polygon with squares elsewhere the two degrees can depend on the chosen gap. The restriction in §1 is a necessary condition for a square-free curve. It does not exclude either choice of the fixed odd order.
