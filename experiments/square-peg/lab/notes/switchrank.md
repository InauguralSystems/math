# Two independent classes at an upward switch

Status: Proof draft

## 1. Claim

Use the hypotheses and notation of [L280](sideswitch.md). At **every**
high-to-low switch from its §5 fix the offset $s$, the switch
coefficient $K$, and $d=D(s,K)$. Use the original curve and the
kernel of the law at that point. Write
$$
 Q(t)=H^1\operatorname{Hom}
     (F,T_{-t}K_{H_{s,K}}R_\pi F),\qquad
 L_b(t)=\operatorname{im}(Q(t)\to Q(b))\quad(t>b).
$$
Take the kernel by uniform smooth approximation as in
[L234](selector.md). For all $b<d$ sufficiently close to $d$,
$$
       \dim\left(L_b(d)\bigg/\bigcup_{t>d}L_b(t)\right)\ge2.      \tag{1}
$$
These are images after lowering by a **positive** amount. A class
visible only at an isolated level would not count. Equivalently
at least two independent classes appear at exactly $d$ and persist
below it, modulo all classes coming from above $d$.

In particular square exclusion requires this multiplicity somewhere
on **each** sufficiently small positive offset line, even for a
curve without regular arcs. The survival test itself in L280 has a
one-dimensional target. The extra class in (1) need not be detected
by that target.

## 2. The two families of stalks

Work on the coefficient line at the fixed offset. Put $q$ equal to
half the square of $s/(1-K)$. Take $\gamma>0$ small enough to have
the following properties on a neighborhood of the switch.

* The split of [L280 §4](sideswitch.md) into the low and high groups
  works on a fixed box about $(K,d)$ for every sufficiently late
  smooth movie. The coefficient covector ratios in the low group
  are at most $q-4\gamma$, those in the high group at least
  $q+4\gamma$. Both are bounded in absolute value by some $M$.
* For sufficiently small $h>0$,
  $$
   D(s,K-h)\ge d+(q+4\gamma)h,\qquad
   D(s,K+h)\ge d-(q-4\gamma)h .                                 \tag{2}
  $$

Indeed the missing square supplies the gap for the first assertion,
and the two open sides of the switch give (2) by L280 §5.
Only a single split is needed here. Denote the two closed ratio
intervals used in the split by $I_-,I_+$ in increasing order.
Write $x\preceq_i y$ for the order in which $t+vk$ does not
decrease for any $v\in I_i$, and $x\preceq y$ if both orders hold.

For approximation $n$ write $V_n(x)$ for the degree-zero stalk of
the smooth movie at $x=(k,t)$. These are the right germs of the
degree-one modules by [L238 (7)](splitangle.md). In particular
at each fixed $k$ a level strictly below $D_n(s,k)$ in this box
has a witness in the stalk, meaning a class with nonzero continuation
to the half turn. A level strictly above it cannot have one. On a
vertical line these tests are compatible with lowering throughout
the box by L280 (4) and the isomorphisms of the positive reference
levels. We make the box small enough to lie in $0<t<\pi$.

Fix a lower point $o=(K,b)$ strictly below $(K,d)$ in the box.
At any $x\succeq o$ write $A_n(x)$ for the image in $V_n(o)$.
By [L238 (9)](splitangle.md),
$$
                     A_n(x)=A^-_n(x)\cap A^+_n(x).                \tag{3}
$$
Here $A^i_n(x)$ is the image in the split family with just factor
$i$ moved from $o$ to $x$. It decreases for $\preceq_i$.
All maps on the diagonal compose along ordered chains, and agree
with ordinary vertical maps on vertical lines. These are exactly the
[ordered rectangle identities](rectglue.md). We need no compatibility
of the witness test with nonvertical maps.

## 3. A rank difference on the approximants

Choose $0<e<(d-b)/4$ small. Take $h>0$ so small compared with $e$
that for the three points
$$
 l=(K-h,d+(q+2\gamma)h),\quad
 r=(K+h,d-(q-2\gamma)h),\quad m=(K,d)
$$
we have
$$
        o\preceq (K,d-e)\preceq l,r,m\preceq (K,d+e).
$$
Increase $M$ to exceed a Lipschitz constant of $D(s,\cdot)$.
We can also increase the levels of $l,r$ by $(2M+2q+2)h$
while keeping them below $(K,d+e)$ in the order. On their vertical
lines take a common lower level slightly below $b$, still in the
box, so both lower points precede $o$. Fix this $h$ and take $n$
large so the errors in $D_n$ are less than $\gamma h/4$.

Write $A^0=A_n(K,d-e)$, $A^1=A_n(K,d+e)$. Each of $A_n(l),A_n(r)$
contains $A^1$ and lies in $A^0$. Each has **nonzero** image modulo
$A^1$. In fact take a witness at $l$ or $r$ by (2). If its image
in $V_n(o)$ came from $(K,d+e)$, map that preimage first to the
increased level over the same coefficient as the witness. By
composition along chains both classes agree after lowering vertically
to the chosen level below $o$. Thus the increased level would also
admit a witness. It exceeds the threshold by the choice of $M$,
a contradiction.

Suppose $\dim(A^0/A^1)\le1$. Both images must then be all of
$A^0$. But with $z=(K,d+\gamma h)$ we have
$$
                    z\preceq_- l,\qquad z\preceq_+ r .
$$
These inequalities follow directly from the gap in §2. Consequently
$A^-_n(z)$ contains $A_n(l)$ and $A^+_n(z)$ contains $A_n(r)$.
By (3), $A_n(z)$ contains all of $A^0$. In particular the image of
a witness at $(K,d-e)$ lifts from $z$ on the **same vertical line**.
This is impossible because $d+\gamma h>D_n(s,K)$. We conclude
$$
             \dim A_n(K,d-e)-\dim A_n(K,d+e)\ge2                \tag{4}
$$
for every sufficiently late approximation at fixed $e$. Finiteness
is the positive-gap rank bound of L238 §5.

## 4. Passage to an exact level on the curve

Choose $b$ in §2 so that the ranks of $Q(t)\to Q(b')$ are constant
for $b'$ in a fixed neighborhood of $b$ and every $t$ near $d$.
Indeed take a small closed interval of possible targets strictly
below a fixed source $t_*<d$. The images from $Q(t_*)$ have finite
rank by [L235 §1](attain.md) and can only lose dimension as the
target descends. On some open subinterval the maps between these
images are isomorphisms. This also works on their subimages from
any $t\ge t_*$.

Let $R(t,b')$ denote these ranks. For fixed small $e$ and large $n$,
interleaving on the central vertical gives
$$
 \dim A_n(K,d-e)\le R(d-2e,b+e),\qquad
 \dim A_n(K,d+e)\ge R(d+2e,b-e).
$$
In detail one may interleave the smooth right germs with $Q$ at
costs less than $e/4$ in each direction. Use convergence of the two
inputs as in L280 §4 and the comparison of the smooth module with
its right germs by any positive padding. For the latter, send a level
to the germ just below by lowering, and a germ to any strictly lower
level. The compositions are lowerings. For the first inequality the
smooth map factors through the displayed rough map, and for the
second the rough map factors through the smooth one, by inserting
the opposite legs and lowering the unused margins.

By (4) and the choice of $b$,
$$
                    R(d-2e,b)-R(d+2e,b)\ge2 .
$$
The images in either one-sided limit stabilize by finite rank.
From above this gives the union in (1). From below it gives $L_b(d)$
by the compatible lifting argument of L235 §2. Explicitly, for a
fixed element in the intersection of the images, take the affine
spaces of preimages along a sequence of levels increasing to $d$.
Their images at every earlier level stabilize and are nonempty by
finite rank across a gap. Choose compatible preimages and use the
surjection of L235 (5) at $d$. This proves (1) at the chosen $b$.
Raising $b$ toward $d$ preserves the lower bound since lowering
induces a surjection of the displayed quotients.

A uniform bound of one for this particular multiplicity would
settle the conjecture. Finite rank across a fixed gap gives no
such bound. In particular the distance one can lower while retaining
both classes could tend to zero with the offset.
