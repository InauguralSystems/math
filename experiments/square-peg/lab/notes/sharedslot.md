# A318 · Two incompatible sides at the same slot

Status: Proof draft

## 1. A connected control

The simultaneous side condition of [A314](weakdetour.md) can
fail even on a connected regular arc. We place two copies of
[A313](straighttest.md) around the **same** fourth slot. The
model without coils and the arc with all seven coils are both
square-free. Straightening the common slot alone exposes deep
three-coil squares of both sizes. The two limiting families ask
for opposite displacements there if one uses the sign of each
model residual separately. Nevertheless **either** small
semicircle at the slot keeps the arc square-free.

This is a local replacement inside a connected arc. We make
no assumption that all six other corners can be kept inside a
prescribed shrinking two-arm cut at every scale.

## 2. Why the sizes differ

Start with the path from below on $x=0$ up to $(0,-1)$, then
through
$$
         (1,-1),\quad (1,0),\quad (-k,0),\quad
         (-k,k),\quad (0,k)
$$
and straight up. We want the two squares of sides $1,k$ touching
at zero. With $k=1$ there is an extra diamond on the coordinate
axes. We use $k=2$, for which the desired squares are the only
ones.

Here is a finite exact check of the last statement, including
singular edge assignments. The horizontal span is at most three,
so any square, having a point off the exit line, lies between
heights $-4$ and $5$. Truncate at heights $\pm10$. For each
assignment of the four labels to the seven segments put the four
affine parameters in $[0,1]^4$ and impose A312's two complex
equations. Test the vertices of this rational polytope by
elimination and fixing enough coordinates at endpoints to obtain
full rank.
The [checker](../test_sharedslot.py) uses the existing
[component solver](../components.py) for this enumeration,
including repeated segments. It closes the path far away to use
the cyclic parameter convention and ignores cells on those
extra segments. Every positive cell on the path is a singleton.
Up to cyclic labels the output is precisely the two indicated
squares for $k=2$, and the two plus the diamond for $k=1$.
No rounding or clearance inequality is tested by this finite
calculation.

## 3. Two near-squares sharing one hole

Use identical constants $A,B,D,E,\theta,h,w_0$ in the two
copies of A313 §2. In particular take $A,B,D$ in its range
and not all equal. Use its **family** version, with horizontal
plateaus and smoothing as in §4. For $l=1,2$ use unit-piece
coil scale $\mu/l$ and apply the direct similarity
$$
     z\longmapsto \sigma_l l
         \left(z-i-\frac{\mu}{l}(w_0+ih)\right),
              \qquad \sigma_1=1,\quad \sigma_2=-1 .
$$
Thus the fourth center of each piece is zero. Their actual
coil scales at the four vertices are $\mu(A,B,D,E)$ in both
pieces. In each piece retain the portion from the lower vertical
exit through $X,Y,Z$ to the **middle of the flat plateau**
at the fourth center (before inserting the common coil).
Discard the remaining portion. More precisely use the part
ending at plane abscissa $w_0\mu/l$ in the unit chart. After
the similarities the first plateau approaches zero from the
right, the second from the left. Traverse the second part in
reverse order to get a single smooth path. It has a straight
interval around zero. Install the fourth coil on that interval
just once. In its place one may also use the straight slot or
one of the two semicircles of radius $E\mu$ with straight exits.

Use $0<\mu\le\delta^3$ for the small corner parameter $\delta$
of A313. The two outer rays are parallel with abscissas
$-\delta-\mu w_0$ and $2\delta+\mu w_0$, respectively.
They go down and up in disjoint height ranges. The two halves
otherwise occupy opposite horizontal sides except at their shared
interval and the small overhangs at those distant exits. This
gives a simple path. Explicitly near the middle height the only
parts within abscissa $1/4$ of zero are the joined flat interval
and its slot. The two vertical connectors are near abscissas
$1,-2$. The other horizontal portions lie near heights $-1,2$,
each incident only with its own half. All rounding supports are
small compared to the overhangs and disjoint from all slot disks.

## 4. Verification and the conflicting signs

If additional squares away from the designated neighborhoods
persisted along $\delta\to0$, a positive limit would contradict
§2. The rays cause no loss of compactness. A square cannot lie
on the two rays alone since the heights do not overlap, so at
least one point has bounded height and the width is bounded.
For a collapse away from zero the local graph, corner and coil
cases of A313 §4 apply in a single unit chart. At zero the
entire local picture consists of the one module with straight
exits, the plain line or the semicircle with straight exits.
None carries a square. Thus for all sufficiently small $\delta$
we need only check the two groups, uniformly over the choices
of laps and $0<\mu\le\delta^3$.

In either chart the height condition of A313 holds at the
shared slot, regardless of rotation or the direction of traversal
of that slot. The model has a strict gap. With the six outer
coils installed, any square needs all three designated active
corners and a fourth point within $.02\mu$ of zero. This is
impossible on the shared coil or either semicircle. On the
straight slot the transverse solutions in A313 §3 occur for
**both** groups. The estimates are independent of which legs
of the other group are used since the other group is outside
the parameter interval spanning those four corners.

Scale the whole picture by a factor $\lambda\to0$, take
$\mu\to0$ and let $N(\lambda\mu)^2\to\infty$. On a patch
use any fixed area period. The same turn and area choices as
A313 §6 work for each group. For example take an integer of
the appropriate sign of magnitude
$\lfloor\sqrt{N(\lambda\mu)^2}\rfloor$, additionally capped by
$\lfloor1/\lambda\rfloor$ so that the rounding errors vanish.
One can pass to a sequence of finite arcs by truncating the
exits. Reading the second half backwards adds a common half-turn
and does not change the primitive differences. Hence each group
alone gives passing candidates with unbounded sums on the same
straight restorations.

Finally fix small $\delta$ and take the model limit $\mu=0$
in the unscaled picture. Near the four flat sites in each chart
the square family consists of simultaneous horizontal translations.
In the orientation of that chart the scalar displacement of the
fourth point which increases the model height gap is **upward**,
by $e=a+d-b$ in A313. In physical coordinates this requires a
positive vertical displacement for the lower family and a
negative one for the upper family at the same middle point.
The strict inequalities cannot both hold with only that slot
free. The disk estimate still gave either detour. Thus testing
the signs alone can reject a workable route.
