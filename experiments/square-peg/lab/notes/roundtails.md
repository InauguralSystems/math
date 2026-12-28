# A331 · Round tails with independent profiles

Status: Proof draft

## 1. What is round here

Use [A325 §1](balancedcaps.md), changing the profiles. Recall the
simple square-free model with two arms parametrized by outward
arclength from the tip, and the simple square-free decorated patch.
Slots are straight model intervals with disjoint interiors, center
parameter $s_i$, scale $\mu_i=o(s_i)$ and half-length $b_i\mu_i$
with $1.1\le b_i\le2$. They accumulate only at zero. Keep the
simple regular rescaled limits, $C^1$ convergence on positive compact
bands along subsequences, no positive limiting square through zero,
independence of the three moving columns when any one corner is
fixed, and comparable slot scales at comparable parameters. There
is no density bound.

In each slot use its own frame with unit $\mu_i$, reflecting as
needed. Suppress the index and put $T=2\pi N+\beta>\pi$,
$|\beta|\le\pi$, $N$ an integer. The two legs are
$$
 U(t)=(1+u(t))e^{it}\quad(\pi\le t\le T),\qquad
 V(t)=(1+v(t))e^{it}\quad(0\le t\le T).
$$
Traverse $U$ in increasing time, join radially at $T$, then follow
$V$ in decreasing time. Use straight exits at $\pi$ and zero. The
heights are positive, continuous, strictly decreasing and at most
$.01$. Require each inequality of
$$
                 u(t)>v(t)>u(t+2\pi)
$$
where the two terms concerned exist. The supremum of **all**
heights at times at least $a$ tends to zero as $a\to\infty$.
There is no lower bound at bounded times. No common shift, function
or rate of decay is required. The terminal join may lie
on any ray, including the usual $\beta=0$.

Keep [A307 §2](bridgeturns.md)'s local graph roundings of the four
joins, of diameter $o(1)$ in these units, preserving the intervening
turns and keeping the active part within radius $1.01$. The actual
arc off zero is locally regular $C^1$ as in the smooth-tip problem.
Each unmodified leg can have a regular parametrization even when the
angle is a singular coordinate for its tangent. We use regularity
for the tangent lift and for choosing ordinary cap joins. The
integral, length and compactness arguments for the polar graphs
use only monotonicity and continuity.

## 2. A radial menu works even on thin coils

At stage $n\ge1$ shorten all slots with $\mu_i\le\lambda_n$ and
$N_i\ge n+6$. Leave the others unchanged. In each eligible slot use
an angular mesh on the turn
$$
              2\pi(n+1)\le t\le 2\pi(n+2)
$$
of covering radius $O(1/n)$ on the direction circle, staying at
least $1/(100n)$ away from both exit rays and the terminal
ray. The three omitted intervals have total length $O(1/n)$, so
this is possible even if their directions vary by slot. At each mesh
value allow either radial join
$$
                   U(t)\text{ to }V(t),\qquad
                   U(t+2\pi)\text{ to }V(t).
$$
Retain both prefixes from their exits. The mesh can avoid radial
tangencies on all three germs. Indeed for each regular arc the
critical values of its $C^1$ angle function are null. On a compact
parameter interval the image of the set where the derivative has
absolute value below $\epsilon$ has length at most $\epsilon$ times
the interval length, by summing over open components. Exhaust the
leg by compact intervals. The null sets and their shifted values can
be avoided by arbitrarily small mesh adjustments in each slot.

For fixed $n$ choose $\lambda_n$ small enough that the four end
charts in all eligible slots miss these rays. This follows from
their shrinking diameters and their locations on the three excluded
rays at radii at least one. Thus even if early turns are very
close to the circle, the chosen visits are intact,
adjacent on their ray by interleaving, and the open radial segment
misses the whole old slot. The joins have short signed turns. The
new slot is simple. There is no minimum gap width in this argument.

The length along a leg from angular time $a$ to $b$ is at most
$1.01(b-a)+.01$ by monotonicity. Graph roundings cost bounded length
in the local charts of A307. Thus shortened slots and slots with too
few turns cost $O((n+1)\mu_i)$ each. The disjoint intervals give
$\sum_i\mu_i<\infty$, and there are only finitely many slots above
threshold, each rectifiable. Cuts just outside all changes can be
taken off slot interiors on both arms tending to zero, since every
fixed compact band away from zero has only finitely many slots.
The intervening replacements have finite length and fit in shrinking
disks. This does not bound their lengths uniformly in $n$.

The separation proof of [A319 §3](strandcaps.md) applies. Changes
converge uniformly to zero and occur only near the tip. At an
alleged intersection between different pieces divide by the larger
parameter. Simplicity of the limits puts the two parameters on
the same arm with ratio tending to one. Projection along the
limiting tangent has model speed $1-o(1)$ in that neighborhood.
Active points, including caps, project strictly between the slot
ends by the $1.01$ versus $1.1$ margin, and the unchanged exits
are straight. This precludes an intersection, also between a cap
and another old piece. So all these replacements are simple for
small thresholds and any new square must have an open cap vertex.

## 3. A common primitive within each slot

Use twice the centered primitive in unit coordinates. On a leg it
is the signed integral of the squared radius against the angle,
also for the continuous monotone graphs above by the Stieltjes
product rule for continuous functions of bounded variation.
Define in each slot
$$
                   F_i(t)=\int_0^t (1+v_i(a))^2\,da .
$$
The integral on $U$ from $\pi$ to $t$ differs from $F_i(t)$ by
$O(1)$ uniformly. In fact for $a\ge2\pi$ the integrand on $U$
lies between $(1+v_i(a))^2$ and $(1+v_i(a-2\pi))^2$.
The integral of that difference telescopes to end intervals of
length $2\pi$. The initial terms are bounded too. Radial pieces
have zero centered integral. On returning along $V$ subtract
$F_i(T)-F_i(t)$ from the incoming total. The same cancellation
works at either cap, where the two terminal times differ by at
most $2\pi$. The smoothing errors are bounded by the local length bounds
of A307 §2.

Consequently at angular depth $t$ on **either** leg of an old
slot the partial doubled primitive from its entry is
$$
          \sigma_i\mu_i^2 F_i(t)+O(\mu_i^2+|c_i|\mu_i),          \tag{1}
$$
where $\sigma_i=\pm1$ is the frame orientation and $c_i$ the
center. Translation adds the determinant of $c_i$ with the
endpoint displacement. Use depth $T$ at the terminal connector
and its charts, zero at the exits and their charts. The whole
slot differs from the model by $O(\mu_i^2)$ since the translation
terms agree. The same whole-slot estimate holds after capping.

The partial tangent change is $\sigma_i t+O(1)$ on either leg.
In the rotating frame the tangent in increasing time stays in
one closed quadrant by the two monotonicities, including at
radial tangencies. The local graph charts and the radial join
cost bounded changes. At the return reverse the direction and
unwind from the terminal depth. Full slots have zero net turn
between the straight exits by closing along a semicircle as in
[A319 §4](strandcaps.md). Capped slots have the same net turn
and partial turns $O(n+1)$, including the full short intervals
at their joins.

Uniform decay gives $F_i(t)/t\to1$ uniformly on long prefixes
by Cesàro averaging. It does **not** bound $F_i(t)-t$. For
instance the profile data $u(t)=.01/(1+t)$, $v(t)=.01/(3+t)$
give a logarithmically growing error. This example concerns the
integral only. Treating the error as bounded in (1) would lose
control after cancellations of large depths.

## 4. Two distinct deep slots

Write $r$ for the largest unsigned model parameter of a new
square. As the threshold decreases $r$ tends uniformly to zero
for fixed $n$. Indeed one vertex is on a shrinking cap and a
positive limiting square would lie on the original compact patch.
Simplicity localizes all vertices of a collapsed limit to zero.
All four parameters are comparable to $r$ uniformly, by scaling
by $r$ as in [A325 §2](balancedcaps.md). A parameter vanishing
in this normalization would give a limiting square through zero
with a point at parameter magnitude one. Choose the thresholds
successively so $(n+1)r^2\to0$ over all assignments.

Call slots with $\mu_i>\lambda_n$ large. At most **two** active
vertices can lie in the same large slot. Otherwise the fourth
is on an open cap in a different slot. In units of the large
slot about its center the three active radii are between $1-o(1)$
and $1.01$, including graph roundings. Equality of the sums of
squared distances to the center over opposite pairs puts the
fourth radius at most
$$
            \sqrt{2\cdot1.01^2-(1-o(1))^2}<1.03 .
$$
But the centers are then $o(r)$ apart. Simplicity of the rescaled
limit puts them on the same arm at asymptotically equal parameters.
Projection as in §2 puts the cap beyond the large slot end, hence
at least $1.1-o(1)$ from the large center, a contradiction.

For each large slot with active vertices let
$$
 D_i=\sigma_i\sum_{p\text{ in }i}\epsilon_p t_p,\qquad
 G_i=\sigma_i\sum_{p\text{ in }i}\epsilon_p F_i(t_p),
 \qquad \epsilon=(-1,1,-1,1)
$$
in counterclockwise order, summing only those active vertices.
Then $G_i=a_iD_i$ with $1\le a_i\le1.01^2$. With one term or
equal signs this is the average squared radius over one or two
prefixes. With opposite signs take the average over the interval
**between** the depths. Set $a_i=1$ if $D_i=0$. Uniform decay
also gives $a_i\to1$ whenever $|D_i|\to\infty$, by splitting
off the portion before any fixed time.

Use $B$ and $\mathcal T$ for the real alternating sums of
primitive and tangent lift in [A305](turncalm.md). Put
$w_i=\mu_i^2 a_i$. Then
$$
  2B=\sum_i w_i D_i+O((n+1)r^2),\qquad
  \mathcal T=\sum_i D_i+O(n+1).                              \tag{2}
$$
Indeed the model and the sum of slot scales on the intervening
interval cost $O(r)$ in length and all points are $O(r)$ from
zero. Use (1) on partial large slots and the whole-slot bound
on complete slots, even across zero. The other partial costs are
$O((n+1)r^2)$. For turns use §3 and [A319 §4](strandcaps.md)'s
ordered-secant comparison. Its isotopy only uses simplicity,
unchanged straight exits and room inside radius $1.05\mu_i$.
The model cost on comparable bands is bounded by $C^1$ compactness,
including the comparison across zero.

Suppose $|B|\ge\eta>0$ on passing squares. The first estimate
requires a contributing slot. Write $m$ for the largest such
scale. By A305 (2) with the period bounded below,
$$
          m^2\left|\sum_i D_i\right|
           \le C m^2(n+1+|B|)=o(1)+o(|B|).
$$
Match positive $D_i$ against negative ones, exhausting at least
one at each match. At most three slots contribute, so there are
at most two matches. The unmatched weighted cost is at most
$1.01^2m^2|\sum_i D_i|$. By (2) some matched pair thus satisfies
$$
        D_iD_j<0,\qquad |w_i-w_j|\min(|D_i|,|D_j|)\ge\eta/2 .
$$
Both magnitudes tend uniformly to infinity. In each slot a corner
of the net sign has depth at least half the magnitude. The two
are adjacent for equal hands and opposite for different hands.
The effective weights can differ even for equal nominal radii.

## 5. One marked slot and finitely many neighborhoods

If there is no turn-calm sequence, every sufficiently small
replacement has some passing square with $|B|\ge\eta$ for a
common $\eta>0$, by the diagonal argument in
[A320 §3](capbarrier.md). Use the actual whole area on a
closing loop, or the prescribed periods bounded below on an
open control. Call a menu choice safe at a slot if no assignment
of the other slots gives such a witness using its open cap.
If every eligible slot has a safe choice, take the first safe
choice at each, contradicting §2. Thus one slot has witnesses
for **every** mesh direction in both gaps. Their other caps
may vary. In marked units their open cap positions limit to
the full unit circle by uniform decay and the mesh bound.
Both deep partners from §4 approach their own circles even
at terminal joins, by uniform decay and shrinking roundings.

Write $s,\mu$ for the marked parameter and scale. By comparability
all participating slots have scales between $c\mu$ and $C\mu$.
[A325 §3](balancedcaps.md) now applies unchanged. Briefly, fix
the marked vertex at the slot center and take a converging model
subsequence at scale $s$. The possible limiting triples in this
normalization are isolated by independence of the three moving
columns. At a collapsed square the columns are independent too
since velocities on one line cannot form a moving square with
one vertex fixed. There are finitely many triples by compactness.
On a small box around each triple three components of the uncoiled
residual have a uniform lower Lipschitz bound by $C^1$ convergence.
All witnesses have residual $O(\mu/s)$ there. Thus their parameters
within one box differ by $O(\mu)$ in physical units. Disjointness
and comparability bound the number of slot labels per box. This
argument never differentiates a decorated arm.

## 6. Limits of the remaining point and transfer to old strands

Subtract one witnessing square per occupied box and measure in
marked units as in A325. Pass to a common subsequence for the finite
lists of possible slots, their frames, centers, scales and fixed or
diverging counts. The fourth position besides the marked point and
the two deep points can be on a limiting straight line, a circle
(including another cap), a terminal radial segment or a **completed
monotone graph** on a bounded angular interval. Indeed in the
last case pass to Hausdorff limits in angle and height, first
on bounded strips and then diagonally. For a varying finite end
extend the heights constantly to a common upper bound and restrict
the limit at the actual endpoint. The graphs are compact connected
sets, and every vertical fiber of the limit is an interval. To see
the latter take two approximating points and apply continuity at
intermediate heights between their angles. The fibers retain the
weak order at distinct angles. Unbounded times approach the circle
by uniform decay. A rounded chart limits to its join.

Thus tracks may include vertical segments in angle-height coordinates
and shallow arcs on the circle. Analyticity of the old fixed profile
is unavailable. In particular the height assumptions alone allow
an arc of a translated circle. For example take
$$
       1+v(t)=.001\cos t+
         \sqrt{1.005^2-.001^2\sin^2t}
        \quad(\pi/3\le t\le2\pi/3).
$$
Extend strictly decreasingly to zero height at infinity with
$v(0)<.01$ and take $u(t)=v(t-1)$ for $t\ge\pi$.
These profile data illustrate a limit-track issue only.

The connected-path degree transfer of
[A328 §§3–4](connectedexits.md) still works whenever its boundary
margins and real lifts hold. More explicitly, suppose two continuous
old paths give required helper positions $y,z$ on a parameter
rectangle. Suppose their two squared-radius residuals against
limiting circles have nonzero degree at zero, fixed boundary slack
and bounded positions. Assume continuous real arguments in bounded
ranges on the region where both residuals are small, with a fixed
positive tolerance. The helper centers in these coordinates are
$o(1)$ and their limiting radii positive. Correct each argument for
the actual center $e$ by adding the small principal argument of
$(y-e)/y$ or $(z-e)/z$. Extend the corrected lifts to the rectangle
by a cutoff equal to one at half tolerance and zero by full tolerance.
Convert to the helper frames, including reflection, and add whole
turns to put the entire bounded ranges on intact middle turns of
the two diverging $U$ legs. These angular times tend uniformly to
infinity. Replacing each circle residual by the corresponding
$$
                |y-e|^2-r_{\rm actual}^2(1+u(t_y))^2
$$
or its $z$ counterpart is a continuous uniformly vanishing
perturbation. Degree persists, and all new zeros are inside the
true lift region. This gives old points on the actual strands.
The argument uses no continuous choice from a multivalued limiting
graph. The sign and lift hypotheses still have to be checked on
the running paths in any application.

## 7. If the radius can oscillate on one lap

The same necessary alternatives hold if a double spiral means
two continuous polar graphs with the interleaving of §1, allowing
arbitrary radial oscillation **between** successive visits to
a ray. Retain the regularity, upper bounds, uniform depth decay,
straight exits, graph charts and other assumptions. In this
version the family of finite tails needs one modification.
Every new square **relevant to the contradiction** still uses
an open cap.

Here is why uniform decay alone would leave a length issue.
On a compact subinterval of a shallow turn, oscillations of
fixed small amplitude and arbitrarily high frequency between
two separated neighboring graphs can give unbounded prefix
length in slot units. This observation concerns the length
estimate alone. We have no square exclusion for such an example.

At fixed $n$ choose the threshold $\lambda_n$ as before. On
each arm, well inside all slots with $\mu_i>\lambda_n$, take
a second cut at a slot boundary or off the slots, and restore
the bare model from there to zero. Require the unsigned cut
parameter to be at most $\lambda_n^2$ in fixed model units.
Such cuts exist by local finiteness and $\mu_i=o(s_i)$. Between
these cuts and the outer cuts use §2 on the finitely many
eligible slots there. Thus we use only finitely many regular
old pieces and the rectifiable inner model. Simplicity follows
from the same projection bounds, since a restored portion is
inside its straight slot. A new square has an open cap vertex
or a vertex on a restored portion.

The primitive estimates of §3 still hold. On a compact regular
leg the angular coordinate is monotone and the centered area
integral is the integral of the squared radius against that
coordinate, regardless of the derivative of the radius.
Interleaving still sandwiches the integrals on the two legs.
In the rotating frame the tangent in increasing angle now
stays in a closed half-plane, enough for the same lifted turn
estimate. Net turns and the ordered-secant comparison are
unchanged. Complete restored slots have exactly their model
integrals and tangent changes.

For fixed $n$ the localization as $\lambda_n\downarrow0$ is
uniform over these choices too. A vertex on a restored portion
tends to zero, and all modifications approach the original patch
uniformly. The same positive-scale compactness argument of §4
then gives $r\to0$ and comparability of all four parameters.
A square touching a restored portion has $r=O(\lambda_n^2)$.
No vertex can then be in a large slot, since its parameter
would be at least the center parameter minus $2\mu_i$, hence
larger than $\lambda_n$ for late stages. By the whole and
bounded-depth partial estimates of §3 its absolute alternating
primitive is $O((n+1)r^2)=o(1)$ with the same choice of
thresholds. This disposes of all such squares **before** the
argument requiring a marked cap.

Consequently §§4–5 give exactly the same two deep slots and
obstructed menus if turn-calm tails fail. In §6 use compact
Hausdorff limits of bounded portions of the graphs. They need
not have ordered fibers. [A332](roundtracks.md) uses only the
closed limiting traces to obtain an algebraic arc in its third
alternative. [A333](roundexits.md) uses uniform decay for angle
lifts and deep helpers, and straight crossings or actual last
hits for its tests. In A333 §6 replace vanishing mouth heights
by vanishing **suprema** of the heights in slot units, since
they are no longer attained necessarily at the mouths. The
angle comparison of [A336](roundangles.md) separately requires
continuous single-valued inverse readings as stated there.
