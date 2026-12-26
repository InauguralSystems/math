# A20 · Signed area at complementary variation exponents

Status: Proof draft

[Jandhyala, Theorem 1.1 and §3](https://hexagonmath.org/pdf/2612.02851v1) also gives the complementary variation result and the excursion estimate by a global convex hull bound. Section 4 below restricts the hull sum to subarcs meeting one common line. See also [A26](slices.md) for an alternative using the order of visits.

This uses simple polygonal interpolations and the Asano–Ike rectangle theorem. It needs no rate on winding or radial returns. The area estimate exploits simplicity of each excursion from a line, even when the return chord crosses the path many times.

## Claim

Every Jordan arc $c=(x,y)$ with $x$ of finite $p$-variation and $y$ of finite $q$-variation for
$$
 1<p,q<\infty,\qquad 1/p+1/q=1
$$
is Liouville regular. In particular this includes **every Jordan arc of finite 2-variation**, for instance every injective $1/2$-Hölder path. Indeed $|c(t)-c(s)|^2\le K^2(t-s)$ gives an immediate uniform bound on sums over partitions. Finite cyclic concatenations of such pieces with Liouville regular arcs therefore inscribe a rectangle of every prescribed similarity class, including a square. The exponents may differ from piece to piece. The additional endpoint case of a coordinate of bounded variation with the other continuous is already [Asano–Ike, Proposition 3.7](https://arxiv.org/abs/2609.11598v3).

Here $V_p(x;I)$ denotes the supremum over ordered partitions of $I$ of $(\sum|\Delta x|^p)^{1/p}$. The claim is about existence of uniformly convergent approximating primitives. Convergence of arbitrary Riemann sums at equality remains a separate question. Asano–Ike Proposition 3.4 assumes the strict inequality and identifies a particular primitive via Young integration.

## 1. The polygonal estimate

Let $P=(X,Y)$ be any simple polygonal arc on a time interval $I=[s,t]$ with distinct endpoints $A,B$. Let $\ell$ be the **full line** through $A,B$. Consider the finitely many components $J_i=(a_i,b_i)$ of times on which $P$ misses $\ell$. On each such component the arc stays on a single side of $\ell$. Closing the piece $P|_{[a_i,b_i]}$ by the straight segment from its end to its start gives a simple Jordan polygon. Indeed the two endpoints are distinct by simplicity, and the open piece misses the full line. The polygons from different components need not have disjoint interiors.

By ordinary polygonal area, the absolute integral of $Y\,dX$ around each such closure is bounded by
$$
 \operatorname{osc}_{J_i}X\ \operatorname{osc}_{J_i}Y.
$$
The closing chord stays in the same bounding rectangle. On the line itself $Y\,dX$ has a primitive, also in the vertical case where it vanishes. Thus replacing each excursion by its chord leaves a polygonal path in the line, possibly backtracking, whose integral is that of the chord $A\to B$. Subtracting gives
$$
 \left|\int_s^t Y\,dX-\frac{Y(s)+Y(t)}{2}(X(t)-X(s))\right|
 \le\sum_i\operatorname{osc}_{J_i}X\ \operatorname{osc}_{J_i}Y
 \le V_p(X;I)V_q(Y;I). \tag{1}
$$
The last step is discrete Hölder and superadditivity of the powers of variation on disjoint intervals. For equal endpoints $s=t$ the assertion is trivial. In particular there is no logarithmic loss at the critical exponents.

## 2. Uniformly small local variation

For any continuous $f$ of finite $p$-variation with $p<\infty$,
$$
 \lim_{\delta\downarrow0}\ \sup_{|I|\le\delta} V_p(f;I)=0 . \tag{2}
$$
For completeness, if variations on intervals $[a,b]$ with fixed $a$ and $b\downarrow a$ stay above $\epsilon$, take a finite partition with variation sum above $\epsilon^p$. By continuity move the initial vertex time slightly to the right, retaining a sum above $\epsilon^p/2$. Repeating inside the omitted left interval gives arbitrarily many disjoint intervals of that cost, impossible. The same proof applies to left intervals. For intervals straddling $a$, insert $a$ in each partition, losing a factor at most $2^{p-1}$ by the triangle inequality for a split increment. Compactness now gives the uniform assertion by taking a subsequence of any putative shrinking counterexample intervals whose endpoints converge to a common $a$.

## 3. Passing to the original arc

Rescale the time interval to $[0,1]$. By [Asano–Ike, Lemma 3.2](https://arxiv.org/abs/2609.11598v3) (Boedihardjo–Geng) take simple inscribed polygonal interpolants $P_n=(X_n,Y_n)$ with parameter mesh $\delta_n\to0$. They converge uniformly to $c$. For an interval $I$ enlarge to $I_n$ by rounding its two endpoints out to the neighboring partition times. Then
$$
 V_p(X_n;I)\le V_p(X_n;I_n)\le V_p(x;I_n),\qquad
 V_q(Y_n;I)\le V_q(y;I_n).
$$
The second inequality is the scalar linear interpolation bound, Asano–Ike Lemma 3.3, applied on the enlarged mesh interval. Since $|I_n|\le |I|+2\delta_n$, (1) and (2) give uniform equicontinuity of the primitives $f_n(t)=\int_0^t Y_n\,dX_n$. The chord term is bounded by $\|y\|_\infty\operatorname{osc}_{I_n}x$. For any target tolerance first choose the scale in (2), then take all sufficiently large $n$ with mesh below a quarter of that scale. The finitely many other primitives are individually uniformly continuous.

The primitives start at zero, so they are uniformly bounded by partitioning the parameter domain into sufficiently short intervals. Arzelà–Ascoli gives a uniformly convergent subsequence with continuous limit. Round each polygon along that subsequence by Asano–Ike Lemma 2.5 with errors tending to zero in both positions and primitives. This proves Liouville regularity by their definition. Their Proposition 2.7 and Theorem 1.1 give the closed-curve conclusion.

## 4. A more local criterion for arbitrary Jordan curves

For a compact parameter interval $I$ let
$$
 C(I)=\sup_{\ell,\mathcal J}
 \sum_{J\in\mathcal J} |\operatorname{conv} c(J)|,
$$
where bars denote planar area, $\ell$ is one affine line, and $\mathcal J$ is any finite family of compact intervals in $I$ with disjoint interiors, **each meeting that line** in the sense $c(J)\cap\ell\ne\varnothing$. No monotonicity, variation or area assumption is imposed on the path. If
$$
 \sup_{|I|\le\delta}C(I)\longrightarrow0
 \quad\text{as }\delta\downarrow0, \tag{3}
$$
then the arc is Liouville regular.

Indeed use the polygonal interpolation on $I=[s,t]$ as above, and enlarge the closure of each excursion $J_i$ to a mesh interval $J_i'$ by rounding its endpoints out to grid times, inside $I_n$. The polygonal excursion lies in $\operatorname{conv}c(J_i')$, so its absolute closing area is bounded by the area of that hull. Moreover $c(J_i')$ meets $\ell$, since each polygonal endpoint on the line lies on a mesh edge joining two original points on opposite sides or on the line. The intermediate value theorem applies. This includes endpoints $s,t$ in the interiors of mesh edges. Each open mesh edge can meet the interiors of at most two of the enlarged intervals. Indeed a straight edge either lies on the line or has at most one intersection, and for the enlarged interval to contain the open edge the original excursion must meet its interior in a nonempty open subinterval. The enlarged intervals retain the order of both their left and right endpoints. Consequently the odd and even enlarged intervals separately have disjoint interiors. Replace the last bound in (1) by $2C(I_n)$ and repeat §3.

This gives the following necessary geometric obstruction. On a Jordan curve without a square there are arbitrarily short parameter intervals on which a single line meets the images of finitely many time-disjoint subintervals whose convex hulls have total area bounded below by a fixed positive number. Their hulls lie in a ball of vanishing diameter. In particular their covering multiplicity must grow without bound. Since each of their diameters tends uniformly to zero, their number also tends to infinity. The criterion applies separately to any fixed finite splitting into Jordan arcs.

The complementary variation claim follows also from (3), since the area of each hull is at most the product of the two coordinate oscillations. More generally (3) holds whenever every subarc of sufficiently small diameter admits the indicated small hull-area bound, even with arbitrary changes of the most economical axes or of the exponents from one subarc to another.

**Scope.** No proof that (3) holds on arbitrary square-free curves is given. The argument controls primitives of simple polygonal approximations by area and extracts a subsequence by compactness.

[Exact polygon test for (1) at equal exponents](../VARIATION.md)
