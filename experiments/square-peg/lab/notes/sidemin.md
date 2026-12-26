# A square or two independent classes dying at a minimum

Status: Proof draft

## 1. A test at one length

For a null-trace Jordan curve of diameter $D$ and area $A$, use
one chart from [L298](chordtime.md). Set
$$
 B(s)=b(W_s),\qquad F(s)=B(s)+s^2/2\quad(0\le s\le D).
$$
Take **any** global minimizer $r$ of $F$. It lies strictly
between $0$ and $D$, and $0<F(r)<A$. Define
$$
 \begin{split}
 d&=B(r),\qquad Q^k(c)=H^k R\operatorname{Hom}(W_r,T_c W_r),\\
 K_b(c)&=\ker\big(Q^0(b)\to Q^0(c)\big),\qquad b\le c .
 \end{split}
$$
All maps increase the translation amount. If there is **no square
of side $r$**, then
$$
        \boxed{\displaystyle
          \dim\left(K_b(d)\bigg/\bigcup_{b\le c<d}K_b(c)\right)
                        \ \ge\ 2}                                \tag{1}
$$
for every $b<d$ sufficiently close to $d$. Thus rank one for
this particular death suffices for a square. The class of the
structural map at $b$ is always nonzero in this quotient. A
second class must persist up to the **same** death to allow
the corner.

There are also two signed readings
$$
                         P_L<-r<P_R .                            \tag{2}
$$
They are realized as limits on the chosen smooth models with
displacements of length tending to $r$, real time differences
tending to $-d$, and $P=z_{\rm out}-z_{\rm in}$ as in
[L301 (3)](sideslope.md). Each nonzero reading gives a genuine
rectangle on the curve with sides $r,|P|$. In particular $r$
must be **strictly less** than $D/\sqrt2$ in the absence of
a square of that side. We allow $P_R=0$, or $P_R>r$.
The two readings need not give two distinct unmarked rectangles.

In fact in the absence of a square at $r$, the minimum there
is strict locally and stays a strict local minimum at exactly
the same length for all sufficiently small perturbations of
the coefficient $1/2$ of $s^2$. If there is no square at any
minimizer the set of global minimizers is finite.

## 2. Locating both readings

By [L304](sidelimit.md), $F'(0+)<0$. At the other endpoint,
[L300 (2)](sideintegral.md) and the diagonal bound give
$$
       0\le B(s)\le\int_s^D\sqrt{D^2-v^2}\,dv=O((D-s)^{3/2}).
$$
So $F(s)<F(D)$ just to the left of $D$. Positivity in the
interior follows from L298.

Suppose there is no square at $r$. As in L301 §§5–6 compactness
gives an open neighborhood of $r$ and a uniform gap about $-r$
in the normalized parameter covectors of the smooth families.
All time levels are allowed here. In particular we can take
a split with one group in $[-M,-r-4\gamma]$ and the other in
$[-r+4\gamma,M]$ for some $\gamma>0$, increasing $M$ if necessary.
The finite selection argument shows that locally on each side
only one group is needed for the derivative of $B$ at all its
differentiability points there. By absolute continuity and
minimality, the left group must be the lower slopes, the right
group the higher. Thus for small $h>0$,
$$
 \begin{split}
 B(r-h)&\ge d+(r+4\gamma)h,\\
 B(r+h)&\ge d+(-r+4\gamma)h.                                   \tag{3}
 \end{split}
$$
These bounds prove strict local minimality and its stability
under varying the coefficient. If every minimizer is isolated
then compactness gives finiteness.

On either side take differentiability points approaching $r$
and extract a limiting slope. Use L301 (7) along these points.
Its gap proof works also at derivative zero whenever $B>0$,
as the only use of a nonzero derivative before the final vertex
limit is to ensure $B>0$. A diagonal choice gives (2), even
along the whole sequence of sufficiently late smooth models.
The genuine left reading and the diagonal bound give
$r^2+P_L^2\le D^2$, proving the strict inequality for $r$.


## 3. Rank loss on the smooth approximations

Use the split of L301 §5 with the gap just chosen, at
$(r,-d)$. Write $D_j(x)$ for the degree $-1$ stalk at
$x=(s,t)$ as there. Recall that $t$ is **minus** the translation
amount in $Q^k$. Use a fixed high point $o=(r,-b)$ with
$0<d-b$ small enough for the split and $b>0$. Write
$$
      L_j(x)=\operatorname{im}(D_j(x)^*\to D_j(o)^*)
                           \qquad (x\preceq o).
$$
When only factor $i$ is changed to $x$ call the corresponding
image $L_j^i(x)$. Thus $L_j=L_j^1\cap L_j^2$ by L301 (6).
Each separate image increases in its respective order. The
following argument is the dual of [L281 §3](switchrank.md).

Fix $0<e<(d-b)/4$ and take $h>0$ much smaller than $e$.
Suppress the index $j$ on points and put
$$
 \begin{gathered}
 a_-=(r,-d-e),\quad a_+=(r,-d+e),\quad z=(r,-d-\gamma h),\\
 l=(r-h,-d-(r+2\gamma)h),\qquad
 u=(r+h,-d+(r-2\gamma)h).
 \end{gathered}
$$
Then $a_-\preceq l,u,z\preceq a_+\preceq o$. Also
$$
                  u\preceq_1 z,\qquad l\preceq_2 z              \tag{4}
$$
by testing $t+vs$ for $v$ in the corresponding slope ranges.

For large $j$ the structural classes at $l,u$ are nonzero by
(3), uniform convergence of lifetimes and (4) of L301. The
structural classes at $z,a_-$ vanish. We spell out how to test
this from $o$ without assuming that horizontal comparisons
identify structural classes. Over the first coordinate of each
of $l,u$ take a point at time $-b+\delta$ above $o$ in both
orders, with $\delta>0$ small and fixed before choosing $h$.
Bring its structural class down to $o$. Its image at the test
point on that vertical line is the nonzero structural class by
composition along chains. Its image at $a_-$ is zero. Indeed
between the test point and $a_-$ insert a point on the test
vertical at time $-d-e/2$. This is ordered above $a_-$ for
small $h$, and the vertical structural class there vanishes by
continuity and uniform convergence. Thus each of $L_j(l),L_j(u)$
strictly contains $L_j(a_-)$, by taking a functional detecting
the nonzero image.

If $L_j(a_+)/L_j(a_-)$ had dimension at most one, both images
would have to be $L_j(a_+)$. By (4) and the intersection
identity this would imply $L_j(z)=L_j(a_+)$. But on the central
vertical the structural class from $o$ dies before reaching $z$
and survives to $a_+$. This contradiction proves
$$
                 \dim L_j(a_+)-\dim L_j(a_-)\ge2                \tag{5}
$$
for all sufficiently large $j$ at each fixed $b,e$. These
dimensions are finite by L301 §4. The argument only needs $h$
small enough after $b,e$ have been chosen.


## 4. Death at the exact level

Write $R(b,c)$ for the rank of $Q^0(b)\to Q^0(c)$ at $b<c$.
Every positive-gap map in every degree for the limit has finite
rank by L301 §4, using its comparison to a fixed smooth model
also for $W_r$. Furthermore, for $c_i\downarrow c$ strictly,
$$
                         Q^k(c)=\lim_i Q^k(c_i).                 \tag{6}
$$
Indeed the ordinary adjunction of L298 §6 uses sections with
supports $[-c,\infty)$, including for the limiting object. This
identification of functors does not require compact support since
the internal Hom is the right adjoint of proper-support convolution.
Now use [L235 §2](attain.md), the increasing union of the open
left rays, and finite rank across gaps to remove the derived
inverse limit term. In particular the structural class vanishes
at $d$ since it vanishes above $d$.

In a small open interval of possible $b$ strictly below $d$,
choose $b$ so the ranks $R(b',c)$ are constant as $b'$ varies
near $b$, simultaneously for all $c$ near $d$. To see this take
an intermediate fixed target $c_*$ strictly above the interval
and below $d$. The images in $Q^0(c_*)$ form a nested family
with bounded dimension on a smaller closed interval, hence are
constant on some open subinterval. This works for every later
target as well.

As in L281 §4 compare the right germs of the smooth level groups
to the actual level groups on the curve, now with arrows increasing
the translation amount. The former are colimits from strictly
smaller amounts by L301 (4), hence can be compared to the levels
at any positive cost by the structure maps. The two Hom slots
converge by the L298 interleavings. Take total comparisons with
cost less than $e/2$ each way. Factoring the respective rank
maps through the shorter interior gaps gives
$$
 \dim L_j(a_+)\le R(b+e,d-2e),\qquad
 \dim L_j(a_-)\ge R(b-e,d+2e).
$$
Indeed dimensions of the dual images equal the original ranks,
and the unused margins are supplied by structure maps.
Use (5) and the fixed-source choice to obtain, for all small $e$,
$$
                     R(b,d-2e)-R(b,d+2e)\ge2 .
$$
The difference is the dimension gained by the nested kernels
from $d-2e$ to $d+2e$. Modulo the kernel to one intermediate
target strictly between $b$ and these levels the spaces are
finite-dimensional. Hence they stabilize from either side.
From below this gives the union in (1), and from above it gives
$K_b(d)$ by (6). Finally increasing the source $b$ toward $d$
induces an injection on these quotients, since dying at any
earlier level after the increase would already be earlier death
at the original source. This proves (1).

The argument does not bound the death multiplicity from above.
In particular the single structural map detecting the lifetime
need not span the entire space in (1).
