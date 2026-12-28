# A306 · Counting turns on the two-armed L70 return

Status: Proof draft

## 1. What happens to C43?

Use [A299 §§4–5](closestbridge.md), in the direction that enters
$V$ and leaves by $U$. Test an open patch with any whole-loop area
bounded below by $P_*>0$. For the closed example use its actual
capped area. The original square on the closing triangle is outside
the test. All the estimates below are for the patch.

The square-free truncations still pass vacuously. On the second
sequence, the squares marked in A299 **fail** [L247](graded.md).
In the notation there, put $B=f(Q)-f(P)+f(S)-f(R)$ and use the
same alternating signs for $T$. The return is traversed backwards.
The angular variable itself is unchanged by the radial diffeomorphism,
and the lifted direction of the tangent differs from that variable
by a bounded angle along each spiral. Indeed in the frame $e^{it}$
the derivative for increasing $t$ has the form $\rho'+i\rho$ with
positive imaginary part. Reversal adds a constant half-turn.
Consequently
$$
 \begin{aligned}
 T&=(t_Q-t_P)+(t_S-t_R)+O(1)\\
  &=(4\pi M+\pi/2)+(-2\pi M+\pi/2)+O(1)
     =2\pi M+O(1),\\
 B&=\ell^2(\pi M+o(M)).
 \end{aligned}
$$
This violates [A305 (2)](turncalm.md) as $\ell\to0$ and $M\to\infty$.
Both the divergent and prescribed positive finite limits of $B$
give the same failure. Negating the labeling negates both readings.
A finely inscribed polygon keeps these conclusions, even allowing
the whole tangent interval at each marked vertex.

## 2. All the squares for a choice of the deformation

We can make the **entire second sequence** turn-calm, despite
its failure of the unrestricted test. Make one detail of the A299
cutoff explicit. In addition to its original conditions require
$\chi$ supported above $r(10\pi M+2\pi)$, with $r(t)=1+\exp(-10e^t)$.
The largest radial clock of a marked point is less than
$10\pi M+2\pi$, and $5M\le N-3$. Thus the new lower support
boundary is below every marked radius and above $r(2\pi N-2\pi)$.
There is still room to take $\chi=1$ on their span. We make this
choice also when $M$ is much smaller than $N$. Keep the angular
bumps within $\pi/8$ of their marked rays. They then miss the
real axis, in particular both straight exits.

Every square on the deformed patch is confined to the last inserted
pair and its adjoining straight rays. Indeed on the stage before its
insertion use the compact set $K_0$ and the completion clearance
in A299 §4. The whole deformed pair remains in the prescribed
small ball. A square reaching $K_0$ with one point in the modified
piece is excluded by the completion clearance, and two or more
points there make it too small. Without the modification the earlier
patch is square-free. In units of the final scale $\ell$, all square
vertices now have bounded coordinates. The ordinates are bounded
by two, the widths in the two directions agree and at least one
point belongs to the bounded pair.

## 3. One area per turn

Use the center of this pair as origin. On the two spiral portions
of the pair define the depth $d=t$ using the actual angle before
reduction modulo $2\pi$. Give the joining pieces depth $2\pi N$
and the strictly exterior rays depth zero. The initial half-turn
of $U$ and any choice of adjacent endpoint value cost only $O(1)$.
On the bounded portion just described there are constants $a,b$
common to all vertices, depending on the stage, with
$$
           \alpha=a+d+O(1),\qquad
           f=b+\tfrac12\ell^2 d+O(\ell^2).                     \tag{1}
$$
The constants in the errors are independent of $M,N$. For the
first formula use the tangent observation in §1, carrying the lift
across the fixed number of joins by turns of magnitude below $\pi$.
For the second, the unaltered squared radial excess over one has
bounded integral over both spirals even on the infinite parameter
ranges. The change is $O(\exp(-10e^{2\pi M}))$ on intervals of
total length $O(M+1)$ by the cutoff in §2, and zero deeper in.
Thus every partial integral of $\rho^2\,dt$ differs from its
angular increment by $O(1)$. The integrals along the connecting
segments and the bounded ray portions are $O(\ell^2)$ in the
original units. In particular the two long runs cancel at the exit.
The same $b$ works across the terminal join.

For *any* square let $D=[d]$. The common constants cancel. By
[A305 (2)](turncalm.md), a candidate must satisfy
$$
   |D|\le C+\frac{2\pi}{P_*}
                 \left(\tfrac12\ell^2 |D|+C\ell^2\right).
$$
Absorb the coefficient of $|D|$ for small $\ell$. Thus $|D|=O(1)$
and $|B|=O(\ell^2)$ uniformly. Large positive and negative depths
can balance, but on this pair the area has the same coefficient
on both runs.

## 4. Which replacements?

The actual modified stages agree with the limiting patch outside
the stage slot. They are exact tails in shrinking disks, whether
we cut just outside that slot or on the adjacent straight pieces.
Thus §3 proves turn-calmness in the sense of L334. Interpolating
the entire patch, as in A299, gives approximants instead.

The same estimate, with an increased constant, holds for the
sufficiently fine polygonal interpolations of each fixed stage
retaining the joins and marks. Indeed apply the bound in §3
already to squares satisfying the **closed** necessary inequality
(2) of A305 with $P_*$ in the denominator. If polygons of
arbitrarily small mesh violated the increased bound, take the
limit of the four parameters on the fixed compact patch.
Collapse gives zero alternating sum. Otherwise the primitives
converge and the direction argument of A305 §3 puts the limiting
real angles in their correct corner intervals. The limit satisfies
that same closed inequality, contradicting §3. No uniform mesh
size in $N$ is claimed.
