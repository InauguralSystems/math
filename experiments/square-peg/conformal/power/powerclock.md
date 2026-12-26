# Two all-good square families on one power spiral

Status: Proof draft

[L193](../../../../lemmas/analysis/L193-powerclock.md) · [Reproduction](README.md) · [Moving observers](movingclock.md)

**Result.** For $f(z)=(1-z)^p$ with $p=(4+17i)/100$, two continuous families of positive cyclic squares exist for every $r=1-d$ with $0<d\le10^{-14}$. Their side lengths satisfy

$$
  2.66\,d^{1/25}<s_{\rm tip}<2.68\,d^{1/25},\qquad
  0.48<s_{\rm far}<0.49 .
$$

Both families pass the four lifted-angle tests of [L175 §1](../../lab/notes/fourgood.md). The first contracts to the tip. The second reaches a genuine boundary square. These are local continuations near the boundary. Nothing here identifies the largest square or joins either family to the central level.

The [certificate](spiral_certificate.py) proves finite inequalities using Python integers and rational numbers, with assertions enabled. The centers in `SEEDS` originated in a numerical search for squares on the conformal levels. They enter only as candidate boxes. The argument below does not assume the search found all solutions or even that its output was accurate.

## 1. Eliminate the small subtraction

Use the principal branch and set $f(1)=0$. On the closed unit disk with the point 1 removed, $1-z$ has argument strictly between $-\pi/2$ and $\pi/2$. Two unequal logarithms giving the same power would differ by $2\pi i k/p$ for nonzero integer $k$. Its absolute imaginary part is at least $2\pi\Re p/|p|^2>\pi$. Thus the map is injective, with nonvanishing derivative in the open disk and continuous at 1. The boundary is a Jordan curve.

For each corner introduce real unknowns $x,y$ and write $L=x+iy$, $z=1-\lambda e^L$. Use $\lambda=d$ at the tip and $\lambda=1$ away from the tip. The source condition $|z|=1-d$ becomes

$$
  2\cos y =
  \begin{cases}
     d e^x+(2-d)e^{-x} & \text{tip},\\
     e^x+d(2-d)e^{-x} & \text{far}.
  \end{cases}
$$

The tip equation follows by cancellation of a factor of $d$ for $d>0$, and has a regular limit at $d=0$. The boxes ensure $|y|<2$, and the right side is positive at roots. This puts $y$ on the correct principal branch. The physical images are $\lambda^p e^{pL}$. Division by the common factor $\lambda^p$ preserves square geometry. In the tip calculation $d=0$ is a limiting system only.

Write $A,B,C,D$ for the four working points $e^{pL_j}$. The other four real equations are the real and imaginary parts of

$$
 A+C-B-D=0,\qquad D-B-i(C-A)=0.
$$

These require the diagonals to have a common midpoint and to differ by a positive quarter turn. A positive lower bound on $|B-A|$ excludes collapse in the working coordinates. The physical side is $d^{1/25}|B-A|$ at the tip and $|B-A|$ in the second family. The two sets of source points are disjoint. The checker bounds $|1-z|=\lambda e^x$ by $<0.001$ on the tip boxes and $>0.009$ on the far boxes.

## 2. Why the finite checks cover every depth

Let $E_d$ be the eight real equations and $X$ the eight coordinates. Each box has a decimal rational center $X_0$ and infinity-norm radius $h$. For a fixed rational matrix $C_0$ approximating the inverse Jacobian, the program encloses

$$
 b=\sup_{0\le d\le d_0}\|C_0E_d(X_0)\|_\infty,\qquad
 k=\sup_{X\text{ in box},\,0\le d\le d_0}\|I-C_0 DE_d(X)\|_\infty.
$$

The inverse of the rational midpoint matrix is computed by exact Gaussian elimination. It is then enclosed in rational intervals. The test $b+kh<h$ makes $X\mapsto X-C_0 E_d(X)$ a strict contraction mapping the box into itself. The inequality $k<1$ also makes $C_0 DE_d$ invertible. Thus the unique fixed point in the box is a root. The roots depend continuously on $d$ by uniform contraction. The nested smaller boxes contain the same roots by uniqueness.

The arithmetic rounds each interval endpoint outward onto a grid with denominator $10^{32}$. To evaluate $e^t$ or $e^{it}$ the program first divides $t$ by 32 and checks that the resulting absolute value is at most one. It encloses the Taylor polynomial through degree 36 by interval Horner evaluation, adds an error of at most $2/37!$ to each component, and squares five times. The error bound follows by bounding the exponential series tail by a geometric series. The final side bounds use integer square roots.

| Maximum $d$ | Box radius | Tip side divided by $d^{1/25}$ | Far side |
|---|---:|---:|---:|
| $10^{-14}$ | $0.002$ | 2.66931179 to 2.67704246 | 0.48284591 to 0.48678121 |
| $10^{-16}$ | $0.00001$ | 2.67315635 to 2.67319502 | 0.48480371 to 0.48482340 |
| $10^{-20}$ | $2\cdot10^{-9}$ | 2.67317568 to 2.67317569 | 0.48481355 to 0.48481356 |

These are enclosures over intervals of depths, including the limiting systems. For the widest interval the tip displacement is below $0.000976$ and the derivative norm below $0.092$. Thus $b+kh<0.00116<0.002$. For the far root the displacement is below $2\cdot10^{-12}$ and the derivative norm below $0.084$. The program verifies all comparisons by rational inequalities.

At $d=10^{-100}$ the factor $d^{1/25}$ is exactly $10^{-4}$. The observer is $f(0)=1$ and $|f'(0)|=\sqrt{305}/100$. The two side lengths are therefore between $0.000267317568$ and $0.000267317569$, and between $0.48481355$ and $0.48481356$, respectively. The corresponding ratios to the round side are approximately 0.00108234 and 1.96295.

## 3. Clock order and the four angle tests

A pole is good if the three directions to the other vertices, lifted through the closed Jordan disk minus the pole, have range less than $\pi$. Thus reducing each direction separately modulo a turn could give the wrong answer.

For $d>0$, all four source points have positive real part as checked on each box. Their imaginary parts, divided by $d$ in the tip case, increase in the order $A,B,C,D$ or its cyclic shift $C,D,A,B$. This proves positive cyclic source order on the circle. For the far branch the same verification is valid at $d=0$.

The log coordinates of the filled source disk form a strictly convex region in $|y|<\pi/2$, given by the right side of the circle equation being at most $2\cos y$. Strict convexity follows by taking the two second derivatives of the right side minus $2\cos y$. At $d=0$ on the far branch the same strictly convex region is unbounded and omits the boundary point $z=1$. All segments below still have finite endpoints. The order is preserved by the holomorphic changes of variable. At a boundary pole $L_j$ the successive rays to the other three log points are therefore in order inside an angle less than $\pi$.

Set $\Delta=L_k-L_j$ and $w=p\Delta/2$. A lifted direction from the image of $L_j$ to the image of $L_k$, up to a term constant at that pole, is

$$
 \arg\Delta+\Im w+\arg\!\left(\frac{\sinh w}{w}\right).
$$

Indeed factor $e^{pL_k}-e^{pL_j}$ as $p e^{pL_j}\Delta e^w(\sinh w/w)$. Along the straight ray in the convex log region continue the factor from $w=0$. For $|\Im w|<\pi$ the last factor avoids the nonpositive real axis. On either axis it is positive. Off the axes its imaginary part has the sign of $\Re w\,\Im w$, using $x\coth x>1>y\cot y$ for nonzero real $x$ and $0<|y|<\pi$. The lifts along different rays use the same local branch near the pole. The closed Jordan disk minus its boundary pole is simply connected, so the lift obtained along the finite segments agrees with a continuous angle lift there. This also handles the omitted tip at $d=0$ on the far branch.

For every endpoint pair, the script checks $|\Im w|<2.2$ and

$$
 \Re(\sinh w\,\overline w)>2|\Im(\sinh w\,\overline w)|.
$$

Thus the absolute principal argument of $\sinh w/w$ is less than $\arctan(1/2)<1/2$. The difference of the $\Im w$ terms between two targets at a pole is bounded by 2.2 by the check on that target pair. Consequently the lifted change between successive rays is in $(-3.2,\pi+3.2)$. Positive square geometry makes it congruent to $\pi/4$ modulo $2\pi$. Only $\pi/4$ fits. The total angular span at every pole is $\pi/2$.

## 4. What counts as a useful observer change?

For the unit disk, put the observer at real $0\le a<1$. Use $f_a(z)=(a+z)/(1+az)$. The level is a circle of radius $r(1-a^2)/(1-a^2r^2)$, by applying the inverse transformation to the equation of the source circle. The largest square divided by $\sqrt2\,r|f'_a(0)|$ is exactly

$$
                 \frac{1}{1-a^2 r^2}.
$$

At the boundary it is unbounded as $a$ tends to one, even though the physical boundary square always has side $\sqrt2$. Worse, along $a=1-(1-r)^2$ this ratio tends to infinity while the actual level circle shrinks to a point. Thus observer choice can reward a shrinking denominator or change the limiting curve.

One possible test uses a single reference map $f$ and a single denominator $\operatorname{diam}\Gamma$. Write $M(C)$ for the largest side on a curve $C$, with value zero if necessary. Consider

$$
 \lim_{\epsilon\downarrow0}
 \sup_{\substack{|c|+R<1,\ R>0\\1-R+|c|\le\epsilon}}
 \frac{M(f(c+R\mathbb S^1))}{\operatorname{diam}\Gamma}.
$$

The inner circles can be read as levels for different disk automorphisms. After rotating $c$ to the real axis, take the hyperbolic midpoint of the real endpoints $|c|\pm R$ to get the new disk center. The constraint ensures $|c+Re^{it}-e^{it}|\le\epsilon$ uniformly. The continuous Jordan extension then gives uniform convergence to the original boundary. A positive value for each fixed curve is sufficient for Square Peg by [compactness](../../../../lemmas/analysis/L02-physical-limit.md). A zero value would say every such sweep loses its macroscopic squares. Excluding a square that appears only on the limiting boundary would still require an additional argument. See the example at fixed offsets in [L191 §5](../../lab/notes/sizelaw.md).

For one fixed original observer even the simpler condition $\limsup_{r\uparrow1}M(f(r\mathbb S^1))>0$ suffices. If all individual tracks shrink, a succession of different tracks could still give a positive limsup. The quantifier over the largest available square matters. For this particular power map, [L194 §1](movingclock.md) shows that the two tests give the same value after division by the common diameter.
