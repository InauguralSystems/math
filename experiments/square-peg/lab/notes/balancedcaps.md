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

The comparability in §1 excludes arbitrarily different scales
on one band. The balance test can also fail for comparable
radii, for example if all four are asymptotically equal.
The argument makes no assertion that such data are realized
by a square-free connected decoration. The unrestricted
question in L340 remains open.
