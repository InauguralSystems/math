# A73 · Staggered peaks and the need for an actual third contact

Status: Proof draft

Use the separated arms of [A66](tips.md) and the prefix notation of [A70](tandem.md). A chord divides a positively oriented Jordan curve into two open arms strictly on opposite sides. At each endpoint the curve lies in a sector of aperture at most $90^\circ$, with no two equal-radius perpendicular contacts. Normalize the chord to unit length, placing the tested tip at $q=(1,0)$ and the other at $p=(0,0)$. The closed prefixes ending at upper $A$ and lower $B$, starting at $q$, are $U_A,V_B$. A first horizontal hit of $R$ means the first point at horizontal distance $r=R$ from the tested tip, reading the arm away from that tip. The absolute heights on the two arms are $u,v$.

## 1. A local test at an opposing record

Suppose there is no positive cyclic square. Use the common tip of A66. Take first horizontal hits $A,B$ of any $0<R<1$ on the upper and lower arms, respectively. If $v_B=\max_{V_B}v$, the upper prefix $U_A$ must contain a point $D$ satisfying
$$
 R-u_A-v_B\le r_D<R-u_A,\qquad u_D\ge u_A.                     \tag{1}
$$
The same holds with the arms exchanged. Only a narrow horizontal interval is tested on the responding arm, even if it has much higher peaks elsewhere.

Indeed use upper $X$ and lower $Y$, with $D=X+i(Y-X)$ and $C=Y+i(Y-X)$. The first family in A70 (4) exits the prefix rectangle $U_A\times V_B$ with $D$ on the earlier upper arc and $C$ strictly inside the hull of the two current prefixes. On the lower face $Y=B$ one has $-y_C=v_B+R-r_X\ge v_B$, impossible by the record and strictness. On the upper face $X=A$ one has $r_D=R-u_A-v_Y$ and $u_D=u_A+R-r_Y$. Use $0<v_Y\le v_B$ and $r_Y\le R$. The other family gives the reflected assertion. Excluding both tips at any two levels forces a square whose counterclockwise vertex order agrees with the positive traversal.

The [exact checker](../STAGGER.md) tests (1) on entire ranges of levels for polygons. In its example the lower first hit sets a record and the upper prefix has a higher peak. The required narrow slab nevertheless misses all sufficiently high points. The example excludes both tips on $[6/25,13/50]$ even though A70 with zero and unit tilts finds no violation on that range.

## 2. What the support tests alone allow

There are arms on which (1) excludes **both tips**, yet every individual comparison in A66 and every simultaneous comparison in A70 holds at **both tips**. In fact there is, at either tip, an open set of ordered pairs $(X,Y)$ containing pairwise disjoint open paths approaching both limiting corners of the parameter square, with
$$
 D=X+i(Y-X)\in\operatorname{int}\operatorname{conv}U_X,\qquad
 C=Y+i(Y-X)\in\operatorname{int}\operatorname{conv}V_Y.          \tag{2}
$$
Both projected parameters can be strictly increasing along each path. Thus even replacing the missing contacts by membership in the **separate** prefix hulls, allowing all directions of linear comparison, and prescribing the order of two such paths does not yield an impossibility. This is an obstruction to a relaxation. The paths are not claimed to be actual three-contact families.

Measure $r$ from the right tip of a unit chord. Write
$$
 L(r)=r(1-r),\qquad \theta(r)=40\log\frac r{1-r},\qquad \epsilon=10^{-3}.
$$
Let $f$ be continuous, of period 2, equal to $(-1)^j$ within $1/5$ of every integer $j$, and linear on the remaining intervals. Thus $f$ is even, $f(t+1)=-f(t)$, and its Lipschitz constant is at most 4. Take the two graphs
$$
 u(r)=\epsilon L(r)(.55+.45 f(\theta(r))),\qquad
 v(r)=\epsilon L(r)(.55-.45 f(\theta(r))).
$$
Use ordinate $u$ above and $-v$ below the chord, setting both heights to zero at the tips. All slopes from either tip have magnitude at most $\epsilon$, so the acute sectors hold. The same formulas apply on measuring from the other tip, since $L(1-r)=L(r)$ and $\theta(1-r)=-\theta(r)$. Rotation interchanges the arms, which merely replaces $f$ by $-f$ throughout the argument.

Here are useful elementary estimates. If $t<r$ and the phase difference is at most 2, then
$$
 .95L(r)<L(t)<1.06L(r),\qquad r-t<.052L(r).
$$
If that difference is at least $1/5$ as well, then $r-t>.004L(r)$. Indeed the derivative of $r$ with respect to phase is $L/40$ and that of $\log L$ is $(1-2r)/40$. Integrate, using $e^{-.05}>.95$ and $e^{.05}-1<.052$.

For (1) choose $R<1/2$ with $\theta(R)$ an integer at which the lower height is $\epsilon L(R)$. This is a strict record since $L$ increases up to $1/2$. On $[R-1.1\epsilon L(R),R]$ the upper height is $.1\epsilon L(r)$, because this interval stays in the plateau of phase radius $1/5$. The upper height increases strictly there, so (1) fails. Such choices exist arbitrarily close to either tip.

## 3. The paths

Choose any constant $|\eta|<.02$. For the upper point $X$ at distance $r$ take the lower point $Y$ at distance $r+d$, where
$$
 w_0=1.1\epsilon L(r),\qquad
 d=\epsilon w_0(2f(\theta(r))+\eta),\qquad w=u_X+v_Y.
$$
We have $|d|<.000003L(r)$, so both distances belong to $(0,1)$. The map $r\mapsto r+d$ is strictly increasing since $|d'|\le1.1\epsilon^2(2.02+320)<.001$ on the linear phase pieces. The strict interval for $\eta$ gives an open set in the parameter square since $d$ depends affinely on $\eta$ with a positive coefficient. The paths are disjoint for different $\eta$ and all approach both limiting corners. Their relative offset changes sign infinitely often at both tips.

At $t=r$ or $r+d$ let $h$ be the height of that arm and let $g$ be $f(\theta(t))$ for the upper or $-f(\theta(t))$ for the lower. Then $h=\epsilon L(t)(.55+.45 g)$. In each case the added point has horizontal distance $t-w$ and signed height toward its own side of the chord equal to
$$
 h-\xi\epsilon w,\qquad
 \xi=\frac{d}{\epsilon w}\ \text{on the upper arm},\qquad
 \xi=-\frac{d}{\epsilon w}\ \text{on the lower arm}.
$$
We have
$$
 0<w<.002L(t),\qquad |\xi-2g|<.1.                             \tag{3}
$$
Indeed $L$ is 1-Lipschitz, and both height functions have Lipschitz constant at most $\epsilon(1+.45\cdot4\cdot40)=.073$. Thus $|w-w_0|\le.073|d|<.001w_0$. Also $|\theta(r+d)-\theta(r)|<.00013$ by the bound on $d$ and the derivative $40/L$. These estimates give (3).

To place the target in the interior of its own prefix hull, compare heights on chords from the current point at distance $t$ to earlier points. We give a strict upper and a strict lower comparison at distance $t-w$.

* If $g\ge .6$, then $\xi>1$ and the chord to the tip has height $h-(h/t)w$ strictly above the target, since $h/t\le\epsilon$. If $g<.6$, use instead the previous peak center, where the arm coefficient is 1. Its phase distance is between $1/5$ and 2, so its horizontal distance $t_*$ satisfies $.004L(t)<t-t_*<.052L(t)$. Its height is above $.95\epsilon L(t)$ and the present one is below $.82\epsilon L(t)$. The chord height at $t-w$ exceeds $h+(.13/.052)\epsilon w$, above the target by (3).
* If $g\le-.6$, then $\xi<-1$ and the chord to the tip is strictly below the target. Otherwise use the previous trough center of coefficient $.1$, with the same distance bounds. Its height is below $.106\epsilon L(t)$ and the present one exceeds $.28\epsilon L(t)$. The chord height is below $h-(.174/.052)\epsilon w$, below the target by (3).

These two chords and their common endpoint bound a nondegenerate triangle. The target is strictly between its two sides at a horizontal distance strictly between the common endpoint and both earlier endpoints. This proves (2).

## 4. All levels and all tilts

Any one of these paths exits every prefix rectangle of interior cuts. At an exit on the upper face, **every** nonconstant linear functional at $D$ is strictly less than its maximum on the cut upper prefix. At a lower exit the same is true for $C$ and the cut lower prefix. Thus A70 (6) or (7) holds with strict first inequality, even if either tilt is negative and the corresponding upper bound is enlarged to account for the other arm. At the first hits of $r-\mu u=t$ and $r-\lambda v=t$ this proves A70 (1) for every $0<t<1$ and every $\lambda,\mu\ge0$. At horizontal cuts an upper exit gives both $u_A<\max_{U_A}u$ and $u_A<h_U(A)(R-u_A)$ by strict containment, or the lower exit gives the reflected pair. This proves A70 (2). At unit tilts cut instead at the two peak heights within the respective prefixes. An upper exit forces $2u_{\rm peak}<t$ and a lower exit forces $2v_{\rm peak}<t$ by the same strict inequalities and $u,v<r$. This proves A70 (3).

For completeness the individual tests of A66 also hold. At any probe of distance $r$ and absolute height $u\le\epsilon L(r)$, use on the other arm the latest trough center $B$ no farther than $r$. Its distance $b$ obeys $L(b)>.95L(r)$. The preceding peak center at distance $a$ has phase difference 1 from that trough, so $L(a)>.95L(b)$ and $b-a>.023L(b)$ by integration as above. Thus the reversal exceeds $.85\epsilon L(b)>.8\epsilon L(r)$, and the series is at most $1.2\epsilon L(r)<r$. The trapezoidal bound follows as in A66. Write $s=u/r\le\epsilon(1-r)$. The peak slope $\epsilon(1-a)$ exceeds $s^2/(1-s+s^2)$. The very same trough and peak give a tilted reversal divided by $b$ exceeding
$$
 (.85\epsilon+.023\lambda)(1-b)>
 \frac{s^2+\lambda s}{1+s^2}
$$
for every $0\le\lambda\le1$, including the untilted reversal ratio. All these checks apply unchanged at the other tip.
