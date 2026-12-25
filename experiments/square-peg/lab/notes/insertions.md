# A62 · Signed square counts by insertion arc

Status: Proof draft

The integer table of [A60](orders.md) counts the interior contacts of a hypothetical square-free Jordan curve. We separate the three arcs where the missing vertex can be inserted. This also applies to contacts with the missing point **outside** the Jordan domain.

Use the positive traversal and the unit model $A=0,B=1,C=1+i,D=i$. Use $x,y,z$ for the successive gaps of $ABD$, and $x',y',z'$ for those of $ADB$. For any one gap $e$ prescribe its length. For any arc $j$ of the same triangle order, including $j=e$, let
$$
     k_j=\operatorname{wind}_C(\text{arc }j+\text{straight return}),
     \qquad n_{je}=\deg_e[k_j].
$$
The bracket means to weight each part of the signed contact degree by the indicated locally constant integer. The straight return misses $C$. Adding the three returns contributes zero since $C$ is strictly outside the triangle $ABD$. Therefore $\sum_j n_{je}=M_e$.

**Claim.** Suppose there is no square, in any order. Suppose also that each nonsupport arc fails all three convex tests of [A61](supportarc.md), for example if their diameters are at most a sixth of the whole diameter. Alternatively suppose there are three distinct points with supporting wedges of aperture at most $\pi/2$. Then the only possible nonzero entries are
$$
                       n_{yx}=-W,\qquad n_{yz}=W.
$$
On sufficiently close smooth conformal approximations **all** signed counts of A60 rooted at the long gap vanish except the positive cyclic one $P_0=-W$. The same vanishing holds separately on every full four-point lift other than the distinguished positive one. In particular the signed degrees of the two side states $X,Z$ of [A58](chambers.md) vanish at all three gaps.

## 1. Three arcs and six gaps

Intersect arc $j$ with the ray $C+\rho(1+i)$ for $\rho>0$, with the sign of [A56](fiber.md). This computes $k_j$, since the straight return misses the ray. A nonzero count puts $C$ strictly inside $K=\operatorname{conv}\Gamma$ by the triangle formed by $B,D$ and a ray hit. This remains true for a nonzero signed ray count on just one lift.

Use the prism of A60 §3 with $\tau$ confined to $j$. Its ends are triangle vertices, which cannot hit the probe. Every count at a fixed retained gap therefore equals the signed count of larger retained gaps on the smooth approximation, with $C$ inserted in $j$. The passage to the approximation uses compactness at the fixed gap. In particular a triangle hit at the base of the ray there would limit to a square. The degree factorization uses the same isolating neighborhoods and perturbation of the first residual as in [A54 §3](suffix.md). On the square face the coordinate order is $Q,T,P,C$ for retained gap $P\to Q$.

Use the threshold $1/2$ on a sufficiently close approximation, so each square has its times in an interval shorter than $1/4$. In the chronological reading from just after the long gap, insert $C$ in the list $Q,T,P$. The two outer slots both contribute to the retained arc $e$ and have opposite orientation signs. The two inner slots contribute to the two uncut-gap comparisons, with signs $+,-$ in that order. Thus A60 (3) gives the following table. Each row is indexed by the **gap** fixed and each column by the **arc** tested.
$$
\begin{array}{c|rrr}
 e\backslash j &x&y&z\\\hline
 x&-q+w&P_0&-v\\
 y&-u&0&q\\
 z&v&-P_0&-w+u
\end{array}
\qquad
\begin{array}{c|rrr}
 e\backslash j &x'&y'&z'\\\hline
 x'&-u+v&N&-w\\
 y'&-q&0&u\\
 z'&w&-N&-v+q
\end{array}                                                     \tag{1}
$$
For example when $Q,T,P=D,B,A$, insertion between $D,B$ gives the negative cyclic reading. Insertion between $B,A$ gives $D,B,C,A$ with a minus sign. Renaming by rotation gives $A,C,D,B$, whose charge is $w$.

Each column sums to zero by $v-q+w-u=0$. This also follows directly from the end sum for triangle contacts with locally constant weights. In particular the diagonal-arc counts $n_{yy}$ and $n_{y'y'}$ vanish even without the convex hypotheses.

## 2. Removing a negative triangle

Fix an insertion arc for the negative chronological order. Refine the contact class by the angle increments of A61 §1 and the signed ray count. For each nonzero weight the missing corner is strictly inside $K$. Some fixed vertex $E$ has a nonprincipal angle, since the three increments sum to $\pi$ and the three principal angles sum to $-\pi$. It stays off all supports. Refine by its nonsupport component. Under the geometric hypotheses the argument of A61 Sections 2–4 forces every end degree of this refined class to vanish. Indeed that argument needs the fourth point strictly inside $K$ only, including for the wedge test.

Consequently the whole second table is zero. Its off-diagonal entries give $N=w=u=q=0$ and the end sum gives $v=0$. The first table gives the asserted answer, including $P_0=-W$ by A60. We next exclude cancellation between different lifts.

## 3. Keeping one four-point lift at a time

Fix an entire ordered four-point class. Use ordered configurations modulo direct similarities, with paths starting from chronological configurations on a positive circle. This is the universal cover construction of A56 §3, with times always listed in chronological order, even for a geometrically noncyclic square. The strictly convex positive configurations in that order are contractible. Changing the starting time cyclically transports the chosen copy of this set to itself. Permuting the geometric labels changes only which final normalized square is under test. We use one deformation throughout, so that forgetting any point projects to the corresponding triple lift.

When a vertex is omitted, take the resulting triangle sheet and the prescribed arc of insertion. Over this sheet, the fiber of the four-point cover at the fixed triangle shape is the universal cover of the plane punctured at the three vertices, as in A56 §3. Use the ray from the point above $C$ prescribed by the full class. At a ray hit compare its lift with the four-time lift on the chosen arc. The count is locally constant at triangle contacts. On compact gap bands the projected hits avoid the three punctures, the ray origin and infinity. The matching condition is relatively open and closed on the coincidences, by local covering charts. The same isolation works on the mixed prism up to its square face, including the ray origin on that face. This proves the arc comparison of §1 separately for the selected full class. On a negative triple the vanishing proof of §2 applies unchanged.

For a fixed chronological square order call a gap **uncut** in a deletion if neither of its two endpoints is deleted. Its signed contribution with that gap long is then a single inner slot of the mixed comparison. Thus any such rooted count with a negative deletion vanishes individually, up to the irrelevant coordinate permutation sign. In applying this rule rotate the geometric labeling to make the deleted point $C$.

* In the negative cyclic order every deletion is negative.
* For a noncyclic order rotate labels and start time to write $A,C,B,D$. Deleting $D$ gives the negative triangle $A,C,B$, covering the gaps $AC,CB$. Deleting $A$ gives $C,B,D$, also negative, covering $CB,BD$. For the fourth gap use the total degree of this fixed labeled noncyclic class in a fixed time order. It is zero by smooth deformation to the ellipse as in A60 §4. The lift restriction is clopen throughout the compact square locus of that deformation, where no root condition is imposed. Since the other three pieces vanish, the last does too.

Finally suppose the order is positive cyclic but the four-point lift is not distinguished. Delete any one vertex and use the corresponding ray calculation. If the retained triangle is unmarked, A61 §1 supplies a vertex off all supports, either by a nonprincipal angle or by the slit-plane argument. If marked, the point prescribed over $C$ for the suffix has nonidentity word by A56 §3. A letter in the word again forces that vertex off every support. Indeed use the comparison loop of A56 §2 at an outward diagonal hit. The cut from a supporting vertex directly away from $C$ misses this loop since $C$ is strictly inside $K$. Thus the same convex argument applies. Every gap is uncut in some deletion, completing the proof for each lift.

In A58 the signed ray count on the preferred $x$ line is $-1$ in $X$ and zero otherwise. The corresponding statement holds for $z$ and $Z$. Each mixed count on one of these two lines uses only noncyclic squares on the square face, with its full lift specified by the preferred disk. To see that the class is fixed, start on the marked triangle's reference circle, with the inserted point on the chosen circular arc. Move that point to $C$ through the disk. The resulting lift is exactly the comparison with the preferred line, by the fixed-triangle deformation of A56 §3. Hence both signed state degrees vanish. This strengthens the statement about actual interior degrees because these states may also occur with $C$ exterior.

## 4. A finite comparison

For polygons at a single threshold the prism still works when the prescribed gap is free of squares for the chosen order. At retained gap near one, both short arcs close to loops with winding zero about $C$. Each is straight or consists of two edges. If the bend follows $T$ on $Q,T,P$, it is $T+a(T-Q)$ with $a\ge0$. For $C$ to be in the triangle of $T$, that bend and $P$, it would have to be
$$
            C=T+b(T-Q)+c(P-T),\qquad b\ge0,\quad 0\le c\le1,
$$
with $c=1$ possible only at $P$. The three parallelogram possibilities for $C$ give $(b,c)=(1,1),(-1,-1),(-1,1)$, excluding membership. The bend before $T$ is handled by exchanging $P,Q$. Thus the long arc has the whole interior weight, constant for short bends as in A60 §5, and its total degree also vanishes there.

The [checker](../INSERTIONS.md) therefore compares eighteen signed integers when all six gap tests are defined and the polygon square list is finite. On the five-edge sample at gap $1/10$ the $y$ row has entries $-1,0,1$. The cancellation in the interior degree conceals the two nonzero side entries. The short-square assumption used to derive (1) is absent from this finite example.
