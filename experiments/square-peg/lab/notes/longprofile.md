# Longer sides in every interval above the largest square

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a null-trace Jordan curve of diameter $D$
and enclosed area $A$. Let $S$ be the largest side of an
inscribed square, or zero if there is none. Use
[L314](dualshort.md),
$$
             L_a(s)=(s^2-a^2)_+/2,\qquad
             \ell(a)=\lambda[L_a].
$$
Then $\ell$ is **strictly decreasing** on $[S,D]$. In fact,
at every $S<a<D$ where $\ell'(a)<0$ exists, there is a rectangle
on $\Gamma$ with longer side $a$ and shorter side
$$
                            y=-\ell'(a).                         \tag{1}
$$
In particular for every $S\le l<r\le D$,
$$
      0<\ell(l)-\ell(r)=\int_l^r y(a)\,da ,                       \tag{2}
$$
using zero for $y$ at the remaining points. Thus **every** such
interval contains a positive measure of longer sides of genuine
rectangles with a common positive lower bound on the shorter
sides on a positive-measure subset. Under square exclusion this
is the full open length range, and $\int_0^D y=\lambda[\psi]$.

A separate assertion holds at **every prescribed length**
$a\in(S,D)$ on approximations. Take any sequence of smooth or
polygonal positive traversals converging uniformly to $\Gamma$,
with areas $A_j$ and lengths $a_j\to a$. On every sufficiently
late model there is a positively geometrically labeled rectangle
$P,Q,R,T$ with
$$
 \begin{gathered}
 |PQ|=a_j,\qquad 0<y_j=|QR|<a_j,\\
 A_j-\delta_j(P,Q)-\delta_j(R,T)-a_j y_j/2
                                    \longrightarrow \ell(a),   \tag{3}
 \end{gathered}
$$
where $\delta_j$ integrates the area primitive along forward
arcs as in [L307](sideextension.md). This uses neither a good
clock order nor a differentiability condition at $a$. The $y_j$
in (3) may tend to zero. In (1), on the other hand, the limiting
rectangle is genuine, but approximating longer sides there may
vary.

## 2. Strictness

Work first in area units $A=\pi$. For every $0<a<D$ we have
$$
                   0<\ell(a)\le B(a)<A .                        \tag{4}
$$
For positivity use the circle lower bound of L314 (4) at a
slightly larger radius below $D$ and [L298](chordtime.md).
The disk upper bound from L307 §2 at radius $a$ applies since
$L_a$ vanishes on the entire disk, and use [L313](sidestrict.md)
for the last inequality.

Suppose $\ell$ is constant on a nontrivial interval inside
$(S,D)$. Choose two disjoint closed radial bands in this interval
in increasing order. For band $[l,r]$ take a smooth profile $g$
given by averaging $L_b$ for $b$ in that band against a smooth
nonnegative density of integral one compactly supported in
$(l,r)$. This is smooth also near the origin, where it vanishes.
It lies between $L_r$ and $L_l$, and has radial derivative $s$
for $s>r$. Hence its level is the common interior value.
The two profiles are ordered. On the exterior of each band a
match would require an inscribed square with side larger than
$S$, while on the inner disk the profile vanishes. Thus L313 (2)
applies with the two bands as the disjoint closed sets,
contradicting equality. Monotonicity and continuity give
strictness including the endpoints.

## 3. The exact-length assertion

For smooth approximations $\Gamma_j$ write
$\ell_j(b)=\lambda_j[L_b]$. These converge uniformly to $\ell$
on compact length intervals by [L308](sidecharts.md), the
uniform shear comparison of [L309 §3](sideratio.md) and the
common modulus of continuity in L314 §2. The same comparison
applies because the shear is a time homeomorphism even at the
kink. On a compact neighborhood of $a$ inside $(S,D)$ the
levels stay uniformly inside $(0,A)$ by (4). By compactness of
the four vertices, the maximum square side on late models is
strictly below that neighborhood.

Fix a late $j$ with $a_j$ in its interior. Smooth the positive
part in $L_{a_j}$ as in L314 §3 using width $w\downarrow0$,
keeping this model **fixed**. The levels stay interior and
tend to $\ell_j(a_j)$. A matched pair at the smoothed level
has displacement of length $s>0$ by L307 §4 and companion of
length $qs$ with $q$ the derivative of the smoothed positive
part. The case $q=1$ would be a square with
$s^2\ge a_j^2-2w$, impossible for small $w$. The case $q=0$
gives identical ordered chords, with zero shear value and
zero action difference, also impossible. Use a density strictly
positive on the interior of the smoothing interval.

Consequently $|s^2-a_j^2|\le2w$. Pass to the limit at this
fixed $j$. The two ordered chords cannot coalesce, because
their action difference tends to the positive number
$\ell_j(a_j)$ and their common displacement length tends to
$a_j>0$. The smooth forward action is continuous off the
diagonal. The rectangle therefore has sides $a_j$ and
$0<y_j<a_j$, since equality would again be a forbidden square
on the model. The limiting shear value is zero. The determinant
calculation of L307 §4 gives the exact identity
$$
       \ell_j(a_j)=A-\delta_j(P,Q)-\delta_j(R,T)-a_jy_j/2.      \tag{5}
$$
Indeed the input chord is the output chord translated by
$i y_j(Q-P)/a_j$ and the determinant difference is $-a_jy_j$.

For a fixed late polygon apply this argument on successively
finer normalized smoothings as in L308 §5. The levels for the
fixed shear converge to the level of that polygon by the same
chart matching proof. That level stays interior for all late
polygons of the original sequence. To see this directly, approximate
each polygon closely enough by a smooth model with level error
below $1/j$ at $a_j$. This is a smooth sequence converging as
traversals to the original curve, so the assertion follows from
the smooth convergence above.

In taking the limit to a fixed polygon the two ordered chords
still have lengths bounded away from zero and the primitives
converge uniformly on its clock. Their forward actions therefore
pass to the limit even if the two chords converge to each other.
The positive level prevents that coalescence, so (5) holds for
the polygon as well. This proves (3), allowing mixed sequences.

## 4. Selecting the actual shorter side

We give the changes in the derivative argument of
[L310 §§2–4](ratioderivative.md). Use smooth models and a
sequence of widths $w_j\downarrow0$ for the positive-part
smoothing $P_j$ in L314 §3. On a compact neighborhood of $a$
in $(S,D)$ consider the smooth shifts
$$
          g_{j,b}(s)=P_j((s^2-b^2)/2).
$$
The thresholds converge uniformly to $\ell(b)$. In the
parameter and translation sheaf of L310 §2 for these shifts
the normalized parameter covector at a nonzero covector is
$$
            p=\partial_b g_{j,b}(s)=-bq,\qquad
            q=P_j'((s^2-b^2)/2)\in[0,1].
$$
This is the same time pullback as there, with derivative in $b$
in place of the derivative in $k$. At such a covector the
underlying matched chords have companion $sq$, and the negative
translation coordinate is their input action minus output
action plus $g_{j,b}(s)$. In a neighborhood of $-\ell(a)$
with $b$ near $a$, diagonal matches are excluded by the
interior level. As in §3, $q=0,1$ are both impossible on late
models there. In particular $|s^2-b^2|\le2w_j$.

The right-germ and common witness tests in L310 are unchanged.
For the uniform rank comparison across a fixed gap, the second
slots at $b=a$ approach the same limiting object $G_{L_a}E$
in distance, by the uniform shear bound and L298. Hence the
comparison to one late smooth model and its fixed smooth shear
on small open boxes in L310 §3 still applies. The slope range is
now bounded on the negative side. The split in L310 §4 works
for any two bounded slope intervals with a gap by L301 §5.

Thus if $\ell'(a)$ exists and is negative there must be matched
data with $b\to a$, translation coordinate tending to $-\ell(a)$
and $p\to\ell'(a)$. Otherwise apply the gap argument to a
subsequence missing a box about this triple. The finite formulas
for the negative of the threshold would force $\ell'(a)$
outside its own neighborhood. Hence $s\to a$ and
$sq\to-\ell'(a)>0$. Compactness gives (1) with strict inequality
$y<a$ since $a>S$. The precise reading of (5) also holds in the
limit along these smooth matches, with their own lengths.

The absolute continuity of $\ell$ on $[0,D]$ now gives (2).
Undoing area normalization rescales $\ell$ by area and its
derivative by length. In §3 use the correspondingly rescaled
prescribed lengths on each normalization, which still converge
since the areas tend to that of the null target.
