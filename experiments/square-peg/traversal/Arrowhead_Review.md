# What the narrow arrowhead distinguishes

**Research note · proof draft with a reproducible finite check**

Every interior observer can obtain every depth ratio at every angle from 90° through 180° on this polygon. Yet no single continuous family of eligible chords crosses the full range of directed boundary gaps. This separates two possible tests for inscribed squares. A third test, the parity of contacts, distinguishes observers even when their sets of ratios agree.

The inputs are `Narrow_Arrowhead.md`, `Ray_Casting.md`, `narrow_arrowhead.py` and `ray_casting.py`. See the [three illustrated placements](supplied/Narrow_Arrowhead.md). The independent checker `arrowhead_certificate.py` uses rational arithmetic with exact comparisons of two radicals. The geometric arguments below explain why its finite tests suffice. No general solution of the square peg problem or priority claim is intended.

## 1. What a local observer loses

Traverse $(-1,0),(0,6),(1,0),(0,12)$ counterclockwise. Write $J(x,y)=(-y,x)$. For boundary points $D,A$ form

$$B=A+J(A-D),\qquad C=D+J(A-D).$$

A chord is eligible when both added corners are strictly inside. For the ratio test allow either to touch the boundary and exclude the simultaneous contact. The ratio is $d_C/(d_B+d_C)$ using unsigned distances to the boundary. At 180° the observer lies strictly between $A$ and $D$. A contact has $C$ on the boundary and $B$ strictly inside.

| Interior observer | Attainable ratios at 180° | Contacts | Inscribed squares containing the observer |
|---|---|---:|---:|
| $(-7/10,2)$ | $[0,1]$ | 2 | 1 |
| $(0,8)$ | $[0,1]$ | 1 | 0 |

The counts are exact. All seven geometric squares have been included. Neither observer lies on a square side. Both rows give $P+W=1$ modulo two in the notation of the ray draft. The support of the ratio alone cannot distinguish the two rows. For an arbitrary curve, an even coverage count can also mean two or more covering squares.

**Where the full interval comes from.** The uploaded wedge proof works by choosing a corner near the observer, then rotating the normal of a chord in its wedge. For fixed normal, translate the chord away from the corner. The two rays from the observer to its endpoints turn strictly toward the two limiting edge directions, since the observer lies strictly between the edge lines. The viewing angle decreases from 180° to the wedge angle. This gives a unique continuously varying chord for each requested angle in the stated range.

The upper wedge suffices above height $1032/217$ and a lower wedge suffices below $420/79$. These bounds overlap at height 5. The strict inequalities in the draft keep the new corners clear of the other edges. At the two extreme normals the corner on the wedge edge switches from $B$ to $C$. The sum of depths stays positive. Continuity therefore gives every ratio including both endpoints. Monotonicity of the ratio is unnecessary. This argument permits different observers to use different families.

## 2. An interval no eligible chord can cross

Let $\gamma$ use the reference polygon's normalized arclength. For $D=\gamma(t)$ and $A=\gamma(t+g)$ take $0<g<1$. Direction matters. The percentage runs from $D$ to $A$, the order $P$ to $Q$ in L12. Allow both $B,C$ in the **closed** polygonal region, a weaker requirement than eligibility.

| Maximum error per coordinate at matching parameters | Excluded closed interval of $g$ | Nonempty cells checked |
|---|---|---:|
| 0 | $[1/2,2/3]$ | 48 of 64 |
| $1/2000$ | $[1/2,2/3]$ | 48 of 64 |
| $1/50$ | $[11/20,13/20]$ | 52 of 64 |

For a redraw, assume a continuous Jordan parametrization $\tilde\gamma$ with $\sup_t\|\tilde\gamma(t)-\gamma(t)\|_\infty\le\varepsilon$. Measure $g$ in **this shared parameter**. The percentages also describe the redraw's own perimeter if the correspondence uses normalized arclength on both curves. A Hausdorff bound alone does not specify this correspondence.

**Why this blocks a sweep.** The directed gap varies continuously on distinct ordered pairs. Any path with gap approaching 0 and 1 at its two ends must cross every intermediate gap. The excluded interval blocks even a connected set accumulating at both ends. [Hugelmeyer, proof of Theorem 1, p. 6](https://arxiv.org/pdf/2301.01340#page=6) constructs such a path of strictly eligible chords under the square-free hypothesis. The obstruction here applies to one neighborhood of this particular arrowhead. Its extension to every Jordan curve is open in this analysis.

### Exact reduction to 64 convex cells

Choose one of four edges for each of $A,D$. Their two edge parameters $(u,v)$ lie in the unit square, and all four corner positions are affine in $(u,v)$. Choose independently one of two closed triangles for each of $B,C$. A triangle is specified by a sign $\sigma$ with

$$X=\sigma x\ge0,\qquad y-6(1-X)\ge0,\qquad 12(1-X)-y\ge0.$$

This gives $4\cdot4\cdot2\cdot2=64$ bounded intersections of half-planes. Intersect every pair of independent boundary lines and retain the points satisfying all inequalities. This lists every extreme point, including the endpoints of segments and isolated points. Every nonempty cell has an extreme point.

Let $\ell$ be arclength from the first vertex, with either endpoint representation permitted at the seam. The raw difference $\ell(A)-\ell(D)$ is affine on each cell and lies between $-L$ and $L$, where $L=2(\sqrt{37}+\sqrt{145})$. To exclude $g\in[l,h]$, exclude both $[lL,hL]$ and $[(l-1)L,(h-1)L]$. For each interval separately the program requires **all vertices on the same strict side**. This covers the entire cell. Signs of $a\sqrt{37}+b\sqrt{145}$ with opposite-signed coefficients follow by comparing $37a^2$ and $145b^2$.

**Why redraws are covered.** Moving each endpoint by at most $\varepsilon$ per coordinate moves either computed corner by at most $3\varepsilon$. Every point of the closed redraw lies within $\varepsilon$ in max norm of the original filled region. Indeed, a point outside and farther away remains outside by winding number, since the straight-line homotopy of matched parametrizations misses it. Thus each reference corner lies within $4\varepsilon$ of one original triangle. Add $4\varepsilon,28\varepsilon,52\varepsilon$ to the respective left sides of the three inequalities above, using the sums of absolute normal coefficients. This enlargement can admit extra configurations, which makes an exclusion conservative.

### Counting squares and contacts

At zero error intersect a cell with one slanted boundary equality for $C$, then one for $B$. The seam $x=0$ between the two triangles is internal except at its endpoints, which the slanted equalities already include. The code checks that any nontrivial segment of simultaneous boundary solutions collapses identically to $A=D$. Isolated noncollapsed solutions are identified under cyclic relabeling. Each of the seven squares appears exactly four times. Oriented half-plane tests then determine coverage.

For a 180° contact keep just the $C$ equality. On this segment put $X=A-O$, $Y=D-O$, $H=\det(X,Y)$ and $K=X\cdot Y$. Count roots of $H=0$ with $K<0$. Both functions are quadratic at most. The code discards intervals with certified wrong sign and accepts one simple root when the endpoint signs of $H$ are opposite and $K$ is strictly negative throughout. It subdivides ambiguous intervals and stops with an error if it cannot decide. Every accepted root is interior to its segment and no other constraint vanishes there. This also verifies $B$ is strictly inside and prevents double counting.

## 3. The 15° observation holds on an interval

For $O=(0,8)$ take the positive angle $\varphi$ from $A-O$ to $D-O$ in $(0,\pi)$. Even allowing **both** added corners in the closed region, no placement exists for

$$\frac72\le\cot\varphi\le4,\qquad
\arctan(1/4)\le\varphi\le\arctan(2/7).$$

The interval includes 15° since $\cot(15^\circ)=2+\sqrt3$. This conclusion concerns this observer and orientation.

Use $H,K$ from section 2. We require $H>0$ and $\cot\varphi=K/H$. There is one useful cut. With edges numbered from zero, for $A$ on edge 3 and $D$ on edge 2 write $A=(-a,12-12a)$, $D=(d,12-12d)$ and $w=a+d$. Then

$$H=24ad-4w\le6w^2-4w.$$

Positive orientation requires $w>2/3$, so retaining $w\ge2/3$ is safe. For each cell, any pair $(X,Y)$ is a common convex combination of its vertex pairs $(X_i,Y_i)$ with weights $t_i$. For any bilinear form $F$,

$$F(X,Y)=\tfrac12\sum_{i,j}t_it_j\big(F(X_i,Y_j)+F(X_j,Y_i)\big).$$

Testing the signs of all these symmetric coefficients covers interior extrema as well as vertices. After the cut, 19 cells are empty, 36 satisfy $H\le0$, 8 satisfy $K-4H>0$, and one satisfies $2K-7H<0$. This excludes the full closed interval.

### Conditional extension to acute angles

**Assumption.** Take the 180° parity identity in `Ray_Casting.md`, or the equivalent L13 degree statement, as given. This step is independent of the numerical tests. The supplied ray proof states its region formula only for angles at least 90°.

**Deduction.** For any interior observer of clearance $r>0$, if a single ratio is missing at any $0<\alpha\le\pi$, there must be an inscribed square somewhere of side at least

$$s_*=r\min\{\sqrt{2},\,2\sin(\alpha/2)\}.$$

Suppose every inscribed square has side less than $s_*$. At 180° any square containing $O$ would have a corner at distance at most its side divided by $\sqrt2$ from $O$. This follows by dividing the square into four equal subsquares and choosing the outer corner of a subsquare containing $O$. Thus any covering square would have side at least $\sqrt2r\ge s_*$. The assumed identity now gives $W_{\pi,0}=1$.

For $\beta\in[\alpha,\pi]$, take $A=O+ae_\theta$ and $D=O+ue_{\theta+\beta}$ as in the ray draft. A simultaneous boundary hit at all four corners would yield

$$|A-D|^2=(a-u)^2+4au\sin^2(\beta/2)\ge4r^2\sin^2(\alpha/2),$$

which contradicts the size assumption. With $f$ negative inside, the mod-two count of zeros of

$$\big(f(A),f(D),(1-\lambda)f(C)-\lambda f(B)\big),\qquad f(B)+f(C)<0$$

is therefore constant while varying $\beta$ and $\lambda$. At equality in the domain condition a zero would put all four corners on the curve. The radial variables of zeros stay in $[r,R]$, where $R$ is the maximum distance to the curve from $O$. Use the larger open radial box $(r/2,2R)^2$ and the angular circle. Compactness separates the zero set from the moving boundary, so degree is locally constant by excision and homotopy invariance. It stays odd, forcing every ratio. The contrapositive proves the stated bound.

No acute-angle coverage claim follows for $O$. At 15° in this example it gives only $8\sin(7.5^\circ)/\sqrt{145}$, about $0.087$. Section 4 is much stronger for this polygon.

## 4. A separate large square survives rough redraws

For the same pointwise coordinate tolerance $\varepsilon\le1/50$, a square of side at least $7/5$ exists even for a continuous redraw with arbitrary fine oscillations. This proof uses a fixed point on a box. It does not assume the ray or sweep arguments.

On the four successive reference edges use independent **reference** horizontal coordinates $z_i$ in the product box

$$I=[-1,0]\times[0,1]\times[0,1]\times[-1,0].$$

Edge $i$ of the redraw has coordinates
$(z_i+\delta_{ix}(z_i),m_i z_i+b_i+\delta_{iy}(z_i))$ with continuous errors bounded individually by $\varepsilon$, slopes $m=(6,-6,-12,12)$ and intercepts $b=(6,6,12,12)$. The actual horizontal coordinate may reverse direction.

A candidate square has parameters $q=(x,y,u,v)$, first corner $(x,y)$, and successive side vectors $(u,v)$ and $(-v,u)$. Write $(X_i(q),Y_i(q))$ for its four corners in order. Define the matrix $L$ by $(Lq)_i=Y_i(q)-m_i X_i(q)$. For each $z\in I$ solve

$$q(z)=L^{-1}\big(b+(\delta_{iy}(z_i)-m_i\delta_{ix}(z_i))_i\big).$$

The checker verifies the inverse by multiplication. Without error $q_0=(-3/4,3/2,3/2,0)$. Using the absolute row sums weighted by $(7,7,13,13)$ gives

$$|u-3/2|\le5\varepsilon,\qquad
\max_i|X_i(q(z))-X_i(q_0)|\le(1619/600)\varepsilon.$$

Define $T_i(z)=X_i(q(z))-\delta_{ix}(z_i)$. Each baseline coordinate $\pm3/4$ has at least $1/4$ margin within its interval. Since $(1+1619/600)/50<1/4$, the continuous map $T$ takes $I$ into itself. Brouwer's fixed point theorem gives $T(z)=z$. This matches all horizontal coordinates, and the equation defining $q$ matches the vertical ones. The side length is at least $u\ge3/2-5/50=7/5$. No claim of optimal tolerance is made.

## 5. Replay and scope

Run `python3 arrowhead_certificate.py` with Python 3.10 or newer and assertions enabled. It requires only the standard library. The checker verifies the finite reductions and matrix estimates. The wedge argument, homotopy and fixed point step require the mathematical reasoning above.

The original `narrow_arrowhead.py` replay passed all 6,000 sampled triples at 90°–180° and all 2,000 at 64°–90°. Its wider control failed 635 of 1,500 times. Those failures concern the chosen construction. An alternative placement could still exist. The [ray replay](Ray_replay.md) reproduced 19,200 parity trials. Exchanging the inside and outside selections for $B$ preserved all the bits even though 8,444 integer counts changed. Two triangle controls test this distinction directly.

**Ray draft review.** At 180° the counting convention agrees with L13. For a standalone proof, define the four-corner index explicitly on squares modulo cyclic relabeling. The four values of $f$ are permuted as labels change, so use the mod-two zero count of the associated rank-four vector bundle section, or an equivalent local construction. Counting all four labeled representatives would erase the parity. In the stability argument, use a common enlarged isolating box before perturbing $f$.

[Schulz's v411 note](https://github.com/HiroSakuraba/Toeplitz.-Round-peg/blob/main/research/v411-pair-cuts.md) uses a normalized pair of signed distances under a global size deficit. Its sign convention is positive inside. In the common angle range the nonnegative directions there encode the same depth ratios. The supplied ray draft keeps a separate coverage term when large squares may already exist. Agreement on the arrowhead is a consistency check for that distinction.

**Suggested regression test.** A procedure that infers a global sweep from complete local ratio coverage must fail here. A procedure that tracks connected components of eligible ordered pairs must detect the intervening forbidden interval. On other curves, a projection onto the entire gap axis could still come from several disconnected components. Full projection alone would not prove that any one component makes the crossing.
