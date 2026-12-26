# Reaching the invariant length with the four clocks

Status: Proof draft

## 1. The short and long sides in one family

Let $D$ be the diameter of a Jordan curve and let $w$ be the intrinsic
chord length of [L287 §2](chordmedian.md). For this proof $w$ is
defined purely topologically. It is the length with a connected
component of its ordered chords preserved under reversal. We use
neither the translation Hamiltonian nor the quantitative bound of
L287 §3.

Suppose there is **no square with all four corners good** in the sense
of [L175](fourgood.md). At each vertex this asks that the three
directions to the other vertices, lifted through the closed Jordan
domain punctured at that vertex, have angular range less than $\pi$.
In particular the hypothesis holds under square exclusion.

There is a single connected family $\mathcal F$ of genuine inscribed
rectangles with these properties.

1. The vertices are kept as **four clocks** in positive cyclic order,
   with all four corners good. Use the same designated edges for
   the longer side $x$ and the shorter side $y$ throughout.
2. There is an element with $(x,y)=(X,w)$ where $X>w$. At the other
   extreme there are elements with $(x,y)\to(0,0)$.
3. Every $0<l\le w$ occurs in this family as a shorter side and
   also as a longer side. These give geometrically distinct rectangles
   at that length.
4. For every real $k<X/w$ the family realizes
   $$
                 x-ky=s\quad\text{for all }0<s\le X-kw .         \tag{1}
   $$
   In particular **every** sufficiently small positive side
   difference occurs. One family works for all the offsets and
   coefficients. On compact subintervals of positive offsets for
   fixed $k$ the required rectangles can be confined to a compact
   connected subfamily.

An immediate square criterion is
$$
                     w\ge D/\sqrt2
      \quad\Longrightarrow\quad
       \text{an inscribed square with all four corners good}.    \tag{2}
$$
Indeed otherwise the rectangle of part 2 has diagonal
$\sqrt{X^2+w^2}>\sqrt2\,w$. The square in (2) has positive cyclic
order by [L174 §6](sidefan.md). For polygons the comparison in
(2) is an exact rational test by [L287 §4](chordmedian.md).
Since $w$ is at least twice the inradius, inradius at least
$D/(2\sqrt2)$ also suffices.

## 2. Following the all-good count

Use a positive traversal $\gamma$ of period one. For $0<g<1$ and
$t>0$ put
$$
  V=\gamma(p),\quad R=\gamma(p+g),\quad
  W=-i(1+t)(R-V),\quad S=V+W,\quad Q=R+W.
$$
At a zero of $(\delta(S),\delta(Q))$ for signed boundary distance
$\delta$ positive inside, use the four good tests. Then the cyclic
order is $V,S,Q,R$ by L174 §6, and
$$
                      x=|W|,\qquad y=|R-V| .
$$
The degree in $(p,t)$ at **every** fixed $g$ on this selection is
odd. This is the gap count recalled in [L178 §1](contactlift.md).
For precision its source is the four-corner count of L175, since
the count keeping only the two base tests in L174 need not be odd.

Here is the transfer of parity. On any closed gap band the base length
has a positive minimum, so $t$ has a common upper cutoff by the
diameter. The selected zero set is isolated and compact. The four
tests are locally constant on genuine inscribed rectangles, and a
selected limit at $t=0$ would give the excluded square. Thus the
gap degree is constant by continuation. Near $g=0$ all four
vertices of a selected rectangle lie in the shrinking forward arc
from $V$ to $R$ by the cyclic order above. Take
$0<B<\min_p|\gamma(p+1/2)-\gamma(p)|^2$. In the three-variable
degree on $\epsilon\le g\le1/2$, append the equation
$$
                        (1+t)y^2-B=0.
$$
On the first two selected zeros this output is negative at the
lower end for sufficiently small $\epsilon$, and positive at the
upper end. Thus its degree modulo two is the fixed-gap parity by
homotopy to an increasing affine function of $g$ with one interior
zero. Alternatively eliminate $t$ by this equation as in L174 §4.
Uniform collapse excludes selected hits of area $B$ over the entire
interval $0<g\le\epsilon$. Gaps at least $1/2$ are outside the
definition of $Y_B$. The resulting count is therefore the full
$Y_B$ of L175, odd by its orbit formula (2)
under the stated exclusion.

On each compact band $1/j\le g\le1-1/j$, $j\ge3$, some component
of the selected zeros meets both end faces. Otherwise separate the
two end fibers by a clopen partition of the compact zeros. The
degree on the piece containing the first fiber is constant along the
band by excision and homotopy invariance, yet odd at one end and
zero at the other.

Use nested continua as in L174 §5. A continuum spanning a larger band
contains one spanning the smaller band. Otherwise a clopen separation
in its restriction to the smaller band would disconnect the original
continuum by adjoining the portions strictly below and above that
band. For each finite collection of successive bands start at the
largest and cut down. Take a diagonal subsequence of Hausdorff limits
on the fixed compact bands. The limits are nested continua spanning
their bands. Their union is connected, and we retain the property
that any two of its points lie in a common compact connected subset.
Passing to the four clocks preserves these claims since the inverse
traversal is continuous.

## 3. Using the invariant level

The designated ordered base $(V,R)$ belongs to the open cylinder of
L287. Its gap $g$ runs from arbitrarily close to zero to arbitrarily
close to one on the family of §2. The invariant component at level
$w$ separates the two ends by the cylinder argument of
[L282 §5](chordcylinder.md). In particular one of the compact spanning
continua already meets that component in its base projection. Indeed
take a band with both faces beyond the full compact component on
their respective sides. This gives $(X,w)$ with $X>w$. As $g\to0$
the cyclic order gives simultaneous collapse of all four points,
hence $x,y\to0$.

Apply the intermediate value property to $x$, $y$ and $x-ky$ on
this connected family. For the compact version of (1) choose one
element sufficiently close to collapse and take a compact continuum
containing it and the element giving $(X,w)$. This proves the claims.
In particular for any $0<\eta<X/w-1$ and fixed $0<s<X-(1+\eta)w$
the image under $(x-s)/y$ contains the entire interval
$(-\infty,1+\eta]$. This removes the regularity and exceptional
distances of [L278](sidefanout.md) for this conclusion. The same
family gives all positive areas up to $Xw$, by applying the argument
to $xy$.

## 4. The remaining zero

At a common length $l$ the two occurrences use **different marked
edges**. With the labels of §2 fixed, $x-y$ stays strictly positive
on the whole family. Thus the argument gives a connected family
realizing an interval down to arbitrarily small positive differences,
with zero admitted only as a limit. A limit with $y$ bounded below
at that end would be a square. The degree proof supplies no such
bound as the gap tends to zero.
