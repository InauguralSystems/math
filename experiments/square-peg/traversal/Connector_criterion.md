# Which connectors can miss an observer?

**Proof drafts and exact arithmetic controls.** A connector is a continuous path from one boundary point to another. It may go outside. The square peg problem remains unresolved here.

Use a counterclockwise Jordan parametrization $\gamma$, its interior $\Omega$, and the open cylinder $A=(\mathbb R/\mathbb Z)\times(0,1)$. At $a=(t,u)$ put $P=\gamma(t)$, $Q=\gamma(t+u)$, $d=Q-P$, $R=P+id$, $S=Q+id$. A strict base has $R,S\in\Omega$. A weak base allows $R,S\in\overline\Omega$. Only the corners have these constraints.

## 1. One normalized shape

Choose $z\in\Omega$ and a continuous path $K$ from $0$ to $1$ after seeing the curve. Use $P+dK$ on every base in a specified set $E\subset A$. The miss condition is exact. The points 0 and 1 must belong to the same path component of

$$
\mathbb C\setminus W_z(E),\qquad W_z(E)=\{(z-P)/d:a\in E\}.
$$

Indeed, membership in $W_z(E)$ is exactly a hit. The image can identify distinct bases. Even if it contains an entire separating graph, the graph need not lift to a path of bases.

| Curve | Test | Result |
|---|---|---|
| [Capped spiral](L12_joint.md) | Straight base, then a bent path | Every interior point is on a straight base. A bent path gives a certified miss. |
| [Narrow arrowhead](Arrowhead_Review.md) | Circular arc, including redraws | One fixed connector misses a whole observer box. See §2. |
| [Interleaved notches](Comb.md) | All continuous normalized shapes, all interior points | A single polygon defeats the universal miss claim, already on strict bases. Its proof uses different physical bases at the joins. |

The last row is a change in quantifiers from the [earlier false join](L12_bit.md). It allows choosing both the observer and the path to suit the curve. It also explains why allowing a more elaborate fixed path cannot by itself solve the problem. See the [offline join viewer](Comb.html) and [rational controls](comb_check.py).

## 2. Positive control with clearance

Take the arrowhead with vertices $(-1,0),(0,6),(1,0),(0,12)$ in this order. Allow a Jordan redraw with a matched parametrization moving each coordinate by at most $\varepsilon=1/2000$. Use

$$
K(s)=\frac{s}{s-(1-s)(15-4i)},\qquad 0\le s\le1 .
$$

Its denominator never vanishes. All weak bases miss **every** $z$ in the closed box $\|z-(0,8)\|_\infty\le\eta=1/1000$ with this connector. The box stays interior by winding invariance. Indeed the upper edge lines have max-norm distance $4/13$ from the center and the lower edges have height at most 6.

**Hit equation.** In the arrowhead notation $P=D,Q=A$. A hit at $0<s<1$ requires

$$
\frac{A-z}{D-z}=\frac{K(s)-1}{K(s)}=(15-4i)\frac{1-s}{s}.
$$

Thus for $X=A-z,Y=D-z$, one must have $H=\det(X,Y)>0$ and $4X\cdot Y-15H=0$. The order of the vectors matters. The endpoints of the connector are on the boundary and cannot hit the box.

**Enclosure.** [The checker](arrowhead_connector.py) reuses the 64 expanded feasibility cells in [the arrowhead review, §2](Arrowhead_Review.md). Each endpoint selects an original edge and each added corner selects one of the two filled triangles. A reference corner lies within $4\varepsilon$ of its triangle by the matched redraw estimate. We omit the old exact-angle cut, which used an unmoved observer. Each bounded convex cell is the convex hull of its extreme points. Triangulate from its leftmost lowest vertex in slope order, including segments and singletons as degenerate triangles.

On each triangle take coordinate ranges of the two endpoints and subtract $(0,8)$. Enlarge each coordinate by $\varepsilon+\eta$ to include the redraw and observer errors. Both test expressions are affine separately in each vector. Their extrema on the two boxes occur among the 16 vertex pairs. Discard a triangle only if $H\le0$ throughout or the other expression has strict constant sign. Otherwise bisect the longest parameter edge. Exhausting the budget fails the check. All comparisons use rational arithmetic.

Of 64 cells, 16 are empty. Of 3,466 terminal triangles, 110 fail the orientation test, 3,321 have strictly positive second expression and 35 have strictly negative second expression. This certifies the miss under the stated enclosures. For comparison, the straight base $(1/3,8)\to(-1/3,8)$ on the original polygon passes through the center and has both added corners strictly inside. The calculation supplies a sufficient margin, with no optimality claim.

## 3. Exact criterion for a connector depending on the base

Let $E$ be **any** subset of $A$. Require a continuous assignment $a\mapsto B_a$ of paths from $P$ to $Q$, in the uniform metric, with diameters tending uniformly to zero at both gap ends within $E$. The following are equivalent.

1. One interior point is missed by all assigned paths.
2. There is a continuous bit $b:E\to\{0,1\}$ and a $0<\delta<1/2$ with $b=0$ on $u<\delta$ and $b=1$ on $u>1-\delta$.
3. An assignment exists that misses the entire interior simultaneously.

Here 1 and 3 are existence statements. The assignment may change between them.

**Proof.** For 1 to 2 close the forward arc by the reversed assigned path and take its winding about the missed point, reduced modulo two. The winding is locally constant. Near zero the whole loop fits inside a disk missing the observer. Near one the complementary loop fits inside such a disk, and the two windings sum to one. The same $\delta$ works throughout $E$ by uniform shrinking, uniform continuity of $\gamma$ and positive observer clearance. This is the argument of [L21](../../../lemmas/topology/L21-connector-coverage.md).

For 2 to 3 use

$$
B_{(t,u)}(s)=\gamma\big(t+s(u-b(t,u))\big).
$$

The bit selects the forward arc or the reverse complementary arc. Local constancy gives continuity, and the prescribed end values ensure uniform shrinking. Every path lies on the boundary. The implication from 3 to 1 is immediate. $\square$

**Consequence.** Once shape can depend on the base, choosing a better observer cannot change existence. The entire missing information is a continuous choice separating the two ends. Computing that choice can require information about the full curve.

### A bounded normalized alternative

Statements 1 and 2 remain equivalent even if the paths in 1 must satisfy $\operatorname{diam}B_a\le C|d|$ for some finite curve-dependent $C$. Given a bit and fixed $z$, lift the argument of $\gamma(t)-z$ to $\phi(t)$ with $\phi(t+1)=\phi(t)+2\pi$. Put $\theta=\phi(t+u)-\phi(t)-2\pi b$. Join the two points in polar coordinates about $z$ by linear interpolation of the radii and a turn $s\theta$. This formula is continuous, independent of the lift, and stays at distance at least $\operatorname{dist}(z,\Gamma)$ from $z$.

Near either end $\theta\to0$ uniformly. For $|\theta|\le\pi$ and radii $r_0,r_1\in[m,M]$, $m>0$, the chord identity gives $|d|\ge 2m|\theta|/\pi$ and $|r_1-r_0|\le|d|$. Path length is at most $|d|+M|\theta|$. On the remaining compact gap band the endpoint distance has a positive lower bound by injectivity and every path has diameter at most $2M$. Thus a finite uniform $C$ works. This version avoids the specified point. The boundary version avoids all interior points with no relative length requirement.

**Cusp control.** Statement 3 can fail with the added relative diameter bound. Take $\Omega=\{(x,y):0<x<1,\ |y|<x^2\}$ and restrict $E$ to the bases $P=(t,t^2)$, $Q=(t,-t^2)$, $0<t<1/4$. The two added corners $(t+2t^2,\pm t^2)$ are strictly inside and have equal depth by reflection. The forward arc through the tip shrinks near collapse, and its gap is bounded away from 1 by continuity up to $t=1/4$. Thus the constant zero bit works on this subset. A path missing the entire interior must cross $y=0$ at $x\le0$ or $x\ge1$. Its diameter is at least $t$ while $|d|=2t^2$. The ratio diverges. This leaves avoidance of one chosen interior point with bounded relative diameter intact.

## 4. Where uniformity enters

For the open strict set $E$, the bit exists exactly when **some** $\delta$ has no component meeting both indicated collars. Necessity follows by connectedness. Conversely, components are open in $E$. Assign zero to those meeting the lower collar and one to all others. This works also for an open subset of strict bases. For the full weak set, append the two collapsed circles and use the compact separation argument of [L19](../../../lemmas/topology/L19-exterior-separation.md). A bit extends constantly to the end circles, and a clopen separation of those circles supplies uniform collars by compactness.

The difference between “one component for every scale” and “a component at each scale” matters. In the abstract cylinder take the union, for $n\ge3$, of the open rectangles

$$
1/(n+1)<t<1/n,\qquad 1/n<u<1-1/n.
$$

Every fixed component stops short of both ends. For any proposed $\delta$, one rectangle reaches both collars, so no such bit exists. This is a logical control for open sets. No realization as the strict set of a Jordan curve is claimed.

**Remaining question.** The comb disproves universal omission for fixed normalized shapes. The bit criterion reformulates adaptive omission. The [depth-direction test](Depth_directions.md) asks for the bit on a smaller subset, including the equal-depth locus alone. We have no construction of such a bit for arbitrary Jordan curves.
