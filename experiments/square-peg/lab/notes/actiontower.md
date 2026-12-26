# A connected rectangle graph with prescribed action down to zero

Status: Proof draft

## 1. What the graph alone permits

Fix any area $A>0$ and any $0<a\le A/2$. There is one bounded
Jordan curve of area $A$ and planar trace measure zero with the
following properties. Put
$$
 \beta_0=2\arctan(1/4),\qquad
 (\cos\beta_0,\sin\beta_0)=(15/17,8/17).
$$
For some $r_0>0$ and **all** $0<r\le r_0$, it carries genuine
rectangles of squared half-diagonal $J=r$ and clockwise angle
$\beta_0$ with
$$
 B=f(W)+f(Y)-f(X)-f(Z)=-a,\qquad
 C(r)=-B-r\beta_0=a-r\beta_0>0.                                  \tag{1}
$$
Here $f$ is the primitive of $(x\,dy-y\,dx)/2$ along the traversal
from its initial point to the indicated vertices. Each such
prefix is piecewise smooth. The designated rectangles all shrink
to the same point of the curve. They give a single connected
graph in $(r,\beta,B,C)$ with $-C'=\beta_0$ on its whole open
interval. On every compact positive subinterval, the same
vertices and the same phases occur **exactly** on all sufficiently
late members of one sequence of area-preserving polygonal
approximations.

Taking $A=\pi$ gives the normalization of L236. The real identity
for $B$ itself works for any $a>0$, whether or not $a\le A/2$.
The construction has squares, including ones arbitrarily near
the accumulation point. It exhibits the limitations of retaining
a connected parameter graph and the scalar identities in L236
and L237, even with the exact derivative and limiting phase of [L238](splitangle.md). We do not identify this function with the particular
sheaf selector of L234. The designated vertices change families
at joins of the scale intervals.

## 2. A polygonal piece and its exact contacts

Join the following points in increasing index order. The entries
in the table are **five times** the coordinates.

| Index | $5x$ | $5y$ |
|---:|---:|---:|
| 0 | −35 | 0 |
| 1 | −24 | −6 |
| 2 | −16 | −4 |
| 3 | 16 | −4 |
| 4 | 24 | −6 |
| 5 | 24 | 6 |
| 6 | 16 | 4 |
| 7 | −16 | 4 |
| 8 | −24 | 6 |
| 9 | −25 | 10 |
| 10 | 25 | 10 |
| 11 | 35 | 0 |

Write $P_i$ for the actual points and $e_i=[P_i,P_{i+1}]$.
The arc is simple. Up through $P_4$ it is strictly increasing
in $x$ with negative height except at the start. The side $e_4$
is vertical at $x=24/5$. The next three segments are strictly
decreasing in $x$ at positive heights. The segment $e_8$
continues to the left, $e_9$ lies above all earlier segments
except at its start, and $e_{10}$ lies to the right of all the
first nine segments. Only the two ends meet the lines $x=\pm7$.

For $1\le s\le101/100$ take
$$
 X=(-4s,-s),\quad Z=(4s,s),\quad W=(-4s,s),\quad Y=(4s,-s).
$$
These points lie on $e_1,e_5,e_7,e_3$ respectively, strictly
between the scale factors $4/5$ and $6/5$ on those radial
segments. The midpoint is zero. Rotating $X-Z$ clockwise by
$\beta_0$ gives $W-Y$, and $J=17s^2$. The radial segments
contribute zero to the primitive. Each of the traversals
$X\to Y$ and $Z\to W$ contributes $64/25$ from its horizontal
segment, so
$$
                         B_0=128/25.                            \tag{2}
$$
The full integral from $P_0$ to $P_{11}$ is $-93/25$ by the
determinant sum.

## 3. Changing one contact's primitive without moving it

Center a disk of radius $1/2$ at $c=(-4,-1)$. The squared
distances from $c$ to $e_0,\ldots,e_{10}$ in order are
$$
 17/25,\quad 0,\quad 17/25,\quad 1297/25,\quad 1936/25,
 \quad 1377/25,\quad 97/25,\quad 64/17,\quad 137/25,\quad 9,\quad 90 .
$$
For a segment $[p,p+v]$ these use the nearest parameter
$(c-p)\cdot v/|v|^2$ clipped to $[0,1]$. The disk meets just
$e_1$, along a diameter, with both ends of $e_1$ outside.
Throughout the designated interval,
$$
                    |X-c|^2=17(s-1)^2\le17/10000<1/100 .       \tag{3}
$$

Put $L_0=1/100$, $U=16/100$, and use the $C^1$ function
$$
 q(v)=\begin{cases}(v-L_0)^2(U-v)^2 & L_0\le v\le U,\\
                    0 & \text{otherwise.}
        \end{cases}
$$
For any real $k$, apply the twist
$$
           z\longmapsto c+(z-c)\exp\big(i k q(|z-c|^2)\big).
$$
Its inverse uses $-k$. It preserves area by the polar-coordinate
formula and is the identity on the inner disk in (3) and outside
radius $2/5$. Thus the arc remains simple and all the designated
vertices stay fixed. It stays in the strip $-3/2\le y\le2$.
The disk misses both vertical end lines.

To track the sign, subtract $c$ in the primitive. This adds only
an exact differential whose endpoint terms cancel when comparing
the original and twisted arcs with the same endpoints. The
traversal enters the disk from $P_1$ and **decreases** the squared
radius $v$ until reaching $c$. In centered coordinates the change
at any $X$ in (3) is therefore
$$
 \frac{k}{2}\int_U^{L_0} v q'(v)\,dv=kD,\qquad
 D=\frac12\int_{L_0}^U q(v)\,dv=\frac{(U-L_0)^5}{60}
   =\frac{81}{64000000}>0.                                     \tag{4}
$$
On the way out it contributes $-kD$. The full integral of the
arc is unchanged, as are the primitive values at $Y,Z,W$.
Since $f(X)$ enters $B$ with a minus sign, the new value is
$B_0-kD$.

## 4. One bounded curve and every small scale

Set $\lambda=100/101$ and $d_n=d\lambda^n$ for $n\ge0$.
Use the $n$th piece scaled by $d_n$, with its twist parameter
$$
                    k_n=\frac{B_0+a/d_n^2}{D}.                   \tag{5}
$$
Translate it so its start is at $(14\sum_{j<n}d_j,0)$.
The pieces occupy successive vertical strips with disjoint
interiors, meeting only at their common endpoints. The terminal
point of the infinite concatenation is $(Ld,0)$, where
$L=14/(1-\lambda)=1414$. Diameters of the remaining tails tend
to zero, so this gives a continuous simple arc, for example
using successive time lengths $2^{-n-1}$.

Close it by the two vertical sides and the upper horizontal
side of height $Hd$ with $H>2$, traversing the right side
upwards. This is a counterclockwise Jordan curve. Its trace is
null by countable piecewise smoothness away from the terminal
point. The area is
$$
 A=d^2(LH-S),\qquad
 S=\frac{93/25}{1-\lambda^2}=\frac{316231}{1675}.               \tag{6}
$$
Indeed truncate just before piece $N$ and continue horizontally
to the terminal point. Each completed piece contributes
$-93d_n^2/25$ to the signed integral, including after its twist.
Horizontal translations do not change the full integral of a
piece because its endpoint heights agree. The remaining closure
contributes $LHd^2$. Passing to the limit is valid by convergence
of the traversals and the null trace, or directly because only
a shrinking terminal strip is altered. This area computation
does not require the primitive to converge at the terminal
point. For any prescribed $A>0$, take $d>0$ sufficiently small
and set $H=(A/d^2+S)/L>2$.

Translation leaves the alternating primitive unchanged since
$W+Y=X+Z$ for the vertex labels. Scaling multiplies it by
$d_n^2$. Thus (5) gives $B=d_n^2(B_0-k_n D)=-a$. The intervals
$$
            [17d_n^2,\ 17d_n^2(101/100)^2]
$$
cover $(0,17d^2(101/100)^2]$ with consecutive endpoints
matching. Choose $d$ still smaller initially if necessary to
make $r_0=17d^2(101/100)^2<a/\beta_0$. This proves (1).
The designated rectangles converge to the terminal point as
$r\downarrow0$. The repeated changes $d_n^2k_n D\to a$
prevent convergence of the primitive there.

## 5. Exact polygonal realization on compact scale windows

At stage $N$ keep pieces $0,\dots,N-1$. Replace the rest by the
two sides of a triangular bump joining the remaining endpoints,
with horizontal base $Ld_N$ and central height $2Sd_N/L$.
Its signed contribution is $-Sd_N^2$, exactly that of the
remaining pieces in (6). Since $2S/L<2$, this stays below the
upper closure. It is simple and lies wholly in the tail strip.

Each retained twist can also be made polygonal without changing
its contribution at the selected contacts. On both rays of the
twisted diameter use the same finite radial partition of
$[1/10,2/5]$ with chords between successive sampled points. Keep
the inner diameter and the outer straight parts. For bounded
$k$ and fine enough mesh the distance to $c$ increases strictly
along every outward chord. Indeed for successive radii $t<t'$
the sufficient condition is $t'\cos(\Delta\theta)>t$, and
$|\Delta\theta|\le M(t'-t)$ on the fixed bounded range of
$k$. This gives disjoint interiors for the different radial
bands. The two corresponding chords on opposite rays are
negatives about $c$, with a unique point of each radius on
each, so they cannot intersect.

The signed correction on the incoming polygonal ray is
continuous in $k$ and converges to $kD$ for each fixed $k$ by
the ordinary line integral. At $k_n-\epsilon$ and
$k_n+\epsilon$ the two corrections therefore straddle $k_nD$
for fine enough partitions. The intermediate value theorem
gives a twist parameter between them with correction exactly
$k_nD$. The opposite ray contributes its negative by central
reflection and reverse traversal. This preserves both $B$ and
the full area. There are finitely many retained pieces at each
stage, so the perturbations and meshes can be chosen to give
uniform convergence of the traversals. On each compact positive
scale window all designated vertices and phases persist for
all sufficiently large $N$. No rationality of the approximating
vertices is asserted.

## 6. Two checks for actual squares

An explicit unaffected control is the square
$(\pm4/5,\pm4/5)$ on $e_2$ and $e_6$. Its squared
half-diagonal is $32/25$ before scaling. Every square contained
in the same piece has $J\le49/8<17$ by the strip height $7/2$.
This last bound concerns one piece only.

The twist itself also forces a square **inside** the disk of
radius $1/2$ in every piece. Here is a direct check using the
[L33 transport argument](radial.md). The outgoing half of the twisted
diameter is a radial arm about $c$, with lift in turns
$f(v)=f_0+k_n q(v)/(2\pi)$ for $0<v\le1/4$. Use squared
radius intervals
$$
 I=[.04,.06],\qquad J'=[.12,.14],\qquad
 2J'-I=[.18,.24].
$$
The last interval has constant lift $f_0$. Each of the two
input lifts varies between its endpoints by more than four
turns, since
$$
 k_n\min\{|q(.06)-q(.04)|,|q(.14)-q(.12)|\}
 \ge\frac{2465792}{50625}>32>8\pi .
$$
The width inequality $.02^2<.04\cdot.18$ holds.

For completeness rotate the common outer direction to zero.
For independent $x\in I$, $u,v\in J'$ put $y=u+v-x$,
$Y=\sqrt y$, $X=\sqrt x\exp(i\arcsin((u-v)/(2\sqrt{xy})))$,
and $Z,W=(X+Y\pm i(Y-X))/2$. Their squared radii are
$x,y,u,v$ in order $X,Y,Z,W$. Since $|X|<Y$, the points
$Z,W$ lie in the open disks centered at $(1\pm i)Y/2$ of
radius $Y/\sqrt2$. Thus $X,Z,W$ have continuous arguments
in turns in $(-1,1)$. In each variable subtract the model
point's argument from the relative lift $f-f_0$ and then
subtract a fixed integer chosen strictly between the two
endpoint lift values with a margin of one turn on both sides.
The three residuals have opposite signs on the respective
opposite faces. Poincaré–Miranda gives a common zero. This puts
the square on that outgoing arm with distinct diagonal ends
since $x<y$. In particular the twisting mechanism here cannot
supply a square-free example.

More generally, varying the radial twist profile inside radius
$2/5$ cannot remove all squares on the outgoing segments while
maintaining (1) at $s=1$ in arbitrarily small pieces. Indeed
suppose such a segment from $c$ to $P_2$ is square-free. Its
terminal squared radius is $R=17/25$. Write the rotation in
turns as $g(v)$ with $g=0$ for $v\ge U$. Then $U<R/4$ and
the radial estimate of [L230](laggedradial.md), after normalization to terminal
squared radius one, gives
$$
       |g(v)|\le M(1+\log(R/v))^{5/2},\qquad 0<v\le R,
$$
with the same $M$ for every such arm, since all their outer
lifts agree. For a smooth radial twist constant near zero the
incoming correction at $X=c$ is
$\pi\int_0^R g(v)\,dv$ by (4) with $2\pi g$ in place of $kq$.
The bound is integrable and uniform. After multiplication by
$d_n^2$ this correction tends to zero, contradicting (1).
Here the use of L230 concerns this generalization only. The
specific polynomial twist was checked directly inside the
smaller disk above.

## Exact checks

Run `python3 -B actiontower.py --a 1 --d 1/100 --n 3` and
`python3 -B -m unittest -v test_actiontower` from the [lab directory](../README.md).
The checker uses rational segment intersections, projections,
determinants and polynomial integrals. It verifies the geometry,
endpoint and angle bounds, signs and the exact scaled phase for
a rational input $a,d$ and index $n$. The limiting and
intermediate-value arguments above are mathematical arguments.
