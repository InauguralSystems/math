# A51 · A logarithmic angular envelope for moving disks

Status: Proof draft

## 1. Setting and consequences

Let $c:[0,1]\to\mathbb R^2$ satisfy
$$
 \kappa|s-v|\le |c(s)-c(v)|\le\lambda|s-v|,
 \qquad 0<\kappa\le\lambda<1.                                      \tag{1}
$$
Let $r:[0,1]\to[0,1]$ be continuous and nondecreasing with $r(0)=0$, $r(1)=1$ and $r(t)>0$ for $t>0$. Use radians in
$$
 z(0)=c(0),\qquad z(t)=c(r(t))+r(t)e^{i\theta(t)}\quad(t>0),
$$
where $\theta$ is any continuous lift. The disks are strictly nested at distinct radii. The path need not be simple for the angular estimates.

**Theorem.** If $z$ has no square, there are absolute constants $C,C_p$ such that, with
$$
 B=\kappa^{-1}(1+\log(1/(1-\lambda))),
$$
on every sufficiently small dyadic band $b\le r\le2b$ there is a baseline $A_b$ satisfying
$$
 |A_b|\le C_z+C B\log(1/b),\qquad
 \frac1b\int_{b\le r\le2b}\exp\!\left(\frac{|\theta-A_b|}{C B}\right)\,dr\le C.     \tag{2}
$$
Here $dr$ is the Stieltjes measure of the monotone radius and $C_z$ may depend on the lift and the outer part of the path. In particular
$$
 \left(\frac1b\int_{b\le r\le2b}|\theta|^p\,dr\right)^{1/p}
 \le C_z+C_p B(1+\log(1/b))\quad(1\le p<\infty),\qquad
 \int_0^1 r|\theta|\,dr<\infty.                                      \tag{3}
$$
The lift as a function of radius also has bounded mean oscillation on $(0,1/2]$, with seminorm at most $CB$. On each band one can remove at most an absolute constant number of exceptional radii and bound the angular deviations pointwise by logarithmic functions of distance to these radii.

If $z$ is a Jordan arc under these square-free hypotheses, then
$$
 z\text{ is Liouville regular}\quad\Longleftrightarrow\quad
 r(t)^2\theta(t)\longrightarrow0\quad(t\downarrow0).                    \tag{4}
$$
For instance a monotone lift satisfies $|\theta|=O_z(1+\log(1/r))$ in the absence of squares. The same conclusion holds for lifts with bounded backtracking, meaning that for some sign $\sigma$ and finite $M$ we have $\sigma(\theta(t)-\theta(u))\ge-M$ whenever $u<t$ sufficiently small. Thus a Jordan curve consisting of finitely many such bounded-backtracking disk arms and Liouville regular arcs inscribes a square by [Asano–Ike](https://arxiv.org/abs/2609.11598v3). The weaker condition $b^2 D_b\to0$ of §5 also suffices on each arm. Arbitrary angular reversals are allowed in (2)–(4). Estimate (2) alone does not control the pointwise limit in (4) at very narrow reversing spikes.

## 2. Two input tests

We use two previous square tests, stated here in the forms needed.

* By [A42 §4](offsets.md), on a radius band $[b,2b]$ of a square-free path, if two subintervals $I,J$ have angular oscillation at least $3\pi$ each, and $s_I,s_J$ are midpoint radii of their respective radius ranges of widths $\Delta_I,\Delta_J$, then
$$
 |c(s_I)-c(s_J)|<20\max(\Delta_I,\Delta_J).
$$
Indeed a constant radius interval of such angular oscillation covers a circle, and otherwise failure of the inequality lets one freeze both centers at radial midpoints and apply the two-annulus test there. This uses only the upper Lipschitz bound by one.
* By [A45](plateau.md), for a path in a fixed polar frame with squared distance range in $[m^2,5m^2/4]$, suppose the squared distances of the endpoints are strictly below $2a-b'$ and strictly above $2b'-a$, respectively, where $[a,b']$ is the squared distance range on a middle subinterval. If the two remaining end pieces have angular oscillation in turns at most $N+1/6$ for an integer $N\ge0$, absence of a square gives absolute net change strictly below $4N+7/4$ turns. This conclusion uses the net angle across the whole interval, irrespective of reversals inside it.

## 3. A local bound away from one radius

Write $W=[q-w/2,q+w/2]$, where $0<w\le q/128$ and $W\subset(0,1]$. A radius interval always means its full time preimage. If the angular oscillation on $W$ is less than $3\pi$, the estimates below hold directly. Otherwise let $I_*$ be a subinterval of its time preimage of least radius width among all subintervals with angular oscillation at least $3\pi$, and let $s_*$ be its midpoint radius. The minimum exists by compactness and continuity of oscillation in the two endpoints, and the width is positive by the circle observation.

For every subinterval $I$ with that much oscillation and every $s$ in its range, the first test and (1) give
$$
 \kappa|s-s_*|\le |c(s)-c(s_*)|\le21\Delta_I .                        \tag{5}
$$
On either connected tail $W\cap\{|s-s_*|\ge L\}$, $0<L\le w$, we therefore have
$$
 \operatorname{osc}\theta
 \le 3\pi\left(1+\frac{21}{\kappa}\log\frac wL\right).               \tag{6}
$$
Indeed between the two extreme lift values extract successive traversals of $3\pi$ by taking first hits of successive levels in the appropriate direction. The radius intervals have disjoint interiors and each contributes at least $\kappa/21$ to the integral of $ds/|s-s_*|$ by (5). The total on one side is at most $\log(w/L)$. This also proves the estimate for truncated tails, and no strict monotonicity of $r$ was used.

## 4. Comparing the two sides

The core of $W$ is $U=[q-w/8,q+w/8]$. We claim there is a real $a_W$ and a radius $s_W\in W$ such that
$$
 |\theta(t)-a_W|\le C B+\frac{C}{\kappa}\log\frac w{|r(t)-s_W|}
 \qquad(r(t)\in U,\ r(t)\ne s_W).                                  \tag{7}
$$
If $\operatorname{osc}_W\theta<3\pi$, take any lift value there and any $s_W\in W$. If $s_*$ is outside the central half $[q-w/4,q+w/4]$, apply (6) with $L=w/8$ on the side containing $U$ and take a lift value in $U$ as baseline. In both cases a uniform bound $C/\kappa$ already suffices.

It remains to treat $|s_*-q|\le w/4$. Freeze the center at $c(s_*)$. For $s=r(t)$ the new radius $R(t)=|z(t)-c(s_*)|$ satisfies
$$
 |R-s|\le \lambda|s-s_*|,\qquad |R-s_*|\le2|s-s_*|.
$$
In particular $(s_*+2w)^2/(s_*-2w)^2<5/4$ since $s_*\ge127w$. The frozen angle has a lift $\phi$ with $|\phi-\theta|<\pi/2$ throughout, because the displacement of the center is strictly smaller than $s$ and the short difference is continuous.

Put $L=(1-\lambda)w/256$ and take the full preimage of $[s_*-L,s_*+L]$ as the middle piece. Its frozen squared range $[a,b']$ is contained in $[(s_*-2L)^2,(s_*+2L)^2]$. At the initial endpoint of the window $R\le s_*-64L$ and at the final endpoint $R\ge s_*+64L$. These estimates imply the strict endpoint conditions, since
$$
 (s_*-64L)^2<s_*^2-12s_*L+4L^2\le2a-b',
 \qquad
 (s_*+64L)^2>s_*^2+12s_*L+4L^2\ge2b'-a .
$$
By (6), the frozen end oscillations are at most $C B$ radians. Choose $N$ to be the ceiling of the larger end oscillation in turns. A45 gives an absolute net change at most $C B$ in radians for $\phi$, hence for $\theta$ as well. This is the only place where we compare the two sides across the exceptional radius. Take the initial value of $\theta$ on $W$ as $a_W$ and $s_W=s_*$. On each side use (6) with $L=|r(t)-s_*|$ back to the corresponding endpoint. The net comparison proves (7), in this case throughout $W$.

## 5. Overlaps and the integral

Choose $q_0=1/2$, $q_j=q_0(1-1/1024)^j$, $w_j=q_j/128$, and take windows and cores $W_j,U_j$ as above with baselines $a_j$. Consecutive cores overlap in a radius interval of length at least $w_j/10$, since their centers are separated by $w_j/8$ and their half-lengths are $w_j/8,w_{j+1}/8$. On the overlap choose any radius outside both exceptional neighborhoods of radii $w_j/100$ around $s_{W_j}$ and $s_{W_{j+1}}$. Such a radius exists by length and is attained by continuity. Applying (7) at one common time gives
$$
 |a_{j+1}-a_j|\le C B.
$$
Consequently $|a_j|\le|a_0|+C B j$. This avoids treating the ends of nonoverlapping windows as good cuts.

Each sufficiently small dyadic band is covered by the cores it meets. There are at most an absolute constant number of them, their widths $w_j$ are comparable to $b$, and their indices are $O(1+\log(1/b))$. Use any one of their baselines as $A_b$. The others differ from it by at most $C B$. Equation (7) proves the stated pointwise version, with one exceptional radius per core. Since the pushforward of $dr$ by $r$ is Lebesgue measure, the exponential average in (2) follows by integrating a constant times $(w_j/|s-s_{W_j}|)^{1/2}$ on each core, choosing $C$ large. This proves (2), then (3) by integration or exponential moments and dyadic summation. The same argument gives $\int r^a|\theta|^p\,dr<\infty$ for all $a>-1$ and finite $p\ge1$.

For bounded backtracking, each value on the band is between the angles at a point of the adjacent smaller band and a point of the adjacent larger band, up to an additive error $M$ and the common orientation sign. Choose points in the adjacent bands with absolute angles at most their mean absolute values. The logarithmic pointwise bound follows.

### Bounded mean oscillation on the full radius interval near zero

The same estimates bound the BMO seminorm, including on intervals much shorter than their distance to zero. Regard the angle as a function $f(s)$ of the radius by taking any one value on each radius fiber. This is measurable by taking first hits, and any choice differs only on the countably many plateau radii. If $I\subset(0,1/2]$ has midpoint $q$ and length $d>0$, write $f_I$ for its mean. Then
$$
 \frac1d\int_I |f-f_I|\,ds\le C B. \tag{7a}
$$
For $d\le q/512$ use (7) with $w=4d$. The mean of the logarithm on this core is at most $1+\log 8$ by integrating its level sets. This bounds the mean deviation from $a_W$, and using $f_I$ costs at most a factor two.

For $d>q/512$, the upper endpoint $v$ satisfies $v<513d$. Cover $(0,v]$ by consecutive dyadic bands starting with $[h,2h]$ where $h<v\le2h$. The construction of §5 works up to radius $1/2$ since the first core contains $1/2$. The baselines of adjacent bands differ by at most $CB$, since a core containing the common endpoint links the two bounded chains. The mean deviation on band $j$ from the first baseline is therefore at most $C(1+j)B$ by (2). Summation with lengths $2^{-j}h$ gives (7a). A general BMO function can have high narrow peaks, so (7a) does not yield the pointwise condition (4).

### A changing preferred direction

For each sufficiently small dyadic $b$ let
$$
 D_b=\min_{\sigma=\pm1}
 \sup_{u\le v,\ b/2\le r(u)\le r(v)\le4b}
       \sigma\big(\theta(u)-\theta(v)\big).
$$
Repeating the comparison with points of the two adjacent bands gives
$$
 \sup_{b\le r(t)\le2b}|\theta(t)|
 \le D_b+C_z+CB(1+\log(1/b)).
$$
The sign may change from band to band. Thus $b^2D_b\to0$ suffices for (4), and it is necessary if $r^2\theta\to0$ by direct comparison on the enlarged bands. This allows reversals growing with $1/b$ without a summability assumption on the sequence $b^2D_b$.

## 6. The primitive on compact positive subarcs

Translate so $c(0)=0$, put $C=c\circ r$, $V=r e^{i\theta}$, $z=C+V=(x,y)$, and let $[u,v]=\det(u,v)$. On positive time intervals the following expression specifies primitive increments for $y\,dx$, using Stieltjes integrals and endpoint differences $\Delta$:
$$
 2\Delta F
 =\Delta\big(xy-[C,V]-r^2\theta\big)
   -\int[C,dC]-2\int[V,dC]+\int\theta\,d(r^2).                      \tag{8}
$$
For smooth data this follows from $2y\,dx=d(xy)-[z,dz]$, $[C,dV]=d[C,V]+[V,dC]$ and $[V,dV]=r^2d\theta$.

Assume from now on that $z$ is a Jordan arc. On a compact positive time interval, extend $r,C$ constantly at the endpoints and convolve both in time with the same nonnegative smooth mollifier. Add $t/n$ to the smoothed radius, and approximate the angle uniformly by smooth lifts. Use mollifier widths tending to zero. Before the addition the smoothed data obey $|C_n'|\le\lambda r_n'$ by the increment inequalities and positivity of the mollifier. After the addition the radius derivative strictly dominates the center speed. Hence the circles are strictly nested and the path is a smooth embedding, with positive velocity component along the moving outward radius. All approximations converge uniformly on this interval, and the center and squared radius have uniformly bounded variations. Consequently the integrals in (8) for these approximants converge uniformly in the upper endpoint. One may first replace each limiting continuous integrand by a step approximation and use the uniform variation bounds and uniform convergence of the integrators. Thus (8) gives a Liouville primitive on every compact positive subarc.

For completeness this primitive is unique up to a constant there. We explain how to invoke the zero-area uniqueness statement of [Asano–Ike, Remark 6.4](https://arxiv.org/abs/2609.11598v3), which refers to subarcs of closed curves. The trace on a positive compact interval is null. In $(s,\alpha)$ coordinates the compact set $(r(t),\theta(t))$ has singleton vertical sections except at countably many plateau radii. Its image under the Lipschitz map $(s,\alpha)\mapsto c(s)+s e^{i\alpha}$ is null as well.

If the radius is constant on the compact interval, close by the complementary circular arc. Otherwise, at each attained radius $s$ let $h(s),l(s)$ be the largest and smallest angles attained there on the interval. The maximum is upper semicontinuous and the minimum lower semicontinuous by compactness. Injectivity on each constant-radius fiber implies $h(s)<l(s)+2\pi$. There is a smooth $\psi(s)$ satisfying
$$
 h(s)<\psi(s)<l(s)+2\pi.
$$
Indeed choose a constant in the open gap locally, then average using a finite smooth partition of unity on the radius interval. The Lipschitz return arc $c(s)+s e^{i\psi(s)}$ avoids the trace by strict nesting and these gap inequalities. At the two endpoint radii connect it to the original endpoints by circular subarcs of the unvisited gaps. This is possible even with endpoint plateaus, since the corresponding time endpoint is an extreme of the injectively traversed circular subarc. The resulting Jordan curve has null trace. Its return arc is Liouville regular by the compact-interval smoothing above with radius as parameter. The circular connectors are smooth. By Asano–Ike Propositions 2.6–2.7 the closed curve is Liouville regular. Remark 6.4 now gives uniqueness on the original compact subarc.

## 7. The criterion at zero

The center satisfies $|C|\le r$, $|dC|\le dr$. Hence the first two integrals in (8) converge absolutely at zero. By (3) so does the third. Also $xy,[C,V]\to0$. Thus if $r^2\theta\to0$, formula (8) with lower endpoint zero gives a continuous primitive candidate $F$ with $F(0)=0$. Restrict to $[\epsilon,1]$ and reparametrize linearly onto $[0,1]$. The arcs and their normalized primitives converge uniformly by continuity, proving Liouville regularity by Asano–Ike Lemma 2.1, or by a diagonal choice of smooth embeddings in §6.

Conversely a Liouville primitive on the full arc restricts to a Liouville primitive on each compact positive interval. By uniqueness its increments satisfy (8). Continuity at zero and absolute convergence of the three integrals imply that $r^2\theta$ has a finite limit there. A nonzero limit would make $\int r|\theta|\,dr$ diverge by comparison with $\int ds/s$. This proves (4). The closure implication in §1 uses Asano–Ike Proposition 2.7 and Theorem 1.1.

## Scope

The two tests control the signed change across a central concentration and the separate oscillations away from it. For example, if $r(t)^2|\theta(t)|$ stays above a fixed positive threshold at a sequence of decreasing radii, (7) forces each such radius into an interval of length $O(b\exp(-c/b^2))$ around one of the finitely many exceptional radii in that band, with constants depending on (1) and the threshold. The estimates do not themselves exclude such reversals.

[Exact tests on a single window](../ENVELOPE.md)
