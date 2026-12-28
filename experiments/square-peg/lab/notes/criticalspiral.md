# A316 · When the first spiral square appears

Status: Proof draft

## 1. Which arms?

Write $P(r)=r\exp(i\omega\log r)$ for $r>0$ and $P(0)=0$.
Take positive rates. Reflection covers negative rates. There
are different first rates depending on the second arm.

* On the opposite arms $P,-P$ of [L330](twincoils.md) the first
  rate lies in $(4.90775668,4.90775669)$. There is just one
  normalized square through rate $5$, up to common spiral
  similarity, negation and cyclic labeling.
* On **one** arm $P$ the first rate lies in
  $(9.97260961,9.97260962)$. There is just one normalized
  square through rate $10$.
* For $P,iP$ the first rate is $\pi/(2\log 2)$. This is the
  [critical spiral in the diagonal experiments](../../diagonals/spiral-extension.md).
  Its square has a vertex at zero, a different degeneracy.

Every one of these normalized squares gives a continuous family
shrinking to zero by multiplication by $P(R)$, $R\downarrow0$.
Thus an **exact** first-rate model already has squares. The
question about [L340](slidingcuts.md) concerns models approaching
these limits. Sections 4–6 give sufficient conditions for turn-calm
tails even with the limiting families.

## 2. Two scalar tests for the opposite arms and the single arm

Put $n=1$ for the opposite pair and $n=2$ for a single arm,
$T=n\pi$ and $0<\omega\le5n$. There is no square through zero,
since its neighbors would have equal radii and differ by a quarter
turn. Choose a largest vertex $A$ and divide the four corners
in counterclockwise order by $A$. Write the new corners as
$1,B,C,D$. The equations are
$$
 B=(1+i)(1-iC)/2,\qquad D=(1-i)(1+iC)/2 .
$$
All radii are distinct. On the opposite pair a tie would give
antipodal vertices. If they were opposite, the other two would
need the same radius. If adjacent, the other two would have
equal radii and nonzero sum. Both are impossible.

Use $F(z)=\arg z-\omega\log|z|$ with real arguments as specified
below. Membership means $F=0\bmod T$ by multiplicativity of $P$.
Since $B+iD=1+i$ and both radii are less than one, $B$ is in
the open first quadrant, $D$ in the open fourth and both radii
exceed $\sqrt2-1$. With principal arguments,
$$
      0<F(B)<2T,\qquad -T<F(D)<2T
$$
by $\pi/2+5n\log(1+\sqrt2)<2T$. If both readings were $T$,
then
$$
 |B|^2+|D|^2 \le \exp(-\pi/5)+\exp(-2\pi/5)<1 ,
$$
contrary to $1+|C|^2$. Hence $F(B)=T$ and $F(D)=0$.

Set $\theta=-\arg D\in(0,\pi/2)$ and
$$
 s=e^{-\theta/\omega},\quad D=s e^{-i\theta},\quad
 B=1+i-iD,\quad C=B+D-1 .
$$
The first scalar test is $F(B)=T$. Differentiating at fixed rate,
$$
 \partial_\theta F(B)
  =(\omega+1/\omega)\frac{s(\cos\theta-\sin\theta)}{|B|^2}.
$$
At the two ends the reading is respectively zero and less than
$\pi/2$. Its maximum is at $\theta=\pi/4$, where it is
$$
                 \pi/4-\omega\log(\sqrt2-e^{-\pi/(4\omega)}).
$$
This is at most $\pi/4$ when the logarithm is nonnegative, then
increases strictly to infinity. There is one fold rate $m$ at
which the maximum equals $T$. Above it exactly two solutions
$\theta_-<\pi/4<\theta_+$ exist. On these solutions
$|B|<1$, and $|C|^2=|B|^2+|D|^2-1<1$.

For the second test we can take the principal argument of $C$
continuously. Indeed the bounds below give $m>4$ and
$\theta_+<1.07$. For the latter assertion $F(B)$ at $\theta=1.07$
is below $T$ at the top rate $5n$. At this fixed angle the
reading is below $T$ whenever $|B|\ge1$. When $|B|<1$, the
radius decreases with rate since $s<\cos\theta+\sin\theta$,
and
$$
 \partial_\omega F(B)=-\log|B|+
 \frac{\theta}{\omega^2}(-\Re(D/B)-\omega\Im(D/B))>0
$$
since both parts of $D/B$ are negative. This proves the bound.
On the right branch, including the fold,
$$
 \Im C=1-s(\cos\theta+\sin\theta)<0
$$
since $e^{-1.07/4}(\cos(1.07)+\sin(1.07))>1$.
On the left branch $\Re C=s(\cos\theta-\sin\theta)>0$.

**On either branch $F(C)$ decreases strictly with rate.** For
a moving normalized square $Z_j=1,B,C,D$ put $x_j=|Z_j|^2$.
All variations at fixed rate annihilate the weighted differential
$\sum(-1)^j x_j\,dF(Z_j)$, by [A301 §3](twincoils.md).
Indeed $Z_j=1+c_j z$ with $c_j=0,1,1+i,i$ and $z=B-1$, and
$\sum(-1)^j x_j=\sum(-1)^j x_j/Z_j=0$. When the rate varies
along a branch the other three readings are fixed, leaving
$$
     |C|^2\frac{dF(C)}{d\omega}
         =-\tfrac12\sum_{j=0}^3(-1)^j x_j\log x_j<0.           \tag{1}
$$
The two pairs have equal sums but the pair containing $1$
is strictly more spread out. Apply strict convexity of $x\log x$.
The derivative argument is away from the fold and both branches
are continuous up to it.

## 3. Finite enclosures

Here are open bounds on the second reading.

| Arms | Fold $m$ | $F(C)/\pi$ at fold | Left at $5n$ | Right at $5n$ |
|---|---|---|---|---|
| Opposite | $(4.3278,4.3279)$ | $(1.86,1.87)$ | $(1.35,1.37)$ | $(.93,.95)$ |
| Single | $(8.0881,8.0882)$ | $(2.74,2.76)$ | $(2.29,2.32)$ | $(1.99,1.999)$ |

By (1), $F(C)=0\bmod T$ occurs just once, on the right branch
at $F(C)=T$. For $n=1$, if $A$ before normalization was on
$P$, then $B,C$ were on $-P$ and $D$ on $P$. The radii at the
two rates in §1 satisfy the following bounds.

| Arms | $\lvert B\rvert$ | $\lvert C\rvert$ | $\lvert D\rvert$ |
|---|---|---|---|
| Opposite | $(.658,.659)$ | $(.300,.301)$ | $(.810,.811)$ |
| Single | $(.600,.601)$ | $(.411,.412)$ | $(.899,.900)$ |

[The rational checker](../test_criticalspiral.py) proves these
bounds by bracketing the maximum test and the two angular roots,
then testing the right branch at both ends of the two rate
intervals in §1. The brackets use only rational arithmetic with
outward rounding. It uses Machin's identity for $\pi$, Taylor
remainders for exponential, sine and cosine and odd series for
arctangent and inverse hyperbolic tangent on $[-1/2,1/2]$.
Run from the lab directory.

~~~sh
python3 -B -m unittest test_criticalspiral
~~~

## 4. The side of the family

The full square test on either family in §3 has rank three.
Indeed at fixed $\omega$, $F(D)=0$ is regular and can be
parametrized by $\theta$, and the derivative of $F(B)$ along
it is nonzero on the right branch. Thus the two real shape
variables are fixed infinitesimally. The only remaining motion
is common spiral similarity. Its direction at any point $z$ is
$(1+i\omega)z$, nonzero at all four points. Equivalently,
a tangent vector of the product of arms lying in the square
plane must be that common motion, giving rank three in the
notation of [A312](limitdegree.md).

Write $e_j$ for small real phase errors of four points from their
assigned arms at their own radii. After division by the actual
largest corner the two tests $F(B)=T+e_B-e_A$ and
$F(D)=e_D-e_A$ determine $B,C,D$ smoothly by the implicit
function theorem. A square requires
$$
     0=|C_*|^2\big(e_C-e_A-(F(C)-T)\big)
       =\sum_{j=0}^3 (-1)^j |Z_{j*}|^2 e_j+O(\|e\|^2),       \tag{2}
$$
where stars denote the exact normalized template. This follows
from the weighted identity preceding (1) with the rate held fixed.
Thus the innermost vertex is always $C$, and its phase coefficient
is strictly positive on both copies of the opposite-arm family.
In contrast $B,D$ have the opposite sign. In particular the
positive sum of coefficients on just the innermost corner
becomes negative on the innermost **two** corners. A common
constant shift of all restored phases can therefore have either
effect, depending on the split.

Here is one sufficient condition that uses the family rather than
excluding it. Consider opposite arms with the $C^1$ asymptotics
of [A311 (1)](slidingcuts.md) at the first rate, with simple
square-free model, square-free patch and the separate slots
there. Suppose the phase errors on **both the model and the
insertions**, uniformly toward zero, satisfy
$$
                       e(z)=-a |z|^\nu+o(|z|^\nu),
                      \qquad a\ne0,\quad \nu>0 .               \tag{3}
$$
Then there are turn-calm restorations. For otherwise consider
the cuts and restored arcs of A311 §2, and normalize any violating
sequence of squares at its largest radius $R$. A positive limit
has to be the template above or its negative by §§2–3. In (2)
divide by $R^\nu$ and take the limit. This requires
$$
                       -a\sum_j(-1)^j x_{j*}^{1+\nu/2}=0,
$$
impossible by the same strict convexity argument as (1).
For a collapsed limit, [A311 §§3–4](slidingcuts.md) apply
unchanged. Simplicity uses only simplicity of the limiting arms.
All points localize to the same almost straight band and at most
one active slot contributes, giving the turn estimate. This proof
also excludes the single-arm limiting family at its first rate
under (3) on that arm. By itself the single-arm calculation
says nothing about squares using an additional arm.

## 5. The quarter-turn pair has a different test

Put $\omega=\pi/(2\log2)$ and use arms $P,iP$.
The [lens classification, §2](../../diagonals/lens-proof.md)
applies to the full arms by scaling. Its argument for squares
supported on the arms uses no cap. At lower positive rates the
required $\pi/4$ turn over a factor $\sqrt2$ in radius is
unavailable. At equality, with $q=(1-i)/2$, the only squares
in counterclockwise order are
$$
                 A=P(R),\quad B=iqA,\quad C=0,\quad D=qA.
$$
Indeed the other case there requires a negative quarter of a
half turn on the second arm. The family here has a stationary
vertex at the tip. Formula (2) cannot control it.

There is still a sufficient condition on the three nonzero
corners. Keep the assumptions on the model, patch and slots in
§4 with these limiting arms. Write $e$ for deviation from the
appropriate phase $0$ or $\pi/2$. For all small triples from the
union of the model and patch with $A,D$ on the first arm,
$B$ on the second and both radii ratios $|B/A|,|D/A|$ within
a fixed positive tolerance of $1/\sqrt2$, suppose
$$
           e_B+e_D-2e_A>(e_B-e_D)^2 .                         \tag{4}
$$
Only triples fitting this pattern are needed. In particular (3)
with $a>0$ implies (4) after choosing the tolerance small.

For a square limiting to this template put $u=iC/A$. Then
$B/A=iq(1-u)$ and $D/A=q(1+u)$. Write
$\phi(u)=\Im((1-i\omega)\log(1+u))$ near zero. We must have
$e_D-e_A=\phi(u)$ and $e_B-e_A=\phi(-u)$ with no period ambiguity.
Writing $u=x+iy$ and $p=y-\omega x$ gives
$$
 \begin{aligned}
 \phi(u)+\phi(-u)-(\phi(u)-\phi(-u))^2
  &=\omega(x^2-y^2)-2xy-4p^2+O(|u|^4)\\
  &=(1/\omega-4)p^2-\omega(1+\omega^2)(x+p/\omega)^2
       +O(|u|^4).
 \end{aligned}
$$
This is negative for small nonzero $u$ and zero at zero.
It contradicts (4), irrespective of the phase or depth of the
fourth point. The collapsed case is again A311 §§3–4. Hence the
same selections of cuts give turn-calm tails for this family
under (4).

## 6. Examples and limits of the phase tests

Both two-arm conclusions allow genuine infinitely coiled patches.
For example start on small radii $r$ with each exact arm multiplied
by $e^{-ir}$. At radii $r_j=j^{-1/2}$ for all large $j$ flatten
a short interval to its tangent and insert rounded L72 modules
of scales $\mu_j=r_j^3/100$ with slot half-length $1.5\mu_j$,
arbitrary handedness and arbitrarily large finite lap counts.
More explicitly use the affine tangent with the original velocity
on $|r-r_j|\le2\mu_j$ and cut back smoothly by $3\mu_j$.
These windows are disjoint since the spacing is asymptotic to
$r_j^3/2$. The original speed tends to $|1+i\omega|>1$ and
the second derivative is $O(1/r_j)$ in each window. Thus the
cutoff costs $O(\mu_j^2/r_j)$ in position and $O(\mu_j/r_j)$
in derivative. The inserted trace changes positions by
$O(\mu_j)$, hence phases by $O(\mu_j/r_j)=o(r_j)$.
Both traces satisfy (3) with $a=\nu=1$. The model has the
claimed arclength asymptotics by integrating its speed and
inverting the parameter change.

For clarity, the examples are simple and square-free after
restricting to sufficiently late windows with an outer cut
between slots, even for arbitrary subsets of insertions.
Indeed an alleged sequence of double points or squares tending
to zero would have a collapsed normalized limit by simplicity
of the models and the positive-square exclusions above. In
the almost straight band take the projection of A311 §3.
Without an active point both failures are impossible on the
graph. With largest active scale $m$ the width estimate of
A311 §4 (width zero for a double point) gives horizontal span
at most $(4.04+o(1))m$ after moving active points to their
centers. Two contributing centers would instead be separated
by at least $(50-o(1))m$ in projection by the spacing and
speed. A single module with its straight exits is simple and
square-free. If a point is beyond these exits its horizontal
distance from that center is at least $(1.5-o(1))m$. This
excludes a double point by the active radius $1.01m$, and a
square by the disk and line argument of [A309 §4](twopivots.md).
All constants are independent of the lap counts. Thus in these
examples restoration even avoids all new local squares.

The model's own square exclusion does not by this calculation
bound the errors of points on the coils in (3) or (4). The
coefficients in (2) encode conflicts between shifts at different
corners. At the quarter-turn pair even the smallest corner has
zero weight in the limiting relation. These tests do not settle
arbitrary perturbations approaching the two families.
