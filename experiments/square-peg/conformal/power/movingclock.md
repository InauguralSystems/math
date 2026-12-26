# Moving the observer on a power spiral

Status: Proof draft

[L194](../../../../lemmas/analysis/L194-movingclock.md) · [Reproduction](README.md) · [Two families](powerclock.md)

**Result.** The observer can move outward from the tip, enter the surviving square, and give every gap between its corners more than one tenth of a clock turn. At the original seat the smallest gap is about 0.00534 turns. The motion cannot remove the tip square. Its smallest gap has the same leading rate on every sweep that approaches the boundary.

The analysis uses $f(z)=(1-z)^p$, $p=0.04+0.17i$, on the principal branch, with $f(1)=0$. Units of length stay fixed throughout. To express all distances as fractions of the original diameter, divide every length by the same $\operatorname{diam} f(\mathbb S^1)$. No ratio below uses a changing conformal radius.

This is a computer-assisted proof draft, conditional on the two local families in [L193](powerclock.md). Neither continuation to the center nor a complete list of squares is assumed. The [observer checker](spiral_observer.py) redoes the local existence and angle tests on the boxes it uses. It also checks the visibility, clearance and rate constants. The arguments for nesting, similarity and limits are analytic.

## 1. What the observer can change

Use the automorphism $T_a(w)=(a+w)/(1+\bar a w)$ and put the physical observer at $O=f(a)$. Its clock is the turn coordinate of $w$ on $|w|=r$. In the original source disk that level is $|z-c|=R$, where

$$
 c=\frac{a(1-r^2)}{1-|a|^2r^2},\qquad
 R=\frac{r(1-|a|^2)}{1-|a|^2r^2}.
$$

Write $\lambda=1-c$, $q=R/|\lambda|$ and $d=1-q$. The observer's remaining radial depth is $1-r$. The earlier certificate uses the **effective depth** $d$. The two depths usually differ.

For $|u|\le q$, put $z=c+\lambda u$. Then

$$
                 f(z)=\lambda^p f(u).
$$

Indeed $1-z=\lambda(1-u)$. Both factors and their product have positive real part. The arguments add without crossing the principal cut. Hence this is a direct similarity of the entire filled image, preserving all four lifted-angle tests. It transports **every** square on the matching centered level and multiplies every side by $|\lambda^p|$.

For every sweep satisfying $c\to0,\ R\to1$, we have $r\to1$ since $R\le r$, and $q\to1$, $\lambda^p\to1$. Both certified families therefore occur eventually. In particular, for the largest side $M$,

$$
 M(f(c+R\mathbb S^1))=|\lambda^p| M(f(q\mathbb S^1)).
$$

The moving supremum in [L193 §4](powerclock.md) and the centered limsup agree for this map, including after division by the fixed diameter. The upper bound follows by applying the identity along any sequence approaching the boundary. Centered circles give the lower bound. This equality uses the power map.

## 2. An explicit trajectory starting at the original seat

Take $0\le r<1$ and set

$$
 v=1-(1-r)^{1/6},\qquad
 a(r)=1-\exp[-(2.6+0.75i)v].
$$

Then

$$
 O(r)=\exp[(0.0235-0.472i)v].
$$

Its distance from the physical tip at zero increases strictly from $1$ to $e^{0.0235}\simeq1.0237783$. Its limiting position is about $0.911839-0.465480i$. The coefficients were chosen after inspecting the two families. The resulting path formula needs no square search.

**The enclosed levels are nested.** Write $k=2.6+0.75i$, $u=e^{-2.6v}$, $B=2\cos(0.75v)-u$. Both terms of $B$ are concave for $0\le v\le1$. The endpoint bounds $B(0)=1$ and $B(1)>1$ give $B\ge1$. Thus $1-|a|^2=uB>0.07$ and $|a|<0.97$. The speed satisfies

$$
 \frac{(1-r^2)|a'(r)|}{1-|a(r)|^2}
 =\frac{|k|(1+r)(1-v)}{6B}<1.
$$

In the disk metric $|dz|/(1-|z|^2)$ (half the curvature $-1$ metric), the source domains are balls of radius $\operatorname{arctanh}r$ about $a(r)$. This follows by differentiating $T_a$ to see metric invariance and integrating radially at the origin. The distance between two successive centers is less than the increase in ball radius, proving strict nesting by the triangle inequality. Boundedness of $|a|$ away from one gives $c\to0,\ R\to1$.

**Uniform bounds on the certified tail.** For any $a$ with $|a|<0.97$,

$$
 d\ge1-\frac R{1-|c|}\ge1-|c|-R
   =\frac{(1-r)(1-|a|)}{1+r|a|}>\frac{1-r}{66}.
$$

Consequently $0<d\le10^{-14}$ implies $v>0.99$, $|c|<3\cdot10^{-11}$ and $|\lambda^p-1|<10^{-10}$. The last estimate follows from $|\log(1-c)|\le |c|/(1-|c|)$ and the exponential series.

Let $m$ be the smallest of the four consecutive circular gaps in the clock, in turns. The following comparisons hold throughout this effective depth range. Visibility here means separation in the clock and distance to the sides of the square. It imposes no line-of-sight condition in the Jordan domain.

| Test | Centered at the matching radius $q$ | Moving path |
|---|---:|---:|
| Observer relative to surviving square | Outside across edge $BC$ | Inside with edge clearance $>0.11$ |
| Surviving square, $m$ | $0.005336<m<0.005337$ | $m>0.10$ |
| Shrinking square | Present | Present, entirely within $0.78$ of the tip |

The distance from the moving observer to every point of the filled tip square exceeds $1.02-0.78=0.24$. The limiting fixed seat $a_*=1-e^{-k}$ passes the same moving-column bounds on its own tail. The motion lets us start at $a=0$ while keeping the disks nested. These results give no advantage over the best fixed seat for boundary survival.

### How the inequalities are checked

Use $E_j=e^{L_j}$ from the earlier boxes. On the large branch the physical vertices are $W_j=\lambda^p e^{pL_j}$ and the source vertices are $z_j=1-\lambda E_j$. All square points are written in the original physical units. The checker subdivides $0.99\le v\le1$ into 20 closed intervals. For every oriented side $W_iW_j$ it checks length $<0.49$ and

$$
 \Im\big(\overline{W_j-W_i}(O-W_i)\big)>0.49\cdot0.11 .
$$

For every consecutive pair it checks that

$$
 |T_a^{-1}(z_i)-T_a^{-1}(z_j)|
 =\frac{(1-|a|^2)|z_i-z_j|}{|1-\bar a z_i|\,|1-\bar a z_j|}
 >0.63>2\sin(\pi/10).
$$

Dividing by $r\le1$ only increases the chord. This proves the clock bound including across the clock cut. On the small branch $W_j=\lambda^p d^p e^{pL_j}$. The bounds $|e^{pL_j}|<2.8$ and $d^{1/25}<0.276$ put all vertices, hence the entire square, in the claimed disk.

## 3. The observer-independent rate

There is a simple invariant for marked source points $z_i,z_j$ on any such level. Define

$$
 H_{ij}=\frac{|z_i-z_j|}{\sqrt{(1-|z_i|^2)(1-|z_j|^2)}},\qquad H=\min_{i<j} H_{ij}.
$$

Substitute $z=T_a(w)$ and cancel the factors $|1+\bar a w|$. The expression for $H_{ij}$ is unchanged. With $|w|=r$ we obtain the exact identity of [L191 §2](../../lab/notes/sizelaw.md)

$$
                 H=\frac{2r\sin(\pi m)}{1-r^2}.
$$

The closest circular pair is consecutive. When $m\to0$ and $r\to1$, $H\sim\pi m/(1-r)$. This equality of readings concerns fixed marked source points. Moving the level also changes the points. The next calculation handles that change, even when $|a|\to1$.

**Tip family.** Here $z_j=1-\lambda d E_j(d)$. The limiting source equation gives $\Re E_j(0)=1$, and the normalized roots vary continuously to $d=0$. Consequently

$$
 \frac{1-|z_j|^2}{d}=2\Re(\lambda E_j(d))-d|\lambda E_j(d)|^2\ \longrightarrow\ 2,
 \qquad
 \frac{|z_i-z_j|}{d}\longrightarrow |E_i(0)-E_j(0)|.
$$

In particular $H$ has the finite positive limit $\tfrac12\min_{i<j}|E_i(0)-E_j(0)|$. As $r\to1$, the exact identity forces $m\to0$ since $m\le1/4$. Thus on **every** exhausting choice of circles,

$$
 \boxed{\displaystyle
 \frac{m_{\rm tip}}{1-r}\longrightarrow
 \frac{\min_{i<j}|E_i(0)-E_j(0)|}{2\pi}
 \ \in\ (23311.45,23311.47).}
$$

The minimum is $BC$. This limit measures clock gap divided by remaining radial depth. No convergence of the seat is required.

**Surviving family.** Its four source points approach distinct boundary points. Every numerator in $H_{ij}$ stays positive in the limit and every denominator tends to zero. Therefore

$$
                  \frac{m_{\rm far}}{1-r}\longrightarrow\infty
$$

by $\sin(\pi m)\le\pi m$. The raw gap itself can shrink for seats approaching the source boundary. Both statements survive that change of clock.

## 4. How much can any clock spread the corners?

Allow a free change of conformal clock on **one fixed level disk**. This enlarges the choices beyond the observer that generates that disk as a level of the original domain. For cyclic source points $A,B,C,D$ write

$$
 J=\frac{|D-A|\,|B-C|}{|A-C|\,|B-D|}.
$$

The complementary product using $AB,CD$ gives $1-J$ by the cyclic quadrilateral identity. Both ratios are Möbius invariant by cancellation. On the unit clock circle, every side chord is at least $2\sin(\pi m)$ and every diagonal is at most two. Hence

$$
 m\le \frac1\pi\arcsin\sqrt{\min(J,1-J)}.
$$

Equality is attainable. Send $A,C$ to $0,\infty$ on the real boundary of a half-plane. The other two images have opposite signs. A positive dilation makes their product $-1$. Under the map $x\mapsto(x-i)/(x+i)$ both pairs are antipodal, so the gaps alternate and the bound is sharp.

For the two families, the original source coordinates have the form $z_j=1-\alpha E_j$ with a common nonzero $\alpha$. Thus $J$ can be computed on $E_j$ alone. The program checks $J<1/2$ and brackets $J$ between squared sines using the interval Taylor evaluation of [L193 §2](powerclock.md). The sine signs at the two endpoints of the rational interval for $\pi$ certify the bracket because $\pi$ is the only root in $(3,4)$.

The program encloses the optimum between 0.137080 and 0.137082 turns for the surviving square. For the tip square it is below 0.012 turns throughout the certificate. Thus even free changes of clock on the same disk cannot give the tip family four gaps of 10%. The positive optimum for the tip square is compatible with §3 because free recentering need not generate that disk in an exhausting sweep.

## 5. Why divergence alone cannot certify survival

For any Jordan map and exhausting sequence, a lower bound on side length forces $H\to\infty$. Otherwise some pair has source separation tending to zero, and the uniform continuity of the closed-disk map forces that pair of physical corners together. A square then collapses.

Here is a counterexample to the converse for **sequences of selected squares**. Set $h=1/10$. Take the polygonal arc with successive vertices

$$
 (-2,0),\ (-1,2),\ (1/2,2),\ (h,1+h),\ (-h,1-h),\
 (0,h),\ (0,-h),\ (1-h,0),\ (1+h,0),\
 (1,1-h),\ (1,1+h),\ (2,1),\ (3,0).
$$

It passes through the unit square's corners $D=(0,1),A=(0,0),B=(1,0),C=(1,1)$ in that order, each in the interior of a straight segment. The arc is simple, as can be checked by segment intersections. Replace disjoint portions of the unit baseline by copies translated to $x=2^{-n}$ with scale $\rho_n=2^{-n}/10$, $n\ge1$. Each copy lies in $[0.8,1.3]2^{-n}$ horizontally. The copies shrink to the origin. Close the baseline above by way of $(1,1),(0,1)$. This is one Jordan curve.

Each square is transverse. In unit coordinates take infinitesimal translation $(x,y)$, scaling $s$ and rotation $t$ at the original square. The normal incidence conditions at $A,B,C,D$ respectively are

$$
 x=0,\qquad y+t=0,\qquad x+s-t=0,\qquad y+s-x+t=0.
$$

They have only the zero solution. At each of the four straight boundary patches a Riemann map extends across the arc by reflection. Its extension is locally one-to-one, with nonzero derivative, since the reflected side maps to the opposite half-plane locally. The implicit function theorem on the four normal incidence equations therefore gives an inscribed square on all sufficiently close concentric levels for each fixed copy. Its side tends to $\rho_n$ and its four source limits are distinct.

For each $n$, choose a radius $r_n$ closer to one than the preceding one, with $1-r_n<1/n$, side below $2\rho_n$, and $m_n/(1-r_n)>n$. This is possible by the preceding paragraph. Those sides tend to zero despite the divergent rate. This example changes the selected family with $n$. It makes no assertion about the largest square or the behavior of a single connected track.

## Reproduction and scope

Run `python3 spiral_observer.py` in this directory with assertions enabled. The checker uses integer and rational interval bounds for §§2–4 and checks segment intersections and transversality in §5. The normal incidence determinant using actual segment normals is $1/625$. The [regressions](test_powerclock.py) also exercise the moving denominator failure of [L193 §4](powerclock.md). No argument here forces a surviving family on an arbitrary Jordan curve.
