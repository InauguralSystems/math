# The set of points without local area control under almost everywhere uniqueness

Status: Proof draft

## 1. Statement

Let $G$ denote the open subset of a Jordan curve from [L260 §3](densepair.md), defined using absolute winding integrals on short pieces, and $K=\Gamma\setminus G$. Assume $\Gamma$ is square-free and almost every diameter in $(0,d)$ admits at most one geometric rectangle, for some $d>0$.

**Claim.** The set $K$ is nonempty, compact, perfect and nowhere dense. Its distance set
$$
                    \{|x-y|:x,y\in K\}
$$
is nowhere dense in some interval $(0,d_0)$. In every neighborhood of every point of $K$, for arbitrarily small diameter and angle tolerances, there is an **open interval** of diameters below the diameter tolerance carrying rectangles in the neighborhood with positive opening below the angle tolerance. For almost every diameter in a smaller open interval the rectangle is unique and has two adjacent vertices in $K$.

In particular if $K$ is countable, square exclusion would require a set of positive measure of diameters admitting at least two rectangles in every $(0,d)$. The claim makes no assertion that a perfect nowhere dense set will work.

## 2. Extending the local radial test to $K$

The nullity of $\Gamma$ follows from square exclusion. Normalize the enclosed area to $\pi$, scaling all diameter tolerances accordingly. If $G=\Gamma$ then the contour comparison of [L51](depth.md) gives Liouville regularity locally as in [L262 §3](tipreturns.md), and hence a square by finite concatenation. Thus $K$ is nonempty. By L261 §5 every sufficiently small open interval of diameters has a smaller open subinterval disjoint from the distance set. The latter is compact, so this proves the distance assertion. An open arc in $K$ would already realize all distances in some interval starting at zero by continuity. Hence $K$ has empty interior.

Fix $x\in K$. The proof of L262 applies at $x$ provided we also exclude two locally nondecreasing outgoing radii. For this we need control of the absolute winding integrals. On one such arm normalize its maximum squared radius to one. Use the continuous angular lift $\phi$ in turns, squared radius $r$ and first-hit values $A(u)$ of [L36](summation.md). The hypotheses there hold with exponent zero since only equal-radius pairs enter the return bound and they differ by less than one turn. Hence
$$
              \int_0^1 |A(u)|\,du<\infty,\qquad
                             r(t)\phi(t)\to0 .
$$

For the initial subarc ending at $t$ close it by the radial segment to the origin $x$. For almost every $0<u<r(t)$ there is a unique clock of squared radius $u$, since only countably many levels have plateaus. At any point $z$ of that circle off the closed trace the absolute index is bounded by
$$
                          |A(u)|+|\phi(t)|+3.
$$
Indeed the part before the hit, viewed from $z$, lies in a half-plane through the observer and costs at most half a turn. From the hit onward the lift about $z$ differs from the lift about the origin by the argument of $1-z/\gamma$ in a right half-plane, using centered coordinates and position $\gamma$ on the arm. Thus its increment differs by at most half a turn. The radial return costs at most half a turn. Outside the terminal disk the winding is zero. Polar integration therefore bounds the norm by
$$
           \pi\int_0^{r(t)}|A(u)|\,du+
                           \pi r(t)(|\phi(t)|+3)\longrightarrow0 .
$$
Differences of two such windings and one triangle control every subarc near the start. At all other points the radial coordinate itself gives a monotone coordinate in a smooth local chart. Splitting across $x$ by another triangle, two such arms would put $x$ in $G$. Thus at least one arm has descents arbitrarily near $x$.

L262 now supplies either the explicit concentric-arc family or the separated product minimum of L261, inside as small a neighborhood of $x$ as desired. For the short-component case the controlled alternative of L262 §3 is already excluded by $x\in K$.

## 3. The local diameter set contains an interval

In the explicit family this was proved in L262 §4. For the product minimum use [L261 §§2–4](peakbands.md) with $E=-J$, $t$ smaller than both $\pi/2$ and the angle tolerance, and $[s_0,M]$ as there. All distances on the two patches can be taken below $d$ and the prescribed diameter tolerance.

Choose smoothings indexed by $n$ with width $w_n\downarrow0$. At fixed $n$ take the subdivision and negative disk in the free-end minimax common to the full parameter family, including the time and bump comparisons there and **all convex mixtures of two steps** with centers in $[s_0,M]$ and this same width. This is a compact smooth family at fixed $n$. By the bounds in L261 a subsequence of the step minimaxes converges uniformly to a nondecreasing $t$-Lipschitz function $S$ with
$$
                        S(s_0)<0=S(M).
$$
Choose $s_*$ in the interior with $S'(s_*)=p>0$ and at most one geometric rectangle at that diameter. This is possible by absolute continuity and the assumed almost everywhere uniqueness, since the change of variable to $2\sqrt{-s}$ is locally bi-Lipschitz. In particular there are only finitely many possible positive openings at this value.

Fix $0<q<p$. Suppose there are $s_j\to s_*$ for which on the original product no return by an angle of magnitude in $[q,t]$ occurs at $E=s_j$. Use the chosen subsequence at indices $n_j$ so late that for each fixed $j$ we still have no such return on the approximating arcs for $|E-s_j|\le w_{n_j}$, by compactness. Here the condition concerns the two endpoints of the pure rotation, with starts on the plateau in the compact support, as in L261 §3. All limiting endpoints are interior to the prescribed arcs. Also take the uniform step minimax error and $w_{n_j}$ below $j^{-2}$. Choose $b=b_j\downarrow0$ so slowly that $j^{-1}+|s_j-s_*|=o(b)$. Write $w=w_{n_j}$.

As in [L263](mixsteps.md), use the mixture
$$
      \chi\big((1-\alpha) f_w(E-s_j)+
                     \alpha f_w(E-s_j+b)\big),\qquad 0\le\alpha\le1 .
$$
The minimax **decreases** by $pb+o(b)$ between the two endpoints. Its rate of decrease is bounded above by the maximum, over returning trajectories, of
$$
                 t\big(f_w(E-s_j+b)-f_w(E-s_j)\big)
$$
on the plateau, adjoining zero. This follows by the parameter comparison of L261 §3, this time bounding the negative derivative. All moving starts remain on the plateau and no full-time rotation returns by the same choice of $s_0$ as there. The expression is between zero and $tb$, and at or below the lower transition it is at most $2tw$.

For fixed $\alpha$ with $\alpha t>q$ and $\alpha t$ absent at $s_*$, there are eventually no returns in the open middle region. Otherwise compactness gives that angle at $s_*$. In the upper transition the rotation has magnitude at least $\alpha t$, impossible by the choice of $n_j$. Thus the maximum divided by $b$ tends to zero for these $\alpha$. The finitely many possible positive angles at $s_*$ cost zero measure. Integration and reverse Fatou give $p\le q$, a contradiction.

This proves there is a whole open interval of diameters with the local rectangles and angles bounded below by $q$ and above by $t$.

## 4. No isolated point

Apply [L261 §5](peakbands.md) in that open interval, shrinking the original diameter tolerance as needed. Almost every diameter in some smaller interval has a unique rectangle with exactly two adjacent vertices in $K$. The local rectangles of §3 must be these rectangles by uniqueness. Thus every neighborhood of $x$ contains at least two distinct points of $K$, proving perfection. A nonempty perfect compact metric space is uncountable, giving the stated consequence.
