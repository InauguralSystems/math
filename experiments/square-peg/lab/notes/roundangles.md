# A336 · How close must four inverse profiles be?

Status: Proof draft

## 1. The angle sum

Consider a matched group with the same positive exit direction,
the same hand and the same limiting radius at all four sites,
as in [A334](roundlock.md). Reflect and reverse the labeling
if needed. Use units in which that radius is one. Write
$H=R-1$ for radial height and $h=R^2-1=2H+H^2$ for squared
radial excess. In the following test, assume continuous strictly
decreasing positive limiting profiles tending to zero, with
convergence on bounded angular intervals. We include the
straight extensions. Without strict decrease even the inverse
at a given height can have a whole interval of angles.

Take all four $U$ legs, or all four $V$ legs. Read their lifted
angular times $t_j(h)$ at radius $\sqrt{1+h}$, keeping the
initial angle on the outward ray beyond the mouth. These
functions are continuous for $0<h\le .03$. At $.03$ all
readings are the same. Fix any such $h$ before taking the
limit of the matched groups. The crossing is unique in the
limit, including at a mouth, since later slots project beyond
radius $1.1-o(1)$. Apply [A333 §2](roundexits.md) with the
change of scale, running the chosen legs outward and keeping
the two helpers deep. With $d_j=t_{j+1}-t_j$, this gives
$$
 \cos(d_j-\pi/4)\ \le\
 C(h)=\frac{2+3h}{2\sqrt2(1+h)},\qquad
                  \sum_j d_j=0.                               \tag{1}
$$
The lifted differences telescope as real numbers.

Since $C(h)<1$, no difference can cross $\pi/4$. Starting
from zero and staying in the allowed component gives
$$
  -3B(h)\le d_j\le B(h),\qquad
  B(h)=\pi/4-\arccos C(h)=h/2+O(h^2).                         \tag{2}
$$
The lower bound follows by adding the other three inequalities.
In particular the angular estimate is first order in radial
height. It controls **limiting inverse profiles**. It says
nothing uniform at the last turns of the finite slots, where
even a center error can be larger than $h$.

There is a version for unequal radii. Choose the lifts of the
aligned directions so the adjusted consecutive arguments of
the offset pattern are $-\theta_j$, with $0<\theta_j<\pi$.
Let $d_j$ now be consecutive differences of the *changes* from
these directions. On a branch staying on the negative side of
zero in the same allowed component, (1) becomes
$$
 d_j\le\theta_j-\arccos
 \frac{2\sqrt2 ab\cos\theta_j+3h}
      {2\sqrt{2(a^2+h)(b^2+h)}}
       = O(h)
$$
for neighboring radii $a,b$. Summing again gives two-sided
$O(h)$ bounds. One must check the component condition before
using this version. The angular differences alone need not
select it.

## 2. A test as tight as the exponential profile

Consider inverse times
$$
       t_a(H)=\log\big(\log(1/H)/100\big)+aH,\qquad
       a=0,\ 1/8,\ 0,\ 1/8
$$
in cyclic order. Use this time for $U$ and subtract two for
$V$, with the respective minima $\pi,0$ on the outward rays.
Thus $u_a$ is the inverse of $t_a$ on the relevant range and
$v_a(t)=u_a(t+2)$. These are genuine interleaved profiles.
Indeed $t'_a(H)=-1/(H\log(1/H))+a<0$ for $0<H\le .02$ and
all the mouth heights are below $.01$.

All four same-leg tests hold throughout $0<h\le .03$. Clipping
can only decrease the difference, so $|d_j|\le H/8$ and
$$
  \sqrt2\cos(d_j-\pi/4)
  =\cos d_j+\sin d_j
  \le 1+H/8 < 1+\frac{h}{2(1+h)}.
$$
The mixed tests hold too. Before perturbation the $U$ time
minus the $V$ time at the same height is between $2$ and $\pi$
including the clipped portions. Changing one coefficient
moves it by at most $H/8$. Either sign of this difference gives
cosine after subtraction of $\pi/4$ below $.36$. At sufficiently
small heights the same-leg differences have magnitude exactly
$H/8$. Thus even all these tests together do not force a
quadratic bound on the angle differences.

Now compare heights at **equal angle** $t$. Set $L=100e^t$,
$H=e^{-L}=f(t)$ and $y=u_{1/8}(t)$. Then
$$
 y=\exp(-L\exp(-y/8)),\qquad
           \frac{y-H}{H^2}\sim\frac{L}{8}.
$$
Indeed $y\le e^{-L/2}$ eventually, so $Ly\to0$ and
$\log(y/H)=L(1-e^{-y/8})\sim Ly/8$. This gives $y/H\to1$
and the stated equivalent. The gap to the other leg on that
ray is asymptotic to $H$ since $f(t+2)=H^{e^2}$.
The height error can therefore be of order the gap squared
times its absolute logarithm. A constant times the gap squared
alone does not follow from these inequalities.

## 3. Numerical check and scope

[The Decimal checks](../test_roundangles.py) use 1,800 significant
digits. They evaluate all four same-leg differences, the allowance
in (1) and the implicit height equation on the near-zero branch.
The following values are rounded.

| $L$ | $-\log_{10}H$ | $\lvert d_j\rvert/H$ on either leg | $(y-H)/H^2$ |
|---:|---:|---:|---:|
| 2500 | 1085.74 | .125 | 312.5 |
| 3000 | 1302.88 | .125 | 375 |
| 3500 | 1520.03 | .125 | 437.5 |

The computation checks round trips and normalized differences,
with the asymptotics proved above. This example tests the
information in the pair inequalities. We have not shown that
this particular quartet is square-free. The connected example
in A334 uses much closer profiles. Even agreement of all four
**limiting** profiles there is compatible with separation of
the actual finite strands.
