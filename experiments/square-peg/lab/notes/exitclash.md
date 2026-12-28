# A326 · A clash at the exits of a matched group

Status: Proof draft

## 1. Which clocks?

Take a converging sequence of matched groups as in
[A325 §1](balancedcaps.md). In particular the four counts
tend to infinity, the roundings shrink in module units and
the four centers are within $o(\mu)$ of one square, of side
much larger than the common scale $\mu$. Choose this unit so
the limiting radii $r_j>0$ have sum of squares one on each
diagonal. Use cyclic labels $j=0,1,2,3$ in counterclockwise
order and take an offset square
$$
             q_j=M+i^jv,\qquad |q_j|=r_j,\qquad
             d=\big||M|^2-|v|^2\big|>0 .
$$
Either pattern in A325 §6 is allowed, including a translation.
Pass to limiting frame angles $\alpha_j$ and fixed hands
$\sigma_j=\pm1$. The positive exit in physical coordinates
is at direction $\alpha_j$ and the [L72](interleaved.md)
strand of angular parameter $t$ at $\alpha_j+\sigma_j t$.
Even for a reversed traversal use the positive exit attached
to $V$. The module reading at common rotation $\theta$ is
$$
       \tau_j=\sigma_j(\theta+\arg q_j-\alpha_j)
                      \pmod {2\pi}.
$$
Use **angular** readings here. The radial heights on $U,V$
are $f(t),f(t+2)$ respectively, with $f(s)=\exp(-100e^s)$.

For equal hands at neighboring sites, a circular gap $\delta>2$
between these readings forces an original square if
$d\ge10^{-110}$. Section 4 gives a straight exit test with
a simpler margin. Opposite hands force an original square
for every $d>0$ by §5. These exclusions only need convergence
of the normalized center and radius data. Section 6 shows
why even the stronger error estimate (3) of A325 does not
suffice for **all** positive $d$ in the equal-hand case if
one only uses the four slots.

## 2. Follow one old arc with two deep helpers

Call the two adjacent sites $X,B$ and the remaining sites
helpers. Start with ideal centers. Increase the squared radii
at $X,B$ by a common $E\ge0$, leaving the helper radii fixed.
There is a continuous branch of offset squares $q(E)$ for
small $E$, starting at $q$. Here are explicit bounds and one
feature of the angle difference.

For this calculation cycle the pair into positions $0,1$
in order. Put $S=|M|^2+|v|^2=1/2$ and $x+iy=\bar Mv$.
The new values must be
$$
           S_E=S+E/2,\quad x_E=x+E/4,\quad y_E=y-E/4.
$$
Indeed $4x=r_0^2-r_2^2$ and $4y=r_3^2-r_1^2$. The new
squared difference of the two squared magnitudes is
$$
      d_E^2=S_E^2-4(x_E^2+y_E^2)
           =d^2+(S-2x+2y)E-E^2/4.                            \tag{1}
$$
Take $E\le d^2/100$. Then $|d_E^2-d^2|\le 2E$ and
$|d_E-d|\le 2E/d$. Set the larger magnitude to
$\sqrt{(S_E+d_E)/2}$, keeping its phase fixed. Recover
the other vector by the prescribed product $x_E+iy_E$.
Both old and new larger magnitudes are at least $1/2$,
so the larger vector changes by at most $2E/d$ and the
other by at most $4E/d$ by division. Since
$r_j\ge\big||M|-|v|\big|\ge d$, the change in the relative
angle between any two vertices is at most $40E/d^2$ on
the continuous lift, by the angular size of a disk.

On no interval of such $E$ can the relative angle between
the two selected vertices be constant. In fact
$$
 \Re(\bar q_0(E)q_1(E))+\Im(\bar q_0(E)q_1(E))
                = S+2x-2y+3E/2.
$$
For a constant angle the square of the left side would be
a constant at most two times $(r_0^2+E)(r_1^2+E)$, while
the leading coefficient on the right after squaring is $9/4$.

**Old turns instead of circles.** Prescribe the runner $X$
along a compact piece of its old arc, allowing the negative
exit and a fixed finite portion of $U$. In the ideal picture
let $E$ be its excess of squared radius over $r_X^2$. Assume
$0\le E\le d^2/100$ throughout. Rotate $q(E)$ so its $X$
offset agrees with the runner. This gives continuous target
directions for the two helpers, and the position needed at $B$.

These targets lift to actual solutions on the runner and
two deep helper turns, with the completed $B$ position
converging uniformly to the indicated one. To see this subtract
the nearby center square and divide by $\mu$. The three
chosen corners must satisfy the complex linear relation
for a consecutive triple, in its cyclic order
$$
                     P-(1-i)Q-iR=0 .
$$
At the ideal solution the two helper angular derivatives
are independent. Indeed a dependence would give a square
velocity tangent to the three circles and zero at the runner.
The missing velocity is automatically tangent to its circle
by differentiation of equality of opposite squared-radius
sums. But with $d_E>0$ every such four-site velocity is a
common rotation, by the differential of the formulas for
$S,x,y$ in A325 §6. A rotation vanishing at $X$ is zero.

Lift the two ideal helper angles on the compact interval in
their own frames. Add whole turns, fixed throughout that
interval, to place their bounded ranges well inside the
middle halves of the two actual $U$ strands. The residuals
in the two angle corrections converge in $C^1$ in those
variables uniformly along the runner. At its rounded join
only uniform positional convergence in the runner parameter
is needed, using the old graph chart parametrizations of
[A301 §4](twincoils.md). The inverse ideal derivative is
uniformly bounded by compactness. Subtracting this inverse
times the residual contracts a fixed small box into itself
for all late groups, by continuity and uniform convergence.
The unique corrections are continuous and tend uniformly
to zero. This proves the lifting assertion. There is no need
to follow the runner through all its laps at once.

## 3. Equal hands and the endpoint at $\pi$

Assume $d\ge10^{-110}$ and $\delta>2$. Pick a lift of one
oriented difference of readings at $E=0$ in $(2,\pi]$,
and the reverse lift so the sum is $2\pi$. **Both** are
greater than two. They are independent of the common
rotation and continue to sum to $2\pi$ as $E$ varies.
By §2 they are unequal at some
$$
                        10^{-290}<E_*<10^{-289}.
$$
The angle shifts here are below $10^{-60}$. Take the site
order $X,B$ for which the continued difference
$\Delta(E_*)=\tau_X-\tau_B$ is less than $\pi$. This step
includes $\delta=\pi$ and arbitrarily close approaches to it.
Use this order throughout, allowing $\Delta(0)>\pi$.

Begin on the negative exit of $X$ at squared excess $E_*$.
This is an interior point of that exit since $f(2)<10^{-300}$,
$r_X\ge d$ and the slot reaches $1.1$ times its radius.
Continue to the join and along $U_X(t)$ from $t=\pi$ to a
fixed large $t=L$. Use the ideal runner of §2. Its completed
neighbor in its own module has the continuous lifted angle
and squared excess
$$
       u=t-\Delta(E),\qquad
       e=|q_B(E)|^2-r_B^2=E ,
$$
where $t=\pi$ on the exit. On $U_X$ we have
$E=r_X^2(2f(t)+f(t)^2)$. For $B$ on its own $V$ strand the
corresponding excess at $u\ge0$ would be
$$
                G(u)=r_B^2(2f(u+2)+f(u+2)^2).
$$
Initially $u>0$ and $e=E_*>G(u)$. At large $L$ we have
$u>0$ and $e<G(u)$. Indeed $\Delta(E)\to\Delta(0)>2$ and
$$
       f(L)/f(L-\Delta(E)+2)\longrightarrow 0 .
$$
This last step allows the initial radius ratio to be unfavorable
when the gap exceeds two by very little. One cannot infer a
comparison of the **weighted** excesses at the mouth from
the order of the clocks alone. Fix $L$ before passing to
the actual matched groups.

**Why a crossing survives roundings.** In the lifted
$(u,e)$ plane the old target arc is the ray $u=0,e\ge G(0)$
followed by the graph $e=G(u),u\ge0$. The completed path
starts and ends on different sides. To see this take a
rectangle with horizontal range $[-2,T]$, where $T$ is
greater than all the angles in the test by at least one,
and vertical range $[-r_B^2/20,r_B^2/20]$. The ideal path
is strictly inside by the estimates above, since
$2<\Delta(0)<2\pi-2$. The target is a crosscut from the top
to the right. The component with $u>0$ and $e>G(u)$ contains
the start but not the end.

For the actual path use angle in the actual $B$ frame, lifted
close to the ideal one, and vertical coordinate $r_B^2$ times
the excess over one of the squared radius in **module** units.
Thus the actual target crosscut has exactly the same ends in
this rectangle and differs only near the rounded mouth. Its
lift exists through that rounding in one angular chart. The
positive straight piece reaches the top since $\sqrt{1+1/20}<1.1$.
The true completed path of §2 stays inside, with endpoints in
the two different components for all sufficiently late groups.
For example, paths from the two ideal endpoints to the two
boundary arcs can be chosen a positive distance from the ideal
crosscut and still used after the perturbation. The actual
completion must meet the old $B$ arc. This gives a positive
square because the four physical sites are separated on the
larger scale.

## 4. A hit on a straight exit

With $d\ge.1$ and $\delta\ge2.01$, stop on the negative exit
at $E_0=4 f(\pi)$, before reaching its join. At this end
$u=\pi-\Delta(E_0)$. If $u\le0$ then $e=E_0<G(0)$, so the
end is on the required side. If $u>0$, then
$u+2\le\pi-.009$ and
$$
      G(u)\ge .02 f(\pi-.009)>4 f(\pi).
$$
For the last inequality the ratio of the two heights is
$\exp(100e^\pi(1-e^{-.009}))>e^{16}$. Thus the same crossing
proof already works on the straight portion. At $B$ allow
its actual rounded mouth in the endpoint case.

When $\delta\le\pi-10^{-30}$ the chosen $\Delta(0)$ equals
$\delta$. On the entire interval $[E_0,E_*]$ the target angle
lies strictly between zero and $\pi-2$ with a fixed margin.
For all late groups the hits at $B$ are on **intact** $V$
and satisfy
$$
      |u-(\pi-\delta)|<10^{-40},
      \qquad e_X-e_B\to0 .
$$
Here the excesses are in common length units relative to the
respective centers. The estimates follow from §2 and uniform
convergence. The very small numerical tolerances concern the
limiting argument and give no lower bound on the index where
a particular sequence first reaches this accuracy.

## 5. Opposite hands

Now allow any $d>0$. With opposite hands the **sum** of
the two module readings is independent of common rotation.
Take the runner on $U_X(t)$ over $[L,L+8]$ and choose the
lift of that sum at $E=0$ to be some
$c\in[2L+3,2L+10]$, possible since the width exceeds
$2\pi$. The target angle at $B$ is
$$
            u=c-t+O(f(L)/d^2).
$$
For $L$ large, all these angles are above $\pi+1$. At the
start $u>t+2$, at the end $u<t-5$. Compare the ideal
completion excess $r_X^2(2f(t)+f(t)^2)$ to the excess
$r_B^2(2f(u)+f(u)^2)$ on $U_B$. For sufficiently large
fixed $L$ the former is larger at the start and smaller
at the end. The claims hold for any fixed positive radii
by rapid decrease of $f$. The same inequalities hold after
the perturbation of §2, so continuity gives a hit on the
old $U_B$. A matched group surviving this test must have
the same hand at all four sites.

## 6. Failure arbitrarily close to a singular offset square

The height $f(\pi)$ is tiny, but **fixed**. Even a matched
group satisfying A325 (3) can lose the branch (1) before it
gets out to the negative exit. The following four **separate**
slots refute the local implication from a gap above two without
a condition on the offset square. They are not joined to form
a tip. We also check the tangent rank and remove the center
square on the bare straight pieces.

### Data

In square order $X,Y,Z,W$ take centers $0,1,1+i,i$. Use
a common small physical scale $\mu$ and the following squared
module radii in these units,
$$
 \xi=10^{-4000},\quad
 a=\tfrac12(1+\sqrt{(1-4\xi)/2}),\quad b=1-a,\qquad
                 (a,a,b,b).
$$
Thus $d^2=(1-2(a-b)^2)/4=\xi$ and $d>0$.
For comparison use the singular tuple
$q_j^0=\tfrac12(1+i^j e^{-i\pi/4})$. Its arguments in order
are $-\pi/8,\pi/8,3\pi/8,-3\pi/8$.
Choose frame angles
$$
 \alpha_j=\arg q_j^0-\beta_j,\qquad
 (\beta_X,\beta_Y,\beta_Z,\beta_W)=(2t+1,0,t,t+1),
 \qquad t=\arctan\frac{\sin 1}{\sqrt2-\cos 1}.
$$
Here $.766<t<.767$. Use unreflected modules of the same
count $N\ge4$ with both straight exits up to radius $1.1$
in their own units. First leave the joins sharp. For both
offset patterns the neighboring gap at $X,Y$ is within
$.001$ of $2t+1>2.53$, as also follows from the angular
estimate below.

### No mixed square with adjacent ray points

For sufficiently small $\mu$ any mixed square has one
point per slot in the given cyclic order, by compactness
and separation of the four centers. Its four offsets
$p_j$ from the centers in common units must themselves
be a square, allowing a constant tuple. Write
$$
       A_j=|p_j|^2,\quad E_j=A_j-r_j^2,\qquad
       H=A_X+A_Z=A_Y+A_W.
$$
All $E_j$ are positive and $H\le1.21$. If two consecutive
points $j,k$ were on straight rays, their angle difference
$\phi=\arg(p_k/p_j)$ would equal $\alpha_k-\alpha_j$
modulo $\pi$. The identity of §2 gives
$$
  \frac{|A_j+A_k-H/2|}{\sqrt{2 A_j A_k}}
         =|\cos(\phi-\pi/4)|=|\cos(\beta_k-\beta_j)|.
$$
The first equality also follows by expanding $p_j=m+i^j w$.
The two sides are incompatible in each case.

* At $X,Y$ use $H\le\min(A_X,A_Y)+1.21b$. The left side
  is at least $(1.5-.605b/a)/\sqrt2>.98$ since
  $(\max+\min/2)/\sqrt{\max\min}\ge1.5$ for positive
  numbers. The right side is below $.83$.
* For a large-small pair use $H\le A_{\rm large}+1.21b$.
  The lower bound is $(.5a+.395b)/(1.21\sqrt{2ab})>.79$,
  whereas $\cos t<.73$.
* At $Z,W$ use $H\ge\max(A_Z,A_W)+a$. The lower bound
  is $(.5a-1.815b)/(1.21\sqrt2\, b)>.63$, whereas
  $\cos 1<.55$.

### The earliest possible clock

Every nonray excess is at most $3f(2)$. Each ray point has
two nonray neighbors, so $E_j\le6 f(2)$ everywhere by the
diagonal identity. Consequently the four module angles
agree with the $\beta_j$ up to a common rotation and individual
errors below $.001$. Indeed recover $S,x,y$ from the squared
moduli as in §2. They differ from their singular values by
less than $10^{-290}$. Hence the squared magnitudes of
$m,w$ differ from $1/4$ by less than $10^{-140}$. Rotate
$m$ to be positive and use $\bar m w=x+iy$ to recover
$w$. The four points are within $10^{-130}$ of $q^0$,
whose smallest radius exceeds $.38$. This estimate applies
also to either unperturbed offset solution.

A nonray point of clock $c$ has
$$
                   .28 f(c)<E_j<3 f(c).
$$
Use $c=u$ on $U$, $c=u+2$ on $V$ and $c\in[T,T+2]$ on
the terminal connector by inversion of $f$, where $T=2\pi N$.
The corresponding angular parameter on the connector is $T$.
A point with $E_j\ge .28 f(c)$ cannot have both neighbors
of clocks at least $c+.1$ for $c\ge2$, by
$f(c+.1)<10^{-10} f(c)$.

There is no positive ray vertex. Its excess is at least
$.28f(2)$ while the neighboring angles are at circular
distance greater than $.75$ from zero. Every neighboring
clock is at least $2+.75$ on $V$, at least $\pi$ on $U$
or at least $T$ on the connector.

A negative ray point has excess at least $.28 f(\pi)$.
For a neighboring angle $\pi\pm t$ or $\pi\pm1$ within
the stated angular errors, the $V$ clock is at least
$2+\pi-1-.002$ and any $U$ clock is at least $\pi+.75$.
For a negative ray at $Y$ the neighbor $X$ has angle
$\pi+2t+1$ up to $.002$, also too late. Thus the only
remaining possible ray point is a negative one at $X$.

At such an $X$, the angles at $Z,W$ are respectively
$\pi-t-1,\pi-t$ up to $.002$. Neither can be a ray
point. Both clocks are at least $\pi+.2$, so
$E_Z,E_W\le3 f(\pi+.2)$. The nominally favorable neighbor
$Y$ is now immaterial. In fact $E_Y=E_X+E_Z-E_W$ and
the squared discriminant of the putative offset square is
$$
 \begin{aligned}
 (|m|^2-|w|^2)^2
 &=\tfrac14\big((1+E_X+E_Z)^2
    -(a-b+E_X-E_Z)^2-(a-b+E_X+E_Z-2E_W)^2\big)\\
 &\le \xi+\big(\tfrac12-(a-b)\big)E_X
      + E_Z/2+(a-b)E_W+(E_X+E_Z)^2/4 <0 .
 \end{aligned}
$$
For the last inequality $\tfrac12-(a-b)<-.2$,
$E_X\ge .28 f(\pi)$, $f(\pi)>10^{-1100}$, and
$E_X\le 6f(2)$. This is the precise failure of the exit
mechanism.

Finally suppose there are no ray points. Two neighboring
nonterminal clocks differ by more than $.4$ even modulo
$2\pi$, since their angle differences are within $.002$
of $\pm t,\pm1$ or $\pm(2t+1)$ and the shifts are
$0,\pm2$. If the earliest clock is below $T-.1$ it
overpowers both neighbors, including any terminal one.
Otherwise all the angular parameters lie in $[T-2.1,T]$,
contrary to the $X,Y$ gap. This excludes all mixed squares.

### Smoothings, bare straight slots and height accuracy

For fixed $N$ absence of mixed squares persists under
sufficiently small roundings by compactness on the product
of the four slots. For squares on one slot use [A301 §4](twincoils.md).
Choose the rounding diameters in module units tending to zero
as $N\to\infty$. Tiny center translations preserve these tests.

For the underlying straight slots, write the $X,Z$ offsets
as $u e^{i\alpha_X},v e^{i\alpha_Z}$ with real $u,v$.
The required $Y,W$ offsets are respectively
$((1+i)X+(1-i)Z)/2$ and $((1-i)X+(1+i)Z)/2$ in this notation.
Projecting them on the normals to the two slot lines gives
the matrix
$$
     \tfrac1{\sqrt2}
     \begin{pmatrix}
       -\sin(2t+1)&-\sin t\\
       -\sin t&-\sin 1
     \end{pmatrix}.
$$
It has rank one since $\sin(t+1)=\sqrt2\sin t$ and
$\sin(2t+1)\sin 1=\sin^2(t+1)-\sin^2 t$. Hence the
four-parameter test has rank three and a one-dimensional
kernel. Both inputs move, and neither output can vanish,
since that would require perpendicular input lines.

Translate the $W$ slot normally by $\mu\eta$ for sufficiently
small $\eta>0$ at each fixed $N$. The first row must still
vanish and forces the second row to vanish, contrary to the
shift. The four bare pieces are now square-free as well.
We can require $\eta\le f(\pi N/2)^2$, giving A325 (3)
with room to spare. This constructs local controls with
$\mu\to0$ and $N\to\infty$. The four-slot exclusion uses
no surrounding arcs. In fact the $Z,W$ edge has $\cos\theta$
near $-1$ in [A328 (1)](connectedexits.md), so its continuation
test rules out these configurations on a connected tip in
that setting.

The [finite checks](../test_exitclash.py) bound the ray
inequalities and angular constants and check the discriminant
and rank identities. The passage to deep turns and the
local square exclusion remain proof drafts.
