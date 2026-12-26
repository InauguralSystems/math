# Four curves with balanced areas around an arbitrary Jordan curve

Status: Proof draft

## 1. No graph patch

Assume that a Jordan curve $\Gamma$ has no square of positive side.
Its trace is null. Normalize the enclosed area to $\pi$. Fix a
compactly supported area-preserving homeomorphism $\phi$ of the plane
taking the unit circle to $\Gamma$. Such a map exists by the
Schönflies and Oxtoby–Ulam argument of [Asano and Ike, p. 28](https://arxiv.org/pdf/2412.21057v5),
abbreviated AI. Write
$$
       z(t,u)=\sqrt{1+2u}\,e^{it},\qquad
       D_f=\{\phi(z(t,f(t))):t\in\mathbb R/2\pi\mathbb Z\}.
$$
For a continuous profile $f$ with $\|f\|_\infty<1/4$ this is a
Jordan curve enclosing area $\pi+\int_0^{2\pi} f(t)\,dt$,
since the area form is $du\wedge dt$. In particular $D_0=\Gamma$.

**Claim.** There exists $\epsilon>0$ depending on the chart such
that for **any four** continuous profiles of sup norm below
$\epsilon$ satisfying
$$
                  \int(f_X+f_Z)=\int(f_W+f_Y)                  \tag{1}
$$
there exist $X\in D_{f_X}, Z\in D_{f_Z}, W\in D_{f_W}, Y\in D_{f_Y}$
with
$$
           (W,Y)=R_{\pi/2}(X,Z),\qquad
           R_{\pi/2}(X,Z)=(m+iv,m-iv),\quad
           m=(X+Z)/2,\quad v=(X-Z)/2 .                          \tag{2}
$$
If the four profiles never take a common value at a common angle,
this is a **positive square**. Otherwise a constant tuple is allowed.
No bounds on oscillation counts or slopes are needed. In particular
one can fix $X,Z$ on the original curve and put $W$ on any small
strictly inner profile and $Y$ on any small strictly outer profile
whose area gains and losses cancel. The two profiles need not be
pointwise negatives of one another.

The hypothesis of square exclusion on $\Gamma$ is essential to the
argument. It forces all candidate intersections in the proof into
a neighborhood of the diagonal where balanced displacements can be
implemented by a single-valued Hamiltonian. No boundary primitive
of $\Gamma$ or locally monotone projection is used.

## 2. The local Hamiltonian

Let $b$ be half the common mean in (1), so that
$\int(f_X+f_Z)=4\pi b$. Start both product factors on the circle
$u=b$. For either ordered pair of profiles $f,g$ the displacements
$f-b,g-b$ have opposite means. There is a smooth potential in an
angular band about the diagonal, first taking the profiles smooth:
$$
 L(t_1,t_2)=F(t_1)+G(t_2),\qquad F'=f-b,\qquad G'=g-b .
$$
Take primitives on the real line and use lifts with
$|t_1-t_2|<\pi/2$. Simultaneous addition of $2\pi$ changes their
sum by zero. By normalizing at zero and using bounded lifts there,
$|L|+|dL|=O(\eta)$ for $\eta=\max_i\|f_i\|_\infty$.
Multiply by a fixed angular cutoff equal to one on
$|t_1-t_2|\le\pi/4$ and supported strictly within the band, and by
radial cutoffs equal to one for $|u_i|\le1/8$ supported in
$|u_i|<1/4$. Extend by zero. With convention
$\iota_{V_H}\omega=-dH$ use the **negative** of this product as
Hamiltonian.

On the initial product torus the motion keeps the angles fixed
and changes each $u_i$ by $O(\eta)$ because the radial cutoffs
remain one throughout for small enough $\eta$. On the smaller
angular band the final heights are exactly $f(t_1),g(t_2)$.
The time-integrated oscillation is $O(\eta)$, independent of
the derivatives of the profiles. This works for nonzero means
because we only prescribe the displacements on the small band.

## 3. The intersection input

Choose smooth compactly supported Hamiltonian diffeomorphisms
$\phi_n$ converging uniformly to $\phi$ as in AI §5. For any
sequence $\eta_j\to0$, with $b_j$ as in §2 and $n(j)\to\infty$,
use as base curve
$$
       C_j=\phi_{n(j)}\big(\{u=b_j\}\big).
$$
It has area $\pi(1+2b_j)$ and converges as a traversal to $\Gamma$.
Conjugate the two product Hamiltonians in §2 by
$\phi_{n(j)}\times\phi_{n(j)}$. They are compactly supported
and still have time-integrated oscillation $O(\eta_j)$.
Let $U_j$ denote the resulting map for $X,Z$, and $V_j$ the one
for $W,Y$. Then for every sufficiently large $j$
$$
 V_j(C_j\times C_j)\ \cap\ R_{\pi/2} U_j(C_j\times C_j)
                  \ne\varnothing .                           \tag{3}
$$

AI (1.1) uses clockwise rotation. To get the convention (2),
exchange the two inputs, including the ordered profiles. Equivalently
conjugate $U_j$ by factor exchange, which preserves the base torus
and the norm. This gives exactly the image in (3).

Here are the source details of this step. Rescale each configuration
by $(1+2b_j)^{-1/2}$ to area $\pi$. Rotation commutes with this
dilation. The Hamiltonians on the rescaled space are multiplied by
the squared dilation factor after composing with the inverse dilation,
so both oscillation bounds still tend to zero. In the notation of
[L209 §§2–4](squarephase.md) let $F_j$ quantize the rescaled base
product. After common translations $F_j\to F$ by AI Proposition 5.1.
For compactly supported Hamiltonians the kernel distance from the
identity is bounded by the Hofer distance by [Asano and Ike,
Theorem 5.11](https://arxiv.org/pdf/2201.02598v4).
Thus the two arguments $K(V_j)F_j,\mathcal R_{\pi/2}K(U_j)F_j$
of the translated internal Hom are interleaved with
$F_j,\mathcal R_{\pi/2}F_j$ respectively with costs tending to zero.
We use the same letters after dilation. The argument of
[L211 §2](defect.md) applies independently to both arguments.
Their common translations cancel, so the resulting objects on the
line converge to $V(F)$ of L209. Its positive microsupport point
of AI Lemma 4.9 and the conclusion of the proof of AI Theorem 4.1
forces nearby positive microsupport on every sufficiently late
smooth product comparison. By AI Lemma 2.6 as in L209 §3 there
must be spatial intersections, which gives (3). No bound on the
derivative of a conjugation or on its contact-coordinate correction
is required.

## 4. Localization before the limit

For sufficiently small $\eta$ and sufficiently large $n$, all
intersections (3) have **both pairs** of angular parameters in
the smaller band of §2. Otherwise take a sequence with
$\eta_j\to0,n(j)\to\infty$ violating this. Pass to limits of the
four angles. By §2 even outside that band all final heights tend
to zero. Thus the four limiting positions on $\Gamma$ satisfy
(2). Square exclusion makes them all equal. Since the parametrized
boundary is injective, the four angles agree modulo $2\pi$,
a contradiction. The same sequential quantifiers in §3 give (3)
uniformly for all sufficiently small $\eta$ and large $n$.

Fix any four sufficiently small smooth profiles satisfying (1).
For those profiles take $n\to\infty$ in (3) and use compactness of
the angles. By the preceding paragraph the positions have exactly
the prescribed heights before applying $\phi_n$. In the limit they
lie on the four **specified** curves. Continuous profiles follow by
smoothing in the angle with a common nonnegative periodic approximate
identity. This preserves all four means and the norm bound, and
compactness again passes (2) to the limit. This proves §1.

Note the order of the limits. For a fixed test with no common
point the resulting square has positive side. If the test curves
all tend to $\Gamma$, these sides must tend to zero under the
hypothesis. We have not produced a square on $\Gamma$.

## 5. A bound on the first available height

Fix three profiles $f_X,f_Z,f_W$ as in §1. Suppose the prescribed
mean height of the last curve is
$$
            \mu=\frac1{2\pi}\int(f_X+f_Z-f_W),\qquad
                       0<\mu<a<\epsilon .
$$
Suppose there is no completion (2) with these three test curves
and $Y\in D_0$. For each angle $t$ let $h(t)$ be the smallest
$v\in[0,a]$ such that $Y=\phi(z(t,v))$ completes (2) with the
three prescribed curves. Set $h(t)=a$ if there is no hit. Then
$$
                         \int h\ \le\ 2\pi\mu .                \tag{4}
$$
One can reverse the sign of the heights to treat $\mu<0$.

Indeed the relation of hits is compact. Appending the full top
level $v=a$ makes the minimum lower semicontinuous. It has a
strictly positive lower bound since hits at zero are excluded.
If $\int h>2\pi\mu$, take a continuous minorant $k$ bounded
below by that same positive constant and with integral greater
than $2\pi\mu$. For example use the increasing Lipschitz infimal
convolutions on the circle and monotone convergence. Multiply
by a factor in $(0,1)$ to match $2\pi\mu$. This gives a continuous
positive profile $g<h$. Its graph has no hits, contradicting §1.

In particular, for $\mu<d<a$ the angles at which there is **no**
hit up to height $d$ have length at most $2\pi\mu/d$.
Here the three prescribed curves may all be different. If two
are $\Gamma$ and the third is an inner parallel loop, one must
first account for the interior contacts already forced by
[L83](orders.md). The zero-height exclusion cannot be assumed
for those loops.
