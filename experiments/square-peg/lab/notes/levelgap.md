# A119 · Counting squares between two curves

Status: Proof draft

A moving boundary gives an independent construction of the degree. Fix the time from the first corner to the second and count **actual squares on intermediate curves**. One can do this outside or inside the given curve. No interior point is used in the count.

The first identity needs only two regular ends in the sense of §1. Sections 1–3 use no theorem asserting an inscribed square or an odd count. Section 4 proves a parity by deformation to an ellipse. Section 5 compares with the open statement of [A81](route.md).

## 1. An oriented cylinder

Let $p_a$ be a continuous family of positive period-one Jordan traversals, $l\le a\le b$. Write $\delta_a$ for signed distance, positive inside. Fix $0<q<1$ and put
$$
 \begin{aligned}
 R&=p_a(r),& X&=p_a(r+q),\\
 Y&=X+i(X-R),& H&=R+i(X-R),\\
 F(a,r)&=(\delta_a(Y),\delta_a(H)).
 \end{aligned}
$$
The domain order is **parameter first, then starting time**. The residuals are continuous, since away from the moving curve the sign is given by winding. The four vertices stay uniformly distinct by compactness and injectivity.

Call an end regular if it has no inscribed square with this prescribed forward gap $RX$, in any chronological order. At a regular end let $E$ be the signed entry count of $Y$ with $H$ strictly inside. Use the one-dimensional degree of $\delta_a(Y)$ in increasing $r$ restricted to those hits. At $Y$ on the curve and $H$ anywhere in the closed disk, retain the four integers
$$
  A_0=e_R(X,H),\quad B_0=e_R(X,Y),\quad
  A_1=e_X(Y,R),\quad B_1=e_X(Y,H).
$$
Here $e_P(B,C)$ is the change from $B$ to $C$ of the argument about $P$ lifted on the closed Jordan disk minus its boundary point $P$, less the principal change, in whole turns. The tests are locally constant. For example, use normalized interior Riemann maps on a small parameter interval with a common interior point. They vary uniformly on the closed disk by Radó's boundary convergence theorem for uniformly convergent Jordan parametrizations. Rotate to fix the preimage of $P$, join the two preimages by a chord and lift along its image. The principal change varies continuously since the directions are never opposite.

**Transport identity.** For each choice of the four integers, if both ends are regular,
$$
                      \deg F=E_l-E_b .                         \tag{1}
$$
The degree at zero counts precisely squares on the intervening curves. It is taken on an isolating neighborhood of the selected compact zero set. The rule also holds when $q$ varies continuously with $a$ in $(0,1)$.

To prove (1), isolate the selected part of $\{F_1=0,F_2\ge0\}$ by a relatively open neighborhood with frontier missing this set of contacts of all labels. This is possible by the local constancy just proved. Smooth the two residuals by a uniformly small perturbation so that the first zero set is a regular curve transverse to the ends, with the second function regular at its zeros on this curve. No selected nonnegative part can meet the artificial frontier or have a double zero at the ends. Orient the first zero set by
$$
                      (-\partial_r F_1,\partial_a F_1).
$$
The derivative of $F_2$ along this vector is the signed Jacobian. Thus each positive crossing starts a positive portion and each negative crossing ends one. The sum is the number of final ends of positive portions on the cylinder boundary minus the number of initial ones there. At $l$ a positive entry of $Y$ gives a final end, at $b$ an initial one. This proves (1) by stability of the three degrees, including for nonisolated original contacts.

The projection to [A117](phasevolume.md) is
$$
                (n,j,c)=(B_0+A_1,A_0-B_0,B_1).                  \tag{2}
$$
Indeed $-k_Y=B_0+A_1$ by A117 (6), and the principal angles at $R$ add. The entry table projected by (2) is exactly $d_{n,j,c}$ in the given boundary clock.

## 2. The two sides of a Jordan curve

Take conformal maps $f_{\rm in},f_{\rm out}$ onto the interior and exterior of $\Gamma$ from the corresponding sides of the unit circle. The exterior map fixes infinity. Use their continuous homeomorphic boundary extensions. For each side separately put
$$
                      p_\rho(r)=f(\rho e^{2\pi i r}).
$$
Orient both cylinders by **increasing** $\rho$, then $r$. Suppose the boundary clock of this map is regular at $q\ne1/4$. Then
$$
 \begin{aligned}
     \deg_{1<\rho<\infty} F &= E_{\rm out},\\
     \deg_{0<\rho<1} F &= -E_{\rm in}.
 \end{aligned}                     \tag{3}
$$
Each line needs just its own hypothesis. The right sides concern the original curve. Projection by (2) gives the corresponding signed volumes of A117.

Indeed after removing translation and the complex linear scale, the remote contours converge in $C^2$ to the unit circle by the power or Laurent series. For that circle the two completed points have common modulus
$$
           \sqrt{1+4\sin^2(\pi q)-4\sin(\pi q)\cos(\pi q)} .
$$
This is strictly below one for $q<1/4$ and strictly above one for $q>1/4$. At both remote ends even single contacts disappear, so (1) applies on a truncation. This argument does not require a bound throughout an interpolation of the two residuals at infinity.

The quarter is exceptional. For instance $f(w)=w+d/w$ with $0<d<1$ gives exterior ellipses with semiaxes $\rho\pm d/\rho$. Their only geometric square is parallel to the axes, as also seen in §4. Its successive clock gaps are $1/4\pm\arctan(d/\rho^2)/\pi$. They approach the quarter without reaching it at finite radius. A zero escaping at the round end cannot simply be counted as a zero on a finite contour.

## 3. All four corners, including their order

At a square put $Z=(R,X,Y,H)$ with cyclic indices and let $T$ consist of the chronological cyclic order and the eight integers
$$
         A_i=e_{Z_i}(Z_{i+1},Z_{i-1}),\qquad
         B_i=e_{Z_i}(Z_{i+1},Z_{i+2}).
$$
Write $T_0$ for chronological order $RXYH$ with all eight zero. Convex contours have only this type. For a fixed $q\ne1/4$ and regular traversal $p$, define $I_T(p,q)$ by counting the zeros of $F$ of type $T$ along a path **from $p$ to a uniformly traversed round circle**. Paths of positive Jordan traversals suffice. One exists by going through an interior conformal clock and shrinking its levels with rescaling.

**Path independence.** The count along any path between two uniformly traversed circles is zero in each type. Here are details of the contraction. On the interval of the path choose a continuously varying interior point $o_a$. Such a choice follows from local disk charts as above, by joining choices over overlapping intervals in disk coordinates. Explicitly take a finite subdivision into chart intervals, specify any interior point at each joint and interpolate its two endpoint preimages linearly within each chart interval. Now take the interior map $g_a$ normalized at $o_a$ with positive derivative. It varies continuously up to the boundary by the same convergence theorem. The point can be chosen to be the center at each round end.

First interpolate the clock $g_a^{-1}p_a$ to the standard clock by linear interpolation of its increasing real lift with the identity. Choose the lifts continuously in $a$. At the two ends the clocks stay rotations. Then take
$$
               o_a+\frac{g_a(t e^{2\pi i r})-o_a}{t},
                      \qquad 1\ge t>0 .
$$
At $t=0$ use $o_a+g'_a(0)e^{2\pi i r}$, the uniform limit. The ends stay round and regular. The family is compact, contains no degenerate chord at the fixed gap, and the labels stay locally constant at zeros. Homotopy invariance gives zero since the final path consists of circles. Concatenate two candidate paths, reversing the first, to obtain path independence.

Consequently for a regular clock the sum of $I_T$ over extensions of each four-integer label is its $E$ by (1). The exterior conformal family computes $I_T$, the interior family computes $-I_T$ with increasing radius. The rescaling at the two remote ends uses positive similarities and changes no sign or label.

**Now assume $\Gamma$ has no inscribed square in any order.** Then $I_T$ depends only on the oriented curve. In fact a change of positive clock along $\Gamma$ gives no hits. For $T\ne T_0$ the round end has no hits of that type even at $q=1/4$. The same contraction and compactness apply there by isolation from $T_0$. Thus $I_T$ is constant over all gaps for these types. The total in (1) is constant off the quarter by homotopy of the entry count on $\Gamma$ through every gap. Subtraction gives one common $I_{T_0}$ on the two open ranges. At any one ordinary gap compactness gives finite label support, so the sums are finite.

In particular the full type counts on the interior and exterior conformal levels are opposite, even when their clocks are different. For every $T\ne T_0$ with $I_T\ne0$ there must be an actual square of this type at **every** prescribed gap on some contour on each side, including the quarter. The level may depend on the gap and the side.

## 4. One odd type

Continue under the no-square hypothesis. We prove
$$
                         I_{T_0}\equiv1\pmod2.                    \tag{4}
$$
Take $q=1/2$ in the exterior family. On a sufficiently close level $\rho=l>1$ every square has all four times in an interval shorter than $1/4$. Otherwise a subsequence would give a square on $\Gamma$ or a collapsed configuration with distinct limiting times, both impossible. On a sufficiently remote level $\rho=b$ all squares have gaps close to $1/4$. Indeed the normalized contours converge smoothly to a circle and squares cannot collapse on a compact smooth family of regular embeddings. For the latter assertion, near a proposed collapse all times approach one time and all secants there lie in a narrow double cone by uniform continuity of the nonvanishing tangent. Two perpendicular sides are impossible.

Consider the equations $F=0$ in the three variables $(\rho,r,u)$ with gap $u$ ranging from $1/2$ to $1-\epsilon$. Take $\epsilon>0$ small enough to miss all squares at the upper cut throughout the compact band by the same cone argument. The two lower faces carry negative signs in the boundary orientation, and the two upper faces are empty of zeros. The degree sum over the boundary is zero separately in each type by isolation and a regular perturbation as in §1. Thus $I_T$ equals minus the degree in $(r,u)$ on the close level with $u>1/2$.

Equivalently $I_T$ is the signed degree on that level of
$$
           (\delta(R),\delta(X),\delta(Y),\delta(H))
             \quad\text{in physical coordinates }(R,X)           \tag{5}
$$
restricted to type $T$ and forward gap $RX>1/2$. Indeed use the two positive clocks each followed by its inward normal coordinate. Eliminating the first two residuals against columns two and four gives sign $-1$. The remaining clocks change to $(r,u)$ with positive determinant. The unrestricted signed degree of (5) in any fixed type is zero. Continue to the remote level and then to a slightly noncircular ellipse through a small $C^2$ neighborhood of the unit circle, using similarities for the normalization. The family has no collapse. At the ellipse only $T_0$ occurs and the four labellings alternate in sign. A cyclic shift preserves domain orientation by a complex linear change and reverses output orientation by a four-cycle.

For clarity an ellipse has one transverse orbit. Write its equation as $Q=1$ with $Q$ a positive quadratic form with distinct eigenvalues. Write the vertices as $m\pm v,m\pm iv$. Subtracting opposite equations makes $m$ orthogonal for $Q$ to two independent vectors, so $m=0$. The remaining $Q(v)=Q(iv)=1$ fix the radius by their sum and give a simple angular zero of $\cos(2\theta)$ in principal axes by their difference. All four equations are transverse. Signed distances have the same regularity at zero.

Modulo two one may count the **unlabelled** orbits of any rotation class of types. Use the free cyclic quotient of noncollapsed labelled squares. The four equations permute with the labels, defining a section of a rank-four real vector bundle there. Its count modulo two is invariant along the compact deformation just used. To see this, perturb the section locally in bundle charts near its compact zero set to make it transverse, and count boundary points of the resulting compact one-manifold modulo two. Type orbits are separated on that zero set. The ellipse gives one orbit for $T_0$ and zero for every other type orbit. On the close level a positive cyclic square has exactly one gap above $1/2$ because its times cluster. Selecting this labelling locally identifies the quotient count for $T_0$ with (5) modulo two. This proves (4).

More generally, for any chronological order the four successive **geometric** forward gaps have sum $w\in\{1,2,3\}$ determined by the order. At clustered times exactly $w$ exceed $1/2$, as is seen by lifting all times to the short interval and counting descents. Hence each type orbit contributes to the total parity by $w$ times its quotient count. In particular
$$
                           \sum_T I_T\equiv1\pmod2.              \tag{6}
$$
This proves the odd total directly, independently of an odd-winding input.

There is also a signed check. For a cyclic shift $\mathcal R$ and an orbit of size $m=2$ or $4$,
$$
                     \sum_{i=0}^{m-1}(-1)^i I_{\mathcal R^i T}=0.
                                                                    \tag{7}
$$
Sum first over all four rotations and pull them back to type $T$ in (5). The orientation signs cancel the displayed signs. The resulting multiplicity is $w$ at every labelled zero, so the sum is $w$ times the unrestricted degree, zero. This multiplicity argument also works for nonisolated zeros by splitting the compact set according to the four strict gap tests. Divide by $4/m$.

## 5. What the comparison forces

Let $\pi T$ denote (2). Write $0$ for the zero triple. By (1) and the support and triangle identities in [A81 `1–2](route.md),
$$
         S\equiv\sum_{\pi T=0} I_T,\qquad
         D\equiv\sum_{\pi T\ne0} I_T\pmod2.                     \tag{8}
$$
For the first equality move the entry count to the supported chord loop. At least one of $R,X$ has both defects zero there. Then (2) vanishes exactly when both have both defects zero. The remaining side count agrees with the bad diagonal count by A81's same-side and three-gap relations. Neither step needs A81's odd-winding input. Equations (6) and (8) recover $S+D=1$.

If $S=0$, (4) forces an odd type other than $T_0$ over the zero triple. A different odd type must project off the zero triple by (6). Thus at every gap other than the quarter each conformal family must have at least **three labelled occurrences** across its levels. At the quarter at least the two types different from $T_0$ persist. This does not distinguish geometric squares related by relabelling.

The distinction in (8) matters. For example take the order $RYXH$ with consecutive geometric pairs of defects
$$
                 (0,0),\ (0,0),\ (0,1),\ (-1,0).
$$
These are the angle data of [A80 §1](formal.md) at $k=-1$. Give this type and its first shift degree $-1$ each, their next two shifts zero, and give $T_0$ degree $1$. Formula (7) holds. The first type projects to zero, the shift projects off zero. This formal table gives $S=0,D=1$. Using only $I_{T_0}=1$ gives the other parity. Neither assignment is a construction of a square-free curve.

There is also a finite geometric control. The [example annulus](../examples/levelgap.json) at gap $13/29$ has three $T_0$ hits of total $+1$. There is one $RYXH$ hit of sign $-1$ with just $A_2=-1$ nonzero. Its second cyclic shift $RHXY$ occurs with sign $+1$ and just $A_0=-1$ nonzero. The first projects to zero, the second to $(0,-1,0)$. Thus even the cancellation over the zero triple occurs in an actual band. Its endpoint curves are polygons with squares at other gaps. These numbers are differences at one gap, with no assertion of gap independence.

An independent proof of $S=D$ is still missing. In particular, reversing the side of the family negates **each** count and gives no interchange of the two sums. The [polygon check](../LEVELGAP.md) verifies (1) after projection on finite bands, where even the quarter is allowed with regular ends.
