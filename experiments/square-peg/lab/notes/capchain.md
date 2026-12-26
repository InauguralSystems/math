# Nested odd arcs at every small radius

Status: Proof draft

Assume no inscribed square has all four corners good. Let $K$ be the Jordan disk with interior $\Omega$, trace $\Gamma$ and positive period-one traversal $\gamma$. Use the contact integer $M$ and arc difference $\mu$ of [L178](contactlift.md), with odd lap sum. Use the full angular reading of [L181](midarc.md) for compatible observers.

Fix a deep point $U\in\Omega$ and write $d$ for boundary clearance. There exists a single point $X_*\in\Gamma$ which is **not** a disk contact with the following property. At every sufficiently small radius $r>0$ there is a positive contact arc $I_r=[A_r,B_r]$ with $X_*\in I_r^\circ$ and $\mu(I_r)$ odd. These arcs are nested, smaller at smaller radii, and their mesh tends to zero. The two endpoints are contacts of the same open interior disk of radius **exactly** $r$, with center $O_r$ in the closure of the component of $\{d>r\}\cap\Omega$ containing $U$. Its open chord $A_rB_r$ cuts off a small Jordan cap bounded by the arc and this chord. The center sits on the chord or on the other side of it.

On each of these arcs all four necessary tests of [L182](capwidth.md) hold. No assertion about continuity of the chosen centers in $r$ is needed.

## 1. Accessible contacts

For $0<r<d(U)$ let $W_r$ be the component of $\{d>r\}\cap\Omega$ containing $U$. Set
$$
 C_r=\{X\in\Gamma:\ |X-P|=r\text{ for some }P\in\overline{W_r}\}.
$$
These sets are compact. They increase as $r$ decreases. Indeed, at a contact $X$ with center $P$, the clearance on $[X,P]$ equals the distance from $X$. For $0<s<r$, $P$ lies in $W_s$ by approximation from $W_r$. Moving inward from $X$ to distance $s$ along the radius gives a center in $\overline{W_s}$. Also every disk contact belongs to $C_r$ for all sufficiently small $r$, by joining its center to $U$ by a compact path in $\Omega$ and applying the same argument. Since contacts are dense, the longest complementary clock gap tends to zero. We use only small radii for which there are at least three contacts and all gaps are short.

On $C_r$ the integer $M$ in a local clock lift is locally constant. Indeed, for $X_j\to X$ in $C_r$ one may pass to a subsequence of centers $P_j\to P$, the latter a radius-$r$ center at $X$. The short segment from $P_j$ to $P$ has clearance tending uniformly to $r$ and $|X_j-Z|/d(Z)\to1$ uniformly along this segment. The full angular reading at $P$ applies to the short arc between $X_j,X$ by L181 §2. Its degree is zero by L181 (2) since the whole arc lies within $\sqrt3r$ of $P$. This proves local constancy by contradiction on any sequence with unequal integer values.

## 2. Every missing interval comes from a single disk

By Jordan–Schoenflies choose a closed disk chart $\Phi:K\to\overline{\mathbb D}$ with $\Phi(U)=0$ and $\Phi(\gamma(t))=e^{2\pi i t}$. One can adjust the image of the interior point by a homeomorphism fixed on the boundary. As $d(P)\to0$ all nearest clocks to $P$ are uniformly close on the circle to $\arg\Phi(P)/(2\pi)$. Fix $r$ so small that on $d(P)\le2r$ the difference is below $1/12$ of one turn. Also any clock arc lying within $1/12$ turn on either side of one clock is contained in a chart semicircle, so the arc is unambiguous. For the chord arguments below shrink $r$ further so any two trace points within $2r$ have shorter *clock* arc of physical diameter $<d(U)/4$. This is possible by the two moduli of continuity of the traversal and its inverse.

Let $(A,B)$ be a complementary interval of $C_r$ and choose a clock $x$ in it. Take loops in $W_r$ winding once about $U$ with clearances tending uniformly to $r$. Here is an elementary construction even at an irregular level. Approximate signed distance uniformly to error $\epsilon$ on a large polygonal box by a continuous piecewise linear interpolation on a fine triangulation. Choose a value in $(r+2\epsilon,r+3\epsilon)$ missing all vertex values. The level is a finite union of disjoint simple polygonal loops. The outer boundary of the open superlevel component containing $U$ winds once after orientation, is in $W_r$ by approximation from that component, and has true clearance in $(r+\epsilon,r+4\epsilon)$. Send $\epsilon$ to zero.

For sufficiently accurate approximations no nearest contact on the loop has clock $x$, by compactness and $x\notin C_r$. Each loop must have a center with two nearest clocks bracketing $x$ in the short clock interval around its chart angle. Indeed lift the chart angle continuously in turns along the loop. Represent all nearest clocks by their unique lifts within $1/12$ of that angle. If no pair brackets a translate of $x$, all these clocks lie in one common interval $(x+j,x+j+1)$ at each center. The integer $j$ is locally constant by upper semicontinuity of nearest-point sets and the uniform lift convention. This contradicts the unit lap increment. Taking limits gives a center $P\in\overline{W_r}$ of clearance $r$ and two of its nearest contacts $Y,Z$ with their small clock arc bracketing $x$. The ends are distinct and still bracket $x$ strictly because $x$ is missing from $C_r$.

We claim **every point of $C_r$ in this small arc is a contact of $P$**. In particular this holds for $A,B$, as there can be no other $C_r$ point inside their missing interval.

The open chord $YZ$ is an interior crosscut through the disk of $P$. Every point on it has clearance at most $|Y-Z|/2\le r$. The short cap bounded by the chord and the small arc misses $U$ by the diameter assumption and convex hull containment. Hence $W_r$ lies entirely on the other side of the crosscut. Its closure can meet the open chord only at the midpoint of a diameter chord, necessarily $P$.

Use coordinates $Y=(-m,0)$, $Z=(m,0)$, with the small cap locally above the interior of the chord. Write $P=(0,-h)$, $h=\sqrt{r^2-m^2}\ge0$. Indeed if off the chord, $P$ is on the lower side locally as seen by its segment to the midpoint in the disk. Let $T$ be an intermediate $C_r$ point with center $D\in\overline{W_r}$, and suppose $D\ne P$. The open radius from $D$ toward $T$ lies in $\Omega$. Since it starts outside the short cap and ends at its open boundary arc, it crosses the open chord. It cannot touch either endpoint of the chord. Therefore $D=(u,-v)$ with $v>0$ and $T=(x,y)$ with $y>0$, irrespective of folds farther along the cap.

We have $|u|<m$: otherwise the chord crossing is farther from $D$ than one of its endpoints, both of which are at distance at least $r$ from $D$. Next $v^2\ge r^2-(m-|u|)^2\ge h^2$, and $v>h$ since $D\ne P$. Also $|x|<m$, for otherwise $|T-D|>r$ by the same bound on $v$ and $y>0$. Consequently
$$
 |T-D|^2-|T-P|^2
   =u^2+v^2-h^2-2ux+2(v-h)y
   \ge 2m|u|-2ux+2(v-h)y>0 .
$$
This contradicts $|T-D|=r\le |T-P|$. The claim follows. Applying the chord argument once more directly to $A,B$ gives the asserted side of their center as well.

## 3. One point and every radius

For a fixed $r$, the sum of the $\mu$ values over complementary intervals of $C_r$ equals the odd lap increment, with only finitely many nonzero summands. Indeed local constancy on compact contact lifts gives a uniform clock length below which any subarc with both endpoints in $C_r$ has value zero. Choose a finite fine net in $C_r$ including both ends of every gap longer than half that length. Between successive net points there is either one of those gaps or a short interval with zero value, by taking the net sufficiently fine. The same argument inside any arc with endpoints in $C_r$ gives its value as the finite sum over its gaps. No countable additivity is used.

Let $H_r$ be the finite union of closed complementary intervals with odd value. These nonempty compact sets have the finite intersection property. For any finite list of radii, start with an odd interval at the largest, then choose an odd subinterval at the next smaller radius. The summation rule inside the previous interval applies by nesting of the contact sets. Continue down the list. Consequently some $X_*$ lies in $H_r$ for **all** sufficiently small radii $r$.

This point cannot be a disk contact. Otherwise it belongs to $C_r$ for all small $r$ and would have to be an endpoint of each chosen odd interval. Choose any sequence of radii decreasing to zero and let $P_j$ be their common contact centers from §2. After a subsequence the directions from $X_*$ to $P_j$ converge. All late $P_j$ lie inside one fixed earlier tangent disk at $X_*$, since the directions are close and their radii tend to zero. But at the full angular cut $3\pi/4$ a shrinking contact arc with such centers has zero value by the diameter argument of L181: every hit has diameter bounded below, and no middle vertex can approach $X_*$. This contradiction excludes the endpoint case. Thus $X_*$ lies in the unique open gap $I_r^\circ$ of $C_r$ there. The resulting intervals are nested and shrink by §1.

## 4. Checking a proposed gap

The crosscut argument also gives a finite certificate at an arbitrary radius below $d(U)$. Supply a center $P$ of clearance $r$ reached from $U$ by a path of clearance strictly above $r$ except at its final point. Take two consecutive contacts of $P$ and suppose the cap of the intervening arc misses $U$. Then this open arc is a gap of $C_r$. Indeed the chord separates the cap from $W_r$ as in §2. Any intermediate accessible contact must be another contact of $P$, contrary to consecutiveness. This implication uses no square exclusion.

The [checker](../CAPCHAIN.md) verifies such paths and nesting with exact rational data on polygons. For the [triangle](../examples/capchain.json) and the marked clock zero, the four centers give radii $6,3,3/2,3/4$ and the lifted contact intervals are
$$
           [-k/25,k/25],\qquad k=8,4,2,1
$$
in units of one clock step per edge. All four arcs fail the strip test of L182. A separate example has a diameter chord across a neck. The disk at the neck is accessible, while a proposed larger disk on the far side fails the strict path test. The computations check the geometry of these certificates only.

Thus a sufficient square condition is that every noncontact point has arbitrarily small radii at which its gap fails some L182 test. A gap is unambiguous since the open complement of $C_r$ contains every noncontact. This leaves open the existence of a chain passing all the tests.
