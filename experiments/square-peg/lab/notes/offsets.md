# A42 · Winding in two annuli with different centers

Status: Proof draft

The round limits left by [A34](directions.md) have every square direction. One can instead use **two** round levels, with an adjacent pair of vertices on each. The center displacement determines a direction for the sides. This tolerates a radial error proportional to that displacement, even if the displacement is tiny compared with the radii.

## 1. Two annuli

Take centers $c_1,c_2$ at distance $d$, and radii
$$
 0<d\le R_1,\qquad R_1\le R_2\le2R_1 .
$$
For $j=1,2$ let $P_j$ be a continuous path on a compact interval satisfying
$$
 \big||P_j-c_j|-R_j\big|\le d/20 . \tag{1}
$$
Suppose a continuous lift of its argument about its own center has oscillation at least $17\pi/6$ radians, or $17/12$ turns.

**Theorem.** The union contains a square of side at least $2R_1/3$, with one pair of adjacent vertices on $P_1$ and the other on $P_2$.

The paths need not be simple, disjoint or monotone in either radius or angle. They may be portions of a single path. There is no radial crossing hypothesis and no assumed relation between the direction of displacement and the starting arguments.

## 2. Completing two chords

Translate, rotate and scale to $c_1=0$, $c_2=(0,d)$, $R_1=1$, $1\le R_2\le2$, $0<d\le1$. Use measured radii $\rho_{j-},\rho_{j+}$ of two independent points on each path. For a variable half-side $a$ put
$$
 \begin{aligned}
 \tfrac13\le a\le .99-.07d,\qquad
 w_j&=\frac{\rho_{j+}^2-\rho_{j-}^2}{4a},\\
 t_j&=\sqrt{\tfrac12(\rho_{j-}^2+\rho_{j+}^2)-a^2-w_j^2},\\
 \theta&=\pi-\arcsin((w_1-w_2)/d).
 \end{aligned} \tag{2}
$$
Use radians for angles, with the principal inverse sine. By (1),
$$
 |w_j|\le R_j d/(20a)\le .15R_jd,\qquad
 |w_1-w_2|\le .45d.
$$
In particular $|w_j|<a$, $|\theta-\pi|<\pi/6$ and $\cos\theta<-.88$. The radicands are positive since
$$
 t_j^2\ge R_j^2\big((1-.05d)^2-(.15d)^2\big)-(.99-.07d)^2
 \ge .0199+.0386d-.0249d^2>0 .
$$

Let $e=(\cos\theta,\sin\theta)$ and $n$ its positive quarter turn. Make the points
$$
 V_{1\pm}=c_1+(w_1\pm a)e-t_1 n,\qquad
 V_{2\pm}=c_2+(w_2\pm a)e+t_2 n .
$$
Their radii about the indicated centers are exactly $\rho_{j\pm}$. The chord midpoints have identical $e$ coordinates by $d\sin\theta=w_1-w_2$. The required remaining equation is
$$
 F=2a-t_1-t_2-d\cos\theta=0. \tag{3}
$$
Indeed this places the second chord $2a$ beyond the first in direction $n$.

At $a=1/3$ both $t_j^2$ are at least $.95^2-.15^2-1/9>.87^2$, so $F<0$ even allowing $d=1$. At $a=.99-.07d$,
$$
 t_1^2\le .02+.24d\le(.2+.6d)^2,\qquad
 t_2^2\le3.02+.34d\le(1.74+.1d)^2 .
$$
These follow by using the two upper annulus radii in (2). Thus
$$
 t_1+t_2+d\cos\theta\le1.94-.18d<1.98-.14d=2a .
$$
The two signs hold for every choice of the four times.

## 3. Matching the angles

Relative to $e$, each vector $V_{j\pm}-c_j$ lies in one fixed **open** quadrant, since $t_j>0$ and $|w_j|<a$. Adding $\theta$, choose its continuous argument $\beta_{j\pm}$ in an open interval of length $\pi/2+\pi/3=5\pi/6$ fixed for that label.

For each path restrict the parameter to a traversal from a minimum to a maximum argument, reversing time if necessary. Write its lift as $\phi_j$. Shift each target interval independently by an integer multiple of $2\pi$ to fit inside the range of $\phi_j$. This is possible since that range has length at least $2\pi+5\pi/6$. The endpoint inequalities for the actual targets remain strict.

On the product of the four time intervals and the interval for $a$, impose (3) and the four equations
$$
 \phi_j(s_{j\pm})-\beta_{j\pm}=0.
$$
Use the measured radii at $s_{j\pm}$ in (2), with the selected lifts. Each equation has opposite signs on its own two faces, so Poincaré–Miranda gives a common solution. Equality of angles and positive radii gives the actual points of the paths. The conclusion follows from $2a\ge2/3$ in the normalized frame.

The independent angular matches are related to [A1](cross-scale.md) and [A34 §4](directions.md). Here the measured squared-radius **differences within adjacent pairs** determine the side direction in (2). This step would divide by zero for concentric annuli.

### A restriction on pairs of round limits

In the setting of [A34 §5](directions.md), one may have a sequence of subintervals on which all the normalized convex bodies converge uniformly in Hausdorff distance to a single disk. Suppose there are **two** such sequences in a common frame of translation and scaling for each index, with limiting closed disks $D_j=\overline B(c_j,R_j)$, $0<R_1\le R_2\le2R_1$. Assume on each of the two intervals the normalized path winds through at least $17/12$ turns about the corresponding fixed $c_j$ for all sufficiently large indices. If the path is square-free, then $c_1=c_2$.

Indeed nesting gives $D_1\subseteq D_2$ by passing to the limit, since either order of inclusions for arbitrarily large indices passes to the corresponding limiting inclusion. Hence $d\le R_2-R_1\le R_1$. A convex body within Hausdorff distance $h<R_j$ of $D_j$ lies between the concentric disks of radii $R_j-h,R_j+h$ by the support inequalities. If $d>0$, eventually both boundary portions stay within radial error $d/20$. The theorem applies in the common frame. This conclusion does not require the original bodies to be disks or any convergence rate. It does require the angular oscillation on the approximating portions.

## 4. Where many turns can occur on nested disks

Let $c(s)$ be a 1-Lipschitz map from a radius interval into the plane. This is exactly the inclusion condition on the disks $\overline B(c(s),s)$ in order of increasing radius. Consider
$$
 z(t)=c(r(t))+r(t)e^{i\phi(t)}
$$
on a time interval where $r(t)$ is continuous, nondecreasing and contained in $[b,2b]$ for some $b>0$. The lift $\phi$ is continuous in radians. For any compact time subinterval $I$ put
$$
 \Delta_I=\max_I r-\min_I r,\qquad s_I=(\max_I r+\min_I r)/2 .
$$

**Concentration.** If the arc is square-free and $I,J$ each have $\operatorname{osc}\phi\ge3\pi$, then
$$
 |c(s_I)-c(s_J)|<20\max(\Delta_I,\Delta_J) . \tag{4}
$$
Indeed if $\Delta_I=0$, the path covers a circle and contains a square. Otherwise suppose the left side $d$ is at least the right side. Since $d\le b$, both widths are at most $b/20$. Freeze each center at the respective midpoint value. The error in radius about this center from the midpoint radius is at most $\Delta_I$ on $I$ and similarly on $J$, proving (1). The displacement of the center on $I$ is at most $\Delta_I/2\le b/40$. Relative to the moving radius vector this changes the angle by at most $\arcsin(1/40)<\pi/12$, using the continuous short difference. Hence each frozen lift oscillates by more than $17\pi/6$. The theorem gives a contradiction. The same proof of (4) works without monotonicity of $r$.

Returning to nondecreasing $r$, suppose $N\ge1$ intervals with disjoint interiors each carry this much angular oscillation. Choose $s_*$ to be the midpoint radius of a narrowest one. At **every** radius $s$ in the image of any such $I$,
$$
 |c(s)-c(s_*)|\le 21\Delta_I . \tag{5}
$$
The sum of the widths is at most $b$. Thus for each $\lambda>0$ at most $21/\lambda$ of the intervals can meet a radius at which the center is farther than $\lambda b$ from this one center. No bound on the speed of the angle enters this conclusion.

## 5. Quantitative bounds using the radial spread of turns

Assume a compact interval as in §4 with no square. Define $\eta_b$ as the minimum of $\Delta_I/b$ over subintervals with $\operatorname{osc}_I\phi\ge3\pi$, setting $\eta_b=1$ if there is no such interval. This minimum is positive by compactness in the pair of endpoints, continuity of oscillation, and exclusion of a whole circle at constant radius.

The following bound allows the center to reverse or repeat. Assume $c$ is defined on the whole radius band. Put
$$
 J_b=\sup_{v\in[b,2b]}\int_b^{2b}
       \frac{ds}{b\eta_b+|c(s)-c(v)|}.
$$
Then
$$
 \operatorname{osc}\phi\le3\pi(1+22J_b). \tag{6}
$$
Indeed between the two extreme lifts extract $N=\lfloor\operatorname{osc}\phi/(3\pi)\rfloor$ successive intervals each traversing $3\pi$, by first hits of the successive levels in the appropriate direction. If $N>0$, take $v=s_*$ in (5). On the radius interval of each traversal the denominator is at most $22\Delta_I$. The radius intervals have disjoint interiors by monotonicity, proving $N\le22J_b$.

For example, suppose that for some $\mu_b>0$,
$$
 |c(s)-c(v)|\ge\mu_b |s-v|\qquad (s,v\in[b,2b]).
$$
Then
$$
 J_b\le \frac{2}{\mu_b}\log(1+\mu_b/\eta_b). \tag{7}
$$
Thus the oscillation bound is logarithmic in the reciprocal width of the narrowest turn interval. A fixed lower bound on speed alone does not imply this displacement condition if the center doubles back. More generally, if
$$
 \big|\{s\in[b,2b]: |c(s)-c(v)|\le ub\}\big|\le C b u^\alpha
 \qquad(0<u\le1,\ b\le v\le2b)
$$
for $0<\alpha\le1$, then $J_b=O_{C,\alpha}(1+\log(1/\eta_b))$ when $\alpha=1$, and $J_b=O_{C,\alpha}(\eta_b^{\alpha-1})$ when $\alpha<1$. Split the integral first at distance $b\eta_b$ and then into doubling distance ranges to obtain these bounds.

## 6. Shrinking levels

Let $r$ be continuous and nondecreasing on $[0,1]$ with $r(0)=0$ and $r(t)>0$ for $t>0$. Assume $c$ is 1-Lipschitz on $[0,r(1)]$ and $z$ is a Jordan arc of the form in §4 on $(0,1]$, with $z(0)=c(0)$. Use the full time preimages of the dyadic bands $[b,2b]$, $b=2^{-k}r(1)$, $k\ge1$. If
$$
 \sum_b b^2 J_b <\infty, \tag{8}
$$
then the arc either contains a square or is Liouville regular. In particular when the displacement lower bound in (7) is uniform it suffices that $\sum_b b^2\log(1/\eta_b)<\infty$. This permits $\eta_b$ as small as $\exp(-b^{-\sigma})$ for any fixed $\sigma<2$.

To verify the primitive assertion, use the approximation of [A32 §7](convex.md) for the nested disks. On a compact positive time interval $[\delta,1]$ take $o=c(r(\delta))$, interior to every subsequent disk. About $o$ the lifted angle differs from the moving-center lift by a continuous quantity in $(-\pi,\pi)$, since the center segment stays interior. For arbitrary reversals the angular antiderivative estimate of A32 applies directly to the full range. Explicitly, on a portion $[a,t]$ in the band the squared radial function about $o$ on the smooth approximations is nondecreasing in time and periodic in angle. The angular antiderivative starting at the initial argument, and the integral of its time derivative evaluated along the moving argument, are each bounded in absolute value by
$$
 2\left(1+\left\lceil \frac{\operatorname{osc}\phi+2\pi+2}{2\pi}\right\rceil\right)
 \times\text{the final approximating area}.
$$
Indeed integrate the nonnegative functions over complete periods plus at most one extra period, also for the nonnegative time derivative. The extra 2 allows uniform angular approximation. After the limit the area is at most $4\pi b^2$. The endpoint term in the primitive of $y\,dx$ is an exact differential, so telescope it over the bands. Its tail increments tend uniformly to zero by continuity at the initial point and boundedness of $o$. By (6) and (8) the summed remaining tail costs vanish uniformly in $\delta$. The compact-interval equicontinuity, constant extensions, and passage $\delta\downarrow0$ in A32 §7 now give the stated regularity. A fixed positive radius plateau cannot have angular oscillation $2\pi$ by injectivity. At a shared band endpoint choose a single cut time to assign the plateau once.

As an example take $r(t)=t$, $c(t)=(t/2,0)$ and $\phi(t)=\exp(1/t)$. These give strictly nested disks and an injective arc. On $[b,2b]$ the derivative of the angle has magnitude at most $b^{-2}\exp(1/b)$, so $\eta_b\ge3\pi b\exp(-1/b)$ for all sufficiently small $b$. The oscillation is $\exp(1/b)-\exp(1/(2b))$, contradicting (6) and (7) for every sufficiently small band. Thus each such band contains a square. The normalized disks here are round with every square direction, so the missing-direction test of A34 does not apply.

## Scope

The offset test forces a square from two nonconcentric thin annuli. It gives no improvement from (7) at a stationary center. The radial results [A10](radial.md) and [A11](returns.md) use different hypotheses. Large signed areas in [A28](depth.md) have not been shown to imply proximity to nested disks or the two separated annuli in §1.

[Exact polygonal checks](../OFFSETS.md)
