# A common side that is longer in one rectangle and shorter in another

Status: Proof draft

## 1. A consequence of square exclusion

Suppose a Jordan curve $\Gamma$ has no positive square. Write $D$ for
its diameter. There are arbitrarily small lengths $s$ each admitting
two inscribed rectangles with sides
$$
                 (s,y_-),\quad(s,y_+),\qquad 0<y_-<s<y_+ .
$$

More precisely, the following hold.

1. The **longer** sides have positive measure in every sufficiently
   small positive interval.
2. There is an open set $U$ of density one at zero on which every
   $s$ admits a companion side $y_+>s$.
3. Every nonempty open subinterval of $U$ contains a set of positive
   measure of $s$ admitting both rectangles. Under the additional
   hypotheses of [L276](sidetraverse.md), for each $0<\epsilon<D$
   the set admitting both with $y_+>D-\epsilon$ has density one
   at zero.

Density here is one-sided Lebesgue density. For the general claim we
need openness in part 2. A set of density one alone could miss all
the lengths in part 1. The proof uses the missing square to separate
derivative readings. See §5 for the issue with requiring a nearly
maximal partner in the general case.

We work at enclosed area $\pi$. A square-free trace is null by
translation continuity. The assertions on lengths scale back directly.

## 2. Capping the rotation

Use $J=|X-Z|^2/4$ and the clockwise convention of
[L272](sideoffset.md). For $0\le k\le1$ and $s>0$ let
$\beta_{s,k}$ be the angle solving $x-ky=s$ clipped to zero below
$4J=s^2$ as in L272, with $k=0$ given by L274 §4. Cap it also
at $\Theta=\pi/2$:
$$
  P_{s,k}(J)=\min(\Theta,\beta_{s,k}(J)),\qquad
  H_{s,k}(J)=\int_0^J(P_{s,k}(u)-\Theta)\,du .
$$
Use this Hamiltonian after the quarter turn with the common large
radial cutoff as in [L236](realdiam.md). On the lower plateau the
motion is the identity with zero increment. On the upper plateau
a match requires a square of positive size.

For $k<1$ the upper plateau begins at $J=s^2/(2(1-k)^2)$. With
$Y=0$ on the lower part, $Y=y$ on the solving part and $Y=s/(1-k)$
on the upper part,
$$
       \partial_s H_{s,k}(J)=-Y,\qquad
       H_{s,k}(J)-J\partial_J H_{s,k}(J)=-sY/2 .                 \tag{1}
$$
Indeed L272 (3) and L274 (2) apply up to the cap. Beyond the cap
$H_{s,k}$ stays constant in $J$ at $-s^2/(2(1-k))$, giving the
same formulas. For $k=1$ there is no upper plateau at finite $J$.
These functions and derivatives are continuous for $s>0$, including
as $k\to1$ on bounded ranges. We always have $0\le Y\le2\sqrt J$.
Thus the Hamiltonian size is $O(s)$ uniformly in $k$ on the working
compact set. Let $C_k(s)$ be its [L234](selector.md) selector.
Uniformly for $0<s<s_0$ with $s_0$ sufficiently small, it stays a
fixed distance from $0,\pi$.

## 3. Strict decrease and an actual longer side

At each fixed $k$, $C_k$ is Lipschitz and strictly decreasing on
$(0,s_0)$. Indeed averaging the Hamiltonian over small $s$ intervals
makes it smooth as in L272 and [L274](oneside.md). The extra moving
break in $s$ for the cap is smooth at positive $J$, and the integrands
agree across it. The strict comparison of L272 §3 applies. Beyond the
second averaging interval's lower-rotation threshold the two
Hamiltonian margins used there are strictly positive since $Y>0$,
including on the upper plateau. A common match for the ordered
family of midpoint translations would put a whole small circle on
$\Gamma$. Below the third law's lower threshold the identity has
no match at the common positive level in the inverse chart. This
last exclusion uses the chart calculation in L272, independent of
the cap.

At any differentiability point with $p=-C_k'(s)>0$ there is an actual
rectangle on $\Gamma$ with
$$
                      y=p,\qquad x=s+kp>p .                    \tag{2}
$$
Apply L272 §4 and [L238](splitangle.md) to the smoothed movie at
fixed $k$. By (1) the nonzero covector ratios are averages of $Y$.
The finite selection argument supplies limiting matches with $Y=p$.
The lower plateau and its boundary have $Y=0$. The upper plateau
and its boundary would give a positive square on $\Gamma$ because
$s>0$. The remaining matches satisfy (2) by the uncapped formula.
Thus for every $k\in[0,1]$ a positive measure of offsets in
each subinterval have solutions with $x>y$. Taking $k=0$ gives
part 1.

Under L276 regularity take the sequence of approximations in its §2.
For fixed $s\in(0,s_0)\setminus N$ and fixed $k$ the smooth
approximants have actual matches at the prescribed parameter by
L272 §4, passing from smoothing at fixed approximation. The identity
region is excluded by the level. Along a sequence the case $y\to0$
would have $x\to s$, with the contact term tending to zero by (1),
contrary to the common exceptional set test in L276 §2. Compactness
excludes the upper plateau in the limit. Thus every such $s$ works
simultaneously for all $0\le k\le1$ with $x>y$.

## 4. An open set of shorter sides

Now use the **uncapped** function $A$ of L274 §4 at $k=0$, anchored
at the half turn. Put $p(s)=-A'(s)$ at differentiability points.
We may shrink $s_0$ so this function is defined on the interval
and $s_0<D/2$. L274 (5) gives
$$
                \int_0^r(D-p(s))\,ds=o(r),\qquad 0\le p\le D .
$$
So the differentiability points with $p(s)>s$ have density one.

Fix any such point $s_*$. There is a uniform gap in possible
companion lengths about $s_*$ for first sides near $s_*$, by
compactness and square exclusion. It is also a gap for the ratios
of the smoothed movies of L274 §4 over a neighborhood of
$(s_*,A(s_*))$ for all sufficiently late approximations. Otherwise
take shrinking neighborhoods and widths and a subsequence realizing
ratios tending to $s_*$. By (2) of L274 these ratios are averages of
$\sqrt{(4J-s^2)_+}$ over shrinking intervals. Their positive limit
forces a true rectangle with both sides $s_*$.

Choose a closed interval $[b_-,b_+]$ strictly inside this gap with
$b_-<s_*<b_+$. The finite formula conclusion of L238 §§3–6 applies
with the positive comparison target of L274 §2. Thus near $s_*$
the function $A$ selects among finitely many Lipschitz formulas with
negative secants either all at most $b_-$ or all at least $b_+$.
After shrinking, any formula still used agrees at $s_*$ and every
formula used arbitrarily near it must be of the second kind, by the
derivative there. The remaining finite selection has negative
derivative at least $b_+$ almost everywhere on a neighborhood of
$s_*$. Indeed at a differentiability point one formula recurs along
a sequence approaching it. Shrink the neighborhood within $(0,b_+)$.
By L274 the corresponding rectangles have companion length at least
$b_+$ at almost every parameter there. Taking limits by compactness
extends that existence to the whole neighborhood.

The union of these neighborhoods is the desired $U$. Part 1 now
applies in each of its intervals. Under L276 regularity intersect
the full-measure longer-side set of §3 with the density-one set
of L274 (3) to obtain the last assertion of §1.

## 5. What could prevent a nearly maximal partner?

Fix $0<\epsilon<D$. Suppose no $s$ sufficiently close to zero admits
both rectangles with $y_+>D-\epsilon$. Then for a set of $s$ of
density one at zero, **every** length in
$$
                         [D-\epsilon,D-\epsilon/2]
$$
is a companion side. Indeed take $s$ so small that $s<D-\epsilon$,
with $p(s)>D-\epsilon/2$. Such differentiability points have density
one. If some length in that interval were missing, compactness gives
a gap about the missing length for the same movie as in §4. Repeating
§4 at $s$ with that gap yields an entire neighborhood on which
the companion can be taken greater than $D-\epsilon$. Part 1 gives
the forbidden simultaneous pair in that neighborhood.

This implication does not rule out an interval of companions. It
separates the use of the gap at equality in §4 from any claim of a
gap near the diameter.
