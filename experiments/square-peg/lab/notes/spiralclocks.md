# A327 · A uniform exit clash at the first opposite-spiral rate

Status: Proof draft

## 1. The comparison and the slot axes

Use the first opposite-spiral family of [A316](criticalspiral.md),
with corners $Z_j=1,B,C,D$ in counterclockwise order, largest
radius one. Suppose four slots match as in [A325 §1](balancedcaps.md).
In particular their centers approach these corners after rescaling
and their limiting relative radii $\rho_j$ are the moduli of
an oriented square of offsets. Use the following meaning of
a 25 percent spread in size divided by distance,
$$
     \max_j\frac{\rho_j}{|Z_j|}
       \ \le\ \frac54 \min_j\frac{\rho_j}{|Z_j|}.                \tag{1}
$$
A bound on the limsup of the ratio of the maximum to the minimum
in the approximating groups suffices. This allows a different
common scale for every group.

In these coordinates the outward tangent at each site has
direction $(1+i\omega)Z_j$ by [A311 (1)](slidingcuts.md).
Thus the physical frame angle $\alpha_j$ of its positive exit
is $\arg Z_j$ plus one common angle, with independent additions
of $\pi$ allowed if the slots are turned end for end. For
either offset solution $q$, the angular coordinate of a
rotated offset in the slot before reflection is
$$
                   \theta+\arg q_j-\alpha_j .
$$
Reflection in the slot axis negates this whole reading. For
equal handedness the gap at $B,C$ is the circular distance
of the difference from zero, independent of $\theta$.
We prove a gap **greater than $2.21$** in at least one
offset solution. Opposite handedness uses the separate
opposite-motion argument in [A326](exitclash.md).

## 2. A polygon of possible radii

Normalize the squared radii to
$$
       (a,b,c,d)=(1-c,b,c,1-b)
$$
using equality of the two diagonal sums. Put $q_j=M+i^j v$,
$j=0,1,2,3$, and set $T=|M|^2+|v|^2=1/2$,
$\Delta=|M|^2-|v|^2$. Then
$$
  4\bar M v=(a-c)+i(d-b),\qquad
  \frac{\Delta^2}{T^2}=1-(1-2b)^2-(1-2c)^2 .                 \tag{2}
$$
The following bounds hold throughout (1),
$$
 \begin{gathered}
 .2964<b<.5085,\quad .0544<c<.1241,\qquad
 \Delta^2/T^2>.06549,\\
          |\tau|<.75,\qquad \tau=\frac{b+c-1/2}{\sqrt{2bc}} .
 \end{gathered}                                                 \tag{3}
$$
Here is a finite rational proof. Use the A316 bounds on
$1000|Z_j|$ with endpoints
$$
   L=(1000,658,300,810),\qquad H=(1000,659,301,811).
$$
Writing $x=(a,b,c,d)$, impose the twelve half-planes
$$
                   16 L_j^2 x_i\le25 H_i^2 x_j,\qquad i\ne j .
$$
They follow by squaring (1). They force all entries positive
since at least one entry is positive and each is bounded by
a positive multiple of every other one. Their intersection
is therefore bounded. The [exact checker](../test_spiralclocks.py)
intersects every pair of boundary lines and keeps feasible
intersections. There are eight distinct vertices. It checks
the first line of (3) and $(b+c-1/2)^2<2bc(.75)^2$ at all
eight. These checks extend to the polygon by concavity of
the right side of (2) and convexity of
$|b+c-1/2|-.75\sqrt{2bc}$ on the positive quadrant.

Consequently all four radii lie in $(.23,1)$ and
$|\Delta|>.127$. In particular
$$
 \left(\frac{\min(|M|,|v|)}{\max(|M|,|v|)}\right)^2
       =\frac{1-|\Delta|/T}{1+|\Delta|/T}<.77^2 .
$$
The two rotating solutions of A325 §6 therefore remain distinct
and its height bound (3) applies.

## 3. The two gaps

By direct multiplication,
$$
             \bar q_B q_C
        =\frac{(1+i)(b+c-1/2)+(1-i)\Delta}{2}.
$$
The real part after division by $\sqrt{bc}$ and rotation by
$-\pi/4$ is $\tau$. Swapping the magnitudes of $M,v$ reverses
the sign of the imaginary part. Thus, putting $h=\arccos\tau$,
the two arguments of $q_C/q_B$ are $\pi/4\pm h$. By (3)
we have $.72<h<\pi-.72$, since $\cos(.72)>.75$ by Taylor's
inequality.

Take $\arg C$ between $\pi$ and $3\pi/2$ and $\arg B$ in
the first quadrant. The intervals of A316 give
$$
        1.6478538<\delta=\arg C-\arg B-\pi/4<1.647857 .
$$
For outward frames the two signed differences before reflection
are $\pm h-\delta$ modulo $2\pi$. The negative choice has
circular distance $\min(h+\delta,2\pi-h-\delta)>2.21$.
If just one of the two axes is reversed, use the positive
choice instead. The new distance is $\pi-|h-\delta|>2.21$.
A common reflection or reversal leaves distances unchanged.
These bounds allow a gap of exactly $\pi$ and are uniform
as the normalized data vary. For actual groups converging to
these data there is still a gap above $2.2$ eventually.

This excludes the matched sequence by A326, with its separate
argument if the two handednesses differ. In particular under
A325 §1 at this rate, imposing (1) only on the putative
matched groups suffices for turn-calm tails. This use still
requires the band comparability and shrinking roundings there.
No density condition enters the argument.

## 4. The proportional case

Take outward frames without reflection at $B,C$ and sizes
proportional to $|Z_j|$. The two offset patterns, up to
normalization and rotation, are $Z_j$ and $i^j\bar Z_j$.
The first gives zero gap. In the second, $C$ leads $B$
by $g=2\pi-2\delta$, where
$$
          2.987471<g<2.987478 .
$$
Put $C$ on its negative straight exit. By A326 §4 the hit has
$B$ on $V$ with angle $t$ arbitrarily close, up to the
angular error bounded there, to $2\delta-\pi$. In particular
at sufficiently late stages
$$
             .154115<t<.154122,\qquad
        4.20\cdot10^{-375}<f(t+2)<4.25\cdot10^{-375}.
$$
The helper points at $A,D$ are on deep old turns.

Write $u$ for the radial excess at $C$ in its **own** slot
units. Equality of squared excesses at $B,C$ up to $o(1)$
in A326 yields
$$
       2u+u^2=\frac{|B|^2}{|C|^2}\big(2f(t+2)+f(t+2)^2\big)+o(1).
$$
The ratio lies between $4.8014$ and $4.8015$. Since the
height bounds are fixed positive numbers, the vanishing
errors can be taken below any fixed fraction of them. Hence
$2.01\cdot10^{-374}<u<2.05\cdot10^{-374}$ eventually. This
recovers the reported high-precision example by inequalities.
The checker computes $e^{t+2}$ by inverting a small exponential
and taking its eighth power. For $f$ it evaluates the reduced
exponential with exponent divided by $4096$ using A316 and
raises both rational endpoints to that power exactly.

## 5. Failure of the angular test outside (1)

Use the outward axes, all with the same handedness. The
offset tuple $q_j=3+i^j(2+2i)$ has balanced squared radii
$(29,5,5,29)$ and unequal amplitudes. It violates (1), since
$B,C$ have equal slot radii but their distances have ratio
above two. In consecutive order $AB,BC,CD,DA$ the signed
differences before reflection are within $.0001$ of
$$
 \begin{array}{c|rrrr}
 q_j              &-.3630&1.6356&-1.0026&-.2701\\
 i^j\bar q_j      &-.2454&1.3518&-.8850&-.2214 .
 \end{array}
$$
Indeed the four original arguments are $\arctan(2/5)$,
$\arctan 2$, $-\arctan 2$, $-\arctan(2/5)$. Subtract the
corresponding changes of the center arguments on each edge.
Both patterns avoid a gap above two. This tests only the
angular criterion. It gives no square-free group or tip.
