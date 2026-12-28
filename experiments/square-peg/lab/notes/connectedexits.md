# A328 · Follow two connected exits against two deep coils

Status: Proof draft

## 1. The obstruction

Use the four-slot conclusion of [A325 §1](balancedcaps.md).
The centers are within $o(m)$ of the corresponding corners
of a square, $m$ the smallest slot scale. The four counts go
to infinity. Use the **largest** slot scale as length unit,
pass to limits of the four relative radii $r_j>0$, and write
$$
               r_j=|q_j|,\qquad q_j=M+i^j v,
                    \qquad j=0,1,2,3 .
$$
In particular $\max r_j=1$. Use counterclockwise labels. At
each corner take the limiting tangent line of the uncoiled
model, with either unit direction $T_j$. Define on each edge
$$
 \begin{aligned}
 \theta_j&=\arccos\cos\big(\arg(q_{j+1}/q_j)-\pi/4\big),\\
 \delta_j&=\arccos\big|\cos\big(\arg(T_{j+1}/T_j)-\pi/4\big)\big|.
 \end{aligned}                                                \tag{1}
$$
Thus $\theta_j\in[0,\pi]$ and $\delta_j\in[0,\pi/2]$.
Both offset patterns of A325 §6 give the same $\theta_j$.
Using lines in the second formula lets us choose **either**
exit of each of the two adjacent slots, independently of
the ordering of their mouths.

Here are two sufficient conditions for an **old square**.

* On some edge both limiting radii are at least $10^{-24}$
  and $\cos\delta_j-\cos\theta_j>10^{-20}$.
* On some edge one radius is below $10^{-24}$, the other is
  at least $1/2$, and $\cos\delta_j>.05$.

The cutoffs leave explicit room for the nonzero L72 mouth
heights. The second test uses no angular condition on $q$.
In particular these tests do not require a lower bound on
$||M|-|v||$ or even its nonvanishing. We do not need the
height estimate (3) of A325.

For the first opposite spirals **one of the tests always
applies**, for every pattern of limiting radii (§6). Thus
under A325's band comparability and shrinking rounding
hypotheses there are turn-calm tails on those arms at any
density. The slot radii need follow no specified profile.

## 2. Use actual continuations

Call the edge $W,X$, cycling the labels if needed. We may
exchange its ends by conjugating the plane and reversing
the cyclic order. This leaves (1) unchanged for the edge.
Subtract a reference square approximating the centers and
use the units of §1. Thus the centers in these coordinates
are $o(1)$ and the square equations on the offsets are exact.
An offset solution gives a positive physical square since
the reference side tends to infinity in these units.

On any fixed bounded parameter window in these units about
each center the uncoiled model converges in $C^1$ to a line.
Indeed the slot scale is little-oh of the original center
parameter, and the four original parameters are comparable.
The convergence follows by restricting the $C^1$ convergence
on positive bands to these smaller windows. Every slot
meeting such a window has bounded scale in the chosen units,
by band comparability and $\mu_i=o(s_i)$. Hence we may
extend to the end of any such slot and still have a bounded
window. The four neighborhoods remain separate.

Choose a side on each of $X,W$ and follow its straight exit
outward, continuing on the **actual decorated arm**, including
any later slots. The side may lead toward the tip in model
arclength. There is room to continue any fixed finite distance
in the chosen units. The projection along the selected side
has model speed $1-o(1)$. Beyond the central slot end, every
point projects at least $(1.1-o(1))r_j$ ahead of the center.
Indeed a later active point at a slot of scale $u$ can lose
$1.01u$ from its center projection, but that center is at
least $(1.1-o(1))u$ beyond the preceding slot end.

In particular beyond a starting point strictly on the straight
exit inside radius $1.05r_j$ the modulus stays above $r_j$
by a fixed amount if the start has this margin. The position
lies in a fixed open half-plane through the origin. Very near
the mouth, levels of the modulus strictly between the start
and $1.05r_j$ occur only on that same straight exit. These
facts hold for all sufficiently late members of the sequence,
with the starting radii fixed first. The rounding diameters
tend to zero in the chosen units. Even the larger unrounded
mouth radius is only $1+f(2)$ in its own units, where
$f(2)=\exp(-100e^2)<10^{-300}$.

## 3. A crossing in two real parameters

For actual positions $x,w$ on the two continuations, the
required other two positions are
$$
      y=(1+i)x-iw,\qquad z=ix+(1-i)w .
$$
Use $h_X=|x|^2-r_X^2$, and analogously $h_W,h_Y,h_Z$,
always with the **limiting** radii. The exact identities are
$$
 \begin{aligned}
 h_Y-h_Z&=h_X-h_W,\\
 h_Y&=2r_X^2+r_W^2-r_Y^2+3h\\
     &\quad-2\sqrt{2(r_X^2+h)(r_W^2+h)}
              \cos(\arg(w/x)+\pi/4)
             \qquad (h_X=h_W=h).
 \end{aligned}                                                 \tag{2}
$$
The constant in the second line equals
$2\sqrt2 r_Xr_W\cos\theta$ by substituting the offset
square. At $h=100$ the expression is strictly positive for
every direction, by $300-1>2\sqrt2\cdot101$.

Use the $W$ path from an initial $h_W=b\in(0,1)$ to its
first hit of $100$. The $X$ path starts below **every**
$h_W$ of this path and ends above $100$. Take it to its first
hit of $101$. Both paths stay strictly outside their respective
limiting circles by fixed amounts, and both lie in the
half-planes of §2. Suppose at the initial $W$ point, whenever
$h_X=h_W$, we have $h_Y<0$ with fixed slack.

Then the degree of $(h_Y,h_Z)$ on the interior of the parameter
rectangle at zero is $1$ or $-1$. In the equivalent
pair $(h_X-h_W,h_Y)$ the first component has strict opposite
signs on the two $X$ ends. On the two $W$ ends we only need
the second component to have the prescribed strict signs
where the first vanishes. Homotope the second component to
a linear function of the $W$ parameter with those end signs,
then the first to a linear function of the $X$ parameter.
Neither homotopy incurs a boundary zero. This argument allows
arbitrary backtracking between the ends. The boundary margin
is uniform when the end inequalities hold also for subsequential
limits of boundary positions, as they will below.

## 4. Return to the old strands

Two ideal circle targets do not suffice. We must choose
**continuous real angles** on the helper coils $Y,Z$ in a
neighborhood of all possible zeros, with bounded ranges.

At any zero of (2) we have
$$
                   x=(1-i)y+iz,\qquad
       |x|>r_X\ge|\sqrt2r_Y-r_Z|.
$$
The weak inequality comes from the same equation for $q$.
Consequently neither $(1-i)y/x$ nor $iz/x$ lies on the
nonpositive real ray. A negative summand in their sum $1$
would force equality in the reverse triangle inequality.
Since $x$ lies in a half-plane, we can lift its argument in
a fixed interval of length $\pi$. The principal arguments
of the two ratios now give real lifts for $y,z$ with bounded
ranges. This works even when the two offset patterns at the
central radii coincide.

All positions here are bounded and the lower bound on
$|x|-r_X$ is fixed. By compactness these formulas work on
$\max(|h_Y|,|h_Z|)\le 2\varepsilon$ for some fixed small
$\varepsilon>0$. Use a continuous cutoff equal to one up
to $\varepsilon$ and zero from $2\varepsilon$ on to extend
the real-valued lifts to the rectangle, setting them to
zero outside. Convert to actual helper frames, allowing
reflection, and add whole turns to center the ranges in
the middle of the intact $U$ strands. These are continuous
choices with times tending uniformly to infinity.

More explicitly, for a helper centered at $e_Y=o(1)$ take
the lift of $y-e_Y$ on this neighborhood, adding the small
principal argument of $(y-e_Y)/y$ to the preceding formula.
Do the same at $Z$. Use the corrected lifts before cutting
off and converting frames. Replace $h_Y$ by
$$
            |y-e_Y|^2-r_{Y,\mathrm{actual}}^2(1+f(t_Y))^2
$$
and likewise at $Z$, where the actual radii are in the common
units. These continuous perturbations tend uniformly to zero.
The degree persists, and every new zero is within the region
of true angle lifts. It therefore lies on the original four
arcs. This transfer uses neither jumps across the spiral mouths
nor continuous inverse functions for the radii along the two
running arms.

## 5. Find the negative end

Choose the two sides so the cosine involving $w/x$ in (2)
tends to $+\cos\delta$ at straight positions. There are two
cases.

**Both radii at least $10^{-24}$.** Use $b=10^{-100}$ and
start $X$ at $h_X=b/4$. Both starts exist on the straight
exits by §2. No later excursion of $W$ can bring its excess
down to $b/4$. At the initial $W$ point any $h_X=b$ still
puts $X$ on its straight exit. At this pair the limiting
$h_Y$ is at most
$$
       2\sqrt2 r_Xr_W(\cos\theta-\cos\delta)+3b<0 .
$$
Here we used $\cos\delta\ge0$ and the first margin in §1.

**One very small radius.** Call that site $W$, so
$r_X\ge1/2$. We want an old straight point of $W$ at distance
between $10^{-8}$ and $10^{-5}$ from its center and no later
return inside radius $10^{-9}$. Start at model distance
$5\cdot10^{-8}$ along the selected side. If this is outside all
slots we are done. Otherwise let $u$ be the scale of the
slot there. If $u\le10^{-6}$, move to its far endpoint, at
model distance at most $5\cdot10^{-8}+4u$. If $u>10^{-6}$, stay
at the proposed point. Measured along the model the center
of this slot is at least $1.1u$ from the original center,
so the point is at least $1.05u$ from the center and still
on the near straight exit. Every active
point there projects at least $(.09-o(1))u$ ahead of the
original center. Subsequent slots obey the projection bound
of §2. This proves the requested margins, even in the presence
of much larger neighboring coils.

Now $10^{-17}< b=h_W<10^{-9}$ and every subsequent $h_W$
is above $10^{-19}$ for late slots. Start $X$ at
$h_X=10^{-22}$. At the initial $W$ point the test $h_X=b$
still uses a straight exit on $X$. In (2) at this pair
$$
 h_Y\le 2\sqrt2\,10^{-24}+3b
          -2\sqrt2\cdot\tfrac12\sqrt b\cdot .049<0
$$
with uniform slack. This proves the second test. It would
not have been legitimate to start both paths arbitrarily
close to their limiting circles, since the unrounded mouth
heights in slot units are fixed.

## 6. Add the four angles

For any square tuple with nonzero entries,
$$
                         \sum_j\theta_j=\pi .                  \tag{3}
$$
Indeed replace $q_j$ by $i^j\bar q_j$ if necessary to have
$|M|>|v|$, treating equality afterwards by continuity.
The centered angle differences
$\arg(q_{j+1}/q_j)-\pi/4$ have representatives strictly
between $-\pi$ and zero, since
$$
       \Im(e^{-i\pi/4}\bar q_j q_{j+1})
                         = (|v|^2-|M|^2)/\sqrt2 .
$$
Decrease $v$ to zero with $M$ fixed. The sum of the
representatives is constant modulo $2\pi$, hence constant
by continuity, and ends at $-\pi$. This proves (3).

In particular, for tangent lines represented by a nonzero
square motion with every vertex moving, the corresponding
acute angles $\delta_j$ sum to at most $\pi$. Folding
**one** of its angles above $\pi/2$ to an acute angle
gives a strict loss. If all radii are at least $10^{-24}$
and the loss exceeds $10^{-8}$, then for some edge
$\theta_j-\delta_j>2.5\cdot10^{-9}$. This gives the first
test since for $0\le d\le t\le\pi$,
$$
 \cos d-\cos t\ \ge\ 1-\cos(t-d)\ \ge\ 2(t-d)^2/\pi^2 .
$$

On the first opposite spirals, label the square $1,B,C,D$
as in [A316](criticalspiral.md). Its entries represent
the four tangent lines after a common rotation, since the
infinitesimal motion multiplies them all by $1+i\omega$.
All four absolute cosines in (1) exceed $.07$ and the
**signed** one for $B,C$ is below $-.07$. See the
[interval bounds](../test_connectedexits.py). Thus folding
the angle on that edge alone loses more than $.14$ radians.
This handles the first size range. If instead some radius
is below $10^{-24}$, the two adjacent squared radii sum
to at least one by the opposite-pair identity and the
normalization. One of those neighbors has radius at least
$1/2$, giving the second test. In every case we get an
old square. By A325 this proves the claim in §1.

The method also applies to other models with the indicated
angular margins. When no folding occurs and the two angle
lists agree, (3) by itself gives no negative end. To handle those
cases [A330](nomatchedgroups.md) also starts the two running
corners on the old spiral strands and uses the simultaneous
bend argument of [A329](alignedexits.md).
