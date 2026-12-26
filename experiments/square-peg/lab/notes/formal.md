# A80 · A signed control for the diagonal parity

Status: Proof draft

**Claim about the equations.** The signed rooted and insertion identities, angular support tests, side cuts and diagonal balances below admit a solution with $y[G]$ odd and both common-index side totals in [A74 (9)](bridge.md) zero. It uses just one noncyclic four-point lift in addition to the distinguished positive one. At twist $-1$ one cyclic list also passes the winding and reduced observer tests of §§5–6, including the two-sheet bound of [A79](charged.md).

This is a formal control. We realize individual lift data on Jordan disks and then assign signed multiplicities. There is no construction of a curve carrying those multiplicities simultaneously.

## 1. A realizable angular sheet

Use $A=0,B=1,C=1+i,D=i$ as geometric labels. For the noncyclic sheet use **chronological order $A,C,B,D$**. Take $\gamma=\beta_{AB}=0$ and the following forward directions with starts in the indicated lap:
$$
 \beta_{AC}=\pi/4,\quad \beta_{AD}=\pi/2,\quad
 \beta_{BC}=\pi/2,\quad \beta_{BD}=3\pi/4,\quad
 \beta_{CD}=\pi+2\pi k.
$$
In particular $\beta_{BC}$ uses $C$ on the next lap. The integer $k$ can be arbitrary. The reverse directions follow by adding or subtracting $\pi$ as in [A65](common.md).

These lifts occur on an ordinary Jordan curve. Start with the positive polygon
$$
 A,C,B,(2,1/4),(2,2),(0,2),D,A.
$$
Read the angles directly at $k=0$. In particular viewed from $C$ the arc from $B$ to $D$ turns through $3\pi/2$ from the downward ray to the leftward ray. From $A$ and $B$ the displayed directions are principal since both points are supported. The implied forward angles at $D$ are principal as well. Apply an ambient isotopy rotating the closed disk of radius $1/2$ about $1/2+i$ through $2\pi k$ and tapering the rotation continuously to zero at radius $7/10$. It changes only the $C,D$ direction among the listed angles, since the moving points stay in a disk missing $A,B$. The endpoint positions are unchanged. Both $A$ and $B$ retain supporting lines. In particular one may choose a slightly sloping line through $B$ with all three other vertices strictly on its interior side. Denote the resulting **full** lift by $F_k$. No identification of full lifts by angle data is being assumed.

For $k\ne0$ the two vertices $C,D$ both fail a support test when their full four-point data are used. The directions at $C$ toward $B$ and $A$ still differ by $7\pi/4$, so $C$ cannot be supported. At $D$ the directions to $A,B$ are fixed and that to $C$ acquires $2\pi k$.

## 2. Root charges and signs

In the notation of [A60](orders.md) set
$$
              P_0=-1,\quad u=w=+1,\quad v=q=N=0.
$$
Use the distinguished positive lift for $P_0$. Both noncyclic contributions are on $F_k$, with geometric labels returned to the initial convention before comparing lifts. The root following the long gap is $D$ for $u$ and $B$ for $w$. Indeed the chronological lists $D,A,C,B$ and $B,D,A,C$ become $A,B,D,C$ and $A,C,D,B$ on rotating the geometric names. Their signs are both $+1$ in their respective rooted coordinate orders. In the single time order $A,C,B,D$ their signs are opposite, so even the zero total **on this one noncyclic lift** holds.

The signed table A60 (3) yields
$$
 (M_x,M_y,M_z)=(0,-1,1),\qquad
 (M_{x'},M_{y'},M_{z'})=(-2,1,1),\qquad W=-1 .
$$
The $M$ subscripts use A60's convention. For [A72](prism.md) the full contributions are below. The original geometric names in the first column specify $(U,P,Q,R)$. The same ordered triangle with $R$ omitted is used for all three columns of its row.
$$
\begin{array}{c|c|c|rrr}
 &\text{sheet}&(a,b,c,d,n,g)&x&z&y\\\hline
 K&\text{positive}&(0,0,0,0,0,0)&1&-1&0\\
 M=(A,B,C,D)&F_k&(0,0,-1,k,0,1)&-1&1&0\\
 L=(B,C,D,A)&F_k&(0,0,k,0,1,1)&-1&0&1\\
 T=(D,A,B,C)&F_k&(0,k,0,0,0,0)&0&1&-1
\end{array}                                                     \tag{1}
$$
Omitting $B$ from $F_k$ contributes zero. In $K$ the positive labelings have been aggregated. All four rows sum to zero across gaps. All nonzero gaps for the noncyclic sheet are incident to the same supported vertex $B$.

Here is a check of the gap signs without an angular calculation. In A60 the triangle labels corresponding to $(U,P,Q,R)$ are $(A',B',D',C')=(P,Q,U,R)$. When $g=0$, the three readings $(x,z,y)$ of A72 are $(M_z,M_x,M_y)$ of A60. For $g=1$ they are $(M_{x'},M_{z'},M_{y'})$. At a given retained gap the endpoints in the chronological triple must be the last and first vertices after omitting $R$ from the rooted list. The insertion sign when $R$ occupies slot $j$ starting at zero is $(-1)^{3-j}$. In $M$ the remaining lists for roots $B,D$ are $B,A,C$ and $A,C,B$ in order, with $D$ in slots $1,0$. The first is the gap $CB$, hence $z$ with sign $+$, and the second $BA$, hence $x$ with sign $-$. In $L$ the lists are $B,D,C$ and $D,C,B$, with $A$ in slots $2,1$, giving $x=-1,y=1$. In $T$ the lists are $B,D,A$ and $D,A,B$, with $C$ in slots $3,2$, giving $z=1,y=-1$. For the omission of $B$ both lists coincide and the slots $0,3$ have opposite signs. The labels in (1) follow from §1 and A74 §2, advancing the starting times on crossing the time seam. For example $\beta_{CB}=-\pi/2$ in $M$ gives $c=-1$. For $L$ the start at $C$ is one lap later, giving $\beta_{CA}=5\pi/4+2\pi$, hence $n=1$.

For the insertion-arc refinement, the arc receiving $R$ joins the cyclic predecessor and successor of its slot. In A60 coordinates the resulting two matrices of [A62 (1)](insertions.md), with prescribed gap indexing rows and insertion arc indexing columns, are
$$
 \begin{pmatrix}1&-1&0\\ -1&0&0\\0&1&0\end{pmatrix},\qquad
 \begin{pmatrix}-1&0&-1\\0&0&1\\1&0&0\end{pmatrix}.
$$
Indeed the positive row $K$ puts the omitted vertex in the diagonal arc for every rotation. For $M,L,T$ the deletion puts it respectively in $x',z',x$ in A60 coordinates. This gives the displayed matrices using (1).

## 3. Side and diagonal readings

Write $V=(0,0,k+1,1)$. Applying (5) of A74 gives
$$
 \begin{array}{c|cc|cc|c}
 &\lambda_x&\lambda_z&X&Y&G\\\hline
 K&0&0&0&1&1\\
 M&0&V&k&0&1\\
 L&V&(-k-1,-k,-k,-k)&0&1+k&0\\
 T&(k,0,0,0)&0&-k&1&1
 \end{array}
$$
The $z$ reading in $L$ and the $x$ reading in $T$ are unused. In particular the first two $x$ contributions cancel at zero, as do the $K,T$ contributions to $z$ there. The remaining totals are
$$
                   x[V]=-1,\qquad z[V]=1,\qquad y[G]=-1.
$$
Here $y[G]$ means the signed total before reduction modulo two. At $V$ the two side windings are $1,k+1$, unequal for every nonzero $k$. All common-index side degrees in this table then vanish, including the class of four zero defects. The parity in A74 (10) holds through the diagonal term.

For every integer cut $q$ of A65, the $M$ term in $x[0]$ and the $T$ term in $z[0]$ are both selected exactly for $q\le k$. The $L$ term in $x[V]$ and the $M$ term in $z[V]$ are both selected exactly for $q\le0$. In fact A74 (1) gives upper cut thresholds $r+p+X-Y$ for $x$ and $r+p+Y-X-1$ for $z$. The positive row $K$ alone has threshold $-1$ with weight $+1$ and threshold $0$ with weight $-1$. Thus all the extra terms cancel at every cut, leaving exactly the distinguished positive contribution $m(0,0)=1$ modulo two with every other $m$ zero. This agrees with the square-side rotation calculation since $F_k$ is neither positive nor negative cyclic. In particular the example respects both cut parities of A74 (8).

To assign the formal strict diagonal component labels, take $L,T$ on transposed components. Their four defects are $(0,0,k,0)$ and $(0,k,0,0)$, exactly interchanged by reversal. Their $y$ totals are opposite. Give $K,M$ separate labels with $y=0$ and unused transpose labels. This meets the A72 equations. The $L$ contact has a buried right angle, with $g=1,n=1,a=0$. The $T$ contact passes $G$. In either orientation the additional depth/strip restriction of A74 still has to be met geometrically.

## 4. Full-lift checks

These formal charges can be decorated more finely than by the angles. For each row take the square on the specified deformation sheet. Perturb the boundary in a small disk about its omitted vertex $R$, keeping the three other vertices fixed, first to leave the fixed point $R$ just inside and then just outside. A Jordan chart straightening the local arc supplies these perturbations. The support at $B$ is preserved for each nonzero noncyclic row by using the strict supporting line in §1. The deformations through the original square give consistent labels on opposite sides of this crossing.

Assign the inside contact the signed vector in (1), and the outside contact its negative. This cancels the bare triangle degrees on every lift upon forgetting the omitted point. On any one prescribed insertion arc and full four-point lift, the change in signed outward probe count is $+1$ on the arc and lift of the omitted vertex and zero elsewhere. Indeed the difference of the two counts is localized by the compact probe homotopy to the one coincidence at the ray origin. It has sign $+1$ from exterior to interior by ordinary winding. All the other arc-and-lift restrictions persist by isolation. This gives exactly the insertion table from the two rooted readings even when all the other ray intersections in the two models are retained. In the omission of $B$ the two contributions cancel on the same arc and lift. For $K$ one can use the usual circle with a small perturbation at the omitted vertex. This construction uses actual local states, so the pointwise restrictions on preferred ray counts and lifted disk chambers are obeyed by the individual states. Distinct local states are being combined as formal multiplicities.

Inside the strict diagonal configuration with endpoints $B,D$, the two contact decorations $L,T$ agree after transposition as limits from the same local model. Move both $A,C$ just inside by disjoint small boundary perturbations. Likewise the two copies of the nonzero side tuple $V$ come from the same local model with side $BC$, on moving both $A,D$ just inside. Thus these pairings also agree at the level of classes of decorated disks.

For the zero side tuple we need a weaker comparison, allowing both targets to move in the interior and the boundary to deform. The $M_x,T_z$ sides are both $AB$. The corresponding interiors with $C,D$ pushed inside agree with the preferred class in this comparison. At $k=0$, lower the inward notch at $C$ slightly and push the boundary left near $D$, so both points are interior. Move the shortened notch tip a little to the left and then flatten it into the open segment $AB$, without meeting either interior point. The outer path may be deformed to a convex enclosing arc through the same endpoints, leaving $C,D$ interior. For example keep the top and the segment from $B$ to $(2,1/4)$ and replace the left side by two segments through a point $(-\varepsilon,1)$, $0<\varepsilon<1/4$. This encloses both points and is convex after flattening. For the preferred model enlarge the square's circumdisk by replacing it with the disk through $A,B$ centered at $1/2+i$, moving the center vertically and keeping $A,B$ on the circle. Both $C,D$ are interior immediately. Intersect with the half-plane above a horizontal line rising from below this disk to $AB$. Now interpolate convex enclosing domains by Minkowski sums, keeping $A,B$ on their bottom supporting line and $C,D$ inside. Radial projection from a common interior point gives a continuous parametrization of these boundaries. For general $k$ begin in a large convex domain above $AB$ whose interior contains the disk swept by the two targets. Rotate those targets $-k$ full turns inside it first. Pass to the enlarged untwisted model with targets in their original positions, then perform the twist of §1 on the entire decorated disk. The two motions of the target configuration relative to $A,B$ cancel as paths in the configuration space. Equivalently, the extra $k$ turns are in the image of the fundamental group of the ordered pair of interior points in the starting disk, hence invisible when interior positions are freely chosen. This last statement concerns the weak side class allowing both targets to move inside. It does not identify the full square lift with a positive cyclic square.

## 5. A cyclic order control

For $k=-1$ there is even a formal cyclic reading with matching ordinary inside and exterior indices throughout. Use a subscript $x,z$ for the contact type, and a bar for the negative-vector companion in §4. Read
$$
 K_x,\ M_x,\ \overline T_z,\ \overline M_x,
 \ M_z,\ L_x,\ \overline M_z,\ \overline L_x,
 \ T_z,\ K_z,\ \overline K_x,\ \overline K_z.                   \tag{2}
$$
This is a circuit in the four quadrants of $(\delta(D),\delta(C))$, entering the indicated target when the recorded sign is positive. Its winding is $-1$. To check also the observer readings on the intervening intervals, at a boundary contact subtract one from the inside reading to get the exterior reading if the contact is on the forward arc, and subtract zero if on the return. This follows from the full Jordan winding, since the complementary arc misses the contact and the straight returns miss it. The same rule applies to the omitted vertex when moved to the exterior in §4. In (2) the successive pairs of ordinary winding numbers immediately **after** each letter, in side order $D,C$, are
$$
 (0,0),(0,-1),(0,-1),(0,0),(1,0),(1,-1),
 (0,-1),(0,0),(0,0),(0,0),(0,0),(0,0).
$$
The successive quadrants are
$$
 ++,\quad +-,\quad --,\quad -+,\quad ++,\quad +-,\quad --,\quad -+,\quad ++,\quad -+,\quad --,\quad +-.
$$
Both values agree with the incoming readings at the next letter, including across the seam. In fact the first eight steps make two clockwise turns and the last four make one counterclockwise turn.

**Why this twist?** Among all permutations of these letters, $k=-1$ is forced if the states match cyclically and the common-index totals vanish. The four $V$ letters $M_z,L_x,\overline M_z,\overline L_x$ have the following states as their starts, and the same set as their ends, by the subtraction rule above.
$$
 (-+,0,k+1),\quad (++,1,k+1),\quad (+-,1,k),\quad (--,0,k).
$$
The other eight letters use only states with first winding zero. Among those states the $-+$ quadrant has second winding zero, and the $--$ quadrant has second winding $-1$ or zero. The two groups are therefore disconnected unless $k=-1$ or $0$. For $k=0$ the two windings at $V$ coincide, so it contributes to the common-index totals. This argument uses the specified multiplicities and allows no additional cancelling pairs. No continuous choice of contacts on an actual curve is implied.

## 6. Angular labels of reduced observer lists

There is no immediate contradiction from the abstract reduced cycles either. Use the two diagonal projections $T_+,T_-$ of [A67](observer.md) and [A68](itinerary.md), and the two side projections $B_-,B_+$ of [A71](balance.md). Read $x$ for $T_+,B_-$ and $z$ for $T_-,B_+$. In each projection give each row one label shared with its bar, except for a single row which we split into two labels. Split $K$ for both diagonals, $L$ for $B_-$ and $T$ for $B_+$. Use transposition to identify the two diagonal lists. Delete adjacent equal labels with opposite signs, also at the cyclic seam. From (2) one gets
$$
 \begin{array}{c|cc}
 T_+&K^+&\overline K^-\\
 T_-&K^-&\overline K^+\\
 B_-&L^-&\overline L^+\\
 B_+&\overline T^-&T^+
 \end{array}                                                    \tag{3}
$$
For example the $x$ subsequence is $K^+,M^-,\overline M^+,L^-,\overline L^+,\overline K^-$. The $z$ subsequence is $\overline T^-,M^+,\overline M^-,T^+,K^-,\overline K^+$. Thus the two diagonal lists have opposite degrees under transposition. Both side lists are nonzero as required by [A76](rightloop.md) in the presence of nonzero $y$.

For each row use ordered endpoints $S,T'$ and observer $Z=S+\lambda(T'-S)$ at the boundary limit from inside. Write $(h,e_S,e_{T'})$ for the winding sheet and two endpoint defects of A79. They are
$$
 \begin{array}{c|c|c|ccc}
    &(S,T',Z)&\lambda & h&e_S&e_{T'}\\\hline
 T_+ &(U,Q,P)&(1-i)/2&1+c-a&a&c\\
 T_- &(Q,U,P)&(1+i)/2&a-c&c&a\\
 B_- &(P,Q,U)&i&g-a&a-c-g&-c\\
 B_+ &(P,U,Q)&-i&1-g-c&c+g-a&-a
 \end{array}                                                    \tag{4}
$$
Indeed the endpoint defects subtract the base directions and the principal arguments of $\lambda,1-\lambda$, respectively. In the lap from $U$, setting $\gamma'=\beta_{UQ}$ gives
$$
 \beta_{PU}=\gamma'+3\pi/4+2\pi a,\qquad
 \beta_{PQ}=\gamma'+\pi/4+2\pi(c+g).
$$
The other endpoint differences use $\beta_{QP}=\gamma'+5\pi/4+2\pi c$ and $\beta_{UP}=\gamma'-\pi/4+2\pi a$ with $\beta_{QU}=\gamma'+\pi$. Both terms of a difference advance equally if the corresponding start advances a lap. Finally $h=\mathbf 1_{\Im\lambda<0}+e_{T'}-e_S$ by A79 §2, proving (4).

At $k=-1$ the surviving pairs in (3) have identical triples within each pair. In the order shown these triples are
$$
                 (1,0,0),\quad (0,0,0),\quad (1,0,1),\quad (1,0,0).
$$
All angular indices of charged labels are therefore in $\{0,1\}$. Even before cancellation the $x$ rows $K,M,L$ have diagonal indices $1,0,0$ and side indices $0,1,1$. The $z$ rows $K,M,T$ have diagonal indices $0,1,0$ and side indices $1,1,1$. In the exceptional $B_-$ pair the nonzero last defect requires the second endpoint to be buried. In the individual $L$ model that endpoint is $D$ and the supported observer $B$ occurs between $C,D$ on the forward arc, consistent with $h=1$.

## 7. Scope of the control

The control gives no realization of the full root table on one approximation, no geometry of the nonzero observer components over all interior points and no simultaneous lift of the formal matching paths to one chord cylinder. In particular the required side component over the buried right vertex of $L$ must still meet the localization of [A78](localize.md). The projection and collapse conditions in A79 §3 are also geometric. Neither follows just by assigning two abstract labels of opposite charge.

The [exact checker](../FORMAL.md) reconstructs the signed tables, tests all integer cuts by their jumps and checks the cyclic and angular readings above. It uses no geometric realizability oracle.
