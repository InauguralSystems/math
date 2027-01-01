# Spiral slots and the choice of cuts

**Proof draft · 29 December 2026**

For [InauguralSystems/math, PR #26](https://github.com/InauguralSystems/math/pull/26), examined at 2ce6389c04b6. These arguments have not been formalized in Lean or reviewed by a mathematician.

## Results

1. **One fixed role suffices in L366.** Each sufficiently small slot must have partners in the collection for the same one of the three inner roles. The proof uses only forward choices.
2. **A test using three annuli.** If retaining two coils can force only finitely many more retentions from every finite starting set, the cap argument works without restricting the fourth corner.
3. **A sufficient condition at the first opposite-spiral rate.** Both arms can have arbitrarily many slots. If, along some shrinking bands, one arm has small maximum $\mu_i^2(N_i+1)$, then there are turn-calm tails. The lap counts on that arm may still diverge.

The second and third results use estimates from [A331](../../experiments/square-peg/lab/notes/roundtails.md), itself a proof draft. They do not depend on the first result. The unrestricted square peg problem is left open.

## 1. One fixed inner role

### Statement

Use the model, slot and matching hypotheses of [A337 §1](../../experiments/square-peg/lab/notes/spiralroles.md). Use the spiral asymptotics in [A311 (1)](../../experiments/square-peg/lab/notes/slidingcuts.md), allowing squares on the limits. Write
$$
P(x)=x\exp(i\omega\log x),\quad Z=(1,B,C,D),\quad r_X=|Z_X|.
$$
Here $Z$ is a single normalized square on $P$ or on $P,-P$. The radii are positive and distinct, and $r_A=1$ is the largest. Retain the arm labels up to simultaneous interchange, the disjoint straight slots, the $C^1$ rescaled convergence and the independence of the three moving columns with one vertex fixed.

**Claim.** Fix $J\in\{B,C,D\}$. There is no infinite collection of slots accumulating only at the tip with the following property. Every sufficiently small member can play $J$ in a match whose other three slots belong to that same collection. For these chosen tuples the model centers are within $o(m)$ of a square, where $m$ is the least of their four slot scales. The normalized positions tend to $Z$ with the prescribed labels along every sequence of sources tending to zero.

### Forward choices preserve order

Choose one tuple per sufficiently small source. Denote its $X$-partner's outward arclength parameter by $p_X(s)$, with $p_J(s)=s$. The spiral asymptotics give
$$
p_X(s)/s\longrightarrow r_X/r_J.
$$
For each source arm the target arm is fixed by the labels. Each map is eventually strictly increasing on that arm's list of sources.

Indeed, suppose a sequence of sources $s<t$ tends to zero with a reversed or tied target. The positive ratio limits force $t/s\to1$. Set $\Delta_X=p_X(t)-p_X(s)$ and $H=\max_X|\Delta_X|$. Then $0<t-s\le H=o(s)$. Disjoint source intervals give $1.1(\mu_s+\mu_t)\le t-s$. Each tuple's minimum slot scale is at most its own source scale. Hence both square residuals are $o(H)$.

Subtract the two residuals and divide by $H$. The square equations are linear in the four positions. After extracting a subsequence and a common rotation at each scale, integrate the arm derivatives over the four signed intervals. Rescaled $C^1$ convergence puts the limit $v$ of $\Delta/H$ in the kernel of the limiting square differential. It has $\|v\|_\infty=1$ and $v_J\ge0$. Three-column independence bounds the kernel dimension by one. Multiplying the spiral square by $P(a)$ gives an actual variation with arclength speeds proportional to $(r_X)_X$, all positive. Thus $v$ is a positive multiple of this vector, contradicting the reversal or tie. No inverse role map was used.

### The expanding map fixes the index spacing

On any arm with infinitely many collection members list their parameters $s_1>s_2>\cdots\to0$. For each $X$ take the $J\to X$ partner, then take that partner's own $J\to X$ partner. This is possible eventually since intermediate parameters tend to zero. In the two-arm case the same sign change occurs twice. We obtain a strictly increasing map $F_X$ from a tail of indices into the original arm's indices with
$$
\frac{s_{F_X(n)}}{s_n}\longrightarrow \lambda_X=(r_X/r_J)^2.
$$

For any strictly increasing integer map, $F(n)-n$ is nondecreasing. Since $\lambda_A>1$, eventually $F_A(n)<n$. Its integer displacement stabilizes at $-k$ for some $k\ge1$. Substitution of $n+k$ and inversion give
$$
s_{n+k}/s_n\longrightarrow q=r_J^2<1.
$$
For any $X$ choose a fixed $M$ with $q^M<\lambda_X$. Then $s_{n+Mk}<s_{F_X(n)}$ eventually. Thus $F_X(n)-n<Mk$, and this displacement also stabilizes, say at $d_X$.

Compare $k$ shifts of $d_X$ with $d_X$ shifts of $k$, using reciprocal ratios for negative shifts. Both compute the limit of $s_{n+kd_X}/s_n$. Consequently
$$
\lambda_X^k=q^{d_X},\qquad r_X=(r_J^{1/k})^{k+d_X}.
$$
For $A$ the exponent is zero. For every other role it is a positive integer since $0<r_X<1$.

### Arithmetic contradiction

Here is a shorter form of [A337 §2](../../experiments/square-peg/lab/notes/spiralroles.md). Put $t=r_J^{1/k}$ and write $r_B=t^b,r_C=t^c,r_D=t^d$. At $u=t^2\in(0,1)$ the identity for opposite squared radii gives
$$
1+u^c=u^b+u^d,\qquad u^c=u^{b+d}-(1-u^b)(1-u^d)<u^{b+d}.
$$
Thus $c>b+d$. The relation $1+C=B+D$ for signed powers of $P(t)$ makes $P(t)$ an algebraic unit, since the leading and constant coefficients are both $\pm1$. Under every embedding of $\mathbb Q(P(t),i)$ into $\mathbb C$, the square equations still hold, possibly with orientation reversed. Thus $u=|\sigma(P(t))|^2$ satisfies the same first identity. No $u>1$ can do so, since then $1+u^c>1+u^{b+d}>u^b+u^d$. Every conjugate has modulus at most one and the identity embedding has modulus below one. This contradicts the absolute field norm of a unit.

### Where this stops

If the source is $A$, no partner expands the scale. If the source role varies with the slot, the fixed map need not be defined on an entire tail. Infinitely many hits in one role give no guarantee that their partners stay among those hits.

For an exact control on the recurrence, let $a_X=-\log r_X$ and take the set of log depths
$$
\mathcal T=\{m_Ba_B+m_Ca_C+m_Da_D:m_B,m_C,m_D\in\mathbb N_0\}.
$$
Use $s=e^{-t}$ at depth $t$ and both arm signs if necessary. Bounded depth intervals have finite occupancy. Every $t$ plays $A$ via the four depths $t+a_X$. Every positive $t$ also plays some inner role by subtracting a summand in one of its representations and using that earlier depth as the base. The translations are exact and preserve order wherever defined. Thus universal outer participation together with varying inner participation is compatible with the order and ratio rules. This example tests the recurrence only. Sampling exact spirals supplies actual squares and does not construct a square-free patch.

In [A331 §5](../../experiments/square-peg/lab/notes/roundtails.md) the marked slot can change with the stage, and the other slots can depend on the direction. These quantifiers leave the closure hypothesis of the claim unproved.

## 2. A test that leaves the fourth corner free

### The two retained slots

Use [A331 §§1–4](../../experiments/square-peg/lab/notes/roundtails.md), initially with monotone profiles. On the simple square-free two-arm patch let $s_i$ be outward model arclength at a slot center $c_i$, $\mu_i=o(s_i)$ its scale and $N_i$ its lap count. Write
$$
E_i=\mu_i^2(N_i+1).
$$
The quantity $E_i$ bounds the size of a partial area contribution up to a constant and a vanishing translation error. Use the whole-loop areas bounded below as in [A305](../../experiments/square-peg/lab/notes/turncalm.md), or a prescribed positive lower bound for an open patch. A sequence is turn-calm when the supremum of $|B|$, the absolute alternating primitive sum over new squares passing A305 (1), tends to zero. Here $B$ denotes the primitive sum, independently of the corner label in §1.

At depth $n$ retain a finite set $R$ of whole slots which includes all slots outside a sufficiently small neighborhood of zero. We may add **any finite number** of other slots to $R$. Outside $R$ leave slots with $N_i<n+6$ alone and use A331's radial caps on the rest.

The following details justify this freedom in the cutoff.

- For fixed $n$, uniform shrinking of the rounding charts makes the cap menu available throughout the chosen tail. Only finitely many unbounded-depth exceptions are retained at a given stage. The other lengths sum to at most $C(n+1)\sum_i\mu_i$. The actual endpoints of the replacement may be taken just outside the modified slots on both arms, tending to zero. The separation argument of A331 §2 only needs the projection margin $1.01<1.1$ and the simple rescaled limits.
- Each new square has an open cap vertex. As the largest modified center parameter tends to zero, all its parameters tend uniformly to zero by compactness, simplicity and square exclusion on the original patch. Denote their largest absolute value by $r$. Choose the neighborhood for each $n$ small enough that $(n+1)r^2\to0$, uniformly over the allowed caps and extra finite retentions. Scaling by $r$ shows all four parameters are comparable, since a vanishing parameter would give a positive limiting square through the tip. Slot center parameters at active vertices differ by $o(r)$ from the vertex parameters.
- For the primitive and the lifted turns, keep the terms of A331 §4 exactly for the active vertices in $R$. Whole-slot errors are unchanged, and every omitted partial slot has angular depth $O(n+1)$. The comparison of lifts uses the unchanged straight exits and the ordered secants of [A319 §4](../../experiments/square-peg/lab/notes/strandcaps.md). A retained slot cannot contribute three active vertices. Otherwise the cap vertex in a different slot is within $1.03\mu_i$ of its center by the opposite squared-radius identity, yet projects at least $(1.1-o(1))\mu_i$ away by slot separation. None of these bounds orders retained and shortened slots by size.

Suppose along a subsequence a passing square has $|B|\ge\eta>0$. A331 §4 now gives **two distinct retained slots** $i,j$ with opposite net signs of the signed alternating depths $D_i,D_j$ and
$$
|w_i-w_j|\min(|D_i|,|D_j|)\ge\eta/2,\qquad
\mu_i^2\le w_i\le1.01^2\mu_i^2.
$$
Indeed $2B=\sum w_iD_i+O((n+1)r^2)$ and the lifted turn equals $\sum D_i+O(n+1)$. The turn bound A305 (2) shows that the largest weight times $|\sum D_i|$ is $o(1)+o(|B|)$. Cancel opposite depth contributions in pairs. At most three retained slots occur, so at most two cancellations suffice. The remaining unmatched cost vanishes relative to $|B|$, giving the displayed inequality for one pair.

Choose $H>1$ larger than the uniform bound on ratios of participating center parameters and $K\ge1$ the corresponding two-sided bound on ratios of scales in A331 §1. Since $|D_i|\le4\pi(N_i+1)$ and $|w_i-w_j|\le1.01^2 K^2\mu_i^2$, and likewise for $j$,
$$
E_i,E_j\ \ge\ \frac{\eta}{8\pi\,1.01^2 K^2}. \tag{1}
$$
At each helper a vertex of the net sign has depth tending to infinity. Its distance to its center divided by its slot scale tends to one by uniform decay. The same holds for any open cap vertex in its own slot $k\notin R$.

### A finite closure criterion

For $e>0$, a tail $s_i<\rho$ and a fixed $0<\delta<1$, take only slots with $E_i\ge e$ as vertices. Join three distinct slots by a triple if their center parameters have maximum-to-minimum ratio at most $H$ and three corners of some positive square can lie in their three closed annuli
$$
(1-\delta)\mu_i\le |z-c_i|\le(1+\delta)\mu_i.
$$
The fourth position is entirely free. Start with any finite vertex set. Whenever two members of a triple are present, include the third. Call the union over finite iterations its closure.

**Criterion.** If for every $e>0$ there are $\rho>0$ and $0<\delta<1$ for which every finite starting set has finite closure, turn-calm tails exist. The same conclusion holds with the larger graph obtained by permitting collapsed triples in the annulus test.

**Proof.** At stage $n$ use $e=1/n$ and the corresponding $\rho_n,\delta_n$. First choose the depth of the cap menu sufficiently large for this stage, then the outer bound $b_n$ on modified center parameters sufficiently small. We can require the estimates above with $|B|\ge 1/\sqrt n$ and annular error at most $\delta_n$ as follows. For each fixed large $n$ let the menu depth tend to infinity and shrink $b_n$ accordingly. If these estimates failed arbitrarily late at that fixed tolerance, a contrary sequence would give the two retained helpers and the cap just proved, with normalized radial errors tending to zero. Require also that the three centers in such a witness have parameters below $\rho_n$, and take $b_n<\min(\rho_n,1/n)$. By (1) both helpers have $E_i\ge1/n$ for all sufficiently large $n$.

Take the closure of the finite high-$E$ seed with $b_n\le s_i<\rho_n$. Retain it and all slots with $s_i\ge b_n$. Also retain every low-$E$ target in the tail that can complete an annulus triple with two members of this closure, using the same ratio cutoff. This adds finitely many slots since each fixed pair bounds target parameters away from zero. It creates no new eligible high-$E$ helper. A passing square with $|B|\ge1/\sqrt n$ would now have both helpers in the closure, forcing retention of its cap slot in either case. This is impossible. The resulting replacements are turn-calm.

A simple sufficient count test is $|V(F)|-|F|\to\infty$ uniformly for finite sets $F$ of triples with $|F|\to\infty$, where $V(F)$ denotes their union. From $m$ initial vertices, $p$ productive additions use $p$ distinct triples covering at most $m+p$ vertices. This contradicts the count test if the process is infinite. For instance a forest in the bipartite incidence graph has $|V(F)|\ge2|F|+1$ for any nonempty $F$.

**An explicit test for a triple.** With $i$ the right-angle site and either orientation, compute
$$
d=\big|c_k-(1\mp i_{\mathbb C})c_i\mp i_{\mathbb C}c_j\big|,
\quad (l_1,l_2,l_3)=(\sqrt2\mu_i,\mu_j,\mu_k),\quad L=\sum l_p.
$$
Here $i_{\mathbb C}=\sqrt{-1}$. A necessary condition is
$$
\max(0,2\max_p l_p-(1+\delta)L)\le d\le (1+\delta)L.
$$
It follows by the triangle and reverse triangle inequalities for the three independent displacement vectors. Try all right-angle sites and both orientations. Keeping every triple that passes this necessary test only enlarges the graph. The criterion is sufficient, and failure of the test for finite closure would not establish an actual obstruction.

## 3. A condition on one arm at the first opposite-spiral rate

The next result uses the two-helper estimate of §2 directly. It requires no assumption about finite closure.

Use the first opposite-spiral asymptotics of [A316 §§1–3](../../experiments/square-peg/lab/notes/criticalspiral.md) and the two-arm hypotheses of A331. Call the arms 1 and 2. Either arm may be chosen as arm 2.

**Claim.** Put $\theta=369/1000$ and $L=10/3$. With the maximum over the empty set taken to be zero, suppose
$$
\liminf_{a\downarrow0}
\max_{\substack{i\text{ on arm }2\\\theta a\le s_i\le La}}
    \mu_i^2(N_i+1)=0. \tag{2}
$$
Then turn-calm tails exist. This permits arbitrarily dense slots on both arms, arbitrary handedness and independent monotone profiles as in A331. It needs no control on the fourth corner's path.

### Choose two different thresholds

Take a sequence $a\downarrow0$ witnessing (2). Retain all slots with center $s_i\ge a$ on arm 1 and $s_i\ge\theta a$ on arm 2. As in §2 leave short slots unchanged and shorten the remaining long slots. At each shortened slot choose a permitted radial cap whose direction is closest to the inward model tangent, pointing toward smaller parameter. The mesh in A331 §2 approximates that direction to $O(1/n)$ even though the exit ray itself is excluded. Use either permitted gap. The thresholds apply to centers. The actual endpoints of the replacement lie outside the modified slots. Choose successive members of the sequence sufficiently far out to meet the fixed-depth chart and localization requirements of §2.

Assume there are passing new squares with $|B|\ge\eta>0$ along a subsequence. Take two retained helpers and one cap vertex $W$ as in §2. Each helper has $E_i$ bounded below by a positive constant.

Scale by the largest of the four model parameters. At a collapse all four parameters have limiting ratio one on a single arm. At a positive limiting square A316 gives exactly two corners on each arm, with normalized radii
$$
1,\quad .658<r_B<.659,\quad .300<r_C<.301,\quad .810<r_D<.811.
$$
The arclength ratios are the radius ratios. The same limits hold for centers at active slots since $\mu_i=o(s_i)$. Thus the ratio of any two of the three participating center parameters is eventually less than $L$ in either case.

Every retained helper on arm 2 would be in $[\theta a,La]$, because the cap center has parameter below $a$. This contradicts (2) and (1). Both helpers are therefore on arm 1.

A positive limiting square would put the cap on arm 2. The smaller of the two arm-1 helper parameters has normalized limit at most $.811$ and the cap parameter has normalized limit greater than $.300$. Their limiting ratio, cap divided by smaller helper, exceeds $.300/.811>\theta$. But the cap is below $\theta a$ and both helpers are at least $a$. This excludes the positive limit.

### Exclude the collapse

All three slots now lie on arm 1. The two retained centers are farther out than the cap center. Scale by the cap slot scale, rotate the outward tangent to the positive real axis and place the cap center at zero. All three center distances stay bounded in these units. Indeed the uncoiled model is almost straight across this collapsing parameter band, and the radius errors from the three centers are bounded by comparability. If their span were unbounded, dividing by that span would give three collinear corners of a square with at least two distinct, which is impossible.

Pass to a limit. The cap vertex is at $W=-1$ by the chosen direction and uniform height decay. Write $d_i,d_j$ for the positive distances along the line from $W$ to the two helper centers, and $r_i,r_j$ for the helper slot scales in these units. Both scales are positive. Disjoint slot interiors, the half-length lower bound and the $C^1$ limit give
$$
d_i\ge1.1r_i,\qquad d_j\ge1.1r_j,\qquad
|d_i-d_j|\ge1.1(r_i+r_j).
$$
The helper vertices lie within $1.01r_i,1.01r_j$ of their centers respectively. Three vertices of any square form a right isosceles triangle.

- **Right angle at $W$.** Before moving the helper centers to the actual vertices, the norm of the quarter-turn residual is $\sqrt{d_i^2+d_j^2}$. This exceeds $1.01(r_i+r_j)$ by the separation bound. The two allowed movements cannot cancel it.
- **Right angle at helper $i$.** The residual has norm $\sqrt{d_i^2+(d_j-d_i)^2}$, at least $1.1\sqrt{r_i^2+(r_i+r_j)^2}$. The displacement allowance is at most $1.01(\sqrt2r_i+r_j)$, since the right-angle coefficient has modulus $\sqrt2$. By Cauchy–Schwarz,
  $$
  \sqrt2r_i+r_j=(\sqrt2-1)r_i+(r_i+r_j)
  \le\sqrt{4-2\sqrt2}\sqrt{r_i^2+(r_i+r_j)^2}.
  $$
  The strict gap $1.01\sqrt{4-2\sqrt2}<1.1$ excludes the triangle. Interchanging the helpers covers the remaining case.

This exhausts both orientations and every location of the right angle. Hence no subsequence has passing new squares with $|B|$ bounded below. This proves the claim.

### Consequence and limitation

Under these hypotheses a failure of turn-calm tails would require a fixed $e>0$ such that **on each arm, every sufficiently small band $[.369a,(10/3)a]$ contains a slot with $\mu_i^2(N_i+1)\ge e$**. In particular, each such band on each arm must have a slot with $N_i\ge e/(2\mu_i^2)$ once $\mu_i^2\le e/2$. Large lap counts at isolated scales can leave gaps between bands. Even with full coverage the signed contributions may cancel.

For example, on just one arm $N_i=O(\mu_i^{-p})$ with $0\le p<2$ suffices. At $N_i=\lceil\mu_i^{-2}\rceil$ the weight no longer decays, and a sufficiently frequent sequence on both arms defeats this sufficient condition. Neither this numerical pattern nor failure of the closure test is a square-free curve.

For a closed loop locally rectifiable off this tip, [A305 §2](../../experiments/square-peg/lab/notes/turncalm.md) gives the corresponding inscribed-square implication, conditional on that argument and its dependencies. This proof does not show that every admissible patch obeys (2), or that failure of (2) forces a common inner role.

## Checks and status

The [Python checks](../../experiments/square-peg/lab/test_spiral_slots.py) use exact arithmetic for displacement, changing roles, closure, band gaps and §3’s margins. The two A316 interval tests also passed at the revision above. The limiting arguments, cap estimates and classification remain proof drafts.
