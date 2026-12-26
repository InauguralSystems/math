# A151 · The good side count at fixed area

Status: Proof draft

The odd side alternative has its own family of four boundary points. It needs no condition on the projections of hull gaps. The area can be prescribed throughout an explicit interval depending on the curve. The transformation used to read this count has an exact identity on the plane, independently of any inscribing problem.

## 1. An involution before choosing a curve

For two distinct points $V,R$ in the complex plane and any area $A>0$, set
$$
     w=R-V,\quad W=-iA\,w/|w|^2,\quad
     F_A(V,R)=(R+W,V+W)=(Q,S).
$$
The points $V,S,Q,R$ in geometric order form a positive rectangle of area $A$. Its aspect ratio relative to the base $VR$ is $A/|w|^2$. The map exchanges the opposite sides and reverses the base vector, so $F_A^2$ is the identity. Equality $|w|^2=A$ gives the square.

Write $m=(V+R)/2$ and take the one-form $\lambda=m_x\,dw_y-m_y\,dw_x$. Directly
$$
 \begin{aligned}
 d\lambda &= dx_R\wedge dy_R-dx_V\wedge dy_V,\\
 F_A^*\lambda+\lambda &=-A\,d\log |w|,\qquad
 F_A^*d\lambda=-d\lambda .
 \end{aligned}                                                  \tag{1}
$$
Indeed $(m,w)$ goes to $(m+W,-w)$ and $\det(W,dw)=A\,w\cdot dw/|w|^2$. Thus the involution reverses the difference of the two area forms. The logarithm is single valued off the diagonal. This calculation uses no smoothness of a boundary, and it does not integrate along a rough curve.

## 2. A signed rectangle count

Let $\gamma$ be a positive period-one Jordan traversal bounding the closed disk $K$. Write $\delta$ for signed distance, positive inside. Put
$$
       V=\gamma(p),\quad R=\gamma(p+g),\quad
       A_*=\min_p|\gamma(p+1/2)-\gamma(p)|^2>0.
$$
Write $X$ for the **signed** entry count underlying $S_{104}$ in [L104](route.md). The prescribed side in that convention runs from $R$ to $V$. The tested point is $S=V-iw$, with $Q=R-iw$ strictly inside. Keep the contacts good at both $V,R$, meaning the three lifted directions at each pole through the punctured disk occupy a range less than $\pi$. With no inscribed square the count is independent of $0<g<1$ by the chord-cylinder homotopy.

**Fixed-area formula.** Assume square exclusion. For every $0<A<A_*$ use $F_A$ from §1 and take the selected degree
$$
       \deg_{(p,g)}\big(\delta(S),\delta(Q)\big)
                   \quad\text{on}\quad
       0<g<1/2,\quad |w|^2<A,\quad V,R\text{ good}.
$$
This degree is **$X$**. In particular odd $S_{104}$ forces a rectangle of each such area with $VR$ a strictly shorter side. Both other corners belong to the convex hull of the positive arc $V\to R$. One cyclic order works throughout the interval. No hypothesis on $D$ is used.

There is also a clock prescription. One connected family of inscribed rectangles in a single cyclic order realizes **every** $0<g<1$. Along the end $g\to0$ its entire diameter tends uniformly to zero. On every compact band of gaps the rectangles have a positive size bound and their aspect ratios stay in a compact subinterval of $(1,\infty)$. The area and gap prescriptions are separate.

## 3. Translating the base away from the square

To prove both statements, fix a nonzero pair $(c,d)$ with $d\ge0$. Instead of fixing area use
$$
           W=\big(-i+t(c-id)\big)w,\quad
           S=V+W,\quad Q=R+W,\qquad t\ge0 .                      \tag{2}
$$
The rectangle direction is $(0,1)$. The horizontal choices $(\pm1,0)$ shear the parallelogram at unchanged height. Every positive $t$ gives $|W|>|w|$. The integer labels at the base poles are locally constant on the two weak signs $S,Q\in K$ because the parallelogram is strictly convex, with all three geometric rays at a pole inside an angle less than $\pi$. On the good selection all the lifted angular increments between these rays are principal.

**Arc confinement.** At every good weak hit both targets lie in the closed convex hull of the forward arc $V\to R$. This is the argument of [L144 §1](graphends.md) applied to either triangle with base $RV$. The target is strictly on the left of $RV$. For an interior target the arc $R\to V$ closed by the segment has winding zero. Indeed the endpoint increments are principal and the triangle angle sum cancels the constant $\pi$ in that formula. The complementary winding is one, so the forward hull contains the target. For a boundary target take nearby inward samples. The same principal increments persist and the hull is closed. In particular the diameter of all four points tends uniformly to zero as $g\to0$, even with unbounded $t$.

At fixed $g$ take the degree in $(p,t)$ of the ordered outputs $(\delta(S),\delta(Q))$ on the good selection, for $t>0$. It equals
$$
                                  -X_g .                         \tag{3}
$$
Here $X_g$ is the signed side entry count at that gap. This comparison only needs absence of a square on the prescribed loop. The base has length bounded below by injectivity. A large top cutoff on $t$ excludes simultaneous weak signs by size. On the bottom $t=0$ the induced orientation is increasing $p$. Count the positive second output axis. An entry of $S$ with $Q$ inside crosses this axis clockwise, giving the minus sign. The labels isolate the selected closed ray preimage. As in [L162 §3](raypair.md) the computation holds by local regularization for continuous outputs, since the selected preimage is compact and the bottom avoids simultaneous zeros.

At a fixed gap the signed count **in each cyclic order** is constant over the whole semicircle $c^2+d^2=1$, $d\ge0$, by homotopy. Indeed at a root the four corners are distinct, so each order is a compact open part of the selected zeros. Any two gaps also give the same order counts under global square exclusion. Compact parameter bands admit common cutoffs, and square exclusion keeps $t$ away from zero. Thus odd $S_{104}$ gives one order of odd degree over every such band and all these directions.

## 4. Exchanging the gap for area

Fix $0<A<A_*$. On $p$ times $0\le t\le M$ times $\epsilon\le g\le1/2$, in that order, take
$$
            \big(\delta(S),\delta(Q),(1+dt)|w|^2-A\big).          \tag{4}
$$
Use the good selection. The third output is the signed excess of actual parallelogram area over the prescribed area. On the first two zeros it is negative at $g=\epsilon$ for all sufficiently small $\epsilon$, by arc confinement, and positive at $g=1/2$ by definition of $A_*$. Take $M$ sufficiently large for this entire band. At $t=0$ the first two zeros would give a square. The positive third axis therefore sees only $g=1/2$, with induced orientation $(p,t)$. The degree of (4) equals $-X$ by (3). This also holds order by order with the corresponding signed counts in (3).

For $d>0$ eliminate the third equation using
$$
                  t=\frac{A/|w|^2-1}{d}>0 .
$$
The third row removes the second variable with a **negative** cofactor and the third coordinate increases strictly in $t$. The remaining degree in $(p,g)$ is consequently $X$. This elimination needs only the product rule after the continuous coordinate change from $t$ to the third output. Taking $(c,d)=(0,1)$ proves §2. The same argument gives the fixed-area degree for any specified real shear coefficient $k=c/d$, replacing $W$ in §1 by
$$
                   k(A/|w|^2-1)w-iA\,w/|w|^2 .
$$
When $d=0$, use (4) itself. Then the base length is exactly $\sqrt A$ and the two choices of sign give opposite shears with height equal to the base length.

## 5. Connected families and a necessary test

On a compact gap band times the full semicircle in §3, one component in the chosen order realizes the whole parameter product. The same is true for any compact area interval in $(0,A_*)$ times the semicircle, using (4). In the latter case one common $\epsilon$ works by the positive minimum area, then a common $M$ by base separation. The clopen argument of [L167 §2](tiltcut.md) applies to either product. Otherwise a finite disjoint clopen partition of the compact selected roots would have every part missing a parameter fiber. Each part would have constant degree by local isolation, hence zero everywhere.

For rectangles alone take the direction $(0,1)$ throughout. On compact gap intervals, or separately compact area intervals, there is thus a connected component meeting both ends. Exhaust either open interval by nested compact intervals. A continuum spanning a larger interval contains a subcontinuum spanning a smaller one. Otherwise the two end fibers in the smaller restriction can be separated by a clopen partition, which would disconnect the original continuum by adjoining the portions below and above. As in [L156 §4](clocktrap.md), take nested spanning continua for each finite exhaustion and a diagonal subsequence of Hausdorff limits on each fixed band. Their increasing union is connected and spans the open interval. In the area case keep the area parameter as a coordinate during this construction.

In particular, a way to exclude odd $S_{104}$ under square exclusion is to find just **one** $A\in(0,A_*)$ for which there is no good base with
$$
         0<g<1/2,\quad |w|^2<A,\quad F_A(V,R)\in\Gamma^2 .
$$
The two output points then would have to lie on the curve and in the forward arc hull simultaneously. One can instead use one of the sheared versions of §4. No such exclusion is established for a general curve. Equation (1) alone supplies no cancellation of this restricted degree.

## 6. Why exchanging the two sides cannot pair off this count

The fixed-area involution gives two ordered bases of the same rectangle. **At most one can occur in the selected degree of §2.** This is a local fact and needs no square exclusion.

Indeed suppose all four corners are good. Take either target $T=S,Q$ and approach it from inside $K$. The positive arc $V\to R$ closed by the straight return has winding one at these samples by §3. If $T$ were off the arc, the winding would still be one at $T$. But the lift at $T$ along the arc would then give the principal increment from $V$ to $R$ by goodness. The segment back has the opposite increment. This would give winding zero. Thus both $S,Q$ lie on the open forward arc $V\to R$.

Exchanging the sides puts both $V,R$ on the open forward arc $Q\to S$. Consequently the cyclic order is $V,S,Q,R$. Writing $g'$ for the forward gap $Q\to S$, we obtain
$$
         g+g'=1+\operatorname{gap}(V,S)+\operatorname{gap}(Q,R)>1.
$$
Hence two good bases cannot both have gap below half a lap. If either opposite endpoint is bad, the opposite base already fails the angular selection. The area identity therefore has a precise limitation as a parity argument, even though the geometric map is an involution without fixed points.

## 7. The signed balance on the other half

In fact the complementary degree on $1/2<g<1$ with good base and $|w|^2<A$ is **$-X$**. To see this, first omit the half-lap restriction entirely. The degree is zero, even separately for any fixed angular tests and order. Increase the area from $A$ to a number above the squared diameter. On any hit the base is at least $A/\operatorname{diam}\Gamma$ in length, the boundary $|w|^2=\text{current area}$ is excluded by square exclusion, and the final set is empty. Thus the total degree vanishes. At the original area the half-lap slice is empty by $A<A_*$, giving the claimed split.

Let $Y$ be the part of the fixed-area degree on $g<1/2$ with **all four** endpoints good. Both base orders are then eligible before the gap restriction. The following table gives the signed degrees on this part, with the rows indicating $g$ and columns indicating $g'$.
$$
 \begin{array}{c|rr}
      &g'<1/2&g'>1/2\\\hline
  g<1/2&0&Y\\
  g>1/2&Y&-2Y
 \end{array}                                                     \tag{5}
$$
The upper row follows from §6. To check the lower left sign, the exchange of ordered bases preserves the degree. In planar coordinates $(V,R)$ take the four outputs
$$
                      \delta(V),\delta(R),\delta(Q),\delta(S).
$$
Eliminate the first two in positive clock and inward collar coordinates at each base endpoint. Removing rows one and two and columns two and four gives a minus sign, canceled by swapping the last two outputs. The clocks of $V,R$ have the same orientation as $(p,g)$. As in [L156 §3](clocktrap.md), signed distance can be homotoped locally to the inward collar coordinate with its sign preserved. All angular and gap selections are made on isolated compact zero sets.

Changing variables by $F_A$ preserves orientation since in $(m,w)$ it is a translation in $m$ followed by negation of both coordinates of $w$. It exchanges the two output blocks with positive sign. Thus the lower left entry is $Y$. The total zero gives the remaining entry.

Consequently at every such area, if $X$ is odd, either a short-gap base with good endpoints has a bad opposite endpoint, or there is an all-good rectangle with **both** gaps above half a lap. In the second alternative when the first fails, $Y=X$ and the last entry of (5) is nonzero. The entries count ordered bases, so a nonzero even entry need not give two geometrically different rectangles.

## 8. Exact comparisons at fixed gap

The [checker](../SIDEFAN.md) compares (3) with a four-edge calculation. Use the six-vertex example of L156 and measure the gap in edge units. For the directions listed below the entries in the last five columns are **unsigned** numbers of selected parallelograms.
$$
 \begin{array}{c|r|rrrrr}
  6g& X_g &(-1,0)&(-1,1)&(0,1)&(1,1)&(1,0)\\\hline
  0.7&0&0&0&0&0&0\\
  2.3&1&1&3&3&3&3\\
  3.7&1&7&1&1&1&3\\
  4.9&2&8&14&12&8&8
 \end{array}
$$
At $6g=2.3$ the three rectangles have one contribution $-1$ in order $V,S,Q,R$ and a canceling pair in order $V,Q,R,S$. At $6g=4.9$ the signed contributions are $-1$ in each of $V,S,Q,R$ and $V,S,R,Q$, zero in all other orders. They agree over the five directions. This polygon has squares at other gaps, so the changes of $X_g$ between rows are allowed.

To reproduce the calculation, prescribe the two base clocks at a constant difference. Split this loop into affine pieces. On four fixed edges the equation $Q-S=R-V$ imposes two linear conditions on the remaining three clock variables. On the resulting line impose
$$
               \det(S-V+iw,(c-id)w)=0.
$$
This is at most quadratic. Keep the solutions with positive proportionality, clocks in the specified edges and both pole tests good. Taking the determinant of the two inward normal velocities in base clock and $t$ gives their signs. The checker uses rational numbers and exact quadratic roots. It rejects singular data when the indicated comparisons are undefined.

The independent entry calculation at $t=0$ intersects the piecewise affine target path with the polygon. The tests repeat the four-gap comparison after changing the first coordinate of each of the first three vertices individually by one. At $6g=1/101$ and $6g=605/101$ on the original polygon the signed counts vanish in all five directions. The unsigned totals over the five directions are zero and 64 respectively.

The calculation checks each rectangle against the area involution. It does not enumerate all rectangles at a prescribed area. Neither (1) nor the degree formula forces the aspect ratio to reach one, and the independent parity comparison in L104 remains open.
