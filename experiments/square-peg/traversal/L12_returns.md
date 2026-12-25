# L12 | What repeated 45° returns can force

**Research note · 25 December 2026**

The general implication remains unresolved. The results below separate three different observations. An endpoint pair can have the same image twice under a corner map. A single contact can be compulsory for a given connection. A single family can reach both collapsed ends. The first two observations are possible together in arbitrary numbers. The third imposes additional global conditions.

## 1. Setup and the noncollapse test

Let $\gamma:\mathbb R/\mathbb Z\to\mathbb C$ parametrize a Jordan curve $\Gamma$ counterclockwise, with bounded open interior $\Omega$. The square is in order $P,Q,S,R$, where

$$
P=\gamma(t),\quad Q=\gamma(t+g),\quad
R=(1-i)P+iQ,\quad S=-iP+(1+i)Q.
$$

Only $0<g<1$ counts as a genuine chord. A weak traversal is a continuous family of such chords with $R,S\in\overline\Omega$ and forward gaps tending to 0 and 1 at the two ends. At a strict stage both are interior. A double contact has $R,S\in\Gamma$ and is a square on $\Gamma$. The base segment may leave the domain. A double contact **on this family** is the target.

For two different chords, holding one added corner exactly fixed is equivalent to the indicated equality.

| Return | Necessary and sufficient equality | Motion of the other corner |
|---|---|---|
| $R_2=R_1$ | $\Delta Q=(1+i)\Delta P$ | $\Delta S=i\Delta P$ |
| $S_2=S_1$ | $\Delta P=(1-i)\Delta Q$ | $\Delta R=-i\Delta Q$ |

These identities follow by subtraction. A match alone preserves whatever value the corner had, including a strictly interior value. No displacement equation forces either corner onto the boundary. The earlier local injectivity argument only required two nearby distinct chords with a common image. The stronger examples here use actual contacts.

**Noncollapse lemma.** If the closures of the $R$-contact and $S$-contact configurations intersect at a noncollapsed chord, that chord is a double contact. In particular, infinitely many switches in a compact time interval of a traversal force a double contact there. Infinitely many pairs approaching one another in an interior gap band force a double contact in the closure.

For a quantitative form take any compact set of weak configurations away from the ends with no double contact. Then

$$
m=\min\big(d(R,\Gamma)+d(S,\Gamma)\big)>0.
$$

At an $R$ contact and an $S$ contact in this set both $|\Delta R|$ and $|\Delta S|$ are at least $m$. Hence $\max(|\Delta P|,|\Delta Q|)\ge m/(1+\sqrt2)$. The two colors cannot become arbitrarily close there. At collapse both distances go to zero automatically. A long finite chain need have no uniform $m$ as the curve changes.

Excluding all weak traversals would in particular exclude the strict sweep used in [Hugelmeyer, proof of Theorem 1, p. 6](https://arxiv.org/pdf/2301.01340#page=6). A square-free Jordan curve would give a strictly eligible sweep. A result assuming many contacts would still have to address a sweep with none.

## 2. A global test when a corner touches throughout

**Arc covering lemma.** Let a connected set of noncollapsed weak chords approach both gap ends. Assume every chord has a contact and none a double contact. It need not be a path. Then one and the same corner $C$ touches throughout. This follows because the two contact sets are closed, disjoint and exhaust the connected set.

There is a choice $(X,Y)$ of the other two boundary vertices $(P,Q)$ or $(Q,P)$, fixed for the family, with the following property. Define $T_C(z)=C+\lambda(z-C)$ using this table.

| $C$ | $X$ | $Y$ | $\lambda$ |
|---|---|---|---|
| $R$ | $P$ | $Q$ | $1+i$ |
| $R$ | $Q$ | $P$ | $(1-i)/2$ |
| $S$ | $P$ | $Q$ | $(1+i)/2$ |
| $S$ | $Q$ | $P$ | $1-i$ |

In each case $Y=T_C(X)$. Write $A$ for the open boundary arc between $C$ and $Y$ which omits $X$. Then
$$
\boxed{\displaystyle \Omega\ \subseteq\ \bigcup_{\text{chords in the family}} T_C^{-1}(A).}
$$

In words, take just the indicated arc of the boundary at each stage. Rotate and rescale it about the touching corner, taking $Y$ to $X$. These images must collectively pass through **every** interior point. The covering must occur at actual noncollapsed chords.

**Proof.** The forward parameter gaps $p=C\to P$ and $q=C\to Q$ are continuous in $(0,1)$ since the three boundary vertices are distinct. Their order cannot change. Thus $q-p$ equals $g$ throughout or $g-1$ throughout. At either collapsed end the three points approach each other. Uniform continuity of the inverse parametrization gives subsequential limits in $\{0,1\}$ for each gap. Choose one sequence at each end where both gaps converge. At one end the limits coincide and at the other they differ. Exactly one gap changes its limiting bit. Call its vertex $X$ and the other $Y$.

Orient the arc from $C$ to $Y$ forward if the common limit of its gap is 0 and backward if it is 1. It shrinks along both sequences and excludes $X$ throughout by the fixed order. Use the forward arc from $C$ to $X$. For an observer $z$ inside $\Omega$ consider the change of argument along the latter arc about $z$. Compare it with the change along the oriented $C$ to $Y$ arc about $T_C(z)$. Neither endpoint equals its observer. If the claimed hit never occurs, both changes are continuous functions of the chord. They agree modulo $2\pi$ because the corresponding endpoint vectors differ by the same complex multiplier $\lambda$. Their difference is constant on the connected set.

The first change tends to 0 on one sequence and $2\pi$ on the other. The second tends to 0 on both, since its arc shrinks and $|T_C(z)-C|\ge|\lambda|d(z,\Gamma)$. This contradicts constancy. The same proof works for a continuously moving $z$ confined to a compact subset of $\Omega$. $\square$

**Two consequences.**

- If $C$ were fixed, the union would lie on a single similar copy of the Jordan curve, which has empty interior. Thus a frozen contact cannot carry a traversal. The contact image is connected, so it must contain a nondegenerate boundary arc. Even a countable collection of possible locations is insufficient if contact is continuous.
- The arc test gives a size requirement. If $\Omega$ contains a disk of radius $r$ centered at $z$, some arc in the family reaches a point $W$ with $|W-C|=|\lambda|\,|z-C|\ge|\lambda|r$. Also, writing $I$ for the full image of the touching point, a necessary condition is $\Omega\subseteq\lambda^{-1}\Gamma+(1-\lambda^{-1})I$ with set addition. Using the actual arcs gives a stricter test than using all of $\Gamma$.

## 3. When the contacts have strict intervals between them

Here is an exact alternative for a continuous weak traversal with no doubles. It identifies the part of the argument that a strict interval can carry. Assume some stage is strict. Use $X=P,Y=Q$. At each contact use $C$ and $\lambda$ from Section 2.

Pick a signed boundary arc from $Q$ to $C$ continuously on the contact times, with signed parameter length tending to zero at the ends. One way to do this is to cut at any strict time, which has a whole open strict neighborhood. On either side use the forward gap $Q\to C$ in $(0,1)$, subtracting 1 where needed to approach zero at that end. More precisely, on a sufficiently short end tail take the representative in $(-1/2,1/2)$, which exists because $Q,C$ coalesce. If the tail contains arbitrarily late strict cuts toward that end, splice the tail to the middle across one such cut. Otherwise the entire sufficiently short tail consists of contacts and its forward gap tends to a single bit, so one fixed integer adjustment works up to the central cut. These choices are independent across strict cuts.

At each contact construct the closed loop
$$
P\xrightarrow{\text{forward on }\Gamma} Q
\xrightarrow{\text{chosen arc}} C
\xrightarrow{\text{reverse transformed arc}} P.
$$
The last piece is the inverse image under $T_C$ of the chosen arc, taken in reverse. For a fixed $z\in\Omega$ there are two possibilities.

1. Some transformed contact arc passes through $z$.
2. There is a whole strict interval across which the two endpoint winding numbers about $z$ differ. At an open end of the traversal use the value 0 at the start or 1 at the finish.

To prove this, suppose the first option fails. Winding is locally constant on the contact times and extends to the two formal ends with values 0 and 1. Indeed the last two pieces shrink there, and the forward arc either shrinks or covers all but a shrinking arc. If every complementary interval of this closed set had equal endpoint integers, fill it by that constant. The extension is continuous, since near an accumulation of gaps the endpoint values are locally constant. This contradicts the two end values.

The second possibility is the precise loss in using contact data alone. An interval where both corners are inside can carry a change of winding. No contradiction follows just from knowing the motions where a corner happens to touch.

## 4. Forced contacts in an interior band

A single explicit construction realizes any prescribed finite alternation and even infinite sets of compulsory contacts of one color without a double along the connection.

Choose disjoint nonempty compact sets $F,G$ in $(-0.01,0.01)$, each with empty interior. Put $f_H(x)=\tfrac14\min(1,d(x,H))$. Start at $(-1,-1)$, go by straight edges through $(1/4,1/4),(3/2,-1),(3/2,-1/4)$, then follow
$$
Q(v)=(1+2|v|,v),\qquad -1/4\le v\le1/4.
$$
Go vertically up to the roof, follow it left to $x=-1$ and close vertically. The roof is
$$
y=\min\big(1+f_{2F}(x),\ 2-x+f_G(x-1)\big),
\qquad 2F=\{2a:a\in F\}.
$$
This is a simple closed curve. The descending lower edge has $y=1/2-x$ below the approaching arm of $Q$. The roof stays above the entire lower chain, since it is at least $1/2$.

With $P(u)=(u,u)$ on the first edge, the corners are
$$
R=(2u-v,1+2|v|),\quad
S=(1+u+2|v|-v,\ 1-u+2|v|+v).
$$
On $v=0$ from $u=-0.01$ to $0.01$, $R$ touches exactly on $F$ and $S$ exactly on $G$. At the first corner the first roof term controls, and at the second the second term controls. Both corners stay above the lower boundary. Thus all other stages are strict.

**Every one of these contacts is compulsory between those two chords, even for a route elsewhere on the curve.** For each $a\in F\cup G$, take the parameter rectangle $[-0.8,a]\times[-0.25,0.25]$. It embeds in the full space of directed chords since the endpoint arcs are disjoint. The starting chord is inside and the ending chord outside. Its only weak boundary point is $(a,0)$.

- On the left wall $R_x\le-1.35$. On both horizontal walls $R_y=1.5$, above the whole roof.
- On the right wall for $a\in F$, $R_y-1=2|v|$ while $f_{2F}(2a-v)\le |v|/4$.
- For $a\in G$, $S_x+S_y-2=4|v|$ while $f_G(a+2|v|-v)\le3|v|/4$.

Each forced contact has genuine neighboring matches. For $a\in F$ choose $x\to2a$ outside $2F$ and $t=f_{2F}(x)/2$. The pairs $((x\pm t)/2,\pm t)$ give the same boundary $R$. For $a\in G$ take $x\to a$ outside $G$ and $t=f_G(x)/4$. The pairs $(x-2t\pm t,\pm t)$ give the same boundary $S$. The other corner stays interior by continuity. The matched pairs need not lie on the line $v=0$.

For example, take $F$ a scaled Cantor set on the negative side and $G$ a single positive point. This forces uncountably many contacts. Disjoint compact $F,G$ have positive separation so this does not give infinite color changes. The chosen chords stay in a compact interior gap band, and no claim about a crossing of the two collapsed ends follows. This curve has local graph charts, so the previous winding argument already excludes such a crossing.

## 5. Stronger failure at collapse on one spiral

Here is a construction of **two distinct tails on the same curve**. Each has infinitely many local pinches of alternating colors and exact same-corner returns on the tail. Both winding pairs are $(0,0)$. One tail approaches gap 0, the other gap 1. A certified loop still separates them. The distinction between local and compulsory pinches matters. There are strict detours on the larger spiral.

### The unmodified geometry

Let $U(s)=e^{-(1+5i)s}$. Travel from the tip 0 out along $U$ to 1, around the upper unit semicircle to $-1$, and inward along $-U$ to the tip. Untwisting $z\mapsto z e^{-5i\log|z|}$, with 0 fixed, gives the upper half-disk. The interior has radius below 1 and phase $T(z)=\arg z-5\log |z|$ between 0 and $\pi$ modulo a turn. Scaling by $U(s)$ preserves phase.

Consider bases $P=U(s), Q=\sigma U(s+t)$ for $s\ge 2$. In coordinates divided by $U(s)$ put
$$
q=\sigma U(t)=x+iy,\quad A=1+i(q-1),\qquad B=q+i(q-1).
$$
The normalized added corners are $A,B$. Each row below gives a range of $t$, a strict reference $t_0$, and certified brackets for a contact $t_R$ where $T(A)=0$ and $t_S$ where $T(B)=\pi$.

| Gap limit | $\sigma$ | Range | $t_0$ | $t_R$ | $t_S$ |
|---|---|---|---|---|---|
| 0 | $+1$ | $[-.258,-.209]$ | $-.240$ | $(-.2570,-.2569)$ | $(-.2098,-.2097)$ |
| 1 | $-1$ | $[.406,.410]$ | $.408$ | $(.4066,.4067)$ | $(.4092,.4093)$ |

Use the principal argument in these ranges. Neither normalized corner crosses its cut. For $Z=A$ or $B$, $dT(Z)/dt=26(y-x)/|Z|^2>0$. The checker bounds the signs and endpoint phases. The phase interval from $t_R$ to $t_S$ is weak with exactly the named single contacts at its ends and strict interior. Radii after multiplying by $U(s)$ are below 1. The reference bases have uniform phase margins in normalized coordinates.

For the reference gap-zero family the short forward loop is entirely in the right half-plane in normalized coordinates, whereas both corners lie in the left. For gap one we may continue the reference family back to $s=0$ where both corners have modulus less than 1 and negative imaginary part. Its forward loop is in the closed upper half-plane. The winding pair about the added corners is therefore $(0,0)$ in both cases. For boundary contacts use limits from the interior of the domain. They are well defined by local connectedness on the interior side of a Jordan boundary and the positive distance of each corner from its base. These integers are locally constant even through single contacts.

### Insert actual local pinches

Use centers $s_j=10j$, $j=1,2,\dots$, cycling through the four combinations of gap and touching corner. Normalize each occurrence by dividing by $U(s_j)$. At $t=t_R$ or $t_S$, the three distinct boundary points to edit are $1,q,Z$. Here $Z=c+dq$ where $(c,d)$ is $(1-i,i)$ for $R$ or $(-i,1+i)$ for $S$. Let $D$ be a complex tangent vector at $Z$ pointing in the oriented boundary direction with the interior on the left. Use three separate local coordinates
$$
z_P=c(P-1)/D,\qquad z_Q=d(Q-q)/D,\qquad z_Z=(X-Z)/D.
$$
For the actual moving corner $X=cP+dQ$, the exact equation is $z_Z=z_P+z_Q$.

The three original arcs are smooth graphs over their local real axes. For the first two, the relevant nonzero real projections are proportional to $\Re(c/Z)$ and $\Re(dq/Z)$. The checker proves both have absolute value above $0.1$ and $|\Im(dq/Z)|>0.4$. In particular, moving $Q$ from the contact toward its strict reference gives a positive linear height to first order. The original third graph has height $O(x^2)$.

Choose one sufficiently small $h>0$. In the first two charts replace the graphs for $|u|,|v|\le h$ by
$$
z_P=u+i u^2,\qquad z_Q=v-i v^2/4.
$$
Blend linearly in height back to the old graphs on $[h,2h]$ in absolute coordinate. In the third chart flatten the graph to height zero for $|x|\le4h$ and blend it back up to $8h$. Only these three arcs are edited per occurrence. In the four normalized templates the centers have radii strictly between $0.28$ and $1.31$. The charts can be chosen disjoint, meeting only their own boundary arcs within an annulus $0.2<|z|<1.5$. The copies at successive scales are then disjoint. Each graph edit preserves simplicity and the regions where the graph changes shrink to the tip, giving a Jordan limit by an injective continuous parametrization. Here the uniform size of the edits in each normalized template is $O(h)$.

In the central box the signed height of $X$ is exactly
$$
u^2-v^2/4.
$$
The other corner stays interior for small $h$. The two strict sectors cannot connect inside this box. Choose $0<a<h/6$. The two contact points $(a,2a)$ and $(-3a,6a)$ both give $z_Z=3a$. Connect the two ends $(\pm h,0)$ through their respective matched points by straight segments in parameter space, and join those points via the contact rays to the origin. The segments are strict except at the contacts. This route realizes the exact nonzero 45° relation between distinct chords on the **same path**. It can be traversed in either direction.

### Joining the patches to each tail

Follow each edited reference family using the old clock with the local graph replacements parametrized by their old real coordinates. Whenever its first endpoint traverses its assigned central patch, insert the route just constructed. To get from either $(\pm h,0)$ back to the reference chord, hold that $P$ fixed and move $Q$ along its arm in the direction of the reference value.

For $|v|\le h$ the height is at least $3h^2/4$. From $h$ to $2h$ on that side, the replacement height for $Q$ is at least $-v^2/4$, with strict improvement for $|v|>h$, while the third graph is still flat at $u+v$. Beyond $2h$, the original $Q$ height is bounded below by a positive constant times $|v|$ on a fixed small favorable interval. The third graph is bounded in absolute value by a constant times $(h+|v|)^2$. Taking that interval small gives strict clearance. From there to the reference, strictness follows from the positive margins of the original compact subinterval away from the contact. This works for either sign of $u$.

The four templates suffice uniformly. On the reference families the endpoints and added corners stay in fixed compact annuli after normalization. A graph edit affecting such a neighborhood, including the second endpoint at an unassigned event, has normalized displacement $O(h)$ uniformly since the scales differ by factors $e^{10}$. The reference corners stay interior by their positive margins, also throughout interpolation from the original graphs. This preserves their winding pair. Both tails continue indefinitely, with each change near a point of parameter $s_j$ involving only bounded offsets in $s$. The positive-arm endpoint on the low-gap tail stays farther inward than its partner. The high-gap tail continues to use opposite arms. This gives the asserted gap limits and winding pairs.

### Why these two tails cannot join

In the unmodified normalized arclength clock put $m=t_{\rm base}+g/2$ modulo 1. Here $t_{\rm base}$ is the first base endpoint parameter, distinct from the offset variable above. Use straight segments between the following lifted $(m,g)$ points and divide both coordinates by 1,000.

$$
(0,720),(130,840),(395,580),(405,60),(601,85),
(600,274),(582,396),(798,713),(1000,720).
$$

The checker encloses these eight segments with 518 closed subintervals and includes an additional outward error of $10^{-7}$ in each corner coordinate. At least one corner stays strictly outside the original closed domain everywhere on the loop, even with that error. The test uses a speed bound of $13.35$ for the normalized clock, enclosing both varying endpoints about the interval midpoint. Then it verifies either radius above 1 or negative imaginary part after untwisting.

Take $h$ small enough that the matched parametrizations differ uniformly by less than $10^{-8}$. The corners move at most $(1+\sqrt2)10^{-8}$, and the homotopy of the boundary moves each point by at most $10^{-8}$. Winding of the exterior corner therefore stays zero. The loop remains strictly excluded. It winds once around the parameter cylinder, so it separates the two ends. For instance, embed the cylinder by $(m,g)\mapsto(1+g)e^{2\pi i m}$ and compare winding of the forbidden loop about the two end circles.

The statement for the edited curve is an existence proof for sufficiently small $h$. The interval code establishes the input inequalities and the old loop with extra tolerance. It does not simulate infinitely many edits or specify an optimal $h$.

## 6. Which 45° returns can change the area?

This separate test requires regularity of the **traversal**. Suppose the joint path $(P,Q)$ extends over the closed time interval, with different collapse points $x,y$ at its ends, and has finite $p$-variation for some $1\le p<2$. This means the sum of the $p$th powers of successive displacements is bounded over all time partitions. Assume distinct times in the open interval give distinct base pairs. This avoids counting a replay of an identical chord as a new 45° match.

For a closed path $B$ let $\mathcal A(B)$ denote the integral of its winding number over the plane. Write $S-R$ for following $S$ and then reversing $R$. Then
$$
\mathcal A(S-R)=\mathcal A(Q-P)=|\Omega|.
$$
Indeed for any two successive times, with $[u,v]=\det(u,v)$, the exact identity is
$$
[P_j,P_{j+1}]+[S_j,S_{j+1}]
=[Q_j,Q_{j+1}]+[R_j,R_{j+1}].
$$
It follows by substituting the square equations, using $[u,iv]+[iu,v]=0$. The winding of $Q-P$ equals 1 everywhere inside $\Gamma$ because the difference of their lifted parameters changes by one turn. It is zero outside. The path covers $\Gamma$ by its degree.

Here are details justifying integration in the limit. Refine common partitions successively at scales $\delta=2^{-j}$. Inside each parent interval insert times whenever the joint displacement from the latest knot first reaches $\delta$, keeping the parent endpoints. Finite variation gives $O(\delta^{-p})$ new knots. The old intervals have oscillation $O(\delta)$, so replacing one old edge by its refinement changes polygon winding by a sum of triangle windings of total $L^1$ norm at most $O(\delta^{2-p})$ over all edges. This is summable. Each trace has area zero by the same covering estimate. Off the traces, uniform convergence identifies the limiting winding. For polygons the integrated winding formula follows by a fan of oriented triangles. This proves the identity without assuming a smooth boundary.

**Consequence.** If both $S$ and $R$ are simple arcs from $x$ to $y$, they must both lie entirely on the boundary. Close each with the same simple exterior arc from $y$ to $x$, obtainable from a Jordan disk chart. The two Jordan loops have the same orientation, as can be seen at a shared piece in the exterior, with the same side connected to infinity. Equivalently, map the domain to the disk and take the common return out radially and around a larger circle. Their winding difference is bounded above by 1 and is zero outside the closed domain. If either arc enters the interior, both sides of that arc meet some interior disk in nonempty open sets. On one such set the difference cannot equal 1. The signed area would be strictly below $|\Omega|$.

**A stronger test for repeated contacts.** Erase loops in each added corner track separately, leaving simple arcs $S_*,R_*$ up to pauses. Every deleted interval $J$ has equal endpoint values for that corner, hence an exact 45° match on the original traversal. Denote the closed excursion on $J$ by $S_J$ or $R_J$. Then
$$
\sum_J\mathcal A(S_J)-\sum_J\mathcal A(R_J)
=|\Omega|-\mathcal A(S_*-R_*)\ge0.
$$
If either retained arc enters the interior, the right side is strictly positive. Thus at least one $S$ return must have positive signed area, or one $R$ return negative signed area. In particular, if one particular corner touches throughout and the other is strictly inside between the collapsed ends, the strict corner retains interior points. Returns that merely retrace the same curve contribute zero and cannot supply this required area.

For completeness, for each track take a minimal closed subset of times containing the endpoints for which every complementary interval has equal endpoint images. Nested intersections retain the condition, since a gap is exhausted by nested gaps using compact interior subintervals. Minimality follows by Zorn's lemma. Flatten each complementary interval to its endpoint value. Two retained times with identical images have no retained point strictly between, since otherwise that interval could be removed. Hence the flattened path is simple after collapsing constant intervals. It remains continuous by uniform continuity and its $p$-variation cannot increase. For an observer off the trace, only finitely many erased intervals wind about it, since a sufficiently short time interval has image in a disk missing that observer. Lifting the argument, the winding change from erasure is the sum of the corresponding full turns. The triangle estimate above, scaled to each interval, bounds the integrated absolute winding by a constant times its $p$-variation norm squared. These bounds are summable on disjoint intervals since $2/p>1$. This justifies the displayed sums.

**Limitations.** The two loop erasures need not retain the same times. If both retained arcs lie on the boundary, this argument alone does not put both corners there simultaneously. When $x=y$ the simple crosscut comparison also changes. Uncontrolled variation may invalidate the passage from finite signed sums to winding integrals. No such assumptions were used in Sections 1–5.

### The same 45° match with three different area outcomes

In the local model of Section 5 rescale $u,v$ by $a$, the real image coordinate by $a$ and its imaginary part by $a^2$. In these coordinates $A=(1,2)$ and $B=(-3,6)$ have identical image $(3,0)$. Follow the path from $A$ to the origin using $u=w$, $v=2w(1-b+bw)$ as $w$ decreases from 1 to 0, for any $0\le b\le1$. Return from the origin to $B$ on $u=-3w,v=6w$ as $w$ increases from 0 to 1. This is weak throughout. The signed area of the returning corner in scaled coordinates is

$$
\int_0^1 w^2\big(1-(1-b+bw)^2\big)(3-2b+4bw)\,dw=\frac{b(15-b)}{30}.
$$

The physical factor is $a^3|D|^2$. Setting $b=0$ gives exact retracing. Positive bend gives positive signed area, and reversing time changes its sign. The two chords and their matching image stay the same. The separate interactive file illustrates this local calculation.

## 7. What remains to break or prove

A double contact follows if the two contact types converge to the same noncollapsed chord. The compact-band examples defeat any prescribed finite count. The spiral construction defeats the use of even infinitely many locally essential, alternating 45° matches at each end as a substitute for a global connection. It deliberately has a separator, so it is **not** a counterexample to the implication for a single end-to-end traversal.

For a continuous contact-only traversal the sharp test here is the transformed arc covering in Section 2. For mixed traversals one must also account for the strict intervals in Section 3. The signed-area identity allows an independent test when the paths admit the required variation control. Neither the existence of a double contact on a general traversal nor an end-to-end example avoiding it has been established.

**Reproduction.** Run `python3 -I L12_returns.py` with Python 3.10 or later, with assertions enabled. No third-party packages are required. The checker uses rational arithmetic for the compact examples and outward-rounded integer intervals at scale $2^{-72}$ for the analytic inequalities. The loop and arithmetic primitives are adapted from the previous boundary-contact experiment. The checker also verifies the polynomial area for a grid of 101 rational bend values by exact coefficient integration. It tests the brackets, graph projections, reference phases, separator margin and finite gate examples. The arguments about continuity, compactness, the infinite sequence of local edits and the area identity are written proofs for review, not formal verifications. No priority claim is made.
