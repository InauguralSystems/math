# A102 · A balanced family of inscribed parallelograms

Status: Proof draft

Let $p$ be any positive Jordan traversal of period one. Take distinct times in cyclic order, writing $A,B,Y,Z$ for the corresponding points and $a,b,c,d$ for their successive positive gaps of sum one. Put
$$
 u=a+c,\quad J(A,B,Y,Z)=(B,Y,Z,A),\quad F=A+Y-B-Z .
$$
Call configurations with $F=0$ parallelograms, allowing collinear ones with four distinct corners. The following family is obtained directly on the Jordan curve. It does not require smooth approximation or a square count.

**Claim.** There is one compact connected set $K$ of inscribed parallelograms at $u=1/2$, invariant under $J$. In this set every point of the curve occurs in each of the four roles. Either $K$ contains a square in positive geometric order, or $K$ contains both a nonsquare rectangle and a nonsquare rhombus, each in positive geometric order. In the latter case the logarithmic shape on $K$ surrounds the square in the sense of §3.

**Further claim.** If the curve has no square in positive cyclic order, one connected family of parallelograms has the following property at **every** $0<u<1$. Its slice at $u$ contains a compact connected set on which the logarithmic shape surrounds the square. On that same set there are positive rectangles with either side longer and positive rhombi with $A$ acute or obtuse. The intermediate parallelograms may be collinear or negatively oriented.

Moreover a connected family consisting solely of acute-at-$A$ positive rhombi spans the full range of $u$. On it all three forward gaps from **one fixed corner** to its three companions span $(0,1)$. This last family is obtained separately.

The distinction between one half and general $u$ matters. On the example in the [polygon checker](../HALFTURN.md) the half slice has both shapes. The one-third slice has a positive rectangle and no positive rhombus. The polygon itself has squares.

## 1. The compact slices

On $F=0$ write $e=B-A$, $f=Z-A$, so $Y=B+f$ and the shape parameter is $w=f/e\in\mathbb C\setminus\{0,1,-1\}$. We have $J(e,f)=(f,-e)$. On every compact band of $0<u<1$ the parallelogram locus is compact. If $a$ or $c$ tends to zero then both corresponding side lengths tend to zero. By injectivity of the limiting traversal both gaps have limits in $\{0,1\}$ after a subsequence, impossible since their sum stays in a compact subinterval of $(0,1)$. Use $b+d=1-u$ for the other two sides. This also works in a compact deformation through embeddings.

For convenience make one clopen selection, meaning a relatively open and closed part of the solution set. Use a continuous real lift $\beta_{PQ}$ of the secant direction from the time at $P$ to a later time at $Q$ less than one lap away. Simultaneous translation of the times by one adds $2\pi$, and $\beta_{QP^+}=\beta_{PQ}+\pi$ where the plus advances one lap. These identities hold on a positive circle and persist under an embedding deformation to the given traversal. Such a deformation follows from Jordan–Schoenflies and the Alexander trick, matching the boundary clock. The lift exists continuously through the deformation on the real strip of these pairs.

Start the four times on the lap from $A$, so the last edge ends at $A^+$. Keep
$$
 \beta_{YZ}=\beta_{AB}+\pi,\qquad
 \beta_{ZA^+}=\beta_{BY}+\pi.                                    \tag{1}
$$
Opposite sides are negatives, hence these are clopen conditions on $F=0$ even during the deformation. They are invariant under $J$ and hold on all parallelograms of the circle. Write $X_u$ for the selected compact locus.

## 2. A clock degree at one half

For fixed $u$ the domain has coordinates $s\in\mathbb R/\mathbb Z$ for $A$, $0<a<u$, $0<b<1-u$, with $c=u-a$ and $d=1-u-b$. Quotient by the free half-turn $J^2$. The complex equation $F=0$ descends unchanged. For a circle-valued function $g$ on $X_u/\langle J^2\rangle$ denote by $I_u(g)$ the mod-two degree of
$$
                          (F,g)\quad\text{at }(0,1)
$$
on that quotient of the three-dimensional domain, restricted to the selected zeros. Work on a relatively compact isolating neighborhood, extending $g$ a little if needed by extending its two coordinates and normalizing. The result is independent of the extension, since two extensions agree on the selected locus and are homotopic on a small neighborhood. One may replace $1$ by any phase. The same definition works on a clopen portion of the selected locus.

We use three elementary facts. The index is additive over clopen partitions. Also $I_u(g_1g_2)=I_u(g_1)+I_u(g_2)$ modulo two. Finally multiplying $F$ by a continuous nowhere zero complex function does not change the index. To see the last two, perturb $F$ slightly and smoothly to be transverse to zero on the isolating neighborhood, keeping the frontier free of zeros. On its compact zero circles the index is the sum of winding numbers of the phase modulo two, by local product coordinates. Multiplication by a smooth nonzero factor preserves these regular zero circles and their transverse coordinates up to orientation-preserving linear changes. Continuous factors follow by approximation. These arguments use smoothing of functions on a finite dimensional parameter domain only.

Take real successive times $s_1<s_2<s_3<s_4<s_1+1$ starting at $A$, and let
$$
                         P=\exp\left(i\pi\textstyle\sum s_j\right).
$$
This is independent of the lap, unchanged under $J^2$ and negated by $J$. For any $u$ we have
$$
                              I_u(P)=1.                           \tag{2}
$$
Indeed deform the traversal to a positive circle using the compactness and selection of §1. For the usual unit circle every inscribed parallelogram has diameters for diagonals. Hence $a=c=u/2$ and $b=d=(1-u)/2$. The two transverse equations are regular. In the variables $a,b$, differentiating $F$ at those solutions gives the two complex columns $-2\pi i(A+B)$ and $2\pi i(B-A)$, independent since $A,B$ are neither equal nor opposite. On the resulting circle of starting times $P$ turns twice, so once after quotient by $J^2$.

Now take $u=1/2$. On the half-turn quotient $J$ acts as a free involution, negating $F$. If a phase $g$ is invariant under $J$, its index vanishes. Indeed $(PF,g)$ descends through this further twofold covering, so its mod-two degree upstairs is zero. An invariant extension of $g$ can be made downstairs. Multiplication by $P$ preserves the degree. Consequently every phase negated by $J$ has index one, by dividing by $P$ and using (2).

There must be a $J$-invariant connected component downstairs. Otherwise for each component use the clopen separation of distinct components of a compact metric space to give it a clopen neighborhood disjoint from its translate. A finite subcover and its translates generate a finite clopen partition permuted in pairs. Paired pieces contribute equal degrees to (2), since $J$ negates $F,P$ and the phase target is arbitrary. This contradicts (2).

The full preimage of such a component in $X_{1/2}$ is connected. Indeed in a twofold quotient over a compact connected set each component upstairs projects onto it. If it missed a fiber, separate the component and its translate from that fiber by an invariant clopen neighborhood, which would descend to disconnect the base. Thus there are at most two components upstairs and if two, the deck involution exchanges them. But the deck involution is $J^2$, which cannot exchange two components permuted by $J$. This gives the claimed $K$.

If a point of the curve were missed by one label on $K$, it would be missed by all four by invariance. It would stay in one fixed open gap by connectedness, impossible under cyclic relabeling. In fact the initial clock on $K$ has no continuous real lift. Such a lift would change under $J$ by $a$ plus a constant integer $k$, so by $1+4k$ under the identity $J^4$.

## 3. The logarithmic shape and its two omitted points

On the selected parallelograms set
$$
 L=\beta_{BY}-\beta_{AB},\qquad T=\log|w|+i(L-\pi/2),\qquad
 h_\pm=T\pm i\pi/2 .
$$
Here $L$ lifts the argument of $w=f/e$ since $Y-B=f$. Under $J$, (1) gives $L\mapsto\pi-L$ and hence $T\mapsto-T$. A zero of $T$ would give a positive square. The values $i\pi/2$ and $-i\pi/2$ of $T$ are impossible because they require respectively $Y=A$ and $Z=B$.

**Both $h_\pm$ have continuous real arguments**, even on a whole compact band. For $h_-$ continue the expression
$$
 \log\left|\frac{Y-B}{B-A}\right|+i(\beta_{BY}-\beta_{AB}-\pi)
$$
through the embedding deformation from the circle, keeping the clocks. Away from parallelograms this expression still makes sense. It cannot vanish, by $Y\ne A$. At the circle its imaginary part is strictly negative by the angles of the positive triangle $ABY$. Transport the argument from that half-plane by homotopy lifting. For $h_+$ use instead
$$
 \log\left|\frac{Z-A}{B-A}\right|+i(\beta_{AZ}-\beta_{AB}).
$$
It cannot vanish by $Z\ne B$ and starts with positive imaginary part. At the final selected parallelogram it equals $h_+$ since $\beta_{AZ}=\beta_{ZA^+}-\pi=\beta_{BY}$. The two expressions are independent of the starting lap. Their final values are invariant under $J^2$. A real argument upstairs can be taken invariant as well, by taking its maximum over each pair of translates. Thus both arguments exist also on the half-turn quotient.

Say that a shape on a compact connected set **surrounds the square** if $T$ is nonzero there and has no continuous real argument on that set. Then $T$ attains both real directions. Otherwise one missed ray would give a branch. This supplies positive nonsquare rectangles with either side longer, since $L=\pi/2$ and $\log |w|$ has either sign.

The same reasoning applies to each of $T/h_\pm$, because the denominators have real arguments. Each quotient therefore takes a strictly negative real value. For $T/h_+$ this places $T$ on the open straight segment from $0$ to $-i\pi/2$, and for $T/h_-$ on the segment from $0$ to $i\pi/2$. Hence $|w|=1$ and the lifted angle $L$ lies respectively in $(0,\pi/2)$ or $(\pi/2,\pi)$. These are genuine positive rhombi, one acute at $A$ and one obtuse there. The denominator arguments are essential here since a purely imaginary value of $T$ alone could give a reversed rhombus.

On the invariant $K$ of §2, if there is no positive square, $T$ surrounds the square. A real argument would change under $J$ by a constant odd multiple of $\pi$ by connectedness. Applying $J$ four times is the identity. This contradiction proves the first claim.

## 4. One family with all the prescribed slices

Suppose from now on that the curve has no positive cyclic square. Write $g=T/|T|$ on the half-turn quotient. The calculation in §2 gives $I_{1/2}(g)=1$, so compact homotopy gives $I_u(g)=1$ for every $0<u<1$. Indeed the band of parameter domains is a product after using the coordinates $a/u,b/(1-u)$ and the midpoint clock of the first diagonal, which $J^2$ translates by half a period. All degrees can also be restricted to a clopen part of the selected band. We explain how to keep the conclusions on a single connected family.

On a compact slice or a clopen part of it, index one for $g$ implies that on some connected component $T$ has no real argument. Otherwise extend a real argument from each component as a real function to the compact space. Near that component the difference in phase is small and has a principal argument, so an actual lift exists on a neighborhood. Take smaller clopen neighborhoods using the characterization of components as intersections of clopen sets in compact metric spaces. A disjoint clopen refinement of a finite subcover gives a global lift, making the phase homotopic to a constant and the index zero. The obstruction persists under Hausdorff limits of such compact connected sets when $T$ stays nonzero. Indeed a lift on the limit would give one on a neighborhood in the ambient selected band by the same extension.

Let $B_m$ be the selected half-turn quotient on $1/m\le u\le1-1/m$, $m\ge3$. Use a common metric on the union invariant under $J$, for example the maximum of the four translates of a compatible metric. For $n\ge m$ partition $B_m$ into classes joined by finite chains of steps shorter than $1/n$ in $B_m$. These are clopen and finite in number by compactness. The partition respects $J$.

Start on $B_n$ and choose one invariant class with odd index at the central slice. This is possible since disjoint exchanged classes contribute equally there, by $g\circ J=-g$ and $F\circ J=-F$. Then work successively down to $B_3$ keeping the step bound $1/n$. The chosen class on a larger band restricts to a union of classes on the smaller band. Choose an invariant one of odd central index in this union. This gives nested compact sets $C_m^n\subset B_m$. On each such set every slice has odd index by homotopy, hence contains a compact connected subset on which $T$ has no argument.

Pass to a diagonal subsequence of Hausdorff limits $C_m$ for fixed $m$ as $n$ tends to infinity. The sets are nested, invariant and connected. A disconnection of a limit into two disjoint nonempty compact sets would separate the approximating sets into two neighborhoods a fixed positive distance apart, contradicting the chain condition. At any fixed $u$ in the band take a further Hausdorff limit of the connected subsets in the previous paragraph. This supplies a compact connected subset of the $u$ slice of $C_m$ on which $T$ has no argument.

As in §2 each $C_m$ has connected full inverse image upstairs. Their union is the desired connected family. For the connected subset at a fixed $u$, take either component of its preimage if it splits in two. In that case each maps homeomorphically onto the subset. In the connected case a real argument upstairs would give one downstairs by the maximum construction in §3. Thus in either case one connected set upstairs has all four shape conclusions.

## 5. Three gaps on a family of rhombi

Now take the phase of $T/h_+$ with target $-1$. Its index is still one on every slice, since the denominator phase admits a lift. We use the whole selected half-turn quotient here. On any closed band in $(0,1)$ the compact solution set for this phase contains a connected component meeting both end fibers. Otherwise separate the two end fibers by a clopen partition of the solution set. On the part touching the lower end the degree at $(0,-1)$ is odd there and zero at the upper end, contrary to homotopy invariance on its isolating neighborhood. Lift this crossing to a compact connected crossing upstairs as in §2.

Take such crossings on increasingly wide bands and choose successively nested compact connected subcrossings of the smaller bands. To justify the subcrossing step, restrict a continuum to the smaller closed band. If no component meets both levels, separate those fibers by a clopen partition and attach the portions below and above to the corresponding pieces. This disconnects the original continuum. Take Hausdorff limits along a diagonal subsequence on the smaller bands, retaining all conditions by compactness. The union is a connected spanning family of acute-at-$A$ positive rhombi by §3.

As $u\to1$ the gaps $b,d$ tend to zero. All four sides shrink by equality, so all four times cluster by injectivity. One of $a,c$ therefore tends to one on a subsequence. As $u\to0$ one of $b,d$ tends to one on a subsequence. These two long gaps are adjacent, sharing a fixed corner $E$. When the long gap starts at $E$ every forward gap from it tends to one. When it ends at $E$ every such gap tends to zero. Connectedness gives the full range for all three.

This argument does not show that $T$ vanishes. A compact set of logarithmic shapes can surround zero without containing it. The two shape conditions are attained separately, leaving the square peg problem open.
