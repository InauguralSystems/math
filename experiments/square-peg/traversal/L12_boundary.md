# L12 | What happens at a boundary contact?

**Working proof note · 25 December 2026**

A single contact can join two globally separate families of strictly eligible chords. The winding numbers survive the merger. The first result below gives a necessary geometric condition for any failure to replace a weak crossing by a strict one. The second rules out even weak crossings for a class that includes infinitely winding tips. A faster spiral defeats the second test, yet a different certificate still excludes the crossing.

These results leave the general Jordan-curve case unresolved. The elementary computations are reproducible. The topological arguments are written proofs for review, without a claim of formal verification or priority.

## 1. Which connection are we excluding?

Let $\gamma:\mathbb R/\mathbb Z\to\mathbb C$ be a counterclockwise Jordan parametrization. Write $\Omega$ for the bounded open domain. At a point $(t,g)$ in the closed cylinder, define

$$
P=\gamma(t),\quad Q=\gamma(t+g),\quad
R=(1-i)P+iQ,\qquad S=-iP+(1+i)Q.
$$

The square in cyclic order is $P,Q,S,R$. The two base endpoints are on the curve. Neither the base nor any other segment is required to stay inside. At gap zero and gap one the two endpoints coincide. These represent different ends of the cylinder because the forward boundary arc has respectively covered none or all of the curve.

| Set | Condition |
|---|---|
| Strict set $E$ | $0<g<1$ and $R,S\in\Omega$ |
| Weak set $K$ | $0\le g\le1$ and $R,S\in\overline\Omega$ |
| Single contact | $0<g<1$, one added corner on the curve, the other strictly inside |
| Double contact | $0<g<1$, both added corners on the curve, already an inscribed square |

A **strict sweep** is a path in $E$ whose gap tends to zero and one at opposite ends. A **weak crossing** is a connected subset of $K$ meeting both collapsed end circles. The latter need not be a path. We can take its closure since $K$ is compact.

A square-free curve would have a strict sweep by [Hugelmeyer, proof of Theorem 1, p. 6](https://arxiv.org/pdf/2301.01340#page=6), before the outward perturbation. Its closure would give a weak crossing. The converse implication from weak crossing to strict sweep is a separate question. Even a complete repair theorem alone would still leave strict sweeps to exclude.

## 2. What would have to fail at a single contact?

**Proposition A.** Suppose there is a weak crossing and no strict sweep. Then there is a noncollapsed double contact or there is a single contact with the following property. In every neighborhood of its ordered base endpoints one can find two distinct ordered pairs $(P_1,Q_1),(P_2,Q_2)$ on the boundary for which

$$
\begin{aligned}
R\text{ touches} &\quad\Longrightarrow\quad Q_2-Q_1=(1+i)(P_2-P_1),\\
S\text{ touches} &\quad\Longrightarrow\quad P_2-P_1=(1-i)(Q_2-Q_1).
\end{aligned}
$$

In the first case the pairs have the very same image under the corner map $R$. In the second they have the same $S$. Both short displacements are nonzero and can be arbitrarily small. The common image need not be the original contact point. No eligibility of these two nearby pairs is asserted.

**Local argument.** If the map $(t,g)\mapsto R$ is one-to-one on some neighborhood of a single $R$ contact, it is a local homeomorphism. Indeed, restrict it to a small closed parameter disk. The image of the boundary is a Jordan loop. Every point in the bounded complementary domain must be in the image by winding, since otherwise the loop contracts off that point over the disk. The disk interior is connected and misses the loop by injectivity, so it maps exactly onto that domain. Compactness gives continuity of the inverse on the closed image.

The other corner remains strictly inside nearby. A [Jordan–Schönflies chart](https://www.math.stonybrook.edu/~mlyubich/Archive/Topology/Jordan.pdf) at $R$ now pulls back to a neighborhood with $K$ on a closed half-disk and $E$ on its open side, relative to the chart. Such neighborhoods can be chosen arbitrarily small, with a path-connected strict part dense in their weak part. The same holds with $S$ in place of $R$. Failure of local injectivity gives the displayed identities by subtraction. Multiplication by $1\pm i$ rotates by $\pm45^\circ$ and multiplies length by $\sqrt2$.

**Global argument.** The issue is to obtain one genuine path with the correct limits, even if the given connected set has no path through it. Here are details.

1. Collapse the two end circles separately to two points $x,y$. This makes a compact metric quotient, a sphere. Work in the image of the compact weak crossing. Take a compact connected subset $M$ minimal among those containing $x,y$. Such a subset exists by the nested intersection property and Zorn's lemma.
2. $M\setminus\{x,y\}$ is connected. Otherwise a separation into two pieces, with both endpoints reattached to each, gives two proper compact subsets. In neither can $x,y$ belong to the same connected component by minimality. Separate the endpoints in each by relatively clopen sets. The two separations agree at their only overlap $\{x,y\}$ and glue to disconnect $M$. The same reasoning, or adjoining one endpoint to the connected remainder, gives connectedness when just one endpoint is removed.
3. At the lower end take a nested sequence $M_j$ of subcontinua containing $x$, lying in $g\le 2^{-j}$, and reaching $g=2^{-j}$. To pass to the next level, truncate the preceding continuum by that closed sublevel set. The component of $x$ in the truncation meets the new level. Otherwise a relatively clopen neighborhood of $x$ missing the level would disconnect the preceding continuum. Minimize inside this component between $x$ and a point on the level. Thus $M_j\setminus\{x\}$ is connected by step 2. Do the same at $y$ with $1-g$.
4. Assume all noncollapsed points of $M$ are strict or have the local charts above. In any open band containing a connected piece of these points, each point has a uniquely determined nearby path component of $E$ within the band. This follows by taking arbitrarily small charts with path-connected strict part dense in their weak part. Overlapping charts at a weak point share a strict point. This component assignment is locally constant, hence constant on the whole piece.
5. Apply step 4 to $M_j\setminus\{x\}$ in $0<g<2^{1-j}$, starting at $j=2$. The corresponding strict path components are nested because the pieces are nested and the bands shrink. Choose one strict point in each and join it to the next within its component. Concatenation tends to gap zero. Construct the other tail symmetrically. The two initial points can be joined in $E$ by step 4 on $M\setminus\{x,y\}$. This is a strict sweep.

For the clopen statements, in a compact metric space the component of a point is the intersection of its classes under finite chains of jumps shorter than $1/n$. Each class is clopen. Their nested intersection is connected since otherwise sufficiently small classes would be confined to two positively separated neighborhoods yet admit chains between them. Compactness also lets one separate an entire disjoint closed set from that component by one such class.

This proves Proposition A. **The implication is one-way.** Repeated corner values can occur even when there is a strict route. For example, inside the positive sector in the next calculation, the two pairs with $(u,v)=(2h,h),(h,-h)$ have a common $R$ and are connected within that sector for small $h>0$.

## 3. A single contact with no possible strict detour

Take this counterclockwise polygon, closing the list at its start.

$$
(-1,-1),\ (1/4,1/4),\ (3/2,-1),\ (3/2,-1/2),\ (1,0),\
(2,1),\ (2,2),\ (0,1),\ (-1,3/2).
$$

It lies in $-1\le x\le2$, below the roof $y=1+|x|/2$. On two boundary patches put $P=(u,u)$ and $Q=(1+|v|,v)$. Direct substitution yields

$$
R=(2u-v,1+|v|),\quad S=(1+|v|-v+u,\ 1+v+|v|-u).
$$

Near $(u,v)=(0,0)$ the second corner stays strictly inside. The first is strictly inside precisely when $2|v|<|2u-v|$. There are two strict sectors. On $v=0$, $-1/10\le u\le1/10$, all chords are strict except at $u=0$ where $R=(0,1)$ touches and $S=(1,1)$ stays inside. The two symmetric pairs with $v=\pm h$, $u=3h/2,h/2$ respectively, have identical $R=(2h,1+h)$ on the roof. This realizes the exact return relation.

**No detour anywhere.** In the full chord cylinder take the closed rectangle of endpoint parameters $-1\le u\le0$, $-1/2\le v\le1$. The two endpoint arcs are disjoint, so the rectangle is embedded. Its boundary has just one weak chord.

| Wall | Reason |
|---|---|
| $u=0$ | $R=(-v,1+|v|)$ is above the roof unless $v=0$. |
| $u=-1$ | $R_x\le-3/2$. |
| $v=1$ | $R_y=2$ while $R_x\le-1$, outside the polygon. |
| $v=-1/2$ | The only possible roof contact is $u=-3/4$, giving $R=(-1,3/2)$ and $S=(5/4,7/4)$ strictly above its roof height $13/8$. |

The negative branch starts inside the rectangle and the positive branch outside. Removing the single contact separates them even in the weak set. This disproves unrestricted repair of a contact between two strict families. The polygon does **not** have a weak end-to-end crossing, as the next argument proves.

### A sharper diagnostic on smooth patches

Suppose the boundary has regular $C^1$ parametrizations near both base endpoints and the single touching corner. Use independent local parameters for $P$ and $Q$. At an $R$ contact take a local $C^1$ defining function positive inside with nonzero gradient. Compose it with $R$. If either partial derivative is nonzero, the implicit function theorem gives the same half-disk chart used in Proposition A. Thus for a failure of that chart both vectors
$$
(1-i)P',qquad iQ'
$$
must be tangent to the boundary at $R$. In terms of unoriented tangent lines, the line at $Q$ is rotated by $+45^circ$ from the one at $P$, and the one at $R$ by $-45^circ$ from the one at $P$. At an $S$ contact the analogous two tangent vectors are $-iP'$ and $(1+i)Q'$. This test requires all three patches to be regular. First-order tangency alone does not decide whether the strict region splits.

### The same phenomenon with smooth contact patches

Replace the lower part of the construction by the chain $(-1,-1)\to(1/4,1/4)\to(2,-1)\to(2,-1/2)$ followed by $Q(v)=(1+4v^2,v)$ for $-1/2\le v\le1/2$. Continue vertically to $(2,2)$, follow the roof $y=1+x^2/4$ left to $(-1,5/4)$ and close. The descending segment is below the parabolic patch because $20v^2+7v+2>0$.

Near the same contact $R=(2u-v,1+4v^2)$, so the signed vertical clearance is $(2u-v)^2/4-4v^2$. Its gradient vanishes at the origin and the determinant of its Hessian is $-16$, a saddle. It is positive on either side along $v=0$ and negative on either side along $u=0$. The rectangle $[-4/5,0]\times[-2/5,2/5]$ traps one side. On the left $R_x\le-1.2$. On the horizontal walls $R_y=1.64$ and $R_x\le0.4$, so where $R_x\ge-1$ the roof is at most $1.25$. The three active boundary patches are smooth already. The other junctions can be rounded in disjoint small graph charts away from the active patches, using the positive exterior margins on the other walls. The exact finite checker below uses the polygonal version.

## 4. A winding number that survives boundary contact

For a noncollapsed weak chord close the forward boundary arc by the straight return $Q\to P$, giving a loop $C$. For $X=R,S$ set

$$
k_X=\operatorname{wind}(C,X_{\rm in}),
$$

where $X_{\rm in}$ is any sufficiently close interior point, or $X$ itself when interior. This **interior value** matters. An exterior limit could differ.

**Proposition B.** On every Jordan curve both integers are well-defined and locally constant on the noncollapsed weak set, even at double contacts.

**Proof.** Each added corner is at distance $|Q-P|$ from the closed base. Take a small neighborhood of the corner missing the base, with connected interior part. At boundary points a Schönflies chart supplies arbitrarily small such neighborhoods. Interior points of that neighborhood avoid $C$, so their winding agrees. Shrinking gives independence of the chart. For nearby chords the same neighborhood, taken small enough, misses all their bases and still contains the relevant corner. The winding at one fixed interior observer is continuous under this variation and integer-valued. Closing the complementary arc instead gives $1-k_X$ by additivity of winding. $\square$

Consequently, on the noncollapsed part of the minimal continuum $M$ in Section 2, **one fixed pair of integers must reach arbitrarily close to both ends**. For the polygon branches in Section 3 both indices are zero. The entire forward loop is at height at most $1/4$, well below both corners. Matching the indices does not guarantee strict connectivity.

### Exclusion at graph points

A local graph here means a graph of a continuous function in rotated and translated Euclidean coordinates. At such a point take positively oriented coordinates with the interior above the graph and the boundary traversed left to right. For chords shrinking there with $g\to0$, the forward arc is a short graph segment. Both added corners are above the supporting line of the directed base and on or above the graph. Push them vertically upward if needed. Their upward rays miss the forward loop, so both indices vanish.

At $g\to1$ the complementary arc is short. If both forward indices were zero, both complementary indices would be 1. Thus both added corners lie in the closed convex hull of the short arc, since observers outside it have zero winding. Its horizontal projection has exactly the width spanned by $P,Q$, attained uniquely at those endpoints. But $S-R=Q-P$. The added corners would have to be those very endpoints, impossible.

This excludes any weak crossing with a local graph accumulation point at each end, even different points. Compactness supplies accumulation points. Every simple polygon satisfies this test. In particular, a corner with two distinct rays is a graph after a suitable rotation. The next calculation treats tips at which no such graph exists.

### Extension to multiple winding tips

Suppose every point has a local graph chart or is locally, up to similarity, a pair of arms $\pm u\exp(iw\log u)$, $0<u<\varepsilon$, completed by their common tip, where $|w|\le5/2$. Different tips can have different $w$, including opposite signs. No connected compact set of weak chords joins gap zero to gap one.

It suffices to show that for a short arc near such a tip both inward winding indices about the short loop vanish for forward bases, and at least one vanishes for reverse bases. Here the short loop uses the short arc closed by its chord. A corner outside the closed convex hull of the arc has short index zero.

Translate the tip to zero and normalize the larger-radius endpoint to $P=1$. If this requires exchanging the endpoints, reflect as well so the completed corners are exchanged and the forward boundary direction preserved. Write $Q=x+iy$, $r=|Q|\le1$. The arc lies in the unit disk. The added corners are $R=(1-y,x-1)$ and $S=(x-y,x+y-1)$. Inside the closed unit disk, $R$ requires $x,y\ge0$ and they are strictly positive if $r<1$, and $S$ requires $x+y\ge r^2$.

For $w=0$ the arc is straight. Otherwise write $b=|w|$, $a=e^{-\pi/(2b)}<0.534$ and $M=\max_{s\ge0}e^{-s}|\sin(bs)|=b e^{-\arctan(b)/b}/\sqrt{1+b^2}<0.577$. Both maxima increase with $b$, as follows by fixing $bs$. The larger arm is $U(s)=\exp(-s\mp ibs)$. The other endpoint is $\pm U(t)$, $r=e^{-t}$. A second arm in the arc would have radius at most $r$. If $Q$ is the tip then $R,S$ are below both arms. If the endpoints are on one arm with $bt<\pi/2$, all tangents to the short arc have positive pairwise dot products. Projection along the chord is strictly monotone. The hull meets each end support perpendicular to the chord only at its endpoint, excluding both corners.

For $U(s)=e^{-s-ibs}$, first test $R$. For same-arm endpoints in the remaining range, $x,y\ge0$ requires $bt\ge3\pi/2$, hence $R_y\le a^3-1<-M$. On opposing arms $x\ge0$ requires $bt\ge\pi/2$ and shifting $t$ by $\pi/(2b)$ gives $x\le aM$. Thus $R_y\le aM-1<-M$. For $S$ on the same arm, $x+y\le0$ until $bt=\pi$, and later $x+y\le\sqrt2a^2$. This puts $S$ below both arms.

For $S$ on opposing arms we need only the forward short arc. If $bt\ge\pi$ then $x+y\le\sqrt2a^2$ again. Otherwise $y\ge0$ and
$$
x+y=\sqrt2 e^{-t}\sin(bt-\pi/4)\le\sqrt{2a}\,M<0.60.
$$
So $S_y<-0.4$ and $|S|>0.4>a^2$. Take an arbitrarily small inward push $Z$ of $S$. If $|Z|>1$ it is already outside the hull. Otherwise the phase $T=\arg Z-b\log|Z|$ modulo $2\pi$ lies in $(-\pi,0)$ since $P$ travels inward along $U$. Indeed untwisting by $z\mapsto z\exp(-ib\log|z|)$ takes the two arms to the real diameter with the interior below. Then $\alpha=T+b\log|Z|\in(-2\pi,0)$, and $\Im Z<0$ forces $\alpha\in(-\pi,0)$. Move from $Z$ to radius one along the spiral of constant $T$. The angle increases from $\alpha$ to $T$, so this path misses the upper-half-plane chord, and phase excludes either arm. Continue out of the disk. This proves short winding zero.

For $U(s)=e^{-s+ibs}$ the larger arm has imaginary coordinate at least $-a^2 M$ since negative sine requires $bs\ge\pi$. In the remaining same-arm case, $x,y>0$ forces $bt\ge2\pi$ and $R_y\le a^4-1$. Also $x+y\le a$ until $bt=\pi$, and $x+y\le\sqrt2a^2$ thereafter, so $S_y<-a^2M$. On opposite arms, $x,y\ge0$ forces $bt\ge\pi$, and $R_y\le a^2-1<-M$. For $S$ inside the disk, $x+y\ge r^2$ forces $bt>3\pi/4$, hence $r<a^{3/2}<0.391$. Then $S_y\le\sqrt2 r-1<-\max(r,a^2M)$, below both arms.

This proves the assertion at all tips. In this last comparison take $U(s)=e^{-s-ibs}$. At $b=5/2$ the short arc from $1$ through zero to $-U(1.15)$ has diameter at least one, while its chord length is below $0.701$. The diameter shortcut at factor $\sqrt2$ can therefore fail in this class.

### A faster spiral defeats the end test

Now take $U(s)=e^{-(1+5i)s}$. Start at zero and follow $U$ out to 1, the upper unit semicircle to $-1$, and $-U$ back to zero. The twist $z\mapsto z\exp(-5i\log|z|)$ extends over zero and takes the domain to the open upper half-disk. The interior test is $0<|z|<1$ and $\Im(z\exp(-5i\log|z|))>0$. Let $V=\sqrt{26}$, $L=2V+\pi$ and use normalized arclength.

The two families below use **exactly the same first endpoint** $P=U(s)$, $s\ge1/20$.

| Second endpoint | Directed gap | Limit | Winding pair |
|---|---|---|---|
| $Q=U(s-1/20)$ | $Ve^{-s}(e^{1/20}-1)/L$ | 0 | $(0,0)$ |
| $Q=-U(s+1/2)$ | $1-Ve^{-s}(1+e^{-1/2})/L$ | 1 | $(0,0)$ |

For the first family divide by $U(s-1/20)$. The normalized endpoints are $U(1/20)$ and 1. The added corners have radius below $0.8$ and phase $\arg z-5\log |z|$ modulo a turn in $(1.3,1.7)$. The short loop has real coordinate above $0.9$, giving zero windings.

For the second family extend to $s=0$ and divide by $U(s)$. The normalized endpoints are $1,q$ where $q=-U(1/2)$. The added corners $1+i(q-1)$ and $q+i(q-1)$ have radii below 1, negative imaginary parts and phases in $(0.2,0.8)$ and $(0.8,1.2)$. At $s=0$ the entire forward loop lies in the closed upper half-plane, so both windings are zero. Scaling by $U(s)$ preserves phase and decreases radius, keeping both corners inside. The windings remain constant by Proposition B.

Thus both families are strictly eligible, approach the same tip and agree on the winding data. This failure of discrimination does not require any contact.

### Global exclusion on that same fast spiral

Put $m=t+g/2\bmod1$. Join the following lifted $(m,g)$ knots by straight segments, dividing both coordinates by 1,000.

$$
(0,720),\ (130,840),\ (395,580),\ (405,60),\ (601,85),\
(600,274),\ (582,396),\ (798,713),\ (1000,720).
$$

This curve closes on the cylinder. It winds once and **bends back in $m$**, so it need not be a function of midpoint. The companion checker proves that at least one added corner is strictly exterior at every point of the loop.

Here is why that suffices. Embed the cylinder into the plane by $(m,g)\mapsto(1+g)e^{2\pi i m}$. The loop winds once about every point on the inner circle and zero times about every point on the outer circle. Its winding about a moving chord position is constant on a connected set disjoint from the loop. Consequently **no connected weak set joins the ends**, even on this faster spiral. A simple loop is unnecessary.

The certificate encloses each subinterval of the piecewise linear loop. At its midpoint it evaluates the original boundary at $m\pm g/2$ with outward rounding. Across the subinterval each endpoint moves by at most $13.35$ times its parameter change since $L<13.35$. Interval arithmetic propagates those enclosures to $R,S$. It verifies either squared radius greater than one or strictly negative imaginary part after untwisting for at least one of the corners. All eight original segments pass after subdivision into **518 closed intervals** with maximum subdivision depth 9. The loop was chosen experimentally. The interval verification is independent of the sampled map.

The previous, differently capped spiral also passes the weak test. Its existing certified graph has a strictly exterior corner at every point, so allowing boundary contact cannot cross that graph. The previous perturbation bound uses a matched parameter and is specific to that earlier curve.


## 5. What can still be tested on an arbitrary Jordan curve?

### A necessary and sufficient global certificate

**Proposition C.** No weak crossing exists if and only if the open set of chords with at least one added corner strictly exterior contains a closed loop winding once in the cylinder. One can even take a simple polygonal loop in the parameter cylinder.

The winding argument above proves sufficiency. For necessity, partition $K$ into two compact sets $K_0,K_1$ containing the respective end circles. Such a partition follows from the chain argument in Section 2 applied in $K$. The entire lower circle is connected, and its component misses the compact upper circle. For some chain length the lower class misses the upper circle. Use it and its complement.

The continuous function $d(\cdot,K_0)-d(\cdot,K_1)$ is strictly negative on $K_0$ and strictly positive on $K_1$. Approximate it on a fine periodic triangulation of the cylinder by a piecewise linear function with no zero vertex values. Uniform continuity allows an error smaller than half the distance between $K_0$ and $K_1$, so all signs on $K$ persist. Its zero set consists of finitely many disjoint simple polygonal loops in the interior of the cylinder, disjoint from $K$. Indeed, every triangle cut by zero contains a single straight segment and the segments match across edges.

A generic meridian from bottom to top crosses the zero set an odd number of times. Some loop crosses that meridian oddly. Under the planar annulus embedding its winding about the center is odd by the ray crossing rule, and a simple closed curve has winding $0$ or $\pm1$ off its image. Reverse it if needed. $\square$

This sharpens the earlier continuous sign criterion. The search may allow folds in the midpoint coordinate, and every successful loop has a uniform exterior margin by compactness. The statement concerns weak crossings. Failure to find such a loop at a chosen resolution is inconclusive.

### How much of the original boundary must a crossing use?

Take the connected noncollapsed part $M^\circ$ of the minimal continuum in Section 2. The union of its two base endpoint images can miss at most two points of the original boundary.

For any missed point, membership in the open forward arc is constant on $M^\circ$. Two distinct missed points cannot both be always present, since the gap becomes arbitrarily small. Two cannot both be always absent, since the complementary gap becomes arbitrarily small. If there are two, the point always present forces both endpoints to approach it as $g\to0$, and the other forces their limit as $g\to1$.

For instance, if the entire closed domain as seen from a boundary point lies in a cone with aperture strictly below $90^\circ$, neither endpoint can be that point. The two incident sides of the completed square would give perpendicular rays inside that cone. Three such points exclude a weak crossing, regardless of the rest of the curve.

### Two moving interior observers

This is an additional necessary test that makes no regularity assumption. For $O\in\Omega$ let $\Delta_O(t,g)$ be the continuous change of argument about $O$ along the forward boundary arc, retaining whole turns. It varies continuously with $O,t,g$ by lifting the path of directions. Its end values are $0,2\pi$.

Let two interior observers $O_+(u),O_-(u)$ exchange positions continuously over $0\le u\le1$. Every weak crossing must contain a chord with

$$
\Delta_{O_+(u)}=\Delta_{O_-(u)}=\pi
$$

for some $u$. In particular both observers must then lie on its open straight base.

**Proof.** For a chord avoiding the simultaneous event throughout the exchange, put $f=\Delta_{O_+}-\pi$, $h=\Delta_{O_-}-\pi$. The vector $(f+h,f-h)$ stays nonzero. Its final value is the reflection of its initial value across the horizontal axis. A continuous angle lift $\psi$ along the exchange satisfies $\psi(0)+\psi(1)=2\pi N$. Changing the lift changes $N$ by an even integer. Its parity is locally constant in the chord, since the nonzero path has positive minimum norm and nearby paths admit nearby lifts. The bit is odd on the lower end and even on the upper end. Connectedness forces a simultaneous event. Opposite endpoint directions about each observer put it on the base. $\square$

If the exchange maintains separation at least $d$, the base length must exceed $d$. The completed square lies vertexwise in the closed domain, whose diameter equals the boundary diameter $D$ since it lies in the boundary's convex hull. Thus an exchange with $d\ge D/\sqrt2$ excludes a weak crossing. For example, take $\gamma(\theta)=(0.75-0.25\cos(3\theta))e^{i\theta}$ with angle in radians. Exchange $0.96\gamma(\theta)$ and $0.96\gamma(\theta+\pi)$ over $[0,\pi]$. The separation is $1.44>\sqrt2$ while $D\le2$.

**Failure on the earlier spiral.** For the straight-capped spiral in the previous note, the strict family $P=U(s), Q=cU(s)$, with $U(s)=e^{-(1+2.5i)s}$ and $c=11(1+i)/20$, starts with a straight forward arc at $s=0$. There $|\Delta_O|<\pi$ for every interior observer. As $s\to\infty$ the complementary arc shrinks to the tip, so $\Delta_O\to2\pi$ uniformly on the compact observer tracks. The same parity proof forces a simultaneous event somewhere on this family for **every** exchange. Yet its gaps are bounded away from zero, and the certified forbidden graph precludes a weak crossing. The observer event alone cannot detect this disconnection.

## 6. Remaining gap and reproduction

If a weak crossing exists but a strict sweep does not, a double contact already gives an inscribed square. Without double contacts, at least one single contact must have the arbitrarily small matched displacements in Proposition A. The polygon realizes the local obstruction and traps one side, away from the collapsed ends. It leaves open whether such a merger can connect the two ends. The faster spiral shows that even matching the endpoint trajectory and both windings can lose the distinction between the ends.

The remaining global test is to construct the loop of Proposition C for every Jordan curve or to exhibit a Jordan curve with a weak crossing. A more targeted search would first fix the winding pair of a prospective crossing and test whether its noncollapsed component can cross a compact middle band. Exclusion on even one such band for that pair suffices to rule the pair out. Neither example proves general exclusion or supplies a counterexample to the square peg conjecture.

- Run `python3 -I L12_contacts.py` with Python 3.10 or later, assertions enabled. It needs only the standard library. It checks the polygon with fractions, splitting each test segment at all edge intersections, including collinear overlaps, and testing each resulting interval and endpoint. The scalar spiral estimates and the loop certificate use outward rounding to multiples of $2^{-72}$, explicit series tails and Machin's formula for $\pi$. Narrow phase intervals are checked by projection on the sector bisector. The continuous topological arguments and the smooth variant are separate hand proofs.
- Open `L12_contacts.html` locally with JavaScript enabled. The first slider passes through the merger. The two spiral families use the same first endpoint at equal slider values. The fourth view follows the forbidden loop. All colored regions and rendered curves are sampled illustrations.
- The earlier straight-cap example and its certificate are in `L12_coupling.md` and `Adaptive_separator.py` from the previous experiment. The new checker is independent of those files.
