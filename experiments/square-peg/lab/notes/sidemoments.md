# Reading two derivatives of the rectangle action

Status: Proof draft

## 1. A two-parameter test

Let $\Gamma$ be a null Jordan curve of enclosed area $\pi$, and fix $k_*>0$.
There is a Lipschitz function $A(s,k)$ on an open box about $(0,k_*)$,
with $A(0,k_*)=a(2\arctan(1/k_*),\Gamma)$, giving the following test.
Use the labeling $x-ky=s$ of [L272](sideoffset.md), allowing either sign
of $s$. Write
$$
       y_0=\max(0,-s/k),\qquad M>\operatorname{diam}\Gamma .
$$
At any differentiability point put
$$
         p=-A_s,\qquad q=-A_k,\qquad V=2q-p^2.
$$

* One has $y_0\le p<M$ and $V\ge0$. If $p>y_0$ there is an inscribed
  rectangle with $y=p$ and $x=s+kp$.
* If $V>0$, then $p>y_0$ and **every** $y$ in the interval
  $$
         p-\frac{V}{M-p}<y<p+\frac{V}{p-y_0}                    \tag{1}
  $$
  occurs with that same $s,k$. In particular $p$ is interior to a
  whole interval of side lengths.
* At a parameter with no genuine rectangle the action is differentiable
  with $(p,q)=(y_0,y_0^2/2)$. At $(0,1)$ this requires both derivatives
  to vanish if there is no square.

Thus the Hamilton–Jacobi inequality
$$
                  A_k+\tfrac12 A_s^2\le0                        \tag{2}
$$
holds almost everywhere. If the set of ordered pairs of positive side
lengths of inscribed rectangles has planar measure zero, **equality**
holds almost everywhere in the box. In that case $p$ satisfies the
conservation law $p_k=\partial_s(p^2/2)$ in distributions. No entropy
condition or choice of a classical solution is asserted.

## 2. The continuation to both signs

Fix the reference angle $\Theta_*=2\arctan(1/k_*)$ and keep that same
reference in [L234](selector.md) as both parameters vary. At each $J>0$
use the unique angle in $[0,\pi]$ solving
$$
       2\sqrt J(\cos(\beta/2)-k\sin(\beta/2))=s
$$
when this is possible, and clip to $0$ for $s\ge2\sqrt J$ and to $\pi$
for $s\le-2k\sqrt J$. Denote this choice by $\beta(s,k,J)$. Define
$Y(s,k,J)$ as the side $2\sqrt J\sin(\beta/2)$ on the solving region
and $y_0$ on either clipped region, also at $J=0$. It is continuous.
On the upper rotation plateau $Y$ is a formal value. The actual repeated
pair there need not have that side length.

The radial Hamiltonian after the reference rotation is
$$
 h(s,k,J)=\frac{(\min(s,0))^2}{2k}
              +\int_0^J(\beta(s,k,u)-\Theta_*)\,du .
$$
Use the fixed large radial cutoff of L272. At $s=0,k=k_*$ this vanishes.
The extra constant for negative $s$ makes the following derivatives
continuous across both thresholds:
$$
       h_s=-Y,\qquad h_k=-Y^2/2,\qquad
       h-Jh_J=-sY/2.                                             \tag{3}
$$
Indeed on the solving part $x=s+ky$, $4J=x^2+y^2$, so
$$
         \beta_s=-2/(y+kx),\quad \beta_k=-2y/(y+kx),
                    \quad dJ=(y+kx)\,dy/2
$$
in the last formula at fixed $s,k$. Integrating from the threshold,
where the side is $y_0$, gives (3) with the two derivatives of the
added constant. The angle is continuous at all breaks for $J>0$.
At $s=0$ take the limits of the derivatives from either side and use
continuity. The last identity again follows by scaling and at zero
means the continuous limit. The cutoff equals one throughout all
working trajectories.

In a small box define $A$ by this Hamiltonian and L234, using uniform
approximation and the fixed reference. It is Lipschitz by (3) and
signed comparison. For the smooth families below one can first replace
$J$ by $J+\delta$ in $h$ and smooth in the two parameters on a slightly
larger box. For fixed $\delta>0$ the moving breaks as functions of
$s$ are smooth, separate and have smooth one-sided formulas up to
the breaks. Thus parameter smoothing gives a smooth function also
in $J$ on the working range. As the two errors tend to zero the
values and both parameter derivatives converge uniformly. The
$J$ derivatives converge locally uniformly for $J>0$ and stay bounded
everywhere. Hence the physical maps and contact increments converge
uniformly even near $J=0$, by the factors $\sqrt J$ and $J$ there.

For fixed $k$ on the positive side of the box the strict decrease
argument of L272 §3 still applies, using this same reference. Indeed
the first and third smoothing laws are ordered with the strict
margin given by $Y>0$ on the working upper range. Below the third
break the combined motion is again the identity with zero increment.
In particular the test at $k=1$ uses the same action as L272 when
$k_*=1$.

## 3. The directional test

At a fixed parameter let $D$ consist of $y_0$ and all genuine side
lengths $y>y_0$ with $x=s+ky$ on $\Gamma$. It is compact in
$[y_0,M)$ by compactness of the four clocks, shrinking the box so
$y_0<M$. At a differentiability point, **for each** real direction
$(u,v)$ one has
$$
          up+vq=u y+v y^2/2\qquad\text{for some }y\in D .         \tag{4}
$$
Different directions can a priori give different $y$.

Restrict the parameter movie to that line and use
[L272 §4](sideoffset.md) with (3). Its nonzero covectors have ratios
equal to the negative parameter derivative of the smoothed Hamiltonian
at a spatial match. Their possible limits at the designated parameter
belong to the compact set on the right of (4). Indeed the physical
maps converge as in §2, and if $Y>y_0$ the angle is strictly between
zero and $\pi$, giving exactly the indicated sides. At a clipped
angle or $J=0$ we used the formal value. The ratios need not be
positive. One may add a fixed multiple of the line parameter to the
level to translate their bounded range into the interior of a positive
interval. This is an affine change of the translation-line coordinate
in [L238 §§3–6](splitangle.md), shifting the selector reading as well.
The vertical maps and their visible change are unchanged after shifting
the levels back. A missing neighborhood of the derivative ratio is
therefore impossible by that finite selection argument. This gives
(4). When the right side only occurs at genuine $y$, along
any fixed normalized smooth approximation we can require a realizing
limit with
$$
                  B_n\longrightarrow -A(s,k)-s y/2\pmod\pi
$$
as in L272. This permits the parameters to tend to the designated ones.

For a fixed line direction at a parameter, if the possible readings
on the right of (4) lie in a narrow interval, then all nearby directional
secants of $-A$ in that direction lie in any slightly larger open
interval. Indeed $D$ is upper semicontinuous by compactness. At almost
every point on any nearby parallel segment the scalar derivative exists
and the same proof works on that line alone. Integrate using absolute
continuity. Thus if $D=\{y_0\}$, applying this in the two coordinate
directions and adding the increments proves the stated differentiability.

## 4. What a strict inequality forces

Taking $(u,v)=(1,0)$ gives $p\in D$. Taking $(-p,1)$ gives
$V=(y-p)^2\ge0$ for some $y\in D$. Applying (4) with
$u=-(M+y_0)$ and $v=2$ also gives
$$
                 V\le(p-y_0)(M-p)
$$
by $(y-y_0)(y-M)\le0$. In particular $V>0$ forces $p>y_0$.

Suppose $V>0$ and fix a nonzero $z$ with $p+z$ in (1). Choose
$v=2$ and $u=-2p-z+V/z$. In the unknown $w=y-p$, equation (4)
then reads
$$
                         (w-z)(w+V/z)=0 .
$$
For $z>0$ the second root puts $y$ below $y_0$ and for $z<0$ it puts
$y$ above $M$. Hence only $p+z$ is possible. This proves (1), including
the center by the first coordinate test. It gives the phase conclusion
of §3 for each such side separately.

The set of side pairs is measurable by compact exhaustion away from
zero. For each fixed $k$ the linear coordinate change $(x,y)\mapsto
(x-ky,y)$ has determinant one. If the side set is null, almost every
$s$ has a null section. Fubini and almost everywhere differentiability
therefore give $V=0$ almost everywhere in the box. Commuting the two
distributional derivatives gives the conservation law.

## 5. An integrated bound

For $k_1<k_2$ and any two points of the box,
$$
      A(s_2,k_2)-A(s_1,k_1)
          \le \frac{(s_2-s_1)^2}{2(k_2-k_1)} .                  \tag{5}
$$
On the segment of speed $w=(s_2-s_1)/(k_2-k_1)$ in the $s$ coordinate,
the derivative with $k$ as time is $-w y-y^2/2\le w^2/2$ almost
everywhere by the one-dimensional form of (4). Integration proves
(5), even if the whole segment belongs to the exceptional set for
joint differentiability. In particular, if $A(0,k)$ is constant on
$[k_1,k_2]$, then at interior $k$,
$$
        -\frac{s^2}{2(k_2-k)}
        \le A(s,k)-A(0,k)
        \le \frac{s^2}{2(k-k_1)} .
$$
A quadratic drop in the offset is compatible with strict decrease.
These conclusions do not show that $p$ is positive at $(0,1)$.

## 6. Holding the action fixed

One can still read a side from the motion of a level when both ordinary
derivatives vanish. For each fixed $k$, $A$ is strictly decreasing in
$s$. For $s>0$ this is §2. For $s<0$ use the one-dimensional test
$-A_s\ge -s/k>0$ almost everywhere. Continuity gives the result across
zero. Thus locally at any interior parameter, for every nearby level
$c$ there is a unique continuous function $S_c(k)$ with
$$
                         A(S_c(k),k)=c .
$$
Use strict inequalities at two bracketing offsets to choose the common
neighborhood. Each such function is nonincreasing and $M/2$-Lipschitz.
Indeed $A$ is nonincreasing at fixed $s$ by (4) on a vertical line,
and nondecreasing along $ds/dk=-M/2$ by the same test since
$y(y-M)/2\le0$. Compare the two values with $c$ and use strictness.

Fix $s=S_c(k)$. For **every** limit
$$
              v=\lim_{j\to\infty}
                \frac{s-S_c(k+\delta_j)}{\delta_j},
                  \qquad 0\ne\delta_j\to0 ,
$$
one has $2v\in D$. Thus whenever $2v>y_0$ the actual sides
$x=s+2kv$, $y=2v$ occur on the original curve.

Here are details, since the implicit function theorem need not apply.
Pass to a subsequence of one sign. Suppose first $v>0$ and $2v\notin D$.
For $w<v$ sufficiently close to $v$, along the line
$(s-w\delta,k+\delta)$ the possible negative derivatives read
$$
                          P=y(y/2-w).
$$
By the gap at $2v$ and compactness there is a fixed $\alpha>0$ such
that for all these $w$, at all nearby parameters $P\le0$ or
$P\ge\alpha$. Indeed the low group remains uniformly below $2w$ and
the high group uniformly above. The same gap holds on limiting
covectors by §3. For each fixed $w$, split at the closed interval
$[\alpha/3,2\alpha/3]$ by L238 §§3–6, with the same affine level
shift as in §3. Immediately on the chosen side of $\delta=0$ only
one of the two kinds of formulas is needed. To see this last point,
opposite kinds have strictly ordered secant ranges, so each of the
finitely many pairs can meet at most once. Away from their crossings
a continuous selection cannot change kind. Together with the
line derivative test this says that on a sufficiently short one-sided
interval either the negative derivative is almost everywhere
nonpositive or it is almost everywhere at least $\alpha$.

But strict decrease in $s$ gives for all sufficiently large $j$
$$
  0<\frac{c-A(s-w\delta_j,k+\delta_j)}{\delta_j}
        \le M(v-w)+o(1).
$$
For the upper bound compare with $S_c(k+\delta_j)$ and integrate
the $s$ derivative bound. The signs in the numerator and denominator
reverse together for negative $\delta_j$. Choose $w$ so close that
$M(v-w)<\alpha$. Neither derivative alternative is possible after
integration. This proves the assertion for $v>0$. For $v=0$ only
$y_0>0$ needs consideration. Then the same line test at $w=0$ gives
a uniform strictly positive lower bound for the negative derivative,
contradicting $s-S_c(k+\delta_j)=o(|\delta_j|)$.

In particular a square-free curve must have
$S_{A(0,1)}(k)=o(|k-1|)$ near $k=1$ in the quarter-turn box.
A nonzero limiting secant there would give a square even if ordinary
differentiation of $A$ gave no positive side.
