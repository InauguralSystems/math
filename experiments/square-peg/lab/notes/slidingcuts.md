# A311 · Moving a cut to the inner end of a slot

Status: Proof draft

## 1. Dense coils on two arms

For a class of models we can choose cuts that exclude the
second deep coil altogether. No estimate on the combined shadows
in [A310](steercoils.md) is needed. We allow either handedness,
unrelated lap counts and slots that touch end to end.

Use the simple square-free model, square-free patch and separate
coils of A310 §1, with every slot strictly away from zero. We
choose our own cuts here. Neither the first-hit requirement nor
the background turn estimate of A310 is assumed. Give
each model arm outward arclength $s$ starting at the tip zero.
Write its position as $g_\nu(s)$, $\nu=1,2$. On this **model**
the slot centered at parameter $s_i$ is the interval
$$
                 [s_i-b_i\mu_i,s_i+b_i\mu_i],
                 \qquad 1.1\le b_i\le2.
$$
The model is straight there. Give the insertion the same parameter
interval in order, without requiring unit speed on it. All active
points are within $1.01\mu_i$ of the center and the exits are
unchanged. We require $\mu_i/s_i\to0$ toward the tip.

Here is the shape hypothesis. Along every sequence $r\downarrow0$
some subsequence of the rescaled model arms
$$
                      g_\nu(rt)/r
$$
converges in $C^1$ on compact subintervals of $0<t<\infty$ to
unit-speed regular curves extending to zero at $t=0$. The two
limits must be simple, meet only there and together with zero
contain no positive square. Uniform convergence down to zero
follows from unit speed. This holds for arms with distinct outgoing
tangents at zero and continuous tangent directions up to zero.
Another example, with $D=|1+i\omega|$, is
$$
 g_\nu(s)= e^{i\beta_\nu}P(s/D)+o(s),\qquad
 g_\nu'(s)= e^{i\beta_\nu}P'(s/D)/D+o(1),\qquad
 P(x)=x\exp(i\omega\log x),                                   \tag{1}
$$
for distinct phases modulo $2\pi$ whenever the two full logarithmic
arms are simple and square-free
together with zero, as in [L332](skipreturns.md). Take a
subsequence of the common rotations. Section 5 allows a fixed
small relative error in (1) as well.

**Conclusion.** There are independent cuts on the two arms,
tending to zero, for which restoring the model between the cuts
gives turn-calm tails. This allows arbitrarily many coils on a
relative band with no bound on their primitive excursions.
On a loop locally rectifiable elsewhere it gives a square by
[L334](turncalm.md), since we may assume square exclusion to start
with.

## 2. A length estimate on one arm

Use $b=1.1$, $R=1.01$ and $L=3.1$, so
$$
              2R<2b,\qquad 3R<L<3b.
$$
Consider the following strips of the arclength line just inward
of slots,
$$
                     [s_i-L\mu_i,\ s_i-b_i\mu_i].              \tag{2}
$$
Use only slots sufficiently near the tip, so even the left ends
are positive. Earlier slots will never matter in the local
argument. In $(0,x)$ these strips have total covered length at
most
$$
                  \frac{L-b}{2b}(1+o(1))x < .95x
$$
as $x\downarrow0$. Indeed each contributing center is at most
$(1+o(1))x$, by $\mu_i=o(s_i)$ uniformly for late slots. Its
whole slot is in $(0,(1+o(1))x)$ up to endpoints. The slots have
disjoint interiors, length at least $2b\mu_i$ and strip length
at most $(L-b)\mu_i$. This proves the estimate even if no open
gaps remain between slots.

Take $y\in(0,x)$ outside all these strips and away from the
countable set of slot endpoints. In a gap simply cut at $c=y$.
If $y$ lies in slot $j$, move the cut to its **inner** end
$c=s_j-b_j\mu_j$, keeping the entire slot. For every other late
retained slot $i$ we have
$$
                         s_i-c>L\mu_i.                         \tag{3}
$$
Indeed $y$ is inward of that slot and outside its strip, and
moving the cut only increases the distance. There is at most
one exception, the slot $j$ immediately adjoining the cut.
Make the choices independently on the two arms. Keep the
outward portions and put back the model all the way from each
cut to zero. The new arc has finite length and is contained in
a disk of radius the greater of the two cuts in arclength.

## 3. Localization and simplicity

A new square on arbitrarily late replacements would have all
its parameters tending to zero by compactness and square exclusion
on the original patch, as in [A298 §1](calmtails.md). A double
point involving a replacement would likewise have parameters
tending to zero by original simplicity. This uses only uniform
convergence of the parametrized patches, before we establish
simplicity of the replacements.

Let $r$ be the largest of the involved model parameters. Divide
positions by $r$. On a slot the position change is $O(\mu_i)$,
which is $o(r)$ for a participating slot. The limiting points
are on the two model limits of §1, including zero if needed. A
limiting square must collapse, and a double point already has
equal positions. One point has parameter ratio one. Simplicity
of the limiting arms thus puts all the points on **one arm**
with all parameter ratios tending to one. In particular zero
is not a vertex, even though the tail passes through it. Since
there is a new and an old point, the cut on that arm also has
$c/r\to1$. The all-new case is excluded by the square-free
simple model. This works even if the two cut parameters have
unbounded ratio.

Take the horizontal axis along the outward model tangent at $r$.
On the intervening interval including the participating slots
the model has horizontal speed $1-o(1)$ and slope $o(1)$ by
the $C^1$ limit. A retained active point projects strictly beyond
the cut, since its center projects at least $(1-o(1))b_i\mu_i$
beyond it. All other retained points are on the model and project
beyond the cut except for the cut itself. The new portion projects
inward. This excludes every new double point eventually.

## 4. At most one active slot

A mixed square needs an active point since the model is square-free.
Let $m$ be the largest scale of its active slots and let $w$ be
its horizontal width, also its vertical width. Move each active
point to its model center by at most $Rm$. The moved points are
on the graph of §3, so
$$
            w\le 2Rm+o(1)(w+2Rm),\qquad w\le(2R+o(1))m .
$$
If an active slot of scale $m$ satisfies (3), its active vertex
projects at least $(L-R-o(1))m$ beyond the cut. Since a new
vertex projects inward, this contradicts $L>3R$. The only
possibility is that slot $j$ of §2 has scale $m$ and contributes
an active vertex. Any other active slot $i$ is farther outward.
Its center lies at arclength distance at least $2b_jm+b_i\mu_i$
from the cut. Even after subtracting $R\mu_i$ its active point
projects at least $(2b-o(1))m$ beyond the cut, impossible by
$b>R$. This leaves at most one active slot.

On this small interval the model tangent lift oscillates by
$o(1)$. Even a complete module makes no net turn, by A310 §2.
Only the local interval between the square vertices matters, so
the lift through the tip, which may have no tangent, costs nothing.
Write $D_j$ for the signed alternating depth of all active points
in the one slot. The calculation of A310 gives
$$
                   T=D_j+O(1),\qquad 2B=m^2D_j+O(r^2).
$$
Indeed the intervening model length is $O(r)$, the centers are
$O(r)$ from zero and the sum of slot lengths there is $O(r)$.
The necessary bound of [A305](turncalm.md) gives
$|D_j|\le C+(\pi m^2/P_*)|D_j|$ for any passing square, hence
$|B|=O(r^2)$. This proves turn-calmness.

There is an extra margin for $b_i\ge1.5$. Then a point in the
restored portion lies at horizontal distance at least
$(1.5-o(1))m$ from the center. On dividing by $m$ about the
center we would get a positive limiting square in the union of
the radius $1.01$ disk and the horizontal axis with one point
of abscissa of magnitude at least $1.5$. The width bound gives
compactness and the active and far points prevent collapse.
[A309 §4](twopivots.md) excludes exactly this configuration.
For such slots these replacements have no new local squares at all.

## 5. Fixed small relative sizes

Fix the two exact arms in (1) satisfying the condition there.
There is an $e>0$ depending on them such that the conclusion
still holds if eventually the two errors in (1) are bounded by
$es$ and $e$, and $\mu_i\le e s_i$. We keep the other slot,
simplicity and square exclusion hypotheses. Indeed the strip
fraction in §2 is now bounded by
$$
                  \frac{L-b}{2b}\frac{1+2e}{1-Le}<.95
$$
for small $e$. If the geometric conclusions of §§3–4 failed
for arbitrarily small $e$, take a sequence of such patches with
$e\to0$. In each failing patch take a violating configuration at
a sufficiently late cut that all involved parameters and slots
are inside its region of validity. This is possible by the
fixed-patch compactness argument of §3. Failures to consider are
a double point, a square outside a single arm with parameters
in $[r/2,r]$, a square with two active slots, or, for the wider
slots, any new square. Now after division by $r$ the positional
errors go to zero. The exact reference arms converge after
choosing the common rotation. Simplicity and square exclusion
again force all parameter ratios to one on the same arm. On
that shrinking relative interval the derivative errors tend to
zero too, and every estimate in §§3–4 applies with $o(1)$ along
this sequence. This contradicts the geometric failure.

In each fixed patch the resulting one-arm band $[r/2,r]$
suffices for the last turn estimate. The exact model tangent
oscillates there by at most $|\omega|\log2$ and the perturbed
model tangents differ by uniformly small angles on a continuous
lift. Thus the constants are independent of the number of slots.

A square-free finite-length model alone need not come with the
rescaled shape hypothesis. If a normalized square can persist
across both arms, the projection estimate in §4 no longer puts
the two deep corners within reach of a single cut. This is the
gap for general models.

## 6. What survives if a limit has squares?

[Degree](limitdegree.md) still excludes stable contacts.
[A313](straighttest.md) exhibits the failure of straight restoration
at some strip cuts, while [A314](weakdetour.md) handles isolated
degree-zero squares with full null motion and compatible shifts.
See [the cusp](cuspcuts.md), [the first spiral rates](criticalspiral.md)
and [the inward shift](spiraldetour.md) for family results.
[Two families sharing one coil](sharedslot.md) show that opposite
signs need not obstruct an actual detour. No general replacement
for the limit hypothesis is established here.
