# A69 · Equal harmonic measures in a prescribed order

Status: Proof draft

Assume a positive Jordan traversal $p$ has no inscribed square in any order. Use [A65](common.md) and its directed chord $AB$, with $D=A+i(B-A)$ and $C=B+i(B-A)$. In the **strict** set both targets are interior. We can require the strict spanning family of A65 to satisfy two additional conditions.

* The harmonic measures of the forward boundary arc $AB$ as seen from $D$ and from $C$ are equal.
* In a Riemann disk chart, the inverse images of $A,D,C,B$ occur **in this order** on a circular arc or diameter in the closed disk, with just its endpoints on the boundary.

The family meets all gaps in $(0,1)$. The same tests, including the same winding and angle conditions of A65, can be imposed at a chord on any prescribed odd-winding loop in the chord cylinder. Equal harmonic measure differs from equal Euclidean distance to the boundary.

## 1. An angle in a strip

Fix a tuple $w=(r,u,p_0,v,q)$ of A65 §5 on its distinguished lines with odd cut degree $m(w)$. Here $p_0$ denotes the third integer, to distinguish it from the traversal. The four defects $\lambda=(r,u,p_0,v)$ are locally constant on weak chords. Restrict to their selected value throughout. The two winding indices of A65 then have the same value $j$.

Use the closed diameter disk $K$ of $[0,1]$ as in A65, with $d,c$ the preimages of $D,C$ in the normalized chart. The forward boundary arc $\alpha$ is the lower semicircle and the return $\beta$ the upper. Set
$$
 W(z)=\log z-\log(1-z),\qquad z\in K\setminus\{0,1\},
$$
using the ordinary branches on the right half-plane. This is a homeomorphism onto the closed strip of heights $[-\pi/2,\pi/2]$. The two arcs map to the lower and upper edges respectively. The real part tends to $-\infty,+\infty$ at $0,1$. A horizontal line pulls back to a circular arc through $0,1$ or to the intervening diameter, by the Möbius map $z/(1-z)$. Its height divided by $\pi$ plus $1/2$ is harmonic measure of $\beta$. Indeed this bounded harmonic function has the required boundary limits except at the two endpoints, of harmonic measure zero.

On the punctured disk
$$
 W'(z)=1/z+1/(1-z),\qquad \operatorname{Re}W'(z)>0.
$$
The divided difference $(W(c)-W(d))/(c-d)$ has positive real part by integration along the segment. Add its principal argument to A65's lifted angle $\theta$ of $c-d$ to get a continuous lift $\psi$ of the strip direction.

At any single contact the sign of $\sin\psi$ is positive for $d\in\alpha$ or $c\in\beta$, negative for the other two possibilities. Consequently $n=\lfloor\psi/\pi\rfloor$ has the required parity of the boundary target's $L$ in A65. Also
$$
   (n-1/2)\pi<\theta<(n+3/2)\pi
$$
since $|\psi-\theta|<\pi/2$. Hence $n=L$. In particular the single-contact bit of A65 §6 is 1 exactly for $\psi<-2\pi q$ and zero exactly for $\psi>-2\pi q$.

Use the continuous function $f=\psi+2\pi q$ on this weak class. Its zero set consists of strict chords with $W(c)-W(d)$ real and **positive**. Thus it imposes the claimed order, as well as equal harmonic measure. These geometric conditions are invariant under changes of conformal disk chart since disk automorphisms preserve generalized circles and harmonic measure.

## 2. One strict component for all continuous sign tests

In fact replace $f$ by any continuous real function on the same weak class with the same strict signs at the single contacts. For each such test its zero set meets every odd-winding loop. Otherwise on that loop the negative part of the weak class would be compact and relatively clopen in the weak locus. Its total selected contact degree would be zero by the minimum-of-two-signed-distances argument of A65 §6. This contradicts the odd degree $m(w)$ pulled back to that loop. The compact-band separation argument of [Depth directions](../../traversal/Depth_directions.md) now gives a compact connected crossing in the zero set on each closed band of gaps strictly inside $(0,1)$.

A single component of the open strict set can be chosen **before** specifying the test. Here are details for this quantifier. Work on $B_n$, the closed band $1/n\le h\le 1-1/n$, $n\ge3$, and take a finite list of tests including $f$. Inside the weak class on this band, keep every point where the minimum of the list is nonpositive and its maximum nonnegative. This compact set lies in the strict locus since all tests have the same strict sign at each single contact. Only finitely many strict components meet it, partitioning it into disjoint compact pieces.

Some component carries a crossing for every test on the list. Otherwise on each piece choose a test with no crossing in the corresponding component. On the whole weak class extend these choices by a continuous convex combination of the list, agreeing with each choice on its piece. One may use disjoint neighborhoods with weights equal to one on the pieces, and the reference $f$ elsewhere. Off the compact set on $B_n$ no such combination vanishes. Its crossing on $B_n$ must therefore belong to a single piece and gives a crossing for the failed choice, impossible.

For all lists containing $f$ and all $n$ the sufficient components come from the finite set meeting the reference zero set on $B_3$. They have the finite intersection property by merging lists and enlarging bands. Indeed a compact connected crossing of a larger band contains a subcrossing of the smaller band by the finite-chain argument in Depth directions. Choose one component in their intersection. For each individual test take crossings in this component on expanding bands. The nested subcrossings and diagonal Hausdorff limits of the same argument give a connected spanning family. The limits on each compact band remain in the strict locus by the contact signs, hence in the chosen component by relative closedness. The common winding index and trivial connector word follow as in A65.

This includes continuous deformations of the strip coordinates through homeomorphisms preserving the two edges, even if the deformation varies with the chord. The argument of the strip difference lifts continuously through the deformation. At a single contact its sine never vanishes, so the test keeps its prescribed sign.

## 3. A half-gap test in plane coordinates

Here is a version using polygonal charts. Let $g$ be any orientation-preserving homeomorphism from the closed Jordan domain to a centrally symmetric closed convex body $H$ centered at the origin. Assume the traversal satisfies
$$
             g(p(t+1/2))=-g(p(t)).
$$
One can equally use the clock induced by an antipodal boundary traversal of $H$. Write $N(z)=\inf\{a>0:z\in aH\}$ for the gauge. On the open domain set
$$
             F(Z)=\frac{g(Z)}{1-N(g(Z))}.
$$
This is a homeomorphism onto the plane.

**Necessary condition.** On some strict chord of gap $1/2$ with $k_D=k_C=j$,
$$
             F(C)-F(D)=s\,g(B)\qquad\text{for some }s>0.        \tag{1}
$$
In particular a failed search even without the index test forces a square.

To prove it, identify the source $K$ in §1 with the unit disk by $z\mapsto2z-1$. On each half-gap chord rotate $H$ so the direction of $g(B)$ is 1. First identify this rotated body radially with the unit disk by retaining the gauge as radius. The resulting physical-to-disk map carries $A,B$ to $-1,1$ just as the initial chart does. These disk coordinates can be reached continuously from the initial ones, simultaneously along the half-gap loop. Indeed the transition maps are orientation-preserving disk homeomorphisms fixing $-1,1$. On the circle, linearly interpolate the angular coordinates on each semicircle to the identity and extend that change radially. The remaining maps fix the boundary pointwise and contract by the Alexander trick, scaling their action into disks of decreasing radii and leaving the outside fixed. These operations depend continuously on the maps. Throughout, the strip lift continues and the contact signs persist.

Write $d_0,c_0$ for the resulting unit disk images. Continue from the strip difference to the ordinary direction $c_0-d_0$ by subtracting the principal divided-difference correction of §1. From this ordinary angle form a second lift, now of
$$
          V=(1-|d_0|)c_0-(1-|c_0|)d_0 .
$$
Indeed $V\cdot(c_0-d_0)>0$ on all weak chords here. For interior points the radial expansion $z\mapsto z/(1-|z|)$ is strictly monotone in the sense of this dot product. This follows by bounding the cross dot product by the product of the radii, with strictness from different directions at equal nonzero radii. At a single contact $V$ points along $-d_0$ or $c_0$, giving the same strict inequality. Thus add just the principal correction of magnitude less than $\pi/2$ to the ordinary angle. At contacts the new and old lifted directions have the same floor in units of $\pi$. Both are within $\pi/2$ of the ordinary angle and have the same nonzero sine sign.

Finally change the radial unit disk back to the rotated body, keeping the gauge as radius. Interpolate the positive boundary radius in each direction from 1 to its actual value. In the formula for $V$, change the vectors $c_0,d_0$ accordingly while keeping their original radii in the scalar coefficients. The vector stays nonzero since the corresponding radial expansion on the open disk remains injective, and the contact directions stay fixed. In the interior the final vector is a positive multiple of the rotated difference $F(C)-F(D)$. This gives a lifted test with the required single-contact signs on the half-gap loop. The loop argument of §2 on this loop forces the lifted angle $-2\pi q$, proving (1).

The [exact checker](../STRIP.md) triangulates a polygonal domain and counts the solutions of (1) using cubic polynomials over the rationals. The condition is necessary under the square-free hypothesis. Satisfying this one test does not produce a spanning family or exclude a square.
