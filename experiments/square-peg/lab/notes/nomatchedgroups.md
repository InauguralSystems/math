# A330 · Two running corners force alignment of all four exits

Status: Proof draft

## 1. Statement and proof strategy

There are turn-calm tails under the hypotheses of
[A325 §1](balancedcaps.md). In particular we keep square
exclusion on the model **and** its connected decoration.
Assume otherwise. Take the resulting four matched slots,
with limiting radii $r_j$ in units of the largest scale and
offset square $q$ as in [A328 §1](connectedexits.md).
Use $\theta_j,\delta_j$ of that note. We show that the
positive exits line up with one of the two offset squares.
This will contradict [A329](alignedexits.md).

The proof uses three comparisons. The first lets the starting
height go to zero to bound the four angles. The second starts
on the straight exits and uses the model tangent lines to
restrict the possible reversals. The third uses a *fixed*
positive height. This last comparison distinguishes radii
that the zero-height test cannot distinguish. Only the final
sign argument uses the bare slots as complete straight arcs.

The two running corners in A328 started on straight pieces.
We may also start them on **either original strand** at
prescribed heights, then follow them all the way out.
This is useful even for the same hand at all four sites.
At equal radial clocks the two angular readings differ
by exactly two. We can test both choices at both corners
without having to jump across a gap.

This addresses a difficulty with replacing each coil by an
upper or lower semicircle. The actual $U$ half-turn starting
at the negative exit ends at positive radius $1+f(2\pi)$,
while the positive ray begins at $1+f(2)$. The $V$ half-turn
from the positive exit reaches the negative axis at radius
$1+f(\pi+2)$, while the negative ray starts at $1+f(\pi)$.
The gaps are fixed in module units. An exact selection of
either semicircle with both straight continuations is not
provided by these pieces. We keep the continuous old paths,
letting their angular ranges be as long as needed. The
reported 300 random trials motivate this test and play no
part in the proof.

## 2. The two-strand test on an edge

Take a common subsequence with fixed handednesses
$\sigma_j\in\{1,-1\}$ and converging positive exit directions
$e^{i\alpha_j}$. Here $\alpha_j$ denotes the limit and the
positive ray attaches to $V$ as in [A326](exitclash.md).
For each cyclic edge $j,j+1$ put
$$
                 \psi_j=\alpha_{j+1}-\alpha_j-\pi/4 .
$$
For any sufficiently small fixed $h>0$ define
$$
 c_i(h)=\log\left(\frac1{100}
       \log\frac{r_i^2(1+\sqrt{1+h/r_i^2})}{h}\right).
$$
This is the radial clock for which
$r_i^2(2f(c_i)+f(c_i)^2)=h$. On $U,V$ respectively the
corresponding physical directions have limiting arguments
$\alpha_i+\sigma_i(c_i(h)-k_i)$ with $k_i=0,2$.
Take $h$ small enough that all $c_i(h)>4$ and
$h<.01\min r_i^2$.

**Claim.** For every choice of $k_j,k_{j+1}$ in $\{0,2\}$,
writing $a=r_j,\ b=r_{j+1}$, we have
$$
 \begin{split}
  \cos\big(\psi_j+\sigma_{j+1}(c_{j+1}(h)-k_{j+1})
                       -\sigma_j(c_j(h)-k_j)\big)
   &\le \frac{2\sqrt2 ab\cos\theta_j+3h}
               {2\sqrt{2(a^2+h)(b^2+h)}}.                    \tag{1}
 \end{split}
$$

To prove this, call $j,j+1$ the sites $W,X$ of A328. Start
$W$ on its chosen strand at the time for $h$, and $X$ on
its chosen strand at the time for $h/4$. These are fixed
times independent of the sequence index. Follow each strand
toward its own straight exit and then along the actual
decoration as in A328 §2. Stop at the upper levels there.
In the limiting frames the squared excess is strictly
increasing on each initial spiral portion in this direction.
It remains strictly above $h$ through the corresponding
mouth and straight continuation, and at any later slot
by the projection bound. In particular, on the initial
$W$ side of the parameter rectangle, equality of the two
excesses forces the $X$ point to converge to its prescribed
point for $h$. The assertion follows from uniform convergence
on these fixed initial arcs, the shrinking rounding hypothesis
and the margin on later pieces. No monotonicity of the
perturbed excess is being assumed.

A strict reverse of (1) gives exactly the negative lower-end
test in A328 (2), with fixed slack for this choice of $h$.
The top and side tests are unchanged. In the transfer to the
two helper strands we now use the lift along the $X$ path
instead of the single half-plane angle. It is uniformly
bounded for fixed $h$. The initial spiral makes only a fixed
finite number of turns, the rounding lies in a small angular
chart, and beyond the mouth the half-plane estimate applies.
All moduli of $X$ are still bounded above $r_X$ by a fixed
amount. Thus A328 §§3–4 give an old square, proving (1).
This proof takes the limit of the sequence **before** varying
$h$. It never assumes a rate of convergence relative to $f$.

## 3. Common hand and comparable limiting radii

For opposite hands the phase in (1) is continuous and tends
to plus or minus infinity as $h\downarrow0$. Taking its
cosine equal to one along a sequence gives $\theta_j=0$.
For equal hands the clock difference tends to zero, so
$$
       \cos\theta_j\ge\max_{k=0,\pm2}\cos(\psi_j+k).           \tag{2}
$$
The three points $0,\pm2$ on the angle circle leave largest
gap $2\pi-4$. Therefore in either case
$\theta_j\le\pi-2$.

Write $q_j=M+i^j v$. No $\theta_j$ can be zero. Indeed the
imaginary-part identity of A328 §6 would give $|M|=|v|$,
making every angle either zero or $\pi$, impossible by
$\sum\theta_j=\pi$ and the upper bound. Thus the hand is
common and the offset coefficients have unequal magnitudes.

We record a useful coefficient estimate. Interchange the two
patterns if needed and normalize by common multiplication
to $q_j=1+i^j w$, $\rho=|w|<1$. The representative of
$\arg(q_{j+1}/q_j)$ is $\pi/4-\theta_j$. If all angles
are at most $H$ with $\pi/4\le H\le\pi-2$, then
$$
                        \rho\le \tan(H-\pi/4).                \tag{3}
$$
In fact at the edge minimizing
$\Re(i^j w)-\Im(i^j w)$ the real and imaginary parts of
$\bar q_j q_{j+1}$ are $1-L,\rho^2-L$, with
$L=|\Re w|+|\Im w|\ge\rho$. Its argument is nonpositive
and greater than $-\pi/2$, so $1-L>0$ and
$L-\rho^2\le(1-L)\tan(H-\pi/4)$. Rearrangement gives
(3) since $1-\rho>0$. This is the estimate of A329 §7.
With $H=\pi-2$ it gives $\rho<.38$, hence in our original
units **every** $r_j$ exceeds $.4$.

## 4. Which positive rays can be reversed?

A positive limiting square has zero local degree if isolated
and cannot be a regular zero even without isolation, by
[A312 §1](limitdegree.md) and the inverse function theorem.
Thus its square residual has a nonzero kernel. By A325 §1
fixing any corner kills this kernel, so it is one-dimensional
and its nonzero motion is a square tuple $P$ with every entry
nonzero on the respective tangent line. Indeed a kernel vector
has velocities along those lines whose tuple lies in $S$,
the kernel of the residual projection. Taking the velocity component at any one point gives
an injective map from the kernel to a single real parameter,
so the kernel has dimension at most one. Write $\eta_j$ for
the angles defined like $\theta_j$ but using $P$. By A328 §6,
$$
    \sum\theta_j=\sum\eta_j=\pi,\qquad
    \delta_j=\min(\eta_j,\pi-\eta_j).
$$

The **straight** test of A328 now gives a close comparison.
Since $r_j>.4$, in A328 §5 we can use the same starting
excess $10^{-100}$ with the smaller cosine margin $10^{-60}$.
Indeed $2\sqrt2\cdot .4^2\cdot10^{-60}>3\cdot10^{-100}$.
Thus $\cos\delta_j-\cos\theta_j\le10^{-60}$ on every edge.
The cosine estimate in A328 §6 gives
$\theta_j-\delta_j\le 3\cdot10^{-30}$. Since
$\sum\delta_j\le\sum\theta_j$, each difference is also
at least $-9\cdot10^{-30}$. No $\eta_j$ can exceed
$\pi/2$, since that would cost $\pi-2\delta_j>.8$ in
the sum, using $\delta_j\le\pi-2+10^{-28}$. We have proved
$$
           \eta_j=\delta_j,\qquad
           |\theta_j-\delta_j|<10^{-28}.                      \tag{4}
$$

Call an edge reversed if $\cos\psi_j<0$. The positive
exit directions are the directions of $P_j$ with some
individual sign changes. The angles $\eta_j$ are strictly
acute, so exactly the edges with a change of sign are
reversed. There are an even number of them.

On an unreversed edge the distance of $\psi_j$ from zero
on the circle is $\delta_j$, and on a reversed one it is
$\pi-\delta_j$. Equation (2) puts $\theta_j$ below or
equal to the distance to the nearest of $0,\pm2$.
Consequently
$$
 \begin{array}{ll}
  \theta_j\le\min(\delta_j,2-\delta_j)\le1
                  &\text{on an unreversed edge},\\
  \theta_j\le|\pi-2-\delta_j|,
  \qquad \theta_j\le(\pi-2)/2+10^{-27}
                  &\text{on a reversed edge}.
 \end{array}                                                   \tag{5}
$$
For the last bound, $\delta_j>\pi-2$ would contradict
(4) and the preceding inequality. Four reversals are
impossible by summing. With two reversals the upper bounds
add to $\pi$ up to $2\cdot10^{-27}$, so on **both**
unreversed edges we must have
$$
                    1-10^{-26}<\theta_j\le1 .                \tag{6}
$$

## 5. A test before the limit of the clocks

The equality suggested by (6) cannot persist at a fixed
small positive height. Take $h=\exp(-10000)$ in (1).
Every clock exceeds 4. For $a,b>.4$ the right side is at
most $\cos\theta_j+30h$, by direct estimation. Put
$\Delta=\sigma(c_{j+1}(h)-c_j(h))$, using the common hand.
We have $|\Delta|<.001$, since the two inner logarithms
in §2 are in $[9998,10001]$.

On each edge of (6), $\psi_j$ is within $10^{-25}$ of
$1$ or $-1$ modulo $2\pi$. Let $s$ be the corresponding
sign. Of the angles $\psi_j+\Delta$ and
$\psi_j+\Delta-2s$, the nearer to zero has distance
$1-|s(\psi_j+\Delta)-1|$ using the nearby real representative.
Both are tested in (1), since either order of the two
strand choices is available even for reflected frames. By (6) and $\sin t>.8$ for
$.99\le t\le1.01$, this implies $|\Delta|<10^{-23}$.
Hence on both unreversed edges
$$
                            |a-b|<10^{-17}.                   \tag{7}
$$
Indeed the inner logarithms differ by at most
$10001|\Delta|$ by the mean value theorem. As a function of
radius $a$ the inner logarithm is
$\log((a^2+a\sqrt{a^2+h})/h)$, with derivative at least
$1/a\ge1$.

If these edges are adjacent, three radii agree to within
$2\cdot10^{-17}$ and the opposite-pair identity makes the
fourth agree within $10^{-15}$. Then (2) of A328 at the
offset tuple gives $\cos\theta_j$ within $.001$ of
$1/\sqrt2$, contradicting (6). If the edges are opposite,
use instead the exact identity
$$
      r_jr_{j+1}\sin\theta_j
                    =\big||M|^2-|v|^2\big|/\sqrt2 .
$$
Multiplying on opposite pairs gives
$\sin\theta_0\sin\theta_2=\sin\theta_1\sin\theta_3$.
One product is greater than $.8^2$ and the other less than
$.6^2$ by (5)–(6), also impossible. There are no reversals.

## 6. From directions to a contradiction

All edges now satisfy $\theta_j\le\delta_j$ by (5), and
the two sums are $\pi$. Thus $\theta_j=\delta_j=\eta_j$
on **every** edge, exactly in the limit. For a square
tuple the four differences of argument after subtraction
of $\pi/4$ have a common sign on the principal branch by
the imaginary-part identity in A328. Exchanging the two
offset patterns reverses this sign. Choose the pattern
having the sign of the corresponding differences for $P$.
Their directions now agree up to common rotation. Since
there are no reversals, the positive exit directions also
agree with this pattern up to common rotation.

By (3) with $H=1$, the ratio of the smaller coefficient
magnitude to the larger is at most $\tan(1-\pi/4)<.23$.
Thus [A329](alignedexits.md) applies. Following both bends
inward from the bare square-free segments forces opposite
signs, which the old synchronized turns cannot maintain.
This final contradiction excludes the four-slot sequence.

The [finite checks](../test_exitangles.py) cover the bend
identities and several angular margins. The sign, degree and
limit arguments are on paper.

The conclusion is for the full **L354** class. In particular
both arms may carry arbitrarily dense coils. It does not
remove the comparability, vanishing rounding, tangent or
through-tip hypotheses from A325 §1.
