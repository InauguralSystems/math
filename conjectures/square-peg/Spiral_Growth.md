# What quadratic lap growth can force

**Proof draft · 29 December 2026**

This note uses [InauguralSystems/math, PR 27](https://github.com/InauguralSystems/math/pull/27) at revision a94c60478779. The arguments depend on proof drafts and have not been formalized in Lean or reviewed by a mathematician.

## Conclusions

1. Growth at or above the inverse square of the slot scale on both arms **does not force a local square**. Section 1 specializes an existing example.
2. For a Jordan loop locally rectifiable away from the tip, a sufficient condition for a square is that on either arm the slots of appreciable weight occupy a vanishing fraction along suitable bands. Sections 2–5 give a stronger test involving two simultaneous slots and the model error.
3. Section 6 gives another sufficient condition using the heights on fixed turns of one arm. This allows independent monotone profiles and unbounded lap counts.

The closed-loop implication from growth alone remains unresolved here.

### Setting

Use [L360, A331 §1](../../experiments/square-peg/lab/notes/roundtails.md) with monotone profiles and the first opposite-spiral asymptotics of [L345, A316](../../experiments/square-peg/lab/notes/criticalspiral.md) and [L346, A317 §1](../../experiments/square-peg/lab/notes/spiraldetour.md). The two uncoiled model arms are simple, square-free together, regular away from zero and parametrized by outward arclength. Their rescalings approach the opposite logarithmic spirals in the stated $C^1$ sense. The slots have disjoint interiors, center parameters $s_i$, scales $\mu_i=o(s_i)$ comparable on comparable bands, and half-lengths $b_i\mu_i$ with $1.1\le b_i\le2$. Their active parts fit within $1.01\mu_i$ of the centers. Keep A331's graph roundings, interleaving and uniform height decay at large depth. Assume the decorated patch is simple. If it contains a square the loop conclusion follows immediately. Assume otherwise throughout the arguments about replacements.

Write
$$
 E_i=\mu_i^2(N_i+1),\qquad I(a)=[.369a,(10/3)a].
$$
Here $N_i$ counts laps. For replacements use the real alternating primitive $B_{\rm area}$ and lifted turn $\mathcal T$ of [L334, A305](../../experiments/square-peg/lab/notes/turncalm.md), with a period bounded below. The letter $B$ alone denotes a corner. A turn-calm sequence has $\sup |B_{\rm area}|\to0$ over new squares passing A305 (1). By A305 §2 one such sequence implies a positive square on the closed loop.

### The distinction

The product $E_i$ controls a possible partial contribution to the primitive. A full trip into the coil and back cancels most of that contribution. Even for a partial trip, the four terms have alternating signs. To obstruct the replacement argument, two distinct slots must make large contributions with opposing turns and sufficiently different effective areas per turn. The question is where that pair could occur as we move the cuts.

The construction in §3 makes the two cuts depend on one parameter. In either limiting square family it removes one role from the list of possible large contributions. Of the three remaining roles, two are on the arm we want to test. Every pair therefore tests that arm.

## 1. A counterexample on an open patch

Take A316 §6 on **both** arms. Use
$$
 \pm r\exp(i\omega\log r-ir),\qquad r_j=j^{-1/2},\qquad
 \mu_j=r_j^3/100,\qquad N_j=10^4j^3
$$
at the first opposite rate $\omega$, for all sufficiently large integers $j$. Flatten the prescribed tangent windows and insert the rounded [L72 modules](../../experiments/square-peg/lab/notes/interleaved.md) with $b_j=1.5$. Choose the rounding diameters at most $\mu_j/j$, shrinking further as required for each finite module. Then
$$
 E_j=1+\mu_j^2,\qquad s_j\sim D j^{-1/2},\qquad D=\sqrt{1+\omega^2}.
$$
Since $s_j/s_{j+1}\to1$, taking $s_{j+1}\le a\le s_j$ puts $s_j$ in $[a,2a]$ eventually. Raising the counts to $N_j=10^4j^4$ gives $E_j=j+\mu_j^2$.

In fact these examples cover a positive fraction even when measured by slot length. The flattened model has speed $D+o(1)$ uniformly in the late windows and between them. Hence $s_j-s_{j+1}\sim50D\mu_j$. Summing the spacings inside the band, with endpoint errors $o(a)$, gives on each arm
$$
 \frac{1}{a}\sum_{s_j\in I(a)}\mu_j\longrightarrow
 \frac{10/3-.369}{50D}>0.
$$

Both the model and every insertion obey the phase estimate $e(z)=-|z|+o(|z|)$ uniformly. The insertion error is $O(\mu_j/r_j)=O(r_j^2)$. In A316 (2) a positive normalized limiting square would require
$$
 1+r_C^3-r_B^3-r_D^3=0,
$$
where $r_A=1$ and $r_X$ are the template radii. The left side is positive by strict convexity of $x^{3/2}$, since $1+r_C^2=r_B^2+r_D^2$ and the first pair is more spread out. At collapse, neighboring centers have spacing asymptotic to $50D\mu_j$, whereas A316 §6 bounds the span after projection by $(4.04+o(1))$ times the largest active scale. That section treats the single module and straight exits using L72 and [A309 §4](../../experiments/square-peg/lab/notes/twopivots.md). These estimates are independent of $N_j$.

In particular the patch remains square-free after arbitrary subsets of modules are restored to their straight slots. Restoring every slot past a moving index gives simple rectifiable patches with no new local squares. A305 applies to any closing loop as above. A square on that loop must use at least one point outside the square-free patch.

## 2. A necessary condition at every small scale

If there is **no turn-calm sequence**, there are constants $e,c>0$ such that on each arm $h$ for every sufficiently small $a>0$,
$$
 \sum_{\substack{i\text{ on }h,\ s_i\in I(a)\\ E_i\ge e}}\mu_i\ \ge\ c a. \tag{1}
$$
By the bounds on $b_i$ this measures total slot length up to constants. The proof even counts slots wholly contained in the band. Since $\mu_i=o(a)$ there, the number of such slots must tend to infinity on **each** arm. Eventually $E_i\ge e$ gives $N_i\ge e/(2\mu_i^2)$.

In particular a closed-loop square follows if for some arm and every $e>0$ the left side of (1) divided by $a$ has liminf zero. A separate sequence of scales may be used for each $e$. Even if all slots on the other arm have large weights, this condition works. For instance, in §1 put the large counts on just the indices $j=4^k$ of one arm, giving its other slots bounded counts. The large-count slots still hit every $I(a)$ eventually since successive center ratios tend to 2. Their total scale in a band is $O(a^3)$.

### A stronger condition on pairs

Name the arms 1 and 2 in either order. Work at scale $r$ in units of $r$, removing the common spiral rotation. Put
$$
 m=m(r)=\max\{\mu_i/r:s_i/r\in[.05,10]\},
$$
taking zero for an empty set. Thus $m\to0$. In the two limiting square families, $B,C$ are on the same arm and $A,D$ are on the other. Call the family whose $C$ lies on arm $h$ family $h$. Use the regular projected model parameters $u_j^{(h)}(q)$ and remaining signed residual $H^{(h)}(q)$ of A317 §2, with $q$ the parameter of $C$ and $u_C^{(h)}(q)=q$. These functions depend on $r$. On the fixed compact interval $[.09,2.5]$,
$$
 u_j^{(h)}(q)\longrightarrow \lambda_j q\quad\text{in }C^1,
 \qquad \lambda_j=r_j/r_C.
$$
Here $r_j$ with a corner subscript denotes a template radius. Extending the interval in A317 uses the same compact implicit function theorem, as the limit square at every positive $q$ is obtained by similarity and the three moving columns stay independent. The $H^{(h)}$ have uniformly bounded derivatives and constant nonzero sign on this interval by model square exclusion.

For $x\in[1,2]$ put $q_0=(u_D^{(2)})^{-1}(x)$. Its limiting expression is $x r_C/r_D$. Consider the following alternatives.

| Family | Parameter | Available roles with arm subscripts |
|---|---|---|
| 1 | $q=x$ | $A_2,D_2,B_1$ |
| 2 | $q=q_0$ | $A_1,B_2,C_2$ |

**Paired condition.** Under failure of turn-calmness, some $e>0$ and $K<\infty$ work for every small $r$ and every $x\in[1,2]$. In at least one row, two distinct listed roles have distinct slots on the specified arms satisfying
$$
 E_i\ge e,\qquad |s_i/r-u_j^{(h)}(q)|\le K m
 \quad\text{for each selected role }j\text{ with slot }i. \tag{2}
$$
In that same row $|H^{(h)}(q)|\le K m$. The chosen pair is adjacent in square order for equal hands and opposite for opposite hands, using A331's traversal convention. At least one chosen slot lies on arm 2.

The projected parameters matter. Substituting their limiting multiples of $q$ in a test with tolerance $O(m)$ would require a further rate estimate.

## 3. Choosing two cuts

Suppose there is no turn-calm sequence and the paired condition fails. For $n\to\infty$ take $r\to0$, $x\in[1,2]$ violating the assertion with $e=1/n,\ K=n$. Choose $m=o(b)$, $b=o(\delta)$, $\delta=o(1)$ and $\delta=o(nm)$ when $m>0$. For example take $\delta=m\min(\sqrt n,1/\sqrt m)$ and $b=\sqrt{m\delta}$. If $m=0$ use $\delta=1/n,\ b=1/n^2$. Then the necessary band of slots will be empty.

Choose the cut $c_1$ on arm 1 within $\delta$ of $x$. Put $q_*=(u_D^{(2)})^{-1}(c_1)$ and choose the cut on arm 2 in
$$
 q_*-11\delta\le c_2\le q_*-9\delta. \tag{3}
$$
Both cuts are in scaled arclength. Each interval may expand by $4m$ at its lower end when we slide a cut to a slot boundary. Since $m=o(\delta)$, we still have $c_1=x+O(\delta)$ and $c_2=q_0+O(\delta)$. Eventually $c_2>.36$.

Here is the local version of [L340, A311 §2](../../experiments/square-peg/lab/notes/slidingcuts.md) used for both cuts. In the target interval of length $2\delta$ exclude the strips at distances $[1.1,3.1]\mu_i/r$ inward of each center. Only slots in the band defining $m$ matter, by $\mu_i=o(s_i)$. The full intervals of the slots whose strips meet the target have disjoint interiors and lie in the target enlarged on both sides by $6m$. Thus the excluded length is at most
$$
 (2/2.2)(2\delta+12m)<2\delta
$$
eventually. Choose a remaining point off endpoints, moving it to the inner end if it lies within a slot. Its slide is at most $4m$ because the point can start on the outer half and the full slot length is $2b_i\mu_i/r\le 4m$. For every retained slot on this arm except possibly the one adjoining the cut, the center is more than $3.1\mu_i/r$ beyond the cut. Indeed every other retained slot was entirely outward of the original point. Finish the slide of $c_1$ before computing $q_*$.

### The replacement

Keep the outward parts of both arms. Restore the bare model inside the cuts with the following displacement in scaled coordinates. Use the smooth unit normal field $N_h(t)$ for the innermost corner in family $h$ from A317 §3. Its sign makes the normal contribution at that corner have the sign of $H^{(h)}$. Use the limiting field with this choice of sign, extending it down to $.05$. With a fixed smooth cutoff $0\le\chi\le1$ zero through $.05$ and one from $.08$ onward, put
$$
 z_h(t)=d_h(t)N_h(t),\qquad
 d_h(t)=\chi(t)t^{-6}\min\{b,p(c_h-t)_+\},\qquad p=10^{-7}. \tag{4}
$$
Set $z_h=0$ below the support. Use the **same** coefficient of $t^{-6}$ on both arms. The scaled displacement is $O(b)$. Its derivative away from the linear ramps is $O(b)$ on the support. On a ramp $t>.34$ eventually and the extra derivative is at most $p/.34^6<.00007$. Use short turns at the joins.

The replacement is rectifiable of length $O(r)$ in a shrinking disk. It is simple for late choices. Indeed a collision involving a changed point would, on rescaling by the largest parameter, localize to one arm with parameter ratio tending to one, by simplicity of the limits. In a frame along the local limiting tangent the restored graph and retained model have horizontal speed at least $.999$ and slope at most $.001$ there. At a mixed collision the retained active points project outward past the cut by the $1.1$ versus $1.01$ margin. Retained model points also lie outward, and the restored graph projects inward. On the innermost unchanged model there is no collision either. These are the graph arguments of A311 §3 and A317 §5.

## 4. Why a large passing square must supply one of the pairs

By failure of turn-calmness a subsequence has new passing squares with $|B_{\rm area}|\ge\eta>0$. All-new squares have $B_{\rm area}=O(r^2)$ by length, so these are mixed. All parameters tend to zero by original square exclusion and compactness. The largest parameter is at least $.36r$ and is $O(r)$. Otherwise after division by that largest parameter a new point would tend to zero, impossible by A316's exclusion of a limiting square through zero and the presence of a parameter normalized to one.

At collapse all parameters approach one cut in scaled units by simplicity. At a positive limiting square the smallest parameter $q$ is at $C$. It is at least $.36/3.4-o(1)>.09$ and at most $2+o(1)$. Every other parameter $t_j$ is greater than $2q$ and less than $3.4q$ eventually by A316. In both cases the active retained centers are thus in $[.05,10]$ in scaled units.

### The two contributions

At a positive limit the four sites are separated. At collapse three active vertices in the same slot cannot occur. The opposite squared-radius identity would put the new fourth point within $(1.03+o(1))\mu_i$ of that center by A331 §4, whereas it projects at least $(1.1-o(1))\mu_i$ away. Thus at most two active vertices per slot need to be combined.

For active retained slots use the signed depth sums $D_i$ and averaged squared radii $w_i$ of A331 §§3–4. In physical units
$$
 2B_{\rm area}=\sum_i w_i D_i+O(r^2),\qquad
 \mathcal T=\sum_i D_i+O(1),\qquad
 \mu_i^2\le w_i\le1.01^2\mu_i^2. \tag{5}
$$
The averaging between depths for two opposite signs is essential. Whole slots cost $O(\mu_i^2)$ relative to the model and have zero net turn. The restored portion costs $O(r^2)$ in primitive. On comparable parameter bands its directions stay uniformly close to the limiting tangents, including the short corner intervals. To compare lifts across the tip, use anchors at $.025r$ on the two bare arms. The ordered secant path of A317 §6 between those anchors stays on the bare model and has bounded argument change after rescaling. From each anchor the model and displaced graph have bounded lift change on this fixed compact band, and complete retained slots add zero. This proves the turn estimate without assigning a tangent at the tip.

By A305 (2), $(rm)^2|\sum D_i|=o(1)+o(|B_{\rm area}|)$. Cancel positive depths against negative ones, exhausting at least one slot at each step. At most three slots contribute, so at most two cancellations are needed. By (5) one pair satisfies
$$
 D_iD_l<0,\qquad |w_i-w_l|\min(|D_i|,|D_l|)\ge\eta/2.
$$
The scale comparability constant on the band is fixed, say $K_0$. Since $|D_i|\le4\pi(N_i+1)$, each member has
$$
 E_i\ge\eta/(8\pi\,1.01^2K_0^2).
$$
In particular both exceed $1/n$ eventually. The alternating signs give the stated hand restrictions at a positive limit.

At collapse let $M$ be the largest active scale in scaled units. Equal horizontal and vertical spans $w$ and projection to the model centers give
$$
 w\le2.02M+.001(w+2.02M),\qquad w<2.03M.
$$
An active slot of scale $M$ beyond the $3.1M$ threshold would project at least $(.999\cdot3.1-1.01)M>2.03M$ beyond the cut. Thus it must adjoin the cut. Any second active slot is still farther out, past that slot's full length, projecting more than $2.03M$ beyond the cut by the same margins. This contradicts two contributions.

### The two families at a positive limit

Write $t_C=q$. Assign active retained vertices ordered parameters in their own intervals as in A317. Their scaled displacements from the model are at most $4m$. By A317 (2), with $z$ the four displacements and $n_j(q)$ the limiting normal components,
$$
 \max_j|t_j-u_j^{(h)}(q)|=O(b+m),\qquad
 0=H^{(h)}(q)+\langle n(q),z\rangle+o(\|z\|).
$$
In particular $|H^{(h)}(q)|=O(b+m)$. If $C$ is on its plateau, meaning $q\le c_h-b/p$, its displacement is $d=q^{-6}b$. For every other new corner (4) gives displacement at most $d/64$. Since $|n_j|/|n_C|=\lambda_j<3.4$ for $j\ne C$, after multiplying by the model sign the total new contribution is at least
$$
 (1-3\cdot3.4/64)|n_C|d.
$$
This dominates the retained $O(m)$ terms and the $o(d)$ error. It has the sign of the model residual, a contradiction. Hence $q>c_h-b/p$, whether $C$ is new or old.

* **Family 1.** A new point forces $q\le c_1$, since $c_1$ is the larger cut. Thus $q=x+O(\delta)$. The other three parameters exceed both cuts. Only $C$ is new and the two retained contributions come from $A_2,D_2,B_1$.
* **Family 2.** We have $q\ge q_*-11\delta-O(m)-b/p$. If $C$ is new, $q\le c_2\le q_*-9\delta$. Since $(u_D^{(2)})'>2$ eventually and $b+m=o(\delta)$, this forces $t_D<c_1$. If $C$ is old, $B$ is old too. A new point must then be on arm 1, so $t_D\le c_1$ since $D$ precedes $A$ in outward arclength. This gives $q\le q_*+O(b+m)$. In either case $q=q_0+O(\delta)$ and $D$ is on the restored side, allowing equality at the cut. Thus the retained contributions are among $A_1,B_2,C_2$.

Each contributing center differs from its assigned parameter by at most $2m$. Uniform derivative bounds therefore put both center errors and the model residual at the row parameter within $O(\delta)=o(nm)$ when $m>0$. This contradicts the choice of $r,x$. If $m=0$, (5) already contradicts the positive lower bound. This proves (2).

## 5. From the paired condition to a length fraction

Use $r=a$. Every pair in the table uses at least one arm-2 slot. As $x$ varies, the possible arm-2 positions are
$$
 u_A^{(1)}(x),\quad u_D^{(1)}(x),\quad q_0(x),\quad
 u_B^{(2)}(q_0(x)).
$$
The limiting slopes are $1/r_C,r_D/r_C,r_C/r_D,r_B/r_D$, respectively. Each lies strictly between $.369$ and $10/3$ by A316. Hence on a fixed interval $[1,1+\epsilon]$ with $\epsilon>0$ small enough, all four maps stay a fixed distance inside $(.369,10/3)$ and have derivatives bounded below by a common $d_0>0$. The interval is fixed before $r$ decreases.

For each $x$ in that interval, (2) places an arm-2 center of weight at least $e$ within $Km$ of one of these four values. Each such slot covers at most $8Km/d_0$ of the interval in $x$. Therefore at least $\epsilon d_0/(8Km)$ distinct slots are needed. Each has $\mu_i\ge rm/K_0$ and its entire slot lies in $I(a)$ for small $a$. This proves (1) for arm 2. Exchange arms and take common smaller positive constants to finish.

A single large weight per band suffices for the earlier necessary test in PR 27. This proof requires a fixed positive fraction of slot length, a second compatible slot in the same row and a small model residual. These are necessary tests. Coverage of the pairs alone gives no construction of an actual square.

## 6. A separate sufficient condition on the profiles

Use the monotone profiles of A331 and the first opposite-spiral limit of A316. Write $I(a)=[.369a,(10/3)a]$. This argument places no upper bound on the lap counts.

**Claim.** Suppose that on one arm, along some sequence $a_j\downarrow0$, the following condition holds. For each fixed $t\ge 2\pi$ there are $d_t>0$ and integers $j_t,M_t$ such that
$$
 j\ge j_t,\qquad s_i\in I(a_j),\qquad N_i\ge M_t
 \quad\Longrightarrow\quad v_i(t)\ge d_t
$$
for slots on that arm. Take $M_t$ large enough that $t$ is defined. Then there are turn-calm tails. In particular a loop satisfying the closing hypotheses of A305 has an inscribed square, conditional on the cited proof drafts.

The lower bound can depend on the time and tend to zero arbitrarily fast. For instance, one common strictly positive decreasing profile on that arm satisfies this condition whenever the other A331 hypotheses hold. The point is to keep infinitely many distinct limiting radii on each tested ray.

### Test many turns of the same slot

Call the specified arm 1. At stage $n$ choose $a=a_{j(n)}$ very small. Retain all slots with centers at parameters at least $(10/3)a$ on arm 1 or at least $a$ on arm 2. Below those thresholds leave slots with $N_i<n+6$ unchanged and shorten the others.

Choose $K\ge1$ bounding ratios of slot scales for center parameters within a factor of four, as in A331 §1. Fix $k_0\ge 2$ so large that all heights beyond $2\pi k_0$ are below $.05/K$. On arm 2 use the inward direction at turn $n+1$ as in [Spiral Slots §3](Spiral_Slots.md). On arm 1 use the following menu.

* Choose nested finite direction sets $D_k$ in the slot frame, with dense union and covering radius $O(1/k)$, for example dyadic meshes.
* For each $k_0\le k\le n+1$ test the radial join from $U(t)$ to $V(t)$ at $t=2\pi k+\phi$ for each direction $\phi\in D_k$. Move the angles by $O(1/n)$ within their respective turns to miss both exit rays and the terminal ray by at least $1/(100n)$ and to avoid radial tangencies at the joins.

These are finite menus at each stage. The omitted angular intervals and critical values allow the adjustments by A331 §2. Choose $j(n)$ increasing sufficiently fast for all rounding charts to clear the chosen rays, for localization, and for $(n+1)r^2\to0$ uniformly, with $r$ the largest parameter of a new square. All cap costs obey the same upper bounds as in A331 §§2–4. The two thresholds retain only finitely many long slots at each stage. The two-helper argument of Spiral Slots §2 still applies. It needs an upper bound on cap depth, and uses decay at large depths for the two retained helpers.

Suppose there are no turn-calm tails. As in A331 §5, for some $\eta>0$ every assignment at late stages has a passing new square with $|B_{\rm area}|\ge\eta$. Call such squares witnesses. Each has two distinct retained helper slots with depths tending to infinity.

No witness can use an arm 2 cap at late stages. At a positive model-scale limit the ratio between any two center parameters is eventually less than $10/3$ by A316. Both helpers would therefore be on arm 2, giving three vertices on one arm. At a collapse the two helpers are on the same arm as the cap and both lie farther out. The inward-cap triangle estimate of Spiral Slots §3 excludes this case.

Thus some arm 1 slot has witnesses using its open cap for **every choice** in its menu, allowing the other choices to vary. Otherwise choose a safe cap in every slot. Its center parameter $s$ lies in $I(a)$. Indeed both helpers have parameters at least $a$. At a positive limiting square the smaller helper has normalized parameter at most $.811$, and the cap has normalized parameter greater than $.300$. Their limiting ratio exceeds $.300/.811>.369$. At a collapse the ratio tends to one.

### The finite list of possible tracks

Use the finite windows of A331 §§5–6 about this marked slot and pass to a common subsequence. Subtract a reference square in each window, scale by the marked radius and use a common translation to put the marked center at zero. Write $W$ for the marked position and $Y$ for the remaining position. These are local labels with no prescribed adjacency. Use the two helper circles in whichever roles they occupy. The slot frames converge. The window bounds require only bounded displacements in slot units. They hold also on the earlier turns in our menu.

First consider limits along marked turn numbers tending to infinity. Then $|W|=1$. There are only finitely many directions occurring with the fourth point at diverging depth. Otherwise a fixed chart and choice of circles gives infinitely many directions. [A324](../../experiments/square-peg/lab/notes/circlepackets.md) then gives four moving circles or three moving circles and a fixed point. The collapse exclusion of [A332 §2](../../experiments/square-peg/lab/notes/roundtracks.md), the fixed-point exclusion of A332 §5 and the matched-group exclusion of [A333 §5](../../experiments/square-peg/lab/notes/roundexits.md) rule these out. A deep cap is within vanishing distance of an old endpoint in these units.

Work inside a closed angular interval with nonempty interior missing those exceptional directions. At sufficiently large marked turns and sufficiently late stages the fourth depth is uniformly bounded there, by compactness. For other caps count their join times as depths, and use zero depth for straight pieces. Otherwise a diagonal sequence gives a forbidden deep limit. Consequently the possible limiting fourth tracks there consist of finitely many lines, points and compact pieces of completed monotone polar graphs. In particular **another cap at bounded time contributes only finitely many lines**, since each fixed turn has a finite direction set and the angular adjustments vanish. This is why the direction lists are indexed by turn.

For $|W|=1$ remove the finitely many further directions of limiting hits on lines or fixed points, shrinking the interval again. Indeed infinitely many such directions would give a fixed fourth site by A324. For a point in a bounded-time cap, an old endpoint need only be within $.05$ in units of either moving neighbor by the choice of $k_0$ and $K$. This suffices in A332 §5, where the old continuation starts inside radius $.15$ and proceeds to radius 10. Only arm 1 uses bounded cap times along late subsequences. The other line and point tracks are old or limits of old points. Collapse is excluded as before.

### The remaining arcs force a contradiction

Split the bounded legs into angular strips of width at most $\pi/2$ before taking their limits. Each completed graph piece is a simple arc or a point. Indeed the angle minus the height is strictly increasing in the order of the compact connected graph, and the polar map is injective in a strip. This includes vertical fibers.

On an open subinterval write all possible fourth positions for $|W|=1$ as finitely many analytic branches $Y_\ell(\phi)$, using the two-circle formula of A332 §2. Omit the exceptional directions of coincident centers and isolated discriminant zeros. Remove the finitely many limiting hit directions contributed by constant branches. Infinitely many for one constant branch would again contradict the fixed-site argument. Shrink further so each remaining branch is regular and injective. For each branch and each compact graph piece, membership is a closed condition on the angle. Successively restrict the interval to make each of these finitely many conditions either everywhere true or everywhere false.

If a branch lies in a graph piece on the interval, its image contains a relative neighborhood in that piece of each of its interior points. This follows by using the simple arc coordinate. In particular nearby points of the **same limiting piece** must lie on the analytic arc, even if their marked radii differ from one.

### Solving in the reverse direction

For any such arc the corresponding possible $W$ positions, now allowing arbitrary marked radius, lie in the zero set of a nonzero polynomial in two real coordinates. To see this, parametrize the arc by a rational half-angle parameter for the unit circle. Its coordinates are rational functions with at most one square root by A324 §4. Now fix a point $Y$ on this arc and solve in reverse for $W$ using the two helper circles. With $Y$ as base, their centers in the side-vector plane are distinct except possibly at one $Y$, by A324 (2). That exception gives at most a circle of $W$ positions. Else a second circle intersection adjoins at most one further square root. The two coordinates of $W$ are algebraically dependent over the reals, since they lie in a finite algebraic extension of a rational function field in one variable. Equivalently use the monomial count of A324 §4 with at most four basis elements. Take the product for both branches and the exceptional circle, including isolated exceptional values by continuity or their own circle equations.

There are finitely many such polynomials. Each vanishes identically on only finitely many rays through the marked center, as seen from its first nonzero homogeneous part. Choose a direction in the surviving interval from $\bigcup_k D_k$ avoiding all these rays, using the limiting frame for reading directions.

For each sufficiently large **fixed** $k$ this direction is tested at every late stage. Take a limit of the corresponding witnesses first in stage, then let $k$ grow. Since $N_i\ge n+6$ in the marked slot, the limiting radii for fixed $k$ are at least $1+d_{2\pi(k+1)}$ by the hypothesis, monotonicity and interleaving. They tend to one as $k\to\infty$ by uniform upper decay. Thus there are infinitely many distinct radii on our ray.

Pass to a subsequence with one chart, one pair of helper circles, one fourth graph piece and a converging fourth point. A line or point recurring infinitely often would give the excluded unit-radius limit. The limiting fourth point lies on an accepted analytic branch. By the relative neighborhood property, all late fourth points of this subsequence lie on that arc. The reverse circle calculation places infinitely many radii on the zero set of a polynomial on the chosen ray, which is impossible. This proves the claim.

The lower bound is an extra hypothesis. Under A331 alone even the height on a fixed turn can tend to zero as the slot approaches the tip. Then the sequence of distinct limiting radii used in the last step need not exist.

### Verification scope

The accompanying [Python checks](../../experiments/square-peg/lab/test_spiral_growth.py) use exact fractions for the example weights, band inclusions, cut margins, slope estimates and the two lists of eligible roles. They use the radius enclosures as inputs. The existing tests for A316, A333 and PR 27 were run separately alongside these controls. The limiting, degree and compactness arguments still require mathematical review.
