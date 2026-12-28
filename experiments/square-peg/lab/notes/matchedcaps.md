# A321 · Matching four slots, with and without room at the ends

Status: Proof draft

## 1. Two results about the four-corner trial

The opposite-exit argument works if the two coils being followed
have enough **extra turns**, as made precise in §7. It can fail
with equal turn counts. A condition about one lap at a time does
not give a lift through the entire third coil.

Here is a square-free set of four separate [L72](interleaved.md)
modules with both straight exits up to the allowed slot ends.
Straightening is not needed to make new squares. Truncating the
smallest module with **either** radial gap at any ordinary angle
in the first several laps already makes squares on arbitrarily
deep laps of two other modules. Those two laps can be adjusted
to pass the strict [L247](graded.md) tests in local coordinates.
The third old point follows the angle of the cap. Even shortening
that module as well, independently, cannot prevent all these hits.

The four local pieces here are **disconnected**. We test the
implication using just the four slots of [L340](slidingcuts.md).
We do not extend them to a square-free pair of arms. In fact
§6 gives a square if one tries the most immediate continuation
of these pieces. No conclusion that all choices of cuts fail on
a tip follows from this example.

## 2. The data

In counterclockwise order $X,Y,Z,W$, place the centers at
$0,1,1+i,i$. In each slot use coordinates relative to its
center, dividing all lengths by the common small scale $\mu$.
Set
$$
 \begin{gathered}
 h=10^{-6},\qquad d=.35,\qquad
 (\alpha_X,\alpha_Y,\alpha_Z,\alpha_W)=(-d,0,d,0),\\
 r_X=1,\quad r_Y=1+3h,\quad r_Z=1+h,\quad
 r_W=\sqrt{r_X^2+r_Z^2-r_Y^2}.
 \end{gathered}                                                \tag{1}
$$
Thus $W$ is uniquely smallest. For slot $j$ take the **same**
unreflected module of $N\ge4$ turns, multiply by $r_j e^{i\alpha_j}$
and truncate at both real exit coordinates $\pm1.1$ in module
units. Its two strands in those units are
$$
 U(t)=(1+f(t))e^{it},\quad \pi\le t\le T,\qquad
 V(t)=(1+f(t+2))e^{it},\quad 0\le t\le T,
 \qquad f(t)=\exp(-100e^t),\quad T=2\pi N .
$$
Use the radial join $J$ at $T$, and first keep the four corners
of the module sharp. The estimate below allows sufficiently small
roundings at each fixed $N$ by compactness.

A square on the four slots for small $\mu$ must either lie in
one slot, excluded by L72, or have exactly one point in each.
Indeed a mixed square has a diameter bounded below, and taking
$\mu$ small puts its vertices at different centers in the same
cyclic order as the center square. Write $p_j$ for the four
offsets in common units. They must themselves form an oriented
square, allowing a constant tuple. Hence
$$
 p_j=m+i^j v,\quad j=0,1,2,3,\qquad
 |p_X|^2+|p_Z|^2=|p_Y|^2+|p_W|^2 .                            \tag{2}
$$
In particular the **excesses** $E_j=|p_j|^2-r_j^2$ are positive
and have equal sums on opposite pairs. No one excess may exceed
the sum of its two neighbors.

## 3. Why the original slots are square-free

Put $H=f(2)<10^{-100}$, so off the straight rays
$|p_j|/r_j\le1+H$. Give the two strands their radial clocks
$t$ and $t+2$ and the terminal segment a clock in $[T,T+2]$
by inversion of $f$. If the earliest clock has both its
neighbors later by at least $.05$, the excess test in (2) fails.
In fact $f(c+.05)=f(c)^{\exp(.05)}$ and the radii in (1)
are between $.99999$ and $1.00001$. We will also compare ray
heights directly with $f(2)$ or $f(\pi)$.

**The only angular patterns.** For any tuple (2),
$$
 4|m|\,|v|=
 \sqrt{(|p_X|^2-|p_Z|^2)^2+(|p_Y|^2-|p_W|^2)^2}.
$$
All radii are in $[.99999,1.10002]$ and
$|m|^2+|v|^2\ge .99999^2$. Therefore the smaller of $|m|,|v|$
is below $.107$. Each argument is within $.11$ radians of a
common argument (translation pattern) or within $.11$ of
$\arg v+j\pi/2$ (rotation pattern). This follows by angular
projection of a disk of radius $.107$ about the larger term.
In particular adjacent straight exits are impossible. Their
angular difference modulo $\pi$ is $\pm d$, at distance at
least $.35$ from the two permitted differences, while the
combined angular uncertainty is below $.22$.

Every ray vertex now has two nonray neighbors. By (2),
$E_j\le 2(1.00001)^2(2H+H^2)$ there as well. All the radii
therefore lie between $.99999$ and $1.00001$. Repeating the
same angular estimate puts each angular error below $.001$.
Consequently consecutive **module** angles, after subtracting
their frame angles, have differences at circular distance
between $.348$ and $\pi/2+.352$ from zero. We also know that
each such difference is within $.002$ of one of
$\pm d,\ \pm\pi/2\pm d$.

**No straight point.** A positive-ray point has height at
least $f(2)$ in module units. Its neighbors have clocks at least
$2+.348$ on $V$, at least $\pi$ on $U$, or at least $T$.
For the negative ray the height is at least $f(\pi)$. A neighbor
on $U$ has clock at least $\pi+.348$. On $V$ it has clock at least
$2+\pi-(\pi/2+.352)>\pi+.05$. Thus either ray would overpower
its two neighbors. Joins with a ray count as ray points here.

**No interior match.** Two consecutive nonterminal points have
clocks separated by more than $.07$ even modulo $2\pi$.
Indeed the strand shifts differ by $0$ or $\pm2$, and
$2-\pi/2-.352>.07$. If the earliest clock is below $T-.05$,
both neighbors, including any terminal one, are too late.

In the remaining case all angles $t_j$ (using $T$ on $J$)
belong to $[T-2.05,T]$. If none uses $J$, the same separation
applies. Otherwise the rotation pattern is impossible, since
opposite module angles would need distance at least
$\pi-2d-.002>2.05$. In the translation pattern the differences
$t_j-t_k$ agree with $\alpha_k-\alpha_j$ to within $.002$,
now in real values. Only $X$, with smallest frame angle, can
be at $T$. Then $t_Y,t_W$ lie within $.002$ of $T-d$ and
$t_Z$ within $.002$ of $T-2d$. All three must be on $V$ by
the clock lower bound. The $Z$ clock precedes both $Y,W$ by
more than $.34$. The earliest clock is at $X$ or $Z$ and its
two neighbors are again too late. This finishes the exclusion.

For each fixed $N$ the four-slot mixed test has a compact
positive residual margin, so it persists for sufficiently
small smoothings as in [A301 §4](twincoils.md) and small
changes in the centers. Within a single slot use the rounded
module with its straight exits, covered by that same argument.
The margin can depend on $N$.

## 4. A triple that follows both available radial gaps

At $W$ shorten the module in either way. In each case keep the
strands from their outer ends to the stated times and join
radially. The two options in module coordinates are

* $U(t)$ to $V(t)$, with $t\ge\pi+.1$,
* $U(t+2\pi)$ to $V(t)$, with $t\ge .1$.

Take $t\le(1-\delta)T$ for any fixed $0<\delta<1$ and take
$N$ sufficiently large. The open radial interval is free of
the original module by the order of the two clocks at one
angle. We use ordinary unrounded strand points and take the
outer smoothings small enough to leave these ranges unchanged.
We leave all of $X,Y,Z$ intact.

For any large integers $m_Y,m_Z$ giving the indicated turns
inside the untouched range, use these three module clocks
before applying the strand shifts,
$$
 \begin{array}{ll}
 X:\quad t+d+a &\text{on }U\text{ for the first option, }V
                  \text{ for the second},\\
 Y:\quad t+b+2\pi m_Y &\text{on either strand},\\
 Z:\quad t-d+c+2\pi m_Z &\text{on either strand}.
 \end{array}                                                   \tag{3}
$$
It suffices to have $m_Y,m_Z\ge 3$ and $t+2\pi\max(m_Y,m_Z)
\le T-3\pi$. Solve for $a,b,c$ with absolute values below
$.001$. In common units after rotation by $-t$, denote the
three offsets by $x,y,z$. Thus $x=r_X(1+f(t+d+a+\sigma))e^{ia}$
with $\sigma=0$ or $2$, and similarly $y,z$ have angles $b,c$.
The test for a completion $w$ on the ray is
$$
       x-(1-i)y-iz=0,\qquad \Im(x+z-y)=0,\qquad w=x+z-y .
$$
The value of $w$ is positive near the solution. For unit radii
without radial errors the solution at zero has derivative
$$
            D=\begin{pmatrix}
                  0&-1&1\\1&-1&0\\1&-1&1
               \end{pmatrix},\qquad \|D^{-1}\|_\infty=3 .
$$
In (3) all radial errors and their derivatives are below
$10^{-50}$. On the closed $.001$ cube the residual $F$ satisfies
$\|F(0)\|_\infty<.00004$ and $\|DF-D\|_\infty<.01$ by (1)
and $|e^{ia}-1|\le|a|$. Hence $u\mapsto u-D^{-1}F(u)$
contracts the cube into its interior. The solution depends
continuously on $t$ and is transverse, since $DF$ is invertible
and the fourth radial coordinate is uniquely recovered with
coefficient one.

To see that this is on the **open cap**, put $l=t+d+a+\sigma$.
The two other clocks exceed $l+1$ by (3). By the same radial
dominance as in §3, (2) gives
$$
               .5 f(l)< |w|/r_W-1 < 2 f(l).
$$
For the first option $l\in[t+.349,t+.351]$, strictly inside
the clock interval $[t,t+2]$ with room to absorb the factor two.
For the second, $l\in[t+2.349,t+2.351]$, inside $[t+2,t+2\pi]$
with the same property. Thus one continuous family on fixed
legs and fixed additional lap numbers hits every cap in any
interval of allowed times for that choice. The completed corner
can track the removed coil for many whole laps without touching
it. Two other corners can be arbitrarily deep.

### Two shortened slots

Now shorten both $W$ and $X$. Write their times as $t,u$
respectively, subject separately to the restrictions above.
Number the options by $0,1$ and denote their choices by $i_W,i_X$.
Each retained $V$ ends at its time and each retained $U$ ends at
its time plus $2\pi$ times the option number.

Use either angular pattern. With the cap at $W$, the ideal
offsets in the rotated frame are $(1,1,1,1)$ or $(i,-1,-i,1)$.
The latter gives derivative
$$
           D'=\begin{pmatrix}
                 -1&1&0\\0&1&-1\\0&1&0
               \end{pmatrix}
$$
with inverse norm two. With the cap at $X$ cycle the labels
once to $(Y,Z,W,X)$ and rotate by the angle of that cap.
These are the same two problems. In either case use the two
deep legs at the **original** $Y,Z$. Choose their parameters
by subtracting their frame angles from the target angles and
adding $2\pi m_Y,2\pi m_Z$, respectively. Take the target
angles within $2\pi$ of the cap time. We can impose
$\max(t,u)+2\pi\max(m_Y,m_Z)\le T-4\pi$. The same contraction
proof gives errors below $.001$.

Set $\phi=d$ for translation and $\phi=d+\pi/2$ for rotation.
Before those errors the required third old parameters are
$$
\begin{array}{c|cc}
        &\text{option 0 at the hit cap}&\text{option 1 there}\\ \hline
 W\text{ hit} & X: U(t+\phi)& X: V(t+\phi)\\
 X\text{ hit} & W: V(u-\phi)& W: U(u+2\pi-\phi).
\end{array}
$$
All these parameters are past the respective outer joins.
Their radial clocks lie inside the intended cap ranges.
Indeed relative to the starting time of the hit cap the four
clocks in table order are $\phi,2+\phi,2-\phi,2\pi-\phi$,
with $.35\le\phi<1.922$. Even with angular errors they are
more than $.07$ from the endpoints of the appropriate clock
interval $[0,2]$ or $[2,2\pi]$. The same dominance argument
using (2) applies, since the third old point is adjacent to
the hit cap in both cases.

It remains to ensure the third point survives the other cut.
In the first row, comparing its time with the last retained
time of its strand gives, before errors,
$$
 u-t\ \ge\ \phi-2\pi(1-i_W)i_X.
$$
In the second row the inequality is exactly reversed. Choose
the pattern whose threshold has distance at least $\pi/4$
from $u-t$, possible since the two thresholds differ by
$\pi/2$. Then choose the row giving strict retention. This
works even when the two cuts are synchronized. Each square
uses just **one** open cap.

This example can also have **square-free straight model
segments**. Initially the centers themselves make a model
square. Now translate just the $W$ center by $i\mu\eta$ for a
sufficiently small $\eta>0$ at each fixed $N$. Old square
exclusion persists. The mixed hits above persist with
$|a|,|b|,|c|<.002$ by transversality and compactness of the closed
parameter ranges (including the retention margin above) for
the finitely many additional lap choices at that $N$. Use
the translated cap relative to its new center.
There is no uniform lower bound on the allowed translation.
On the bare straight segments write $p_X=Ae^{-id}$ and
$p_Z=Be^{id}$ with real $A,B$. Since
$p_Y=((1+i)p_X+(1-i)p_Z)/2$ is real, we need $A=B$.
But then $p_W=((1-i)p_X+(1+i)p_Z)/2$ is real too,
contrary to its nonzero height $\eta$. A mixed square must
still use all four slots by separation, proving the assertion.

## 5. Which of the hits can count?

This is a **local test**. Specify directions of traversal on
the four slots, bounded real starting angle lifts and bounded
starting primitive values on them. These need not arise from
a single connected arc. Use a period $P$ in a fixed compact
subinterval of $(0,\infty)$. Values may depend on the cap but
must be given independently of which square is tested. Let
$\mu=\mu_j\to0$ and $N=N_j$ with $N\mu^2\to\infty$.

Let $B_0$ be the alternating sum of the four starting primitives
and $B$ that of the four tested values in the order $W+Y-X-Z$.
Write $m_Z=m,\ m_Y=m+\ell$ and let $\mathcal T$ denote the
alternating turn. The partial integral of a strand centered at
its own origin differs from half its clock times its squared
scale by a bounded multiple of its squared scale, by integrability
of the radial excess. Take each rounding so small that the
old and new lengths in its chart sum to less than one module
unit. The graph charts keep the lifted angle change bounded
as well. This formula uses the same depth sign
on the return, as in [A307 §2](bridgeturns.md). The cap itself
has zero centered primitive increment. The angle on it is the
radial direction with the real lift fixed by its entry.
On the two options the entry times differ by at most a full
turn. Thus
$$
 \begin{split}
 B &=B_0+\pi\mu^2\big((r_Y^2-r_Z^2)m+r_Y^2\ell\big)+O(\mu),\\
 \mathcal T&=\mathcal T_0+2\pi\ell+\xi,\qquad |\xi|<.01 .
 \end{split}                                                    \tag{4}
$$
The potentially large common hit time cancels exactly in the
area by (1), also after translating the last center. Translation
to the centers costs only $O(\mu)$ in primitive by the endpoint
formula. Reversing travel changes tangent directions by a
half turn and leaves primitive differences between named points
unchanged. For $\mathcal T_0$ use the lifted directions at the
target angles before adding $a,b,c$ or the lap multiples,
dropping the tiny radial derivative errors. This includes the
choice of leg and traversal and is bounded independently of
$m,\ell,t,u,N$. The bound on $\xi$ follows from the three angle
errors, since the cap itself is radial.

Use the determinant in [A305 (1)](turncalm.md). In the frame
of the hit cap, take tangents $i$ times the ideal offsets
on every strand, and the ideal offset itself on the cap.
For a hit at $W$ these give $(i,i,i,1)$ and $(-1,-i,1,1)$,
with determinants $-1/2$ and $1/2$, respectively. Cycling the
directions once to put the cap at $X$ reverses the determinant
in these examples. Each individual sign flip also reverses it.
Select the leg at $Y$ giving the negative sign. The angular errors preserve strict negativity. For this
choice $\mathcal T_0+\pi/2$ is a multiple of $2\pi$.
For any integer $k$ take
$$
                  \ell=k-(\mathcal T_0+\pi/2)/(2\pi).
$$
The actual turn thus obeys the strict angle test with integer
$k$. Given $q_*\in(0,1)$ take $k\to+\infty$ so slowly that
$k=o(N\mu^2)$ and $\mu^2 k\to0$. Use $m$ nearest to
$$
            \frac{P(k-q_*)-B_0}{\pi\mu^2(r_Y^2-r_Z^2)} .
$$
Both additional lap numbers tend to infinity and are $o(N)$,
so the full range $t\le(1-\delta)T$ works. Now (4) yields
$k-B/P\to q_*$ with $B\to+\infty$. These are strict candidates
with the same integer, even for a cap chosen after specifying
the coil sizes. With bounded hit time the two large depths
are precisely at $Y,Z$. The other two readings have bounded
depth.

A threshold in coil size could remove $W$ alone or $W,X$
together by (1). A rule acting on all four equal lap
counts together need never make this split. Our local test does
not exclude that rule.

## 6. A failure on extending the exits

Suppose we try to continue the other three bare exit lines
out to radius $2.3$ in their own module units. Choose a point
of the $W$ coil on the positive real axis of its unshifted
center frame. At zero translation take a preserved return
turn, for example $t=4\pi$. At small $\eta$ the transverse hit
on height zero persists. Write $u$ for its real coordinate
in common offset units, so $u$ is close to one. Take
$$
 p_X=Ae^{-id},\qquad p_Z=Ae^{id},\qquad
 A=u/(\cos d-\sin d),\qquad p_Y=A(\cos d+\sin d).
$$
These points complete it exactly. Here $1.6<A<1.8$ and
$2.1<p_Y<2.2$, so all three points lie on the extended
straight pieces. Thus even a **single** active coil suffices
to spoil this continuation. Any use of the example on an
actual tip must address the surrounding pieces, including the
possibility of further slots there. A local four-piece lock
does not settle that issue.

## 7. When the opposite-exit argument works

Here is a positive result with room in the angular parameters.
Use the four corners of a center square with common scale much
smaller than its side, and relative radii in
$[.99999,1.00001]$. Allow each center a further displacement
of size at most $.00001$ in the common units and allow arbitrary
frame angles and either handedness. The original modules can
be rounded as in A301, keeping all changes within relative
radii $.99$ and $1.01$ and keeping the stated interior laps.
Use small enough angular charts at the roundings that on the
whole runner from negative to positive exit its argument stays
in the interval from $-1$ to $2\pi N_X+1$ relative to its
frame, negated if reflected. Each of these rounding requirements
can be met for each fixed turn count by taking smaller charts.

Label the runner $X$ and the missing corner $W$, **adjacent**
to $X$. The other two play the roles of $Y,Z$. If
$$
                     \min(N_Y,N_Z)\ge N_X+4,                 \tag{5}
$$
then the four original slots already contain a square.
Reflection of the whole setup and relabeling allow either
neighbor as missing corner. In particular a square-free
near-equal arrangement cannot have a uniquely shortest coil
with three others exceeding its count by at least four, or
two adjacent low counts separated by that margin from the
other two. Equations (1)–(3) show why a one-lap argument
without checking the lifts would be insufficient.

**Follow the runner.** Work in common units about the ideal
centers. Along the $X$ module go from its negative to positive
straight point at distance $1.04$ from its actual center.
Its offset from that center is $x e^{i\phi}$ with
$.9899\le x\le1.04$, where $\phi$ has the indicated continuous
lift. Put the two other offsets relative to their actual centers
at arguments $\phi+u,\phi+v$ respectively. Solve
$$
                 X-(1-i)Y-iZ=0                               \tag{6}
$$
in ideal-center offsets. At unit radii and $x=1$ the angle
pairs $(u,v)=(0,0),(\pi/2,\pi)$ solve (6). At these pairs
the completed offsets at $W$ are $e^{i\phi}$ and $-i e^{i\phi}$
respectively.

For each branch use the angle box of radius $.11$ in maximum
norm. The required helper parameters on the $V$ strands are
the angles minus the frame angles, negated if reflected, plus
whole multiples of $2\pi$. The range needed has length at
most $2\pi N_X+2.22$. The available interval
$[2\pi,2\pi(N_i-1)]$ has length at least $2\pi N_X+4\pi$
for each helper by (5). Thus one choice of the added multiple
for each helper works on the **entire** lifted path and its
whole box. No discontinuous changes of lap are needed.

For clarity, rotate (6) by $-\phi$ and call the residual $F$.
At the ideal solutions the two derivative matrices in $(u,v)$
are
$$
                D_1=\begin{pmatrix}-1&1\\-1&0\end{pmatrix},
 \qquad         D_2=\begin{pmatrix}1&-1\\-1&0\end{pmatrix}.
$$
They have inverse norm two in the maximum norm. On the chosen
box the derivative error from its central ideal value is
at most $(1+\sqrt2)(.11+.00002)$, using the small radial
derivatives on the intact turns. At the center the error in
$F$ from $(x-1,0)$ is below $.0001$, including center shifts.
The inverse of either derivative sends $(x-1,0)$ to a vector
of norm $|x-1|$. Thus $I-D_i^{-1}F$ has Lipschitz constant
below $.54$ and moves the box center by less than $.041$.
It contracts the box into itself. Each solution varies
continuously all the way from one exit to the other.

**Use both ends.** In ideal-center offsets the remaining point
satisfies
$$
              W=(1-i)X+iY,\qquad
              |W|^2=|X|^2+|Z|^2-|Y|^2 .
$$
Thus the path in the actual $W$ frame lies inside radius
$1.06$ throughout, with both ends outside radius $1.03$.
For instance in the squared identity the $X$ length differs
from $x$ by at most $.00001$, and the $Y,Z$ lengths from one
by less than $.00003$. Subtracting the last center shift costs
at most $.00001$ more. The original $W$ module cuts the disk
of radius $1.06$ in a simple arc between antipodal points of
the exit line. Outside radius $1.02$ only its straight exits
remain.

The ideal endpoint directions on each branch are opposite.
The two branches differ by $\pi/2$, so one gives absolute
normal projection at least $1/\sqrt2$ onto the normal to
the exit line. Use **that same branch** at both ends. By the
formula for $W$ the actual endpoint errors from the ideal unit
vectors are below $\sqrt2(.04+.00001)+.11+.00004<.17$.
Hence the endpoints belong to opposite halves of the outer
annulus. They lie on opposite sides of the simple arc in the
disk by the crosscut theorem. The path must hit the original
$W$ module, proving the claim.

This argument uses the sign in the squared identity for adjacent
$X,W$. For opposite slots a larger runner radius instead moves
the completion inward. It also uses the angular reserve in (5).
In the equal-count case the other two points may run into a
terminal turn before the runner can make it through the coil.

[Exact finite checks](../test_matchedcaps.py) cover the radial
spread estimates, both choices at each cut and the determinant
and direction signs. They do not sample the small radial gaps.
