# A325 · A test for dense slots on both arms

Status: Proof draft

## 1. A positive result allowing families of squares

Work in [A319 §1](strandcaps.md). In particular the original
decorated arc is square-free and simple and we keep the regular
simple scaling limits of L340. Suppose the following.

1. No limiting square of positive size contains the tip. At
   each positive square of each limit, fixing **any one** vertex
   leaves no nonzero first-order motion of the square along the
   other three tangents. Equivalently the three corresponding
   columns of the square residual of [A312](limitdegree.md) are
   independent. Rank three with a kernel moving every corner
   suffices. The squares need not be isolated.
2. Radii on comparable parameter bands are comparable. For
   every $D>1$ there is $H<\infty$ such that, sufficiently close
   to zero, any two slots on either arm with
   $1/D\le s_i/s_j\le D$ have $1/H\le\mu_i/\mu_j\le H$.
   The four rounding charts have diameter $o(\mu_i)$ as
   $s_i\to0$. These are extra size and smoothing hypotheses.
   There is **no upper bound on the fraction of either arm
   occupied by slots**.

If there are no turn-calm tails, there must be sequences of
**four distinct slots**, one per corner in square order, with
the following properties. Write $m$ for their smallest radius,
$R$ for the maximum center parameter and use subscripts
$X,Y,Z,W$ in counterclockwise order.

* On scaling the model by $R$ the four centers limit to a
  positive square along a converging subsequence. All four
  lap counts tend to infinity.
* In physical units their centers are within $o(m)$ of the
  respective vertices of one square at each stage. Their radii
  must satisfy
  $$
      \mu_X^2+\mu_Z^2-\mu_Y^2-\mu_W^2=o(m^2).                  \tag{1}
  $$
  More precisely some subsequential limits of the four ratios
  $\mu_j/m$ are the moduli of the corners of an oriented
  square of offsets, possibly a constant tuple.

Thus excluding such sequences suffices for turn-calm tails.
The test involves slot data on the original model. It does
not require a bound on sums of slot shadows or a rate of
convergence of the model to its limits. Section 5 applies
it to the first opposite spirals of [L345](criticalspiral.md).

## 2. Look at one obstructed slot

Assume failure. Use [A324 §5](circlepackets.md), with radial
caps in one gap on a mesh of directions over a full turn whose
starting time tends to infinity. At each stage the chosen
depth and mesh are finite. Choose the radius threshold sufficiently
small afterwards. As in [A320 §3](capbarrier.md), obtain a slot
with a witness for **each** direction on the mesh, allowing the
other caps to vary. Label the marked cap corner $W$. Use $s$
for the slot center parameter and $\mu$ for its scale. Work
along a subsequence with the same arm, converging rescaled
model at scale $s$ and converging frame. Reflecting a slot
only changes how the direction mesh is read.

All four unsigned parameters of all these witnesses are
comparable to $s$, uniformly at late stages. Otherwise scale
a contrary sequence by its largest parameter. Uniform
convergence as in A312 gives a square through zero with
a point at normalized parameter magnitude one. Simplicity
makes this a positive square, excluded in §1. Thus every
participating slot has size between $c\mu$ and $C\mu$ for
fixed positive constants, including any second shortened slot.
Here and below the parameter of a slot point can differ from
its center parameter by at most $2\mu_i$.

Use the quantitative choice of thresholds in A320. Every
witness needs deep points in two distinct retained slots by
[A319 §5](strandcaps.md). Their depths tend uniformly to
infinity since the products there stay bounded below and
the radii tend to zero. In the frame of each such slot the
points approach the unit circle even at the terminal joins,
by the shrinking rounding assumption. Any open cap point,
including $W$, also approaches its own unit circle by our
choice of depths. The two retained slots are distinct from
the marked slot. We have not required the remaining corner
to be old.

## 3. Only finitely many neighborhoods at the cap scale

In units of $s$, the limiting $W$ is now fixed at a model
point of parameter magnitude one. The three remaining signed
parameters lie in a compact set away from zero. Each limiting
solution is isolated with that $W$ fixed. At a positive square
this is hypothesis 1. At a constant tuple, simplicity puts all
four parameters at the same point. The other three velocities
then lie in a single line. With zero velocity at $W$ they
cannot make a nonzero square of velocities. This proves the
same independence at the collapse. There are only finitely
many limiting triples by compactness.

Take small disjoint convex parameter boxes about them. On
each box choose three components of the square residual with
invertible derivative in the three parameters at the limiting
triple. Keep $W$ at the actual slot center in this residual
and evaluate the **uncoiled** model on the other three
parameters. Shrink the box so its derivatives, after applying
the inverse matrix, are within $1/2$ of the identity. This
persists for the rescaled models by $C^1$ convergence, using
strict margins. Integrating on segments gives a uniform lower
Lipschitz bound. At every witness this three-component
residual is $O(\mu/s)$ because all four physical position
changes are $O(\mu)$. Thus within a box the three parameters
of any two witnesses differ by $O(\mu)$ in physical units.
Eventually all witnesses are in the boxes by compactness.

In each nonempty box take one witnessing square as reference
at each stage. Subtract its four positions from the
corresponding vertices and divide by $\mu$. Each arm
neighborhood now has bounded extent in parameter and position.
Only boundedly many slots can meet it since their widths are
bounded above and below in these units and the interiors are
disjoint. This uses no bound on their number on the much
larger $s$ band. Pass to one common subsequence so the boxes
in use, ordered slot lists, frames and limits of all center
and scale data are fixed. For each lap count take a constant
or a divergent subsequence.

## 4. Which tracks can carry the directions?

The reference tuple was itself a square, so in these coordinates
the square equations hold exactly. The uncoiled model converges
on the bounded windows to straight lines after extracting
base points, by the same $C^1$ convergence. Every limiting
position of the remaining corner belongs to the following
countable list.

* There is the model line, including straight exits.
* In a converging module frame, bounded spiral times give
  pieces of $U$ or $V$, and bounded terminal times can also
  give a straight join. Vanishing roundings add at most their
  limiting endpoints.
* Diverging times give a unit circle in the module frame,
  also for terminal joins or caps at diverging times. These
  circles come only from slots with divergent lap counts.

Take limits along the direction meshes. Every direction occurs.
One box and one choice of tracks, marked slot and two retained
slots therefore account for uncountably many directions. This
does not require the witness sets at any stage to be connected.
By [A324 §§1–4](circlepackets.md), there are three moving
circular positions and a fixed point, or four moving circular
positions. In the former case the point may itself lie on a
circle. The moving centers, together with the fixed point
when present, satisfy the square equations in the reference
coordinates.

**A collapsed box is impossible.** In this case all reference
vertices differ by $O(\mu)$ in physical units. Indeed the
collapsed triple consisting of three copies of the marked
model center has zero residual with that center fixed. The
lower bound in §3 compares every witness in the box to it.
Thus in ordinary coordinates about this center in units of
$\mu$, all the slot centers converge to a common straight
line. Adding back the bounded reference square preserves
the square equations. At least two of the moving centers
are different, since the three designated circular sites
belong to distinct slots with a positive lower bound on
separation and at most one site is fixed. This separation
follows by projection along the common tangent on the
$O(\mu)$ interval. A positive square cannot have three
collinear vertices.

**A positive box cannot have a fixed site.** In such a box
the four neighborhoods are physically separated on scale $s$.
If one site is fixed, the three moving sites have distinct
slots with diverging counts and limiting radii in the ratio
$1:\sqrt2:1$. Add the limiting square of centers and fixed
point, multiplied by $\mu$, back to each reference square.
This gives reference squares for [A322 §2](fixedcornercaps.md)
with center errors $o(\mu)$ and sides much larger than $\mu$.
The fixed position is approached within $o(\mu)$ by an old
point. Indeed a marked or additional open cap point is that
close to an old endpoint by the diverging cap times, and
every other point is already old. Its parameter is comparable
to $s$. This contradicts A322 §4, which forces parameter
$o(\mu)$ in this situation. For this argument choose a
subsequence realizing just one of the directions in the
fixed-point family.

There remain four moving circles in a positive box. Adding
the square of their limiting centers back to each reference
square as before gives the required $o(m)$ accuracy since
$m$ is comparable to $\mu$. The identity of squared moduli
on opposite diagonals of the rotating tuple gives (1).

## 5. Dense slots at the first opposite-spiral rate

Take the model asymptotics of [A317 §1](spiraldetour.md),
with the model and decorated patch simple and square-free.
Suppose for constants $a>0$, $p>1$ common to both arms that
$$
                   \mu_i=(a+o(1))s_i^p                         \tag{2}
$$
and take the small roundings of §1. Then **turn-calm tails
exist**, with arbitrary lap counts, either handedness and no
density or phase drift condition on either arm.

Indeed [A316](criticalspiral.md) gives hypothesis 1 for the
first opposite-spiral rate. Hypothesis 2 holds by (2). Suppose
the four slots above exist and let $t_j$ be their limiting
parameters in absolute value in units of $R$. These are
positive and distinct. On the limiting arms the distance to
zero is proportional to $t_j$. Hence
$$
              t_X^2+t_Z^2=t_Y^2+t_W^2.
$$
But (1) divided by $a^2 R^{2p}$ gives the same equality with
exponent $2p$. Two positive numbers of given sum have strictly
increasing sum of $p$th powers as their absolute difference
increases, by strict convexity. Thus the two unordered pairs of
squared parameters agree, contradicting distinctness.

This also works for uniform sufficiently small relative errors
in (2) for each fixed $p>1$. After normalizing the largest
parameter to one, there are only finitely many ordered
parameter patterns by A316. The absolute difference in the
$2p$ identity has a positive minimum over them. A sufficiently
small relative error cannot close that gap.

For instance $p=2$ allows the entire range
$.9a s_i^2\le\mu_i\le1.1a s_i^2$ on both arms. Use
$A,B,C,D$ of A316, with $|A|=1$. Its enclosures give
$.658<|B|<.659$, $.300<|C|<.301$ and $.810<|D|<.811$.
The normalized difference in (1), using the diagonal of
$A,C$ first, has lower limit at least
$$
       .9^2(1+.300^4)-1.1^2(.659^4+.811^4)>.06 .
$$
The [finite checks](../test_strandcaps.py) also bound this
margin directly using the A316 interval computation.

Sections 6 and 7 below handle a further case where the limiting
balance alone gives no contradiction. The comparability in §1 excludes arbitrarily different scales
on one band. The balance test can also fail for comparable
radii, for example if all four are asymptotically equal.
The argument makes no assertion that such data are realized
by a square-free connected decoration. The unrestricted
question in L340 remains open.

## 6. How accurate must the match be?

There is a stronger restriction away from a singular case.
Take a sequence of four-slot matches from §1 and use $m$ as
length unit. Put $\rho_j=\mu_j/m$ and let $e$ be the vector of
the four physical centers divided by $m$, projected orthogonally
onto $S^\perp$, where $S$ is the space of oriented square
tuples of A312. Use $\epsilon=(1,-1,1,-1)$ and put
$$
 D=\|e\|+\left|\sum_j\epsilon_j\rho_j^2\right|,\qquad
 N=\min_j N_j .
$$
We already have $D\to0$, $N\to\infty$. Write the limiting
offset square as $q_j=M+i^j v$ with $j=0,1,2,3$ in order.
Suppose $|M|\ne |v|$. Then
$$
                    D=O(f(\pi N/2)),\qquad
                    f(t)=\exp(-100 e^t).                       \tag{3}
$$
This uses only the old slots. It does not need control of
the relative sizes of two exponentially small rounding charts.

**The two choices of offsets.** There are two complex-linearly
independent square tuples with these limiting moduli. Exchange
the magnitudes of $M,v$ while preserving their phases and
$\bar M v$. If one is zero exchange the zero and nonzero
magnitudes directly. The two resulting coefficient pairs are
independent since their magnitudes have different ratios.
Call either tuple $q$.

At $q$ the only square velocity tangent to all four centered
circles is common rotation. Indeed the four squared moduli
determine $|M|^2+|v|^2$ and $\bar M v$ by adding and subtracting.
Their differentials determine those of $|M|^2,|v|^2$ separately
because the two numbers are distinct and their product is
$|\bar M v|^2$. Constancy to first order therefore permits
just common rotation, also when one vector vanishes, by
differentiating $\bar M v$. In particular fixing any one
argument leaves three independent columns for the other
three angular variables in the square residual.

Suppose contrariwise that $D/f(\pi N/2)\to\infty$ after
extraction. Divide $e$ and $\sum\epsilon_j\rho_j^2$ by $D$
and take limits $E,b$. Then $\|E\|+|b|=1$. For one of the two
tuples $q$ and some angle $\theta_*$ we have
$$
     b+2\operatorname{Re}\sum_j
          \epsilon_j\overline{\exp(i\theta_*)q_j} E_j\ne0 .    \tag{4}
$$
Otherwise averaging gives $b=0$ and varying the angle gives
complex orthogonality of $E$ to both sign-weighted tuples.
Multiplying by the alternating signs takes $S$ onto
$S^\perp$, as is seen on the two vectors $(1)_j,(i^j)_j$.
Thus $E=0$, impossible. Denote the sign in (4) by $\sigma$.

**Run an old strand.** Choose the runner $k$ with
$\epsilon_k=-\sigma$. Use its preserved $U$ strand from
$t_0$ given by $f(t_0)=\sqrt D$ to a time
$t_1\in[\pi N/2,\pi N/2+2\pi]$. Its direction in the physical
frame sets the common rotation angle $\theta$ by the direction
of $\exp(i\theta)q_k$. Choose $t_1$ so $\theta=\theta_*$
modulo $2\pi$ at the end. These times are ordered and $t_0$
tends to infinity. Either handedness works.

On the other three intact old strands use arguments of
$\exp(i\theta)q_j$ plus small errors to be solved for.
Take lifts in their module frames, reversing for reflections
and adding a single multiple of $2\pi$ for each. The needed
ranges have length at most $\pi N/2+2\pi+2$ including a
fixed small box of errors. They fit inside
$[\pi N,1.9\pi N]$ with a whole turn to spare for the placement.
There are no lap switches. The three radial excesses are
uniformly $o(D)$, with angular derivatives tending to zero.

Let $p$ denote the actual offsets from the four centers in
units of $m$. Project $e+p$ onto $S^\perp$, and there drop
the component along $n=(\epsilon_j\exp(i\theta)q_j)_j$.
The three remaining equations can be solved continuously in
the three angle errors, which are uniformly $o(1)$. Indeed
the ideal three columns are perpendicular to $n$ and have
rank three as above. Rotate back by $-\theta$ so the ideal
derivative is constant. The equations in the angle errors
are uniformly $C^1$ close on a small fixed box to the ideal
circle equations. Multiplying by the inverse derivative gives
a contraction for the correction map there, uniformly for
the whole time interval. Local uniqueness gives continuity.

We now have $e+p$ in $S$ plus a multiple of $n$. The last
equation can be taken to be
$$
                   \sum_j\epsilon_j|e_j+p_j|^2=0 .             \tag{5}
$$
Indeed it vanishes on $S$ and its derivative along $n$ at
$\exp(i\theta)q$ is $2\|q\|^2>0$. Along each such normal
line near the rotating tuple the only zero is the projection
to $S$. At $t_0$ the left side of (5) has leading term
$2\epsilon_k\rho_k^2\sqrt D$, all other terms being $O(D)$.
At $t_1$ division by $D$ gives (4) in the limit, since even
the runner's radial excess is now $o(D)$. The signs disagree.
A zero is an old square. Its side is positive by the separation
of the slots on the $R$ scale. This contradiction proves (3).

The assumption $|M|\ne |v|$ is needed for this argument.
At equality the two choices used in (4) coalesce and the
three-angle inverse can fail.

## 7. Radii close to a linear law

Here is a case where the limiting balance holds exactly,
so §5 alone gives no contradiction. At the same first
opposite-spiral rate, write $d_i=|c_i|$ for the distance of
the slot center from the tip and suppose, for common
$a,\beta>0$,
$$
       \mu_i=\frac{a d_i}{L_i^\beta}\big(1+o(1/L_i)\big),
       \qquad L_i=\log(1/d_i).
$$
Keep the shrinking roundings. These slots also give turn-calm
tails at arbitrary density on both arms.

First modify the test of §§2–4 to leave every slot with
$N_i\le s_i^{-1/2}$ intact at every stage. The lengths so
retained are summable. The cost on $h\le s_i\le 2h$ is
$O(h^{1/2})$ by disjoint model slots. Each tail still has finite
length, and the changed slots are a subset of those considered
before. At each fixed menu, any sequence of witnesses for a
positive lower bound on $|B|$ still has comparable parameters
by §2. On that band the additionally retained slots cost at
most $O(s^{-1/2})$ in the **partial** turn terms and
$O(s^{3/2})$ in the corresponding depth terms for the
primitive, since their scales are $O(s)$. Whole turns between
slot ends still cancel. Multiplying the turn error by the
largest squared radius gives $o(1)$. Thus the matching proof
of A319 still needs two deep partners among the other retained
slots, of radius greater than the threshold. Choose thresholds
for successive finite meshes after taking these estimates into
account.

**A shorter fourth coil.** Three of the four moving sites
in §4 now have at least $R^{-1/2}$ turns. The fourth need
not have that many by construction. We show that it has at
least $R^{-1/2}/4$ eventually. This step uses the exit test
of [A321 §7](matchedcaps.md) with the unequal spiral radii.

In units of the largest slot radius the limiting radii are
$1,|B|,|C|,|D'|$, where $1,B,C,D'$ are the normalized
opposite-spiral square of A316. Use $D'$ to distinguish the
last point from the error in (3). Call this tuple $q$. It
satisfies
$$
 \min |q_j|>.300,\qquad
 ||M|^2-|v|^2|=|\Re C|>.27,\qquad
 |\cos(2\arg(q_j/q_{j-1}))|>.1
$$
for each adjacent pair. For example substitute
$D'=e^{-\theta/\omega-i\theta}$, $B=1+i-iD'$,
$C=B+D'-1$ from A316 with its opposite-arm intervals.
The [interval check](../test_strandcaps.py) uses
$\Re((q_j\bar q_{j-1})^2)$ for the last test.

Suppose the shorter count is below $R^{-1/2}/4$ on a
subsequence. Cycle labels so this runner is $X$. Use $W$
as the missing corner and $Y,Z$ as helpers. Subtract the
nearby center square of §1, so center errors are $o(1)$ in
the chosen units. Rotate each of the two offset patterns of
§6 to have its $X$ direction along the current runner radius.
They are $q_j$ and $i^j\bar q_j$ up to common rotations.
Their $W$ directions differ by an angle whose sine has
absolute value above $.1$, by the adjacent-pair test. Thus
at the straight exits of $X$, one pattern has absolute normal
component above $.049$ in unit direction against the $W$
exit line. The same pattern works at both antipodal exits.

Follow the old $X$ arc from straight radius $1+\delta$ on
one exit to the same radius on the other in its **own** units,
with $\delta=10^{-8}$. Its radius throughout differs from one
by at most $\delta$ for late slots, by the shrinking roundings
and $f(2)<10^{-100}$. Solve $X-(1-i)Y-iZ=0$ on true helper
turns near the chosen pattern. For clarity, in the frame
rotating with the runner the ideal two-angle derivative has
columns $-i(1-i)q_Y,q_Z$ up to the common rotation, using
the chosen tuple. The absolute determinant is
$||M|^2-|v|^2|>.27$ by expansion. Its inverse has maximum
row sum below $12$. The true derivative on an angle box of
radius $10^{-5}$ differs by less than $4\cdot10^{-5}$ in
maximum row sum, by convergence of the helper turns to circles.
The residual at the center is less than $2\delta$ in maximum
norm eventually. Thus subtracting the residual times the
inverse gives a contraction into this box. There is room for
single lifts on both helpers, since each has at least four
times the runner's count and that count tends to infinity.
Use a middle half of its turns and the argument range of
A321 §7. These choices work for both handednesses and give
a continuous solution throughout.

The completed $W$ stays within $10^{-4}$ of its rotating
target in common units by $W=X+Z-Y$. In its own units it
therefore stays inside radius $1.01$, with the two endpoint
directions on opposite sides of the exit line. Both endpoints
are outside radius $1+.02\delta$ in those units. Indeed in
common units the increase of the squared radius at each end
over the limiting $W$ squared radius is
$(2\delta+\delta^2)|q_X|^2+o(1)$ by the square identity.
Center and size errors tend to zero. Beyond radius
$1+.01\delta$ the old $W$ arc has only straight exits.
The crossing in A321 §7 therefore produces an old square,
a contradiction.

**Apply the height bound.** We have $N\ge R^{-1/2}/4$ and
the nonsingularity in §6, independent of the common change
of normalization. Thus (3) gives $D=o(1/L)$ with
$H=\max d_j$ and $L=\log(1/H)$, since $H$ is comparable
to $R$. Put $x_j=d_j/H$. They limit to the distinct normalized
spiral radii. The center estimate gives
$\sum\epsilon_j x_j^2=o(1/L)$ by comparison to the nearby
exact square. The radius estimate gives
$$
 o(1/L)=\sum_j\epsilon_j
 \frac{\mu_j^2}{a^2H^2 L^{-2\beta}}
 =\sum_j\epsilon_j x_j^2+
 \frac{2\beta}{L}\sum_j\epsilon_j x_j^2\log x_j+o(1/L).
$$
The second alternating sum has nonzero limit by strict
convexity of $u\log u$ on the two distinct pairs of equal
sum, now with $u=x_j^2$. This contradiction establishes
the claim. A relative error merely tending to zero in this
last radius law need not preserve the term of order $1/L$.
