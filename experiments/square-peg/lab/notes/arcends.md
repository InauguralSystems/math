# A105 · Where the shape tests concentrate

Status: Proof draft

Use the ordered points $A,B,Y,Z$, their four gaps $a,b,c,d$, the sum $u=a+c$, the equation $F=A+Y-B-Z=0$ and the preferred lift of [A103](shapearcs.md). As there, assume the given Jordan traversal has no positive cyclic square with that lift. Normalize the points of a parallelogram to $0,1,1+w,w$.

Let $N$ consist of the clock times for which **every** open arc about the time contains four distinct points in order forming a parallelogram. We allow collinear solutions. This is a closed set. A neighborhood that is a continuous graph in any orthonormal coordinates excludes its central time from $N$. Indeed the four abscissae would be strictly monotone in order, while their alternating sum must vanish.

**Claim.** There is a single connected component $K$ of $N$ with this property. Fix any open neighborhood $V$ of $K$ in the clock circle and any finite $M>1$. For every sufficiently small $u>0$, a compact connected family of ordered inscribed parallelograms at that prescribed $u$ has all four clocks in $V$ and meets **every** simple shape arc starting at $i$ and ending at $0,1$ or $-1$ whose open part is in the upper half-plane and whose modulus stays below $M$. All required hits have the full preferred lift. The threshold is uniform in the choice of arc. By cyclic relabeling, near $u=1$ the same component works for the transformed arcs $w\mapsto-1/w$.

In particular one component supplies both acute and obtuse positive rhombi and positive rectangles with $|AZ|<|AB|$ for every sufficiently small $u$ in that neighborhood. If $N$ is totally disconnected, the component is one point.

There is also a conclusion on **large subarcs**. Partition the traversal into finitely many proper closed arcs with all cut times outside $N$. On at least one of these arcs, a single connected family of parallelograms meets every bounded shape arc above, now with no fixed bound $M$. Each configuration starts at the left endpoint of the subarc or ends at its right endpoint. If the endpoint chord vector does not recur strictly inside the subarc, the same endpoint works for the whole family. See Sections 4 and 5.

## 1. Separated limits of opposite pairs

Write $\pi:\mathbb D\to\mathbb C\setminus\{0,1\}$ for the universal cover with coordinate $\zeta$ centered at the preferred lift of $2$. Use the continuous lifted cross-ratio
$$
 X=\frac{(Y-A)(Z-B)}{(Y-B)(Z-A)}=1-w^{-2}
$$
on the kept parallelograms of A103 §1. Work on the half-turn quotient. The phase index there is one.

Choose $0<r<\min(1/2,1/M^2)$. Let $U_r$ be the connected component over $0<|X-1|<r$ containing the preferred lift of $(1,1+r)$. The sets are nested as $r$ decreases. The shape arcs in the claim lift to proper rays from $\zeta=0$ missing even $\overline U_r$ within the disk, since $|X-1|=|w|^{-2}>1/M^2$ on those arcs.

As $u\to0$, on the part **outside** $U_r$ the four clocks must uniformly approach a common time, with all limit times in $N$. To prove this, $a,c\to0$ imply that $A,B$ coalesce and $Y,Z$ coalesce. If the two clusters stay separated on a subsequence, then throughout the common compact deformation of the traversal from the circle they do so uniformly, by injectivity and compactness. The formula
$$
              X-1=\frac{(B-A)(Z-Y)}{(Y-B)(Z-A)}
$$
therefore tends to zero uniformly along that deformation, even though the intermediate configurations need not be parallelograms. On the circle the cross-ratio starts in $(1,1+r)$, so lifting keeps the entire path in $U_r$. This contradicts the restriction.

By the definition of $N$, every common limit time belongs to $N$. The uniform statement follows by sequential compactness.

## 2. Independence from the shape arc

For a chosen lifted proper ray use an argument phase $g$ after straightening it to the positive real ray by an orientation-preserving homeomorphism of the disk fixing zero, as in A103 §3. Its index at $1$ is one on the selected slice. Two such phases $g_0,g_1$ on the punctured disk have the same winding, so $g_1/g_0$ has a continuous real argument $b$. On the connected $U_r$ both phases have their unique arguments in $(0,2\pi)$. Adjust $b$ by a constant number of turns to agree there with the second argument minus the first. This agreement extends over $\overline U_r$ since both rays miss it. Thus
$$
                         g_0\exp(i\tau b),\qquad 0\le\tau\le1,
$$
never equals $1$ on $\overline U_r$. The same localization applies during this homotopy. Avoidance of just one connected lifted neighborhood is important. The homotopy can enter other lifts of the same punctured disk.

Take any clopen subset $Q$ of $N$, and use disjoint open clock neighborhoods with disjoint closures for $Q$ and $N\setminus Q$. For small enough $u$ all selected configurations outside $U_r$ lie with their four clocks together in one of these two neighborhoods. Restrict the phase index at $1$ to the former. This defines a degree on an isolated part of $(F,g)=(0,1)$, since the sets on the slice outside $U_r$ are compact and separated and no target hit lies on $\overline U_r$. These facts are uniform over every closed band of sufficiently small positive $u$ and over the preceding phase homotopy. As usual extend the phase locally off the selected parallelograms by extending and normalizing its two coordinates. Homotopy invariance and excision show that this local parity is constant for all sufficiently small $u$ and independent of the arc. Changing the open neighborhoods does not change it, by §1 applied with smaller neighborhoods. Changing $M$ or $r$ does not change it either, by using any common ray such as the acute rhombus arc for these comparisons and then taking $u$ small.

Denote this parity by $\mu(Q)$. It is finitely additive on the clopen subsets of $N$ by disjoint neighborhoods and excision. Moreover $\mu(N)=1$. In particular $N$ is nonempty.

## 3. Selecting one component and a single continuum per slice

For each $n$ partition $N$ into equivalence classes for finite chains with steps of length $<1/n$ in the circle metric. These are clopen and finite in number by compactness. Refine successively, always keeping a class of parity one inside the preceding one. Their nested intersection $K$ is a component. In fact it is connected by the vanishing chain bound, and any connected set meeting the intersection stays in every chosen class by clopenness.

For $V$ in the claim take a chosen class $Q\subset V$ and put its open clock neighborhood inside $V$. For fixed $M$ and $r$ take any sufficiently small $u$ as in §2. Let $Y_u$ be the compact subset of the selected quotient slice with $\zeta\notin U_r$ and all clocks in that neighborhood. Compactness follows from the uniform two-neighborhood separation. Its index at $1$ is one. The index restricted to **any** clopen subset of $Y_u$ is independent of the chosen ray in the class, by the same phase homotopy on that fixed slice. Target hits stay off $\overline U_r$ and cannot move between disjoint compact clopen pieces.

Some component of $Y_u$ meets every allowed ray. Otherwise each component misses a specified ray. Its inverse image in $Y_u$ is closed since the ray is proper. By compactness and equality of components and quasi-components, a clopen neighborhood of the component also misses this ray. Refine a finite subcover of such neighborhoods to a disjoint clopen partition. Every piece has zero index by choosing its missed ray. Independence from the ray and additivity contradict the index of $Y_u$.

Lift the resulting continuum upstairs using the compact double-cover argument of [A102 §2](halfturn.md). Every connected component of its preimage maps onto the continuum. For sufficiently small $u$ all its clocks are clustered in a short arc by §1. One may then take the labeling with $d$ the long gap on the entire continuum, since cyclic shift by two exchanges $b,d$. This proves the claim.

The proof localizes bounded arcs only. Rays ending at infinity can enter the region $U_r$ excluded in the degree comparison.

## 4. The boundary of a subarc

Let $J=[L,R]$ be a proper closed clock interval, meaning $L<R<L+1$ in a lift, with both endpoints outside $N$. Suppose $\mu(N\cap J)=1$. For every finite $M>1$ there is a **single compact connected set** of selected parallelograms in $J$, each with
$$
           L\le s_1<s_2<s_3<s_4\le R,\qquad
                  s_1=L\quad\text{or}\quad s_4=R,                 \tag{1}
$$
meeting every bounded shape arc of the claim with this $M$. As before, all required hits have the full preferred lift. In particular the arc $J$ contains a positive rectangle with $|AZ|<|AB|$ and two positive rhombi with opposite choices of acute or obtuse at $A$, each anchored at one of the endpoints of $J$.

Here is a boundary-degree proof. Use the ordered four-time domain in $J$ without quotienting. Truncate by $a+c\ge\eta$ for a small $\eta>0$. Use the map $(F,g)$ with phase associated to one proper ray as in §2. On the selected hits its target is $(0,1)$. The selected hits in this truncated domain are compact away from time collisions. In fact the argument works for the whole selected parallelogram locus there. If either $a$ or $c$ tends to zero both do, contrary to the truncation. If $b$ tends to zero, equality of the other pair of opposite side lengths forces $s_4-s_1\to0$ since $|J|<1$. This again contradicts the truncation.

On the face $a+c=\eta$ the degree is $\mu(N\cap J)$. Indeed the target configurations collapse locally toward $N$ as $\eta\to0$ by §1. Small neighborhoods of the endpoints disjoint from $N$ separate the choices inside and outside. For the choices in $J$ there is exactly one labeling upstairs satisfying the linear order in (1) before imposing its endpoint condition, since one of $b,d$ is the long gap. This identifies the ordered face locally with the half-turn quotient near its selected hits.

There are no hits at the intersection of this face with the endpoint faces for sufficiently small $\eta$, by §1. The union of the two endpoint faces $s_1=L$ or $s_4=R$ is itself a three-dimensional manifold with boundary away from collisions, by unfolding the corner where they meet. Use the degree **on this union**, so a configuration meeting both conditions is not double counted. By the boundary degree theorem it equals the degree on the cut $a+c=\eta$ modulo two. For example extend the phase locally on an isolating neighborhood of the selected zeros in the truncated domain and count the ends of a transverse perturbation there. No other face contributes. Thus the degree on the endpoint union is odd.

In fact on the endpoint union all the selected parallelograms outside $U_r$ form a compact set, without truncation. A sequence with $a+c\to0$ would collapse to a point of $N$ by §1, impossible at either endpoint. The other collisions were already excluded. Thus the preceding degree applies to the full endpoint locus and all clopen restrictions there are independent of the ray by §2. The last clopen partition argument of §3 provides the promised single connected subset.

## 5. Removing the bound on an anchored family

Keep this same $J$. For $m\ge2$ let $D_m$ be the compact set on the endpoint union from §4 outside $U_{1/(2m^2)}$. These sets increase with $m$. Every clopen part has a well-defined parity for any fixed lifted ray of modulus below $m$, independent of its choice by §2. Use the acute unit arc as a common reference. Its entire target set already lies in $D_2$, so a clopen part of $D_m$ has the same parity as its intersection with any earlier $D_j$, by excision.

For $n\ge m$ partition $D_m$ by chains of steps shorter than $1/n$ in the four-clock metric. Start with a class of odd parity in $D_n$ and work down to $D_2$ with this step bound. At each restriction the selected piece is a union of classes on the smaller set and retains odd parity. Choose an odd class inside it. Thus for fixed $n$ these compact classes are nested as $m$ increases. Each chosen class meets every lifted ray of the stated kind with modulus below its own $m$.

Take a simultaneous subsequential Hausdorff limit for each fixed $m$. The limit sets are nested and connected, since the chain bound tends to zero. For any particular ray of modulus below $m$ the hit condition is closed in $D_m$ by properness, so it survives this limit. Their union is one connected family meeting every bounded shape arc. No compactness of this union is asserted.

The endpoint conditions can coincide only if a strict subinterval $[s_2,s_3]\subset (L,R)$ repeats the chord,
$$
                p(s_3)-p(s_2)=p(R)-p(L).
$$
Without such a repetition the two conditions are disjoint and relatively closed. One endpoint then works throughout the connected family. A sufficient test for nonrepetition is that some linear projection have its minimum and maximum at the endpoints of the subarc and at least one of those extrema be unique.

Finally the finitely many intersections of $N$ with the subarcs in the claim form a clopen partition of $N$. Their parities sum to one, so at least one subarc has the required odd parity.

**A square criterion.** Suppose a partition as above has no repeated endpoint chord within any piece. For each piece and for each of its two endpoints, it suffices to rule out just one anchored test there. Different endpoints may use different tests. In particular it suffices at each endpoint to rule out either an acute or an obtuse corner of a positive cyclic nonsquare rhombus lying on the piece, since the two unit arcs require opposite angle types at either endpoint. Thus these exclusions force a positive cyclic square.

The conclusion even holds for a finite collection of proper closed arcs whose endpoints avoid $N$, provided each time in $N$ is covered an **odd** number of times. Indeed refine $N$ by all the clopen intersections with these arcs and their complements. Every piece of this refinement contributes an odd number of times to the sum of the arc parities. That sum is therefore still one.

For example suppose that each piece of a partition lies in a closed half-strip after separately normalizing its two ends to $0,1$. More precisely, every other point of the piece has $0<\Re z<1$, and the imaginary parts on the piece are all nonnegative or all nonpositive. The real projection excludes chord repetition. At each endpoint all directions to points on that piece fit into a closed right angle. This excludes an obtuse rhombus angle there. Provided the cut times avoid $N$, the square follows. The intervening arcs need no local regularity.

In particular take a diameter pair with both times outside $N$. If each of the two arcs lies on one side of the diameter line, a square follows. The real projection condition holds since a third point projecting to or beyond either end would exceed the diameter in distance from the other end.

The [arc checker](../ARCENDS.md) tests six shape arcs and chord repetition on polygonal pieces. In its example the vector $(3,5)$ repeats. A single component can then use both endpoints. The example is a check of the geometry and carries no assumption about odd local parity.

This gives no exclusion when a component of $N$ supports the required families and the endpoint alternatives persist. In particular the partition criterion does not apply if $N$ is the whole circle.
