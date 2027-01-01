# Paired observations and the square peg problem

**Conditional proof draft · 1 January 2027 · Inaugural Systems / math**

[Review PDF](Paired_Cuts.pdf) · [Lean results and assumptions](Paired_Cuts_Lean.md) · [Regression tests](../../experiments/square-peg/lab/test_paired_cuts.py)

## 1. What would certify a square?

Jonathon McReynolds asked what [paired observations, PR 28](../../notes/paired-observations.md) add to the open arguments. Suppose a record says that length $s$ occurs both as a long side and as a short side of an inscribed rectangle. Which rectangle supplied each reading? Two rectangles with sides $(2s,s)$ and $(s,s/2)$ give that report without either being a square.

[Spiral Growth, PR 27](Spiral_Growth.md) used two linked cuts. **Choose the cuts independently here.** Under the spiral hypotheses a hypothetical square-free loop would have to support one entire family of tests at each sufficiently small scale. The family may change when the scale changes. Its geometry, turns and signed areas must be compatible at the same target. To defeat this requirement for every choice of bounds, find gaps in both families at the same arbitrarily small scales. Their targets can differ. Sections 2–5 derive the test. Section 6 gives counterexamples to simpler tests. Section 7 applies the result to unequal arm drift.

### A general identity for paired rectangle data

Fix one Jordan curve of diameter $D$. For each genuine inscribed rectangle keep its two side lengths together, ordered $X\ge Y$. Include the dummy pair $(0,0)$. Let $S$ be its largest inscribed square side, zero if absent. For $\epsilon>0$ allow arbitrary finite probability mixtures of these reports. Then
$$
 S=\lim_{\epsilon\downarrow0}\ \sup\{\mathbb E Y:\ \mathbb E(X-Y)\le\epsilon\}. \tag{1}
$$
A largest square exists when $S>0$ by compactness of the four vertices. Concentrating on it, or on the dummy pair, proves the lower bound. For $a>S$, among reports with $Y\ge a$ the minimum gap $\delta_a$ is strictly positive if that set is nonempty. Otherwise a converging sequence of vertex tuples would give a square of side at least $a$. Thus
$$
 \mathbb E Y\le a+D\Pr(Y\ge a)\le a+D\epsilon/\delta_a .
$$
An empty set contributes zero. Let $\epsilon$ decrease to zero, then $a$ decrease to $S$. In particular $\limsup \mathbb E Y>0$ along mixtures with $\mathbb E(X-Y)\to0$ is enough. Orient every record the same way before averaging.

### A false positive even within one family

Under square exclusion, the [L290 draft, §§1–4](../../experiments/square-peg/lab/notes/widthfan.md) supplies one connected family realizing every $0<x\le w$ as a longer side. Start at such an $x_0$ and repeatedly take a rectangle $(x_j,x_{j+1})$ in the family. Then $x_j$ decreases to zero, since any positive limit would give a square. The long and short empirical distributions differ only by the two endpoint masses divided by $N$. Their mean gap is $(x_0-x_N)/N\to0$, yet their mean short side also tends to zero. This is a conditional consequence of the hypothetical family. It does not construct a square-free loop.

**Scope.** Lean checks (1) on every compact plane set and the chain argument assuming width coverage. For §§2–7 it checks the independent choice of targets, the balancing estimate, numerical bounds and conditional drift implications. The proofs assume geometric recurrence and the projection estimates. The passage from turn-calm tails to a square remains outside Lean. No mathematician has reviewed this draft. The general square peg problem remains open.

## 2. One family must cover the full interval

### Hypotheses and units

Use the full hypotheses of [Spiral Growth §§1–4](Spiral_Growth.md), [A331 §1](../../experiments/square-peg/lab/notes/roundtails.md) and [A317 §§1–2](../../experiments/square-peg/lab/notes/spiraldetour.md). In particular there is a simple square-free model of two arms with the first opposite logarithmic spiral asymptotics in $C^1$ on compact positive bands. Use the simple decorated patch with independent monotone interleaved profiles, the specified roundings, disjoint slots, comparable scales on comparable bands and uniform decay at large depth. We may suppose the patch square-free. For the closed-loop conclusion assume a Jordan loop locally rectifiable off this tip and the replacement and selection hypotheses of [A298](../../experiments/square-peg/lab/notes/calmtails.md) and [A305](../../experiments/square-peg/lab/notes/turncalm.md).

Measure outward model arclength in units of the physical scale $r$. At slot $i$ the center parameter is $s_i$, the physical scale $\mu_i=o(s_i)$, the half-length $b_i\mu_i$ with $1.1\le b_i\le2$, and the lap count $N_i$. Write
$$
 m=m(r)=\max_{.05\le s_i/r\le10}\mu_i/r,\qquad E_i=\mu_i^2(N_i+1).
$$
An empty maximum is zero. Then $m\to0$. The [A316 template](../../experiments/square-peg/lab/notes/criticalspiral.md) has radii $1,r_B,r_C,r_D$ in cyclic order. The innermost vertex $C$ is on arm $h\in\{1,2\}$, defining family $h$. Put $\bar h=3-h$.

Use the **actual projected model** $u_j^{(h)}(q)$ and remaining scalar error $H_h(q)$ from A317 (2), suppressing $r$. Here $q$ is the scaled parameter at $C$. The normal has Euclidean norm one in the four-vertex product. Retain this normalization for every numerical threshold below. The limiting linear maps alone need not be accurate to order $m$.

### Proposed necessary condition

A turn-calm sequence makes the supremum of the absolute alternating primitive over new squares passing A305 (1) tend to zero. If no such sequence exists, there are $K,e,\kappa>0$ such that at **every sufficiently small** $r$, $m>0$ and
$$
 \boxed{\quad\exists h\in\{1,2\}\quad\forall x\in[1,2]\quad R_h(r,x;K,e,\kappa).\quad} \tag{2}
$$
The report $R_h$ requires a single assignment to two or three of the roles
$$
                     A_{\bar h},\quad D_{\bar h},\quad B_h .
$$

* Assign distinct active slot candidates in the band defining $m$ on the specified arms. Require $|s_i/r-u_j^{(h)}(x)|\le Km$ for each slot $i$ assigned to role $j$.
* Two assigned slots have $E_i\ge e$ and opposite signs after multiplying their traversal hands by the alternating square signs. The same assignment must pass the balanced turn and area test of §4 with value at least $\kappa$.
* The error satisfies $|H_h(x)|<1.68m$. If only two roles are assigned, it satisfies $|H_h(x)|<1.23m$.

Failure of (2) for every proposed set of constants forces a turn-calm sequence. Under A305 this forces a positive square on the closed loop. The slots may change with $x$.

## 3. Separate the two cut choices

### Local construction

Assume there is no turn-calm sequence. Along all sufficiently small replacements of the kind below there is a passing new square with $|B_{\rm area}|\ge\eta$ for a uniform $\eta>0$. Otherwise a diagonal choice gives turn-calm tails. Here $B_{\rm area}$ is the alternating sum of the real primitive $df=(X\,dY-Y\,dX)/2$ on the local patch. The fixed lower bound on the periods is understood.

For $m>0$ prescribe **any** pair $(x_1,x_2)\in[1,2]^2$. Set $\delta=100m$. For each arm independently use the interval $[x_h-\delta,x_h+\delta]$. The strip argument of [Spiral Growth §3](Spiral_Growth.md#3-choosing-two-cuts) excludes length at most
$$
 (2/2.2)(2\delta+12m)<2\delta .
$$
Slide a surviving point inside a slot to its inner end. The slide costs at most $4m$, so $|c_h-x_h|\le104m$. Except for a possible adjoining slot every retained center is more than $3.1\mu_i/r$ beyond that cut.

Use the same restoration (4) in PR 27 with $b=\sqrt m$, $p=10^{-7}$. In particular its displacement magnitude at scaled parameter $t$ is $\chi(t)t^{-6}\min\{b,p(c_h-t)_+\}$, normal at the inner role with the favorable sign of $H_h$. We use $m=o(b)$ and $b\to0$. PR 27 needed $b=o(\delta)$ to order its two linked cuts. We drop that ordering and prove the tighter localization directly.

### Why the other cut cannot supply a new corner

The graph, primitive and collapse estimates of PR 27 §§3–4 use the local slope bound, the inward strips and the fixed range of the cuts. All still hold. In particular an all-new square has primitive $O(r^2)$. In a collapse the equal-span estimate gives width below $2.03M$ for the largest active scaled slot size $M$. Its center must adjoin the cut, and any second active slot is too far out. This contradicts the two contributions needed for $|B_{\rm area}|\ge\eta$.

In the positive limit $q\in[1/5,5/2]$ eventually. Indeed a retained parameter is at least $1-o(1)$, a new one is at most $2+o(1)$, and the largest-to-smallest ratio tends to less than $3.4$. If $C$ is on its plateau, its displacement $d=q^{-6}b$ dominates $m$. Other new displacements are at most $d/64$ since their parameters exceed $2q$. Their combined adverse normal contribution is at most $3(3.4)/64$ of the favorable one. This contradicts A317 (2) as in PR 27 (4)–(5). Thus
$$
 q\ge c_h-b/p\ge1-o(1).
$$
All three other parameters now exceed both cuts, since their limiting ratios to $q$ exceed $2.1$. A new square must therefore use **only $C$** on the restored part. When $m=0$, cut directly at the targets and restore the bare model. The same localization gives no active retained slots and primitive $O(r^2)$, so this case cannot recur.

## 4. Keep geometry, turn and area on the same record

### Localize the window

Let $d$ now denote the displacement of $C$ on the ramp. All retained displacements are $O(m)$. The sign choice and [A317 (2)](../../experiments/square-peg/lab/notes/spiraldetour.md) give
$$
 |H_h(q)|+|n_C|d\le O(m)+o(d+m).
$$
The unit normal component $|n_C|$ is bounded below. Absorption gives $d=O(m)$ and $c_h-q=dq^6/p=O(m)$. Thus $q=x_h+O(m)$ with uniform constants. The regular projection in A317 (2) puts each active retained parameter within $O(m)$ of $u_j^{(h)}(x_h)$. Moving to the slot center costs at most $2m$. This gives a common $K$.

### Balance before comparing areas

At a positive limiting square, the three remaining sites are separated and each active slot contributes one vertex. Let $\xi_i$ be its hand in traversal order times the sign at its role in $(-,+,-,+)$. A simultaneous reversal is harmless. Use the actual angular depth $t_i$, terminal depth $T_i$ and the profile $v_i$ of [A331 §§3–4](../../experiments/square-peg/lab/notes/roundtails.md). Write
$$
 g_i(t)=\mu_i^2\int_0^t(1+v_i(a))^2\,da,\qquad
 \mathcal C(I)=\max_{\substack{0\le z_i\le T_i\\ \sum_{i\in I}\xi_i z_i=0}}
                   \left|\sum_{i\in I}\xi_i g_i(z_i)\right|. \tag{3}
$$
This maximum relaxes geometry while retaining exactly balanced signed depths. By PR 27 (5), A331 (1) and A305 (2), in physical units
$$
 2B_{\rm area}=\sum_{i\in I}\xi_i g_i(t_i)+O(r^2),\qquad
 \left|\sum_{i\in I}\xi_i t_i\right|\le C_0(1+|B_{\rm area}|).
$$
Reduce depths of the excess sign until the signed sum is zero. This is possible within the allowed intervals. The change in the signed primitive is at most $1.01^2(rm)^2 C_0(1+|B_{\rm area}|)$ because $g_i$ is $1.01^2\mu_i^2$-Lipschitz. Thus
$$
 \mathcal C(I)\ge(2-o(1))|B_{\rm area}|-o(1).
$$
We can take $\kappa=\eta$ eventually. Only a necessary test has been derived. The trimmed depths need not be actual corners.

By the two-contribution estimate in PR 27 §4, the **same** assignment has an opposite-sign pair with $|w_i-w_l|\min(t_i,t_l)\ge\eta/2$, where $w_i=g_i(t_i)/t_i$ for positive depth. In particular both depths tend to infinity and both $E$ values exceed a common positive $e$ by scale comparability and $T_i\le4\pi(N_i+1)$. The third slot can have small $E$.

For a hypothetical square-free closed loop [A305 §2](../../experiments/square-peg/lab/notes/turncalm.md) gives more. Its fixed selected fraction $q_*>0$ and limiting area $P$ give $\operatorname{dist}(B_{\rm area},P_j\mathbb Z)\to Pq_*$ along selected candidates for every replacement sequence. Hence any fixed $\kappa<2Pq_*$ can be used, with appropriate constants. This uses the actual periods $P_j$ before taking limits.

## 5. A numerical obstruction with no fitted threshold

### The projected error

In [A312 §2](../../experiments/square-peg/lab/notes/limitdegree.md) and [A317 §2](../../experiments/square-peg/lab/notes/spiraldetour.md), $n_j$ is normal to the limiting tangent, and $|n_j|=r_j/L$ where $r_A=1$ and
$$
 L^2=1+r_B^2+r_C^2+r_D^2=2+2r_C^2 .
$$
For an active retained role $j$, first move from its assigned straight-slot parameter to the center. This costs $o(m)$ in the normal projection by $C^1$ convergence. The remaining displacement is at most $1.01\mu_i/r$ in scaled units. At the two deep roles of §4 the stronger bound $(1+o(1))\mu_i/r$ holds by uniform profile decay and shrinking rounding charts. Unmodified model points contribute zero displacement.

The residual $H_h$ tends to zero in $C^1$ on the compact interval by the projected model convergence and its identically zero limit. Hence changing $q$ to $x_h$ costs $o(m)$. Drop the favorable displacement of $C$ from the signed normal equation. At most one of the three remaining radii needs the extra $.01$ allowance, and its template radius is at most one. By the [A316 enclosures](../../experiments/square-peg/lab/notes/criticalspiral.md),
$$
 \frac{|H_h(x_h)|}{m}
 \le \frac{1+r_B+r_D+.01}{L}+o(1)
 \le \frac{2.480}{\sqrt{2.18}}+o(1)<1.68
$$
for small $r$. With two active roles both are deep. The bound becomes $1.811/\sqrt{2.18}+o(1)<1.23$. The strict numerical margins matter. Neither inequality specifies a finite starting scale.

**Refinement in Lean.** Retaining $1+r_C^2=r_B^2+r_D^2$ couples numerator and denominator. Given the template enclosures, normalization and the respective projection estimates with additive error at most $10^{-4}$ in $|H_h|/m$, Lean gives $1.679$ and $1.227$. We keep the original sufficient thresholds in (2) and (4).

### The quantifier change

Fix $\kappa=\eta$. If there were no uniform constants, take $r_n<1/n$ and a missed target on each arm for $K=n$ and $e=1/n$. Make both cuts there. Along a subsequence the limiting family is fixed and the preceding estimates give its report with some fixed $K_0,e_0>0$. This gives the report also for $n,1/n$ eventually, a contradiction. Equivalently, with uniform constants and for each sufficiently small $r$,
$$
 \forall x_1,x_2\in[1,2]\qquad R_1(r,x_1)\ \lor\ R_2(r,x_2) .
$$
Neither report mentions the other target. If each family missed one target, choosing those two targets together would contradict this display. This proves (2). The specific sign and area data can vary with the target. **The family index can be fixed across a whole band.**

### A directly testable consequence

If there are arbitrarily small scales with $m>0$ at which **both** families have a target $x_h$ with $|H_h(x_h)|\ge1.68m$, then a turn-calm sequence exists. The two $x_h$ may differ. Separate sequences of scales need not suffice, since the families can take turns covering the interval. On a qualifying closed loop this gives a positive square. Even where the error is smaller, a target with error at least $1.23m$ requires all three retained roles to be active in a successful report.

## 6. What the tests add and what can still fail

### Separated gaps

When all slots have the same traversal hand, the alternating signs require role $A$ in every successful pair in (2). If the hands are constant on each arm and opposite between arms, role $D$ is necessary instead. The two other roles have the same sign in each case. Thus for one family the entire projected interval of the mandatory role has a center of weight at least $e$ within $Km$ of **each** point. This is stronger than a positive total length of heavy slots.

For a simplified control, give family 1 an unavailable interval $[1.6,1.7]$ and family 2 an unavailable interval $[1.2,1.3]$. Every common target passes one family. The independent pair $(1.65,1.25)$ defeats both. The [companion tests](../../experiments/square-peg/lab/test_paired_cuts.py) also check this with holes in projected slot positions using A316's radii. The script checks finite arithmetic and logic. The simulated gaps describe availability only. They do not exhibit a Jordan curve or refute PR 27, whose original linked cuts use a different second row.

### A sufficient condition even for very large lap counts

For each fixed $K$ consider the windows of §2, allowing all assignments in them, including low-weight slots. Suppose along a sequence $r\downarrow0$ we can choose one target on each arm so that, uniformly for those assignments, each opposite-sign pair satisfies
$$
 |\mu_i^2-\mu_l^2|\min(T_i,T_l)=o(1)
$$
and every assigned slot satisfies $g_i(T_i)-\mu_i^2 T_i=o(1)$. Then (3) is uniformly $o(1)$. Indeed the profile excess is nonnegative and nondecreasing. The nominal linear parts cancel in at most two transfers of balanced depth between opposite signs, each costing at most the displayed pair bound. This contradicts (2). For example, equal scales across the relevant slots at each stage and $v_i(t)\le C/(1+t)^2$ suffice even for unrestricted counts. No realization of arbitrary profile data by a simple square-free patch is assumed.

### Why two matching histories may still mislead

With only two opposite signs, (3) is the maximum of $|g_1(t)-g_2(t)|$ up to the shorter terminal time. With three roles the expression can be $|g_1(t)+g_2(u)-g_3(t+u)|$. Even identical nonlinear histories need not cancel. For an arithmetic control take identical slots of scale $1/n$, $T=2\pi n^4$, heights $u_n(t)=c/\sqrt{n^2+t}$ and $v_n(t)=c/\sqrt{n^2+1+t}$, $0<c\le.01$. They interleave because $1<2\pi$. Integration yields
$$
 2g(T/2)-g(T)\longrightarrow4c\sqrt{2\pi}(\sqrt2-1)>0 .
$$
Equal-depth pairs all cancel. This control concerns the relaxation only. It imposes no square geometry.

**Remaining gap.** The analysis has not ruled out a family passing every window with three compatible roles, or proved that every Jordan curve has this spiral structure. The [moving algebraic arc in L361](../../lemmas/geometry/L361-roundtracks.md) remains a separate issue. A next test is to require the actual depths to meet the geometric and signed constraints together, before the relaxation in (3).

## 7. Apply the test to PR 27 and unequal arm drift

Use the model arms from §2. Suppose the phase error of an **uncoiled** model point $z$ on arm $h$, in physical coordinates, is
$$
 e_h(z)=\arg z-\omega\log|z|-\beta_h
       =a_h|z|^\nu+o(|z|^\nu),\quad \nu>0 ,
$$
using the small branch modulo $2\pi$, with $\beta_1=0$ and $\beta_2=\pi$. The real coefficients can differ. Let $D_\omega=\sqrt{1+\omega^2}$, $R(x)=x/(r_C D_\omega)$ and put
$$
 U=1-r_D^{2+\nu},\quad V=r_B^{2+\nu}-r_C^{2+\nu},\qquad
 \Delta_h=a_{\bar h}U-a_h V .
$$
Here $U>V>0$ by the squared-radius identity and strict convexity of $t^{1+\nu/2}$ on positive $t$.

**A sufficient condition.** With $L$ from §5, turn-calm tails exist if
$$
 \liminf_{r\downarrow0}\frac{m(r)}{r^\nu}
 <\frac{R(2)^{1+\nu}}{1.68\,D_\omega L}
      \min\{|\Delta_1|,|\Delta_2|\}. \tag{4}
$$
This tests the model against the slot allowance. It imposes no lap-count bound.

### Derivation

Take a sequence realizing the strict inequality. If there were no turn-calm sequence, fix a successful family along a subsequence by (2). Take $x=2$. Let $Z$ be the tuple of scaled model points at the projected parameters. With $Q$ the orthogonal projection onto the complement of the square plane as in [A312 §1](../../experiments/square-peg/lab/notes/limitdegree.md), $QZ=H_h(x)n$. The tuple $Z'=Z-H_h(x)n$ is therefore a genuine square for sufficiently small $r$. Its vertices need not lie on the model.

After the common rotation is removed, $|Z_j|\to R(x)r_j$. Restore that rotation and physical scale when reading phase. Since $|H_h|<1.68m=O(r^\nu)$, all four phase errors for $Z'$ are $O(r^\nu)$. The [A316 first-order identity (2)](../../experiments/square-peg/lab/notes/criticalspiral.md#4-the-side-of-the-family) makes their alternating sum with weights $r_j^2$ equal to $O(r^{2\nu})$. For $Z$ this sum, with first sign positive, is $r^\nu R(x)^\nu\Delta_h+o(r^\nu)$. In scaled coordinates the phase gradient at $Z_j$ has norm $D_\omega/|Z_j|$. Cauchy–Schwarz bounds the difference by
$$
 \left(\sum_j r_j^4\,D_\omega^2/|Z_j|^2\right)^{1/2}|H_h|+o(r^\nu)
 =\frac{D_\omega L}{R(x)}|H_h|+o(r^\nu).
$$
Multiply by $R(x)/r^\nu$ to contradict (4).

### Which cases are left?

In [PR 27 §1](Spiral_Growth.md#1-a-counterexample-on-an-open-patch), $a_1=a_2=-1$, $\nu=1$ and $\mu_j\asymp s_j^3$ give $m=O(r^2)$. Both defects are nonzero. This recovers its turn-calm implication for either lap-count growth law. For $m=o(r^\nu)$ and nonzero coefficient vector, only $a_1/a_2=V/U$ or $U/V$ escapes this test. When $\nu=1$, the radius box gives $.549<V/U<.556$. The squared-radius identity sharpens this to $.55161<V/U<.55295$ in Lean. If just one coefficient is zero, both defects are nonzero. The exceptional ratios express first-order cancellation only.

Even at either exceptional ratio, $U>V$ prevents simultaneous cancellation. If $m=o(r^\nu)$ and no turn-calm sequence exists, (2) must therefore select the **same family at every sufficiently small scale**. Under the constant-hand hypotheses of §6 this fixes the arm of the mandatory role as well. Its heavy centers must cover every small parameter $s$ to within $O(\mu_i)$. Indeed for role $j$ choose $r$ with $s/r=1.5r_j/r_C$. Then $s/r$ is inside $u_j^{(h)}([1,2])$ for small $r$, and $rm=O(\mu_i)$ by comparability.

**Record.** Prepared by OpenAI Codex using [InauguralSystems/math at 09b28be](https://github.com/InauguralSystems/math/tree/09b28bee10b8c5c3d30b73f764210a11f64dd2856d78c2dafae25b670bcc8b55).
