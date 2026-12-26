# The enclosed area bounds an integral of rectangle sides

Status: Proof draft

## 1. Statement

Let $\Gamma$ be **any** Jordan curve of diameter $D$, with bounded
open domain $\Omega$. Set $A=|\overline\Omega|$, including the trace.
For $0<s<D$ let $Y(s)$ be the maximum length of the other side of
an inscribed rectangle with one side $s$, taking zero if none exists.
Extend by zero for $s\ge D$.

Then
$$
                 \boxed{\displaystyle
                  \int_0^D Y(s)\,ds\ \ge\ A.}                     \tag{1}
$$
In fact there is a Lipschitz function $B:[0,D]\to[0,A]$ with
$B(0)=A$, $B(D)=0$, and
$$
                 \operatorname{Var}_{[a,b]} B
                        \le\int_a^b Y(s)\,ds
                 \qquad(0\le a\le b\le D).                       \tag{2}
$$
For smooth regular curves one can achieve $|B'|$ itself as a
companion length almost everywhere on $(0,D)$. Only the bound by
$Y$ is asserted at the limit.

The maximum in the definition is attained if positive by compactness
of the vertices. The same argument gives upper semicontinuity on
$(0,\infty)$, since a positive limiting companion gives a genuine
rectangle at a positive limiting side. In particular the integrals
are ordinary Lebesgue integrals. We allow any order of the vertices.

For a circle $Y(s)=\sqrt{D^2-s^2}$, by inscribing a rectangle with
diagonal $D$. This is also the general upper bound by the diagonal.
Consequently (1) is sharp. It gives constraints on the sizes on a
single curve even if the side pairs occur on many separate families.

## 2. A Lipschitz function on the full length interval

For now take a smooth regular Jordan curve of enclosed area $\pi$.
Use the smooth part of [L298](chordtime.md) with the identity
approximation sequence. We recall the precise input. Let $u=R-V$,
$m=(V+R)/2$ and $p=-im$ in the displacement cotangent plane.
The smooth chart object $E$ is a compactly supported positive
representative over the displacement plane in the ordinary
Tamarkin category with real time. We use D for
[Asano–Ike, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).
All nonzero covectors have positive time entry $\tau$, and
$|p|$ is bounded when normalized to $\tau=1$.

For $s\ge0$ restrict to $u=se^{i\theta}$, keeping the angle even
at $s=0$. Take $B(s)$ to be the translation lifetime of this
restriction, the infimum of the nonnegative shifts killing its
natural translation map. Thus $0\le B\le\pi$. For every
$0<s<D$, $B(s)>0$ and some ordered pair of chords has
$$
 u=u',\qquad h=h',\qquad \Lambda-\Lambda'=B(s),\qquad |u|=s,     \tag{3}
$$
where $h=m\cdot e^{i\theta}$ and $\Lambda$ is the real action in
L298 (4). The prime distinguishes the second chord. The order in
(3) takes the larger action first.

The angular restrictions fit into one movie by pulling back along
$(s,\theta,t)\mapsto(se^{i\theta},t)$, also for negative $s$ near
zero. This is noncharacteristic since the time coordinate is
unchanged and nonzero covectors require $\tau>0$. The radial
covectors at $\tau=1$ are bounded by $\sup|p|$. By D Proposition 3.9
on any rescaled parameter interval the two slices have comparisons
with round trips of cost at most $2\sup|p|$ times the interval length
plus any positive padding. Such comparisons bound the lifetime
difference by their cost. Indeed insert a vanishing translation of
one object between the two legs from the other and use naturality.
This proves the required Lipschitz regularity.

For $s>D$ the restriction vanishes, since the reduced support of
$E$ has no such displacement and the sheaf is locally constant
there with compact time support. Hence $B(D)=0$.

For completeness, $B(0)=\pi$ uses the diagonal part of the round
object. Take a smooth compact Hamiltonian isotopy carrying the
circle to the given curve, as in [L282 §4](chordcylinder.md).
Choose the cutoff for the linear coordinate change in L298 large
enough for its entire sweep in both physical factors. At each time
apply the same chart in both factors, the first one reflected as
in L298 §3. Equivalently for this smooth construction one may
cut off the two-factor generator $H_v(R)-H_v(V)$ outside a compact
neighborhood of the swept support and conjugate by the fixed
coordinate change. This gives the same spatial and contact
calculation on the input, which is all that is used in L298 §§2–6.
The contact increments obey D (3.22), and the motion is an
equivalence, so (3) holds with this construction as well.

The only input pairs carried to $u=0$ are diagonal pairs. At them
the generator vanishes at every isotopy time $v$. Therefore the
movie restricted to $u=0$ has zero parameter covector, by the
graph formula D (3.21) and the noncharacteristic restriction
estimate. No pure parameter covectors occur. By the constant
family criterion used in D (A.21)–(A.22) the restriction is
unchanged along the isotopy. Initially it is the constant angular
family of $\mathbf k_{[0,\pi)}$ in real time. Its translation map
is nonzero for every shift less than $\pi$ and vanishes at $\pi$.
This proves the other endpoint value.

## 3. A derivative rule without a regularity assumption on the contacts

We give details because the zero set at a fixed length need not be
a manifold. On a second-countable smooth $n$-manifold take smooth
real functions $S,G,F_1,\ldots,F_k$. Let $b$ be Lipschitz on an
open interval. Consider points with
$$
      F_i=0,\qquad G=b(S),\qquad
            dG-m\,dS\in\operatorname{span}\{dF_1,\ldots,dF_k\}  \tag{4}
$$
for a real number $m$, which may depend on the point.
Outside a null set of **values of $S$**, every such point and
number satisfy $b'(S)=m$.

Induct on $n$, with the discrete case immediate. Discard the
critical values of $S$ by Sard and the nondifferentiability set of
$b$. Work in countably many relatively compact charts with $S$
as first coordinate. Points in (4) where some $F_i$ has a first
nonzero partial derivative of finite order lie on a countable
union of regular hypersurfaces. Indeed use the vanishing derivative
of one order less whose gradient is nonzero there. Pull (4) back
to each hypersurface and apply induction. The differential relation
survives restriction.

At the remaining points all $F_i$ are flat and $dG=m\,dS$.
The transverse first derivatives of $G$ vanish. If any of these
has a nonzero derivative of finite order, use the same hypersurface
argument, again restricting the original relation (4).
At the remaining points every Taylor coefficient of $G$ involving
a transverse variable vanishes. On smaller closed coordinate boxes,
for two such points $x,x'$ and $d=S(x')-S(x)$, Taylor's theorem
to order $n$ yields
$$
  |b(S(x'))-b(S(x))-m(x)d|
        \le C\bigl(|d|^2+|x'-x|^{n+1}\bigr).
$$
Here $m(x)=\partial_S G(x)$. Cover the possible points of disagreement
by countably many subsets on which $|b'(S)-m|\ge\eta>0$, and
the error of differentiating $b$ at $S$ is bounded by
$\eta |d|/2$ up to a common positive radius. This is possible by
taking reciprocal integers for both cutoffs. For close enough
points of one subset the inequality forces
$|d|\le C'|x'-x|^{n+1}$. Cubes of mesh $\delta$ covering a bounded
box give $O(\delta^{-n})$ sets whose images have length content
$O(\delta^{n+1})$ each. The disagreement values are null, which
proves the rule.

Apply this with the four endpoint clocks, restricting to positive
chord lengths. Put $S=|u|$, $G=\Lambda-\Lambda'$, and use the
two components of $u-u'$ and the scalar $h-h'$ as the constraints.
At matched chords write $z=m_{\rm mid}\cdot i e^{i\theta}$, where
$m_{\rm mid}$ denotes the midpoint, and similarly for $z'$.
From [L296 (7)](chordoverlap.md),
$$
                d\Lambda=S h\,d\theta-z\,dS .
$$
Modulo the differentials of $u-u'$ the length differentials agree,
as do the local angle differentials. The angular terms cancel
since $h=h'$. This gives (4) with coefficient $z'-z$. By (3) and
the rule, almost everywhere in $(0,D)$ there is a rectangle with
sides
$$
                      s,\qquad |B'(s)|=|z'-z|>0.                \tag{5}
$$
The strict sign follows because the action gap in (3) is positive.
In particular $|B'(s)|\le Y(s)$. Absolute continuity proves (2)
and the endpoint values give (1).

## 4. General Jordan curves

If lengths are multiplied by $\lambda>0$, replace $B(s)$ by
$\lambda^2 B(s/\lambda)$. Its derivative and the companion bound
scale by $\lambda$, and the initial value becomes the rescaled
area. Thus the smooth statement applies without normalization.

Approximate from the **exterior** by analytic regular curves
$\Gamma_j$. Use the exterior conformal map with infinity fixed,
on circles of radii decreasing to one. The Jordan extension theorem
gives uniform convergence of traversals. Their closed bounded
domains decrease to $\overline\Omega$, so the areas converge to
$A$ even when the trace has positive area. Their diameters $D_j$
tend to $D$.

Extend $B_j$ by zero past $D_j$. By (5) their Lipschitz constants
are at most $D_j$. Pass on a common bounded interval containing
all diameters to a uniformly convergent subsequence. The limit
has the stated endpoints and range. For every fixed $s>0$,
$$
                      \limsup_j Y_j(s)\le Y(s)
$$
by passing to limiting rectangles when the left side is positive.
Variation is lower semicontinuous under uniform convergence, by
taking any fixed partition. Hence on every interval in $[0,D]$,
$$
 \operatorname{Var}_{[a,b]} B
 \le\liminf_j\operatorname{Var}_{[a,b]}B_j
 \le\limsup_j\int_a^b Y_j(s)\,ds
 \le\int_a^b Y(s)\,ds ,
$$
using reverse Fatou with a common diameter bound. This proves
(1)–(2). The limiting function need not have been identified
with a canonical selector on the original trace. No smoothness
of its contact set is used.

## 5. Consequences for the sizes

Let $m$ be the largest shorter side of any inscribed rectangle.
There is at least one by (1), and the maximum is attained by
compactness. Write $k=\sqrt{D^2-m^2}$, so $k\ge m$. For $s>m$
the companion is at most $m$, otherwise the shorter side would
exceed $m$. Thus
$$
 \boxed{\displaystyle
       A\le D^2\arcsin(m/D)+m\sqrt{D^2-m^2}-m^2.}                \tag{6}
$$
Indeed use the circular upper bound $\sqrt{D^2-s^2}$ on
$[0,m]$ and $[k,D]$, and the constant $m$ on $(m,k)$. The
integrals of the circular bound sum to $D^2\arcsin(m/D)$.
The right hand side of (6) increases strictly up to $D/\sqrt2$
since its derivative is $2(k-m)$. In particular $m\ge A/(2D)$.

**Equality in (6) forces a square of side $m$.** When $k=m$,
the maximizing rectangle has both sides equal by the diagonal
bound. Otherwise $Y(s)=m$ almost everywhere on $(m,k)$ by
equality of the integrals. Take $s$ decreasing to $m$ through
these lengths and use compactness at positive size.

There is also a bound on how often a companion must be large.
For $0\le t<A/D$,
$$
     \left|\{s\in(0,D): Y(s)>t\}\right|
                   \ge \frac{A-Dt}{D-t} .                         \tag{7}
$$
Use $D$ on the indicated set and $t$ elsewhere. In particular
the length of the set of attainable sides is at least $A/D$.
This uses the area including the trace.

The integral controls the **largest** companion separately at
each side. Two values of this maximum on opposite sides of the
line $Y=s$ need not lie on the same continuous family. The
argument gives no equality in (6) for a general curve.

## 6. Checking a polygon

Run [sideintegral.py](../sideintegral.py) in the lab.

```sh
python3 -B sideintegral.py examples/box.json --min-ratio 299/1000
python3 -B sideintegral.py ../observer/curves.json --min-ratio 3/10
```

Write $\alpha=A/D^2$. The certificate encloses the **solution of
the equality** in (6), in the variable $q=(m/D)^2$, by rational
numbers. Only the lower endpoint gives a bound on the geometric
maximum. The box certifies $m/D>0.299$, compared with $0.25$ from
the elementary bound. Its actual maximum ratio is $1/\sqrt 2$.
In the twenty archived polygons only `distorted-1-32` clears $0.3$
with this test. A missed threshold is inconclusive.

The program compares $\sqrt q\,T(q)$ with $\alpha+q$, where
$T(q)=2\int_0^1\sqrt{1-qt^2}\,dt$. After the constant term in the
integrated binomial expansion all terms are negative, and the ratios
of successive magnitudes are below $q\le1/2$. Thus twice the first
omitted magnitude bounds the remainder. The function
`replay(data, report["certificate"])` recomputes both endpoint
comparisons and checks the claimed precision. The
[tests](../test_sideintegral.py) independently use a half-angle
arctangent formula.
