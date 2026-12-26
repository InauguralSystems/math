# Almost every small diameter survives on the original curve

Status: Proof draft

## 1. Separation at a fixed scale

Let $\Gamma$ be a Jordan curve and $B$ a compact subset of its trace.
Consider either hypothesis.

* $B$ is countable and $\Gamma\setminus B$ is regular $C^1$.
* $B$ has upper box dimension less than $1/2$ and
  $\Gamma\setminus B$ is regular $C^2$.

Regularity here is local, in an embedded parametrization of
nonvanishing velocity. There is no uniform bound near $B$.
Let $A$ be the open area. On regular arcs use the symmetric
primitive $f$ modulo $A$ of [L216 §1](collarphase.md), with any
fixed regular anchor. To compare even two different regular arcs,
close a boundary path by its return chord and add its signed winding
area to half the determinant of the two endpoints. See
[L53](crosscuts.md) for absolute integrability with these endpoints.

**Claim.** If $\Gamma$ has no square, for Lebesgue almost every
sufficiently small $r>0$ it has an actual nondegenerate rectangle
of diagonal $2r$. Moreover, write $\sigma>0$ for the phase
in [L209](squarephase.md). For every $0<\epsilon<\sigma/2$,
for almost every sufficiently small $r$ the rectangle can be
chosen with either a vertex in $B$ or
$$
 \left|A^{-1}d_A\big(f(W)+f(Y)-f(X)-f(Z)\big)-\sigma\right|
                       \le\epsilon .                            \tag{1}
$$
Here $X,Z$ and $W,Y$ are opposite pairs,
$d_A(t)=\operatorname{dist}(t,A\mathbb Z)$. The threshold
can depend on $\epsilon$. In contrast to [L224](diamphase.md),
the rectangle is on $\Gamma$ itself.

Use more generally any fixed smooth positive function $R$ of
period $\pi/2$. For almost every sufficiently small $r>0$ we
obtain a parallelogram on $\Gamma$ with the same alternatives,
$$
    X=m+v,\quad Z=m-v,\quad W=m+v',\quad Y=m-v',\qquad
    P(v)=P(v')=r,\qquad P(z)=|z|/R(\arg z).                     \tag{2}
$$
The angle from $v$ to $v'$ lies strictly between $0$ and $\pi/2$.
The constant function one gives the ordinary diameter test.

## 2. Approximations with regular arcs under control

Use smooth regular approximants converging as traversals with
$C^1$ convergence in graph coordinates on every compact regular
subarc. One construction uses [L216 §2](collarphase.md).
Exhaust the regular part by increasing finite unions of compact
subarcs contained in the interiors of the next unions. For each
fixed finite union use slightly larger regular arcs, mollifying
in regular clocks to converge in $C^1$. A regular compact arc
admits a $C^1$ arclength parametrization, and finitely many
monotone projection charts suffice there. Thus one can mollify
the entire arc together, keeping every smaller chart monotone.
Trim and join only in windows outside the chosen compact pieces
as in L216. Rounding and an optional area correction on a fixed
regular patch can be made with $C^1$ error tending to zero
on those pieces. Take a diagonal sequence with error tending
to zero on each earlier union.

In particular the directions of chords collapsing at a regular
point tend as lines to its tangent, by the mean value theorem
in a graph frame. The primitives modulo the enclosed area at
regular limiting points also converge to $f$ after anchoring.
For two distinct regular endpoints choose an interior polygonal
crosscut, straight and transverse in the two end charts. It
persists for the late approximants by moving its ends along the
end lines. The resulting Jordan loops of boundary arc and reverse
crosscut converge as traversals, and their areas converge by
winding off the null limiting trace and bounded convergence.
Together with convergence of the crosscut integrals this gives the
required increment by L53. Moving from the end lines to specified
converging points in those charts costs $o(1)$ by the local $C^1$
bounds. For two points limiting to the same regular point, their
short increment directly tends to zero. This proof uses no
primitive limit at points of $B$.

## 3. What a collapsed diameter would require

For fixed $R$ and sufficiently small fixed $r>0$ apply L224
with shape $rR$ to the sequence in §2. The largest square on the
approximants tends to zero and the area condition of L224 holds
for this shape. Take a limit of the selected parallelograms at
this **fixed** scale, passing to a subsequence. An angular limit
of $\pi/2$ would give a positive square by periodicity. For a
strictly intermediate limit, (2) holds, and §2 gives (1) when
all four limits are regular.

Suppose instead that $v'_n-v_n\to0$. The limiting configuration
has two distinct endpoints $p,q$. If both were regular, the two
short increments between matched points would tend to zero,
violating the selected phase. Thus $p$ or $q$ lies in $B$.
If both do, then $r$ is a value of $P((q-p)/2)$ on $B\times B$
off the diagonal. These form a null set, by countability or the
upper box dimension bound and local Lipschitz continuity.

Otherwise write $p\in B$, $q\notin B$. The two chords between
matched points have the same direction as lines, namely that of
$v'_n-v_n$. Their common limiting line is tangent to the regular
arc at $q$. It is also tangent to the level of $P$ at
$(q-p)/2$, because both relative vectors are on that level,
and $P$ is even with nonvanishing gradient there. Consequently
in a regular clock $s$ at $q=q(s)$ we have
$$
      F(p,s)=P((q(s)-p)/2)=r,\qquad \partial_s F(p,s)=0 .        \tag{3}
$$
For countable $B$ the critical values in (3) are null by
one-dimensional Sard on countably many regular charts.

For the second hypothesis take compact regular clock intervals
and fix $d$ strictly between the upper box dimension and $1/2$.
The intervals are separated in space from $B$. Cover $B$ by
$O(\rho^{-2d})$ balls of radius $\rho^2$ and mesh an interval
at length $\rho$. On a product box containing a critical pair
the oscillation of $F$ is $O(\rho^2)$, by the Lipschitz bound
in $p$ and Taylor's formula in $s$ at that pair. Thus the
image of the critical pairs has outer length at most
$O(\rho^{1-2d})$, tending to zero. Exhausting the regular part
gives the null set in this case too. This proves §1.

For any fixed shape the exceptional set just constructed is
independent of the phase tolerance. In particular the angle
cannot collapse along the approximants at a fixed nonexceptional
scale. We have no uniform positive angle bound across scales.

## 4. Avoiding the exceptional vertices as well

Under either hypothesis in §1 assume additionally that the
regular part is $C^2$ with nonzero curvature except at countably
many points. Use the three-parameter shapes
$$
      R_{a,b,c}(\alpha)^2=a+b\cos4\alpha+c\sin4\alpha,\qquad
                     \sqrt{b^2+c^2}<a .
$$
For each $\epsilon$ in §1, for almost every such triple with
$a$ sufficiently small, a parallelogram as in (2) with $r=1$
exists on $\Gamma$ with **all four vertices regular** and
satisfying (1). In this claim $R=R_{a,b,c}$. Indeed, L224 gives
a uniform upper threshold for $a$ since it is the mean squared
radius. Fixing $b/a,c/a$ first, §3 excludes collapsed limits
for almost every $\sqrt a$. Fubini in these parameters gives
a null exceptional set of triples. The exceptional conditions
of §3 are measurable by compact exhaustion of the regular
charts, the off-diagonal pairs and the open parameter range.

It remains to exclude vertices in $B$. Here are the dimension
details. Consider the space of parallelograms on $\Gamma$ with
angular separation strictly between zero and $\pi/2$. Those
with a vertex in $B$ have Hausdorff dimension strictly below two.

* With at least two vertices in $B$, three vertices determine
  the fourth. Products of two copies of $B$ with a regular
  compact arc or another copy of $B$ have dimension below two,
  using the box bound, or countable unions in the first case.
* With one vertex $p\in B$ and two nonparallel tangents among
  the other three, the midpoint equation determines the two
  corresponding regular clocks locally from $p$ and the remaining
  clock by the implicit function theorem. This gives dimension
  at most $1+\dim_H B$ using locally Lipschitz maps.
* When all three tangents are parallel, if at least two
  curvatures are nonzero their clocks are locally determined by
  the tangent line direction of the third, by the inverse function
  theorem on tangent angles. Then the three regular clocks have
  at most one free parameter and determine $p$. Otherwise there
  are two exceptional regular clocks from a countable set and at
  most one other free clock.

All chart arguments admit countable covers and compact
exhaustions. For each such parallelogram the equations
$R_{a,b,c}(\arg v)^2=|v|^2$ and
$R_{a,b,c}(\arg v')^2=|v'|^2$ are independent linear equations
in the three parameters, since the angles are distinct modulo
$\pi/2$. Locally solve for two parameters, leaving one free.
The resulting locally Lipschitz images have dimension below
three. Thus the parameters allowing any such exceptional vertex
form a null set. This proves the assertion.

The generic shape conclusion does not single out the circle.
It gives a way to use the **ordinary** regular-arc primitive
in (1) without any ambiguity at the tips. Those regular points
can still approach a tip arbitrarily fast as the scale shrinks.

## 5. The variation along a regular branch

Under the hypotheses of §4 almost every parameter there has
a selected solution lying on a local $C^1$ branch over the
three parameters. In fact, configurations with all four tangents
parallel have dimension at most one. Given a common direction,
each clock with nonzero curvature is locally determined, and
the zero-curvature clocks have only countably many choices.
These configurations again contribute a null set of triples.
At the others, the midpoint condition on the four clocks has
rank two. Its solution manifold has dimension two and the two
shape equations add one free parameter as above. Project this
three-dimensional $C^1$ manifold to parameter space and use
Sard's theorem in equal dimensions followed by the inverse
function theorem. One may select with half the prescribed phase
tolerance first and shrink the branch to retain (1).

On any such branch choose local real lifts of the primitive
and angles $\alpha=\arg v$, $\alpha'=\arg v'$ with
$0<\alpha'-\alpha<\pi/2$. Define
$$
 S=f(W)+f(Y)-f(X)-f(Z)-
                  \int_\alpha^{\alpha'} R_{a,b,c}(t)^2\,dt .
$$
The differential of the primitive sum is
$|v'|^2\,d\alpha'-|v|^2\,d\alpha$ by cancellation at the midpoint.
It cancels the moving endpoints of the integral, giving
$$
 \nabla S=-\int_\alpha^{\alpha'}(1,\cos4t,\sin4t)\,dt,\qquad
 -\pi/2<S_a<0,\qquad 4(S_b^2+S_c^2)=\sin^2(2S_a).
$$
Thus on regular branches the opening angle can be read from
one derivative of the corrected sum. The argument does not
choose the branches coherently at different scales.
