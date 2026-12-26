# A141 · Two concentric chords at a hull corner

Status: Proof draft

Let $\Gamma$ be a Jordan curve. Assume every open gap off the boundary of its convex hull projects between the endpoints of its chord on that chord line. The projection may reverse arbitrarily often.

Here is a sufficient test for a square. At every hull corner $O$ of exterior angle at least $\pi/4$, measure directions based at $O$ in a supporting upper half-plane. Traverse positively. Suppose the outgoing and incoming arms, the latter read backwards, have limiting directions in two ordered closed angular intervals
$$
                   [u_0,u_1],\quad [v_0,v_1],
       \qquad 0\le u_0\le u_1<v_0\le v_1\le\pi.
$$
Only cluster directions at $O$ matter. Put
$$
     g=v_0-u_1,\qquad m=\min(u_1-u_0,v_1-v_0).
$$
**If at each such corner**
$$
                \cot(g/2)-\cot(g/2+m)<2,                         \tag{1}
$$
**then $\Gamma$ has an inscribed square.** In particular either arm can have a single limiting direction if the other stays separated from it in the indicated order. The arms need not be graphs in radius or in a linear projection. We do not claim an order for the resulting square.

We prove more about a possible failure. Under square exclusion one corner of turn at least $\pi/4$ carries a nonzero side reading at every sufficiently small scale. If its directional intervals separate as above, arbitrarily near that same $O$ there must be inscribed nonsquare rectangles made of two parallel chords of concentric circles centered at $O$. Their midpoints lie on one ray and their distance exceeds the chord length. We also obtain a connected family with unequal translations.

## 1. A nonzero reading at one corner

Write $K$ for the closed Jordan disk, $\delta$ for signed distance positive inside. For distinct $V,R\in\Gamma$ put
$$
      w=R-V,\qquad S_a=V-iaw,\qquad Q_d=R-idw,\quad a,d\ge1 .
$$
These translations are parallel. At $a=d=1$ write $S,Q$. Call a configuration admissible if $S_a,Q_d\in K$ and both poles $V,R$ are good. This means that the arguments of the other three points lifted through the disk minus that pole occupy a range less than $\pi$. At either pole the three geometric directions occupy a quadrant, so this test is locally constant on the closed signs by disk-chart lifts.

Both targets of an admissible configuration lie in the convex hull of the positive arc $V\to R$, strictly inside that hull for an interior target. Indeed both are on the right of $VR$. At either target strictly inside $K$ the arc $R\to V$ closed by the segment winds zero times by [L144 §1](graphends.md). The two endpoint defects vanish and the principal turns give zero after closure, by the angle sum of the triangle. Hence the complementary winding is one. At a boundary target use inward samples as in L144.

Assume square exclusion. The slab hypothesis makes $D$ even by [L158](lid.md), since neither orientation has the required overhang. Thus $S_{104}$ is odd by [L104](route.md). Take a finite support list as in [L162 §2](raypair.md) with these additional properties.

* Mark every turn at least $\pi/4$. At any other middle mark the open two-cell turn is below $\pi/4$.
* At a marked large turn the open two-cell turn is below $\pi$ and each open single cell has turn below $\pi/4$.

Indeed delete the finitely many large atoms from the turning measure and use the net and long gap endpoints of [L160 §2](slabglue.md), adding those marks. The remaining atoms are bounded strictly below $\pi/4$ by finiteness of the measure. Near each deleted atom take the remaining mass smaller also than its positive deficit from $\pi$. A full gap has no turning mass in its interior, so the same short-interval argument applies.

At consecutive marks $A,O,D'$ use $O=0$. Let $X(b)$ traverse the incoming arc backwards from $O$ to $A$, and $Y(c)$ the outgoing arc from $O$ to $D'$, with clocks in $[0,1]$. Use $V=X(b),R=Y(c)$. On any path from $(1,0)$ to $(0,1)$ in this clock square minus the origin let $J_O$ count entries of $S$ with $Q$ strictly inside and both poles good. Use the scalar degree on the selected zeros, with the orientation of the path.

The sum of these readings is odd by taking the paths through $(1,1)$, exactly the support loop with prescribed side $R,V$ of L162. The endpoints have no simultaneous weak signs by the two supports and the turn bound below $\pi$. For clarity the reading is the winding of
$$
                 \exp\left(2\pi i\,\frac{\delta(S)}
                                   {\delta(S)+\delta(Q)}\right)
$$
on the strict admissible signs, extended by 1 elsewhere. This is continuous since simultaneous zeros are excluded. A passage from the $S$ boundary to the $Q$ boundary contributes one, the reverse minus one, and a return to the same boundary zero. Equivalently lift the fraction on each strict interval. Only finitely many passages between the different boundaries occur on a compact path, by uniform continuity. This gives the scalar entry degree when the ends miss the closed selection, also by perturbing the two signs locally as in L162.

At a small turn the two legs through $(1,1)$ have no simultaneous strict signs by L160 §1. Indeed one translated corner is on or outside the supporting line of the gap containing the moving point. For **every** mark the same argument on each single cell applies on the two clock axes, since the corresponding open single-cell turn is below $\pi/4$. In that estimate a gap starting at the fixed mark uses just the projection bound. If the moving point is supported use the supporting tangent facing into the cell. Thus the circle map is identically 1 on the axes away from the origin.

Consequently some large turn has $J_O$ odd, and **every** path from any positive point of the first axis to any positive point of the second has this same winding. Extend the ends on the axes and use convexity of the punctured clock square. Fix this mark for the rest of the argument.

## 2. Two paths with opposite radial inequalities

Suppose the limiting intervals at $O$ separate as stated. Write $U=\limsup_{b\downarrow0}\arg X(b)$ and $L=\liminf_{c\downarrow0}\arg Y(c)$. In sufficiently short prefixes the directions of $V$ and $R$ differ by at least $\eta=g/2$ when both are nonzero. All prefix directions lie in $[L-\epsilon,U+\epsilon]$ for any preassigned $\epsilon>0$ after shortening. Intersect that interval with $[0,\pi]$ so the sector is convex.

Choose a fixed $k>1$ so close to one that $k\cos\eta<1$, and take $2\epsilon<\arctan(1-k\cos\eta)$. We use paths
$$
              (b_*,0)\longrightarrow(b_*,c_*)\longrightarrow(0,c_*)
$$
called cuts here. For a first cut take $c_*$ a small positive radial record, meaning $|Y(c_*)|$ is maximal on its prefix. Such records exist by taking first hits of small radii. Take $b_*$ so small that the whole incoming prefix has radius less than $|Y(c_*)|/k$, with $\arg X(b_*)>U-\epsilon$.

**Every admissible configuration on this cut satisfies $|R|>k|V|$, for all $a,d\ge1$.** This holds on the second leg by size. On the first leg put $\rho=|R|/|V|$ and $\theta=\arg V-\arg R$ when $R\ne0$. Then
$$
              S_a/V=1-a\rho\sin\theta+i a(1-\rho\cos\theta).
$$
If $\rho\le k$, the imaginary part is at least $1-k\cos\eta>0$ and the real part is at most one. This includes $R=0$ by putting $\rho=0$. The required increase in argument exceeds $2\epsilon$, impossible in the prefix hull. Indeed all directions are in the supporting upper half-plane so a positive imaginary part in the quotient means a positive angular increase there.

On a second cut, strictly smaller in both clock coordinates, take the incoming radial record first and the outgoing endpoint near the angular minimum $L$. The reflected argument with $Q_d$ yields $|V|>k|R|$ on this entire cut for all admissible configurations. Both cuts have **no** admissible configurations at their axis endpoints. At the angular extreme this was just proved. At a radial record with the opposite clock zero, the corner translated from the record has radius at least $\sqrt2$ times the record radius, impossible in the prefix hull.

## 3. Three equations between the cuts

Let $P$ be the closed region of clocks between these nested cuts, with the two intervening axis segments. It misses the origin. For $0\le u\le1$ put
$$
           a=1+ut,\qquad d=1+(1-u)t,\qquad 0\le t\le M .
$$
Use $M$ so large that the top has no simultaneous weak signs, possible by the positive minimum of $|V-R|$ on $P$. On $P\times[0,M]$ use the three outputs
$$
      \delta(S_a),\quad\delta(Q_d),\quad |R|-\lambda |V|,
                           \qquad 1/k\le\lambda\le k .             \tag{2}
$$
Keep the admissible zeros. They are compact and isolated from all other zeros, uniformly in $u,\lambda$. Indeed the first two outputs cannot vanish together at the bottom by square exclusion, and the third output cannot vanish on the axes or on either cut at an admissible hit.

**The degree in (2) is odd.** Count preimages of the positive third axis on the boundary. On each cut times $[0,M]$ the plane degree of the first two outputs is $-J_O$ in path-then-$t$ orientation. To see this count positive vertical ray crossings in the output plane. The two ends of the cut and the top contribute nothing. The bottom contributes minus the entry count, since entry of $S$ crosses that ray clockwise. Only the first cut has positive third output at the selected plane zeros. The only other possible contribution is the intervening axis segment $V=0$ times $[0,M]$. Its plane degree is zero by the same ray calculation and constancy of the circle map on the axis. Orientation signs are immaterial for oddness.

Both boundary computations work for continuous data. Isolate the compact selected preimage of the closed ray using the locally constant pole tests on the closed signs. Perturb the outputs near it to be regular at zero and transverse to the open ray, including on boundary faces. The inverse arcs give the boundary count. The relevant face zeros avoid edges, and compact separation preserves the degrees and bottom winding on removing the perturbation. This is the argument of L162 §3 and [L157 §3](pocket.md).

In particular (2) attains zero for every $u,\lambda$. At $\lambda=1$ a single connected component of admissible zeros over $u$ meets both $u=0$ and $u=1$. Otherwise separate the end fibers by a relatively clopen partition of the compact zero set as in L162. The degree on the part containing the first fiber would change from odd to zero. The cyclic order stays fixed on this component since all four vertices are distinct. All four can be kept arbitrarily near $O$ by starting with sufficiently short prefixes, using the prefix hull for the translated points.

## 4. The narrower direction interval

At $u=1/2,\lambda=1$ write $\sigma=a=d>1$. The two parallel segments $VR$ and $S_\sigma Q_\sigma$ have equal length and perpendicular bisector through $O$. Thus they are chords of two circles about $O$. In the frame rotated by minus the mean direction of $V,R$, their endpoints are
$$
                         (x,\pm y),\qquad(x-2\sigma y,\pm y),
                            \qquad y>0 .
$$
Both midpoints have nonnegative first coordinate since their original heights are nonnegative and the mean direction belongs to $(0,\pi)$. The second chord therefore has smaller radius and greater angular separation. Its upper direction increases by the same angle by which its lower direction decreases. This holds also if its midpoint is $O$, in which case the second chord is horizontal in the original frame.

Let the two half-angles be $\alpha,\alpha'$. Then
$$
       0<\alpha<\alpha'\le\pi/2,\qquad
       \cot\alpha-\cot\alpha'=2\sigma>2 .                         \tag{3}
$$
Take a sequence at scales tending to zero, passing to limiting directions. All four points lie on the two small arms by continuity of the inverse Jordan clock. None is $O$, since both segments have positive half-length and share a perpendicular bisector through $O$. The two upper limiting directions must belong to the incoming interval and the two lower ones to the outgoing interval, by separation and the increase in aperture. Hence in the limit $\alpha\ge g/2$ and $\alpha'-\alpha\le m$. Now $g+2m\le\pi$. The cotangent drop over a fixed length decreases as the starting angle increases up to the allowed endpoint $\pi/2$, since $\csc^2$ decreases there. Thus
$$
                2\ \le\ \cot(g/2)-\cot(g/2+m).
$$
This contradicts (1). The limiting step explains the strict inequality in the test.

## 5. Checking the bound

For $m=0$ the drop is zero. Otherwise write $c=\cot(g/2)$ and $d=\cot m$. The drop equals $(c^2+1)/(c+d)$, so it is below two exactly when $(c-1)^2<2d$. Use dot products and oriented areas for $d$ and $\cot g$, then $c=\cot g+\sqrt{1+\cot^2g}$. The [checker](../CORNERCONE.md) compares the resulting single radical exactly.

For example take the successive bounding rays
$$
               (3,4),\quad(-36,77),\quad(-4,3),\quad(-456,217).
$$
Here $c=4$ and $d=99/20$, giving a drop of $340/179<2$. Using just the full outer spread in place of $g+2m$ gives $35/11>2$ and loses the exclusion.

For comparison with [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2), take the rhombus with vertices $(\pm4,0),(0,\pm1)$. Keep those vertices, replacing the sides by simple arcs inside, meeting only at consecutive ends, projecting between the ends on each side, with limiting directions along the sides at their ends. The test applies with $m=0$ at the two large turns. A generating annulus has outer radius at least 4 and inner radius at most 1, so the ratio exceeds $1+\sqrt2$. This comparison makes no claim of priority.

The projection hypothesis is essential to the present argument on the axes and in the reduction to the side count. Neither the general $S_{104},D$ comparison nor the limiting equality case of (1) is settled here.
