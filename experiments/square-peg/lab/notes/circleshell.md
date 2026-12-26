# Every sufficiently small nonzero error persists on a square-free spiral

Status: Proof draft

## 1. The two errors

Use [L211](defect.md) with
$$
 m=(P+R)/2,\quad w=(P-R)/2,\quad
 E=(Q-m-iw,S-m+iw),\quad t=\|(u,v)\|=\max(|u|,|v|).
$$
On an oriented polygonal or smooth arc write $f$ for a real primitive of
$(x\,dy-y\,dx)/2$ and $B=f(Q)+f(S)-f(P)-f(R)$. No order along the arc is required.

There is an absolute $c>0$ with the following property. For $0<\lambda\le 1/2$
one can choose the finite [L72](interleaved.md) module of scale $\lambda$
with arbitrarily many turns beyond a threshold depending on $\lambda$.
Translate, rotate or reflect it. For every
$$
                 c\lambda\le t\le 2c\lambda,\qquad |b|\le 1/\lambda
$$
there are four points on the forward spiral alone with
$$
                 E=(u,v),\qquad |B-b|\le C\lambda^2 .            \tag{1}
$$
Here the center $a$ ranges over a fixed bounded set. The threshold on turns
can depend on that bound. All mutual distances exceed $\lambda/2$.
These conclusions hold simultaneously on **every sufficiently close
simple polygonal approximation** of the forward spiral as a traversal,
with a single closeness tolerance for the whole indicated range at this scale.
One may restrict to a compact subinterval in the interior of the forward spiral.

The entire module with its exterior rays has no square. There is no
extension of this result to zero error. The small-error calculation on a
circle that makes this possible is useful on its own.

## 2. A simple root for every direction of approach

On the unit circle write
$$
 P=e^{i\theta}(x+iy),\quad R=e^{i\theta}(x-iy),\quad
 y=\sqrt{1-x^2},\quad U=e^{-i\theta}u,\quad V=e^{-i\theta}v.
$$
The outputs in the rotating frame must be $x-y+U,x+y+V$. To put
them on the circle near $-1,1$, respectively, it suffices to have
$$
 x-y=A=-\Re U-\sqrt{1-(\Im U)^2},\qquad
 x+y=D=-\Re V+\sqrt{1-(\Im V)^2}.
$$
Hence solve
$$
 F(\theta)=A^2+D^2-2=0 .
$$
Indeed $x=(A+D)/2$ is small and $y=(D-A)/2$ is positive. A simple zero
means that the derivative of $E$ in the four circle clocks is invertible.
The two output tangents eliminate the tangential components. The remaining
radial equations have nonzero factors in passing to the displayed branch
equations, since the output real parts in the rotating frame stay away
from zero. The $x$ derivative of $(x-y,x+y)$ is nonzero tangent to
the radius-$\sqrt2$ circle, whereas $(A',D')$ is transverse when $F'\ne0$.
The input coordinates $(x,\theta)$ are nonsingular near $x=0$.

In fact for all sufficiently small $t>0$ some root has
$$
                 |F'|\ \ge\ c_0 (|u-v|+t^2)                    \tag{2}
$$
for an absolute $c_0>0$. Expanding the two squares gives
$$
 F=2\Re((u-v)e^{-i\theta})+\Re((u^2+v^2)e^{-2i\theta})+O_{C^1}(t^3).
$$
For example the first square contributes the extra term
$2\Re U(\sqrt{1-(\Im U)^2}-1)$ to the remainder. Divide by
$|u-v|+t^2$. Along any sequence $t\downarrow0$ there is a subsequence
converging in $C^1$ to a **nonzero** mean-zero trigonometric polynomial
of degree at most two. Indeed the normalized coefficients are bounded.
If the first harmonic vanishes in the limit then $|u-v|=o(t^2)$ and
$|u^2+v^2|/t^2\to2$.

Such a polynomial changes sign at least twice on the circle. It has at
most four zeros counted with multiplicities, by multiplication by
$e^{2i\theta}$. Thus at least one sign change is simple. In a small interval
about it the derivative is bounded away from zero and the endpoint signs
persist. This contradicts any sequence along which the best normalized
root derivative tends to zero, proving (2).

## 3. Four separate turns

Choose $c$ small enough that §2 applies throughout $[c,2c]$ and that
all resulting mutual distances exceed $1$. Use four independent copies of
the circle with parameter in $(-2\pi,2\pi)$. Each solution can be placed
strictly inside these intervals. The implicit function theorem gives
a transverse solution with distances still greater than $1$ for every
sufficiently small change of the errors and sufficiently small independent
$C^1$ changes of the four copies. Compactness of the closed error annulus
gives a common $C^1$ tolerance by a finite cover.

In the unscaled module take the forward spiral
$$
 Z(s)=(1+\exp(-100e^s))e^{is},\qquad \pi\le s\le2\pi N .
$$
The four copies may therefore be replaced by blocks $|s-2\pi n_i|<2\pi$
with any sufficiently large indices, separated by at least three and with
two turns to spare at the end. This follows from $C^1$ convergence on the
shifted blocks. The centered primitive from the start at $\pi$ is
$(s-\pi)/2+O(1)$ since the radial excess and its square are integrable.
Thus at any resulting match on these blocks,
$$
 B=\sigma\pi\lambda^2 k+\tfrac12\det(a,u+v)+O(\lambda^2),
 \qquad k=n_Q+n_S-n_P-n_R,                                     \tag{3}
$$
where $\sigma$ is the sign of the orthogonal transformation. Translation
contributes exactly the stated term because $Q+S-P-R=u+v$. To pull an
error back through a reflection, interchange $Q,S$ in addition to
undoing the similarity. This exchanges the two errors and preserves their
norm and the expression for $k$.

Choose $k$ by rounding after subtracting the translation term and dividing
by $\sigma\pi\lambda^2$. Only $O(\lambda^{-3})$ integers are needed.
For example take indices $n_0,n_0+M,n_0+2M,n_0+3M-k$ for $P,Q,S,R$
in that order, with $M>2\max|k|+4$. Taking $N$ large enough for this
finite list proves (1) on the spiral with invertible derivative.

## 4. Real phase on close polygons

At a fixed transverse match with error $e_0$, use
[L245](transversephase.md) with the output translation $e_0$ built
into the map, interchanging the output slots for its clockwise convention.
Explicitly, centering at the four actual vertices makes the residual
$E-e_0$ on displacements the same linear map as at an exact square.
In L245 §4 subtract only $e-e_0$ after centering the outputs.
The line argument is unchanged, and the bounded translations of the
frames in §5 still give errors tending to zero in the real primitive.
Equivalently, the translated rotation is the affine symplectic case
of L245 §7.

For each parameter $(u,v,b)$ use phase tolerance $\lambda^2$ and a small
open position tolerance retaining mutual distances greater than $\lambda/2$.
The conclusion persists in a neighborhood of that parameter by L245 and
the triangle inequality, enlarging the constant in (1) by two. Use a
finite subcover to choose a common positive traversal tolerance. All
blocks used lie in a single compact interior subinterval. The tolerance
can shrink without bound as the scale decreases.

## 5. Checking a prescribed pair

Run `python3 -B circledefect.py 1/100 0 0 1/100` from the lab. The
four rational arguments are the two components of $u$ followed by the
two of $v$. The [checker](../circledefect.py) uses two rational
half-angle charts, outward dyadic square-root bounds, opposite endpoint
signs and an interval for the angular derivative excluding zero.
The output includes a lower bound for the absolute four-clock Jacobian
determinant. The chart and bracket can be checked again using the
function `bracket`. The finite search can be inconclusive. It only
certifies individual inputs on the unit circle. The [tests](../test_circledefect.py)
include cancellation of each leading harmonic, a nearly singular
prescribed root, exact zero and rational errors of order $10^{-90}$.
