# Odd rectangle count and unbounded winding costs at the same tip

Status: Proof draft

## 1. What can happen on one arc

There is a positive Jordan curve with a tip at zero such that the
following hold in arbitrarily small open clock intervals about the tip.

* The arc contains no square of positive side in any order.
* At every sufficiently small prescribed forward gap the total local
  all-good rectangle count of [L207 §2](spiraljump.md) is odd.
* The arc contains shrinking smooth subarcs whose signed areas after
  chord closure have unbounded magnitude.
* Single terms of the [L40](tails.md) winding sum are arbitrarily
  large at arbitrarily small scales. The centers can be taken on the
  arc and converge to the tip.

The fourth claim is about the **uniform** tail test. On this curve
each fixed center has a convergent sum, including the tip itself.

The closing arc retains an explicit square. We use square exclusion
only on the two modified arms. The argument combines the existence
result of L207 with the finite interleaved spirals of
[L72](interleaved.md). It gives no numerical choice of the two
initial spiral parameters.

## 2. A uniform margin and straight pieces

Fix one choice from L207 of $\omega,\Delta$ for which the two full
arms together with zero have no square and the local count is odd.
Write
$$
 P(r)=r\exp(i\omega\log r),\qquad
 G(-r)=e^{i\Delta}P(r),\qquad G(r)=P(r)\quad(r>0),\qquad G(0)=0 .
$$
Use the clocks from $-2$ to $2$ on the arms with the unchanged
[L207 closure](spiraljump.md) joining their ends. Multiplication by
$1/P(M)$ for $M>0$ takes $G(u)$ to $G(u/M)$.

We first record a compactness observation. If maps $H_j$ on the arms
satisfy
$$
 H_j(0)=0,\qquad |H_j(u)-G(u)|\le e_j |u|,\qquad e_j\to0,
$$
and four image points make a square with greatest radius $M_j>0$,
its side divided by $M_j$ tends to zero. Indeed, divide the positions by
$P(M_j)$. The four normalized clocks $u/M_j$ have absolute value at most
$1/(1-e_j)$ for large $j$. On subsequences their limits put all
normalized vertices on the original full arms or at zero. A positive
limiting side is impossible.

Let $r_j=2^{-j-3}$ for integers $j\ge1$ and $C_j=P(r_j)$. Choose a
smooth function $\chi$ equal to one on $[-1,1]$, zero outside
$(-2,2)$ and valued in $[0,1]$. Take $0<\epsilon<1/20$.
On each disjoint outgoing window $|r-r_j|<2\epsilon r_j$ replace
$P(r)$ by
$$
 G_v(r)=P(r)+v\chi\left(\frac{r-r_j}{\epsilon r_j}\right)
            [C_j+P'(r_j)(r-r_j)-P(r)],\qquad 0\le v\le1 .
$$
Use $G_v=G$ elsewhere. On the windows $|P''(r)|\le C/r_j$,
so uniformly in $j,v$ the changes in position and derivative
are $O(\epsilon^2 r_j)$ and $O(\epsilon)$, respectively. In
particular the outgoing radial derivative stays above $1/2$ for
small $\epsilon$. The incoming arm stays disjoint away from zero
because the change in $\arg z-\omega\log|z|$ on the outgoing arm
tends uniformly to zero, whereas the phase separation is fixed.
All changes are well inside radius two and the traversal remains
simple and positive.

For sufficiently small $\epsilon$ **all** these arm pairs remain
square-free. Otherwise apply the compactness observation along
$\epsilon\to0$. The normalized squares collapse at one point of
radius one. All four normalized clocks converge on a subsequence
to the same clock, either $1$ or $-1$, by injectivity of the full
arms. In a fixed small neighborhood of that clock the normalized
maps $G_v(Mu)/P(M)$ have derivatives uniformly close to $G'(u)$
by the derivative estimate and the similarity identity. All secants
there lie in a narrow double cone about one tangent line. Taking its
half-angle below $\pi/4$ excludes perpendicular sides. Fix such an
$\epsilon$ and write $G_1$ for the flattened pair.

## 3. Inserting the interleaved spirals

Use the compact module of [L72 §§1–5](interleaved.md), including its
square exclusion after adjoining **both** exterior real rays. Write
$f(t)=\exp(-100e^t)$, $T=2\pi N$ for a positive integer $N$,
and $l=-1-f(\pi)$, $b=1+f(2)$. Let $M_N:[l,b]\to\mathbb C$
traverse its first spiral $U$, connector $J$ and second spiral $V$
in that order, giving each a third of the interval and using affine
parameters on each piece, with $V$ traversed backwards. Its endpoints
are $l,b$, its image lies in the disk of radius 2, and it meets the
two exterior rays only at those endpoints.

There is a number $0<\rho<1/10$ independent of $j$ such that in
$B(C_j,2\rho r_j)$ the flattened traversal consists only of a part
of the straight interval $|r-r_j|\le\epsilon r_j$.
Indeed elsewhere on the outgoing arm the radial difference from
$r_j$ is at least $\epsilon r_j/2$. The distance to the incoming
arm divided by $r_j$ is bounded below by the positive distance from
1 to the original full incoming arm with zero adjoined. Choose
$2\rho$ below both bounds. The closing arc stays far away.

Put $A=|P'(r_j)|=\sqrt{1+\omega^2}$, $u_j=P'(r_j)/A$. Choose
$\kappa>0$ with $2\kappa<\rho$ and $2\kappa/A<\epsilon$.
For each $j$ fix $N_j$ as specified below. At homotopy time
$0<\tau\le1$ put $\sigma_j=\tau\kappa r_j$. In the interval
$$
             l\le x=\frac{A(r-r_j)}{\sigma_j}\le b
$$
replace $G_1(r)$ by
$$
                   C_j+\sigma_j u_j M_{N_j}(x).                  \tag{1}
$$
Outside those intervals use $G_1$. At $\tau=0$ use $G_1$ everywhere.
The formula agrees at the two ends. Each moving module stays inside
$B(C_j,\rho r_j)$ and the balls are pairwise disjoint by the radial
spacing. No other piece can intersect it except at the joins, by
the straight intervals and the exterior ray property. This gives
simple positive traversals depending continuously on both clock and
time. In fact the displacement from the flattened arm is at most
$4\sigma_j$ on each changed interval. This proves joint continuity
at the tip and at time zero, while away from the tip only finitely
many moving intervals matter.

## 4. No squares during insertion

For sufficiently small fixed $\kappa$, uniformly in the positive
integers $N_j$ and in $\tau$, the two arms in (1) contain no square.
To see this, suppose otherwise along a sequence $\kappa\downarrow0$.
Each square uses at least one module since the flattened arms were
square-free. Pick a module used, with center $C_j$. If all vertices
are in $B(C_j,\rho r_j)$, they lie on this module and its exterior
rays, impossible by L72. Otherwise the square of side $s$ satisfies
$$
        \sqrt2 s\ge(\rho-2\kappa)r_j,\qquad
        M\le(1+2\kappa)r_j+\sqrt2 s                              \tag{2}
$$
for its greatest radius $M$. Thus $s/M$ is bounded below by a
positive constant, independently of $j$ along the sequence.

The displacements in (1) are $O(\kappa |u|)$ at clock $u$.
If $M$ stays bounded below on a subsequence, compactness would give
a positive square on the flattened arms. For $M\to0$, choose a
nonnegative integer $m$ with $1/128\le 2^m M<1/64$. Each of the
four clocks satisfies $|u|\le3M$ for small $\kappa$, since
$|G_1(u)|\ge |u|/2$. In particular $2^m |u|<1/16$. On these clocks
the flattened map obeys
$$
                  G_1(2^m u)=P(2^m)G_1(u).
$$
Indeed multiplying the window centers by $2^m$ takes $r_j$ to
$r_{j-m}$ with exactly the same normalized cutoff and linearization.
No missing window of index zero or below can reach the stated range,
as the first such center is $1/8$. Multiply the square by $P(2^m)$.
Its vertices now differ from $G_1(2^m u)$ by $O(\kappa)$, while
(2) gives a uniform positive lower side bound. Compactness again
gives a forbidden square on the flattened arms.

This proves the uniform assertion. Fix such a $\kappa$ and take
$$
 \lambda_j=\kappa r_j,\qquad N_j=\lceil j/\lambda_j^2\rceil+2 .
$$

## 5. The local count survives

Use the entire homotopy, first straightening and then inserting.
For $I=(-1,1)$ and any fixed sufficiently small gap $g>0$, take
$-1\le p\le1-g$ and the targets
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad w=R-V,\qquad
 S=V-i(1+t)w,\quad Q=R-i(1+t)w,\qquad t\ge0 .
$$
Keep the all-good zeros of the signed distances of $S,Q$ in that
order, with clocks $V,S,Q,R$ on the forward span. Take minus the
degree in $(p,t)$ as in L207. Use the same clock throughout, with
the incoming and outgoing clocks still $-r,r$ in the formulas
for modifying the traversal.

The span on either $p$ face lies in an unchanged regular arc with
strictly monotone projection. This is impossible at a selected hit
since $Q-S=R-V$. The same argument excludes spans crossing either
cut for sufficiently small $g$, so restricting just the clock of
$S$ to $I$ gives the same count. At $t=0$ the selected vertices
would give a square on the arms. At fixed $g$ the base length has
positive minimum over all first clocks and homotopy times by compactness
and injectivity. The uniform diameter bound thus permits a common
finite upper truncation of $t$. Signed distances vary continuously
by uniform convergence and winding stability. The order and good
tests isolate the compact selection by [L175](fourgood.md).
Homotopy invariance proves that the final total equals the original
odd integer.

In fact take $I=(-a,a)$ for any $0<a<1$ on the **final** curve.
Every point on the arms except the tip is locally a graph in some
direction. Away from zero the modules are locally finite. Their
smooth pieces are regular and the two traversal tangents at any
join are never opposite, since the spiral tangent has nonzero
angular component at its join to a radial segment or ray.
The straightening joins are smooth. It follows by compactness
away from zero that at sufficiently small $g$ all selected spans
counted on $(-1,1)$ lie inside $I$. Spans crossing its cuts are
excluded by the same local argument. Thus the odd count occurs
arbitrarily close to the tip, with a gap threshold allowed to
depend on the neighborhood.

## 6. Unbounded area and a direct failure of L40

In the coordinates of module $j$ the returning spiral is
$$
             V(t)=(1+f(t+2))e^{it},\qquad 0\le t\le 2\pi N_j .
$$
Take its portion between $2\pi$ and $2\pi(N_j-1)$. The straight
closure is radial. The absolute signed area after scaling is
$$
 \frac{\lambda_j^2}{2}
 \int_{2\pi}^{2\pi(N_j-1)}(1+f(t+2))^2\,dt
 \ \ge\ \pi\lambda_j^2(N_j-2)\ \ge\ \pi j .
$$
These subarcs are smooth and their diameters tend to zero. The
absolute increments of the ordinary primitive of $y\,dx$ also tend
to infinity, since the return chord contributes at most its length
times the bounded height of the curve. As in [L72 §6](interleaved.md)
the agreement of a Liouville primitive with the ordinary one up to
a constant on smooth subarcs would contradict continuity at zero.

For the direct angular test let $p_j$ be the image in (1) at final
time of $V(2\pi N_j)$. Use the $N_j$ points at parameters
$(2k+1)\pi$, $0\le k<N_j$. Their distances from $p_j$ lie in
$[2\lambda_j,2.01\lambda_j]$. About $p_j$ consecutive visits
differ by exactly one turn in absolute lifted angle. Indeed in
module coordinates the radius on the entire intervening portion
is strictly greater than $1+f(2\pi N_j+2)$. Moving the pole from
zero to this last point along the positive real axis misses the
portion and keeps both endpoint directions negative real. The
integer increment therefore stays one for increasing parameter.
Reversing the traversal changes its sign.

For the full curve of diameter $D$, put $d_m=2^{-m}D$ and let
$b_m(p)$ be the oscillation in turns over all boundary visits to
$[d_m,2d_m]$ about $p$, with one lift on the punctured boundary.
The indicated distances fit in at most two consecutive dyadic
bands. In one of them at least $N_j/2$ of the visits occur. Their
lifted angles are distinct and spaced by at least one turn. Thus
for an index $m_j\to\infty$ with $d_{m_j}\ge\lambda_j$ we have
$$
 d_{m_j}^2 b_{m_j}(p_j)\ \ge\
 \lambda_j^2(N_j/2-1)\ \ge\ j/2 .
$$
All these witnesses including the centers lie in any prescribed
neighborhood of zero for large $j$. This disproves the uniform
tail condition on the example.

For contrast, at zero the modified outgoing position at clock $r$
differs from $P(r)$ by less than $r/2$, shrinking the two construction
constants if necessary. Its lifted argument is therefore
$\omega\log r$ plus a bounded function, and its modulus lies between
$r/2$ and $3r/2$. The incoming arm has the original formula.
On each arm the lift from the punctured curve differs from these
choices by a fixed additive constant. In a sufficiently small
dyadic band the relevant clocks on either arm have absolute values
within a factor six of one another. Thus $b_m(0)$ stays bounded.
At each other fixed center the local graph property confines the
directions on the two near sides to separate semicircles, giving
bounded oscillations for that center as well. The failure of uniform
convergence uses the changing centers $p_j$.
