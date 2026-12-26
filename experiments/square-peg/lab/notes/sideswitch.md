# An exchange of the two side orders at a common action

Status: Proof draft

Use [L234](selector.md), [L235](attain.md), [L237](angleinterval.md),
[L238](splitangle.md) and its [ordered rectangles](rectglue.md),
[L273](sidemoments.md), [L274](oneside.md) and [L276](sidetraverse.md).
AI denotes Asano and Ike, [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).

We use the degree-one map **to the half turn** as a fixed test over the whole coefficient interval. This gives one selector on a large box. It is unnecessary to identify it with a selector defined using an intermediate reference angle.

## 1. Statement

Assume the Jordan curve is square-free. Its trace is null. Normalize its enclosed area to $\pi$ and use the clockwise labeling of [L272](sideoffset.md). Thus $X,Z=m\pm v$, $W,Y=m\pm e^{-i\beta}v$, $J=|v|^2$, $x=|X-Y|$, $y=|X-W|$. On a smooth approximation put
$$
 B=f(W)+f(Y)-f(X)-f(Z)\pmod\pi,\qquad df=(z_1\,dz_2-z_2\,dz_1)/2.
$$
Use any sequence of smooth positive approximations of area $\pi$ converging as traversals. In the geometric refinement below use the sequence of L276 §2.

There are constants $0<k_1<1$, $s_0>0$, $b>0$ and one Lipschitz function $D(s,k)$ such that **for every $0<s<s_0$** there is $k_1<k<1$ where the following holds. Write $d=D(s,k)\in[b,\pi-b]$. There are two limiting readings
$$
        0\le L<\frac{s}{1-k}<H,\qquad
        (x,y)=(s+kL,L),\ (s+kH,H).                              \tag{1}
$$
Each reading is obtained from genuine rectangles on the approximations, with
$$
                         B\longrightarrow -d-sy/2\pmod\pi .      \tag{2}
$$
The letters $L,H$ denote the low and high values of $y$. The positive readings give actual rectangles on the original trace. The approximating matches need only satisfy the side relation in the limit. The two limits can be required along the entire chosen approximation sequence.

Under either hypothesis of L276 (countable compact exceptions and regular $C^1$ elsewhere, or compact exceptions of upper box dimension below $1/2$ and regular $C^2$ elsewhere), for $s$ outside the same fixed null set $N$, **both** readings are positive. In particular this holds for almost every small $s$ if the curve is locally regular $C^1$ off one point. The lower reading has $x>y$, the higher has $x<y$, and both labeled sides of the higher one are strictly larger. The rectangles are distinct even after forgetting the labels. The phase difference in their rotation order is $-s(H-L)/2$ modulo $\pi$. It is an identity of limiting phases. At regular vertices the primitive converges locally after passing to a subsequence and fixing an anchor on each regular chart, as in [L275 §4](sidevolume.md).

There is a further restriction. The switches in the proof lie in countably many locally Lipschitz graphs $k=K(s)$. Put $d(s)=D(s,K(s))$ on each graph. Outside one null set of offsets, the readings at every such switch can be chosen to satisfy
$$
                    K'=-\frac{2}{H+L},\qquad
                    d'=-\frac{HL}{H+L}.                         \tag{3}
$$
The derivatives here refer to the graph containing the switch. No single graph covering all offsets is asserted.

In particular $L\to0$ uniformly over these switches as $s\downarrow0$. Indeed $0<x_L-L\le s$ and a positive limit would give a square by compactness. Hence $|d'|\le L\to0$. The estimates do not exclude $H\to0$ as well. The strict exchange, including its equality of corrected actions, is a necessary condition for square exclusion.

## 2. A single target for the whole family

We recall the maps used for the target. Write $F$ for the product of L234, $E$ for $F$ or a translated smooth product, and $R_\pi$ for the clockwise half turn. All groups have coefficients in $\mathbb F_2$. By L274 §2 the maps on
$$
       P_E(t)=H^1\operatorname{Hom}(E,T_{-t}R_\pi E)
$$
are isomorphisms between any two levels of $(0,\pi]$, with value $\mathbb F_2$. Here $R_\pi E\simeq E[1]$ and $T_\pi=[2]$.

Use smooth autonomous nonpositive Hamiltonians $H$ of the form $\chi h(J)$, with the fixed large nonnegative cutoff $\chi$ of L272 depending just on total squared norm. All the Hamiltonians commute. Write $G_H(E)=K_H R_\pi E$. The ordered continuation to zero induces
$$
 \rho_{E,H}(t): H^1\operatorname{Hom}(E,T_{-t}G_H(E))
                          \longrightarrow P_E(t).
$$
Define
$$
 D_E(H)=\sup\big(\{t\in(0,\pi]:\rho_{E,H}(t)\ne0\}\cup\{0\}\big).
                                                                    \tag{4}
$$
This use of the generator at a **positive** level avoids any requirement about its image at level zero. The condition in (4) is downward closed in $(0,\pi]$.

We give the needed compatibility, since $K_H$ need not be close to the identity. If $H\le H'+e$, $e\ge0$, there is a natural arrow $G_H(E)\to T_e G_{H'}(E)$. Its composition to $T_eR_\pi E$ agrees with the original continuation to $R_\pi E$ padded by $e$. This also holds for $e=0$. In particular the corresponding diagram on degree-one groups lowers the right side by exactly $e$.

One construction is the ordered simplex argument of [L256 §6](sharpcompare.md) and the ordered rectangles supplement of L238. Use the family of kernels $T_c K_H$ on the affine simplex of any chain of pairs $(H,c)$ ordered by pointwise order of $H+c$. Along each increasing edge the parameter covector at $\tau>0$ is
$$
                   -\tau(\dot H+\dot c)\le0 .
$$
Indeed the derivative of $H$ is constant along the flow by commutation, so the parameter formula of L237 §3 gives this sign. At $\tau=0$ the parameter entry is zero. This calculation uses ordinary graph kernels before applying them to twisted objects. Translation by $c$ is a shift on the line, so no spatially constant Hamiltonian at infinity is needed. Closed interval evaluation at the **initial** endpoint gives the arrow, and closed triangle evaluation there gives compatibility by restriction to the edges. Apply this to the chains from $(H,0)$ to $(0,e)$ via $(H',e)$ and via $(0,0)$. The last vertical edge is ordinary padding. This is a natural kernel construction, so postcomposition commutes with maps of the initial objects, with translations understood.

It follows directly that
$$
                     D_E(H)\le D_E(H')+\max(0,\sup(H-H')).
$$
Indeed every admitted $t>e$ for $H$ gives $t-e$ for $H'$. In particular $D_E$ is nondecreasing in $H$ and 1-Lipschitz in supremum norm. We use uniform limits for nonsmooth Hamiltonians.

For clarity, replacement of $E$ by $E'$ at interleaving cost $\epsilon$ changes (4) by at most $2\epsilon$. With legs $i:E'\to T_r E$, $j:E\to T_u E'$, $r+u=\epsilon$, send a witness $w$ to $G_H(j)w i$ with translations. On the right side of $\rho$ this is $R_\pi(j)\rho(w)i$ by naturality. Comparing back gives the original right-hand image lowered by $2\epsilon$, so the new right-hand image is nonzero whenever $t>2\epsilon$. This proves the bound in both directions, including when the supremum is at most $2\epsilon$. No compatible choices of half-turn identifications for different objects are needed. Thus the translated smooth approximations $E_n\to F$ of AI Proposition 5.1 give uniform convergence of (4) for the entire family.

## 3. Activation away from the two endpoint levels

For $s\ge0$, $0\le k\le1$, use the law of L272 and L274, clipped to the identity below $4J=s^2$, with $\beta_{0,k}=2\arctan(1/k)$ for $J>0$ and $\beta_{0,0}=\pi$. Put
$$
 H_{s,k}=\chi h_{s,k},\qquad
 h_{s,k}(J)=\int_0^J(\beta_{s,k}(u)-\pi)\,du,\qquad
 D(s,k)=D_F(H_{s,k}).
$$
These nonpositive Hamiltonians are nonincreasing in both parameters. On the working compact, the identities of L273 and L274 give
$$
 -\partial_s h=Y,\qquad -\partial_k h=Y^2/2,\qquad
 h-J\partial_J h=-sY/2,                                         \tag{5}
$$
where $Y=0$ on the identity plateau and $Y=y$ on the solving part. At $s=0$ we need just continuity and the uniform Lipschitz bounds, which follow from $Y\le 2\sqrt J$ and the angle formula. In particular $D$ is Lipschitz and nonincreasing in each parameter.

To see the positive lower bound at $(0,1)$ use a sequence of smooth Hamiltonian charts converging with inverses to the area chart of $F$, as in AI §4 and L236 §3. On each of these smooth products the continuation in (4) is the quarter-turn to half-turn continuation of AI §4. Indeed on the working ball the Hamiltonian adds angle $-\pi/2$, and its increasing homotopy to zero gives exactly the remaining rotations. Use the same compact cutoff for these rotations, including $R_\pi$ on the swept product, as permitted by AI Remark 3.9. Concatenating rotations or adding their Hamiltonians gives the same graph quantizations and continuation here, by commutation or the one-parameter group law of the fixed cutoff flow. Common translations of the product objects cancel.

AI Lemma 4.7 supplies a uniform positive lifting level for the continued degree-one class. Take a fixed $0<\ell<\pi$ strictly below that bound and take a lift $w$ at $\ell$. Its image under continuation to the half turn is **nonzero** in $P_{E_n}(\ell)$. Otherwise precomposing this image by the degree-one $v$ of AI would give zero, contrary to the nonzero germ $\omega$ in AI Lemmas 4.5 and 4.8. In the chart this is precisely their formula for $\omega$, with the continued lift multiplied by $v$. Thus $D(0,1)\ge\ell$ by §2. A different approximating sequence can be used in the remaining argument.

At $(0,0)$ the map is the identity of the half-turn comparison, so $D(0,0)=\pi$. For each sufficiently small fixed $k_2>0$, $D(0,k_2)<\pi$. In fact $H_{0,k_2}=-\delta\chi J$ with $\delta=2\arctan k_2>0$. If the supremum were $\pi$, the compatible lifting argument of L235 §§1–2 with the nonzero target in $P_F(\pi/4)$ gives a witness at $\pi$. The right side of (4) there is $\mathbb F_2$ and maps isomorphically to that target. The split epimorphism argument of L274 §3 applies verbatim to the continuation to zero, giving an impossible isomorphism $K_{-\delta\chi J}F\simeq F$. This proves strictness.

Choose $0<k_1<k_2<1$ with
$$
                   D(0,k_1)>D(0,k_2).
$$
By continuity, monotonicity and the quarter-turn lower bound there are $b,\epsilon,s_0>0$ such that for $0\le s\le s_0$,
$$
 b\le D(s,k)\le\pi-b\quad(k_1\le k\le1),\qquad
                   D(s,k_1)-D(s,k_2)>\epsilon.                  \tag{6}
$$
Shrink $s_0$ also so that $s_0 M/2<b/2$, where $M$ strictly exceeds all the relevant side lengths. This last condition is for the limiting phase separation. Throughout we may enlarge the coefficient interval a little at its left end while retaining smaller margins.

## 4. The movie and its local formulas

Fix an interior point $z=(s,k)$ with $s>0$ in the range of (6). Work on a compact neighborhood of it. Use joint smooth radial approximations to the laws as in L273 §2, with widths tending to zero along the given sequence $E_n$. Here one can just average over small positive $s$-intervals about each $s$ since $k$ stays strictly positive. All slopes, contact increments and motions converge to (5) uniformly on the working range. The smooth laws are still nonpositive, and the selectors $D_n$ of §2 converge locally uniformly to $D$.

Use the ordinary translation-line movie $V_n(s,k,t)$ of L237 §3 and L238 §3, with $R_\pi$ as the initial rotation. Its nonzero covectors have entries
$$
              \tau(P,Q,1),\qquad \tau>0,\qquad
              (P,Q)=(-\partial_s h_n,-\partial_k h_n)
$$
at some spatial match, by the same graph calculation with both parameters. Over the point $(s,k,d)$ let $\mathcal Y$ be the set of limiting $y$ of such spatial matches with parameters tending to $s,k$ and lifted levels tending to $d=D(s,k)$. Use subsequences and include all spatial matches of the approximating laws at those lifted levels. The set is compact. It contains only readings satisfying (1)'s side equation and (2), allowing $y=0$. Indeed the only other possibility, a repeated pair for a smoothed law with the identity motion and zero increment, is excluded at levels bounded away from zero and $\pi$. The same exclusion holds on the identity plateau at a fixed approximation for sufficiently small smoothing widths. More explicitly, with nonnegative averaging weights the smoothed angle can vanish only when every law in the average is still on its lower plateau, in which case the averaged contact increment is zero. The possible limiting normalized directions are
$$
                       \big(y,y^2/2,1\big),\qquad y\in\mathcal Y.
                                                                    \tag{7}
$$
At $y=0$ the limiting data record $x=s$ and a collapsed short side. If a limiting $J$ were strictly below the break, all late matches would be on the exact identity plateau, which is impossible. We can therefore use the genuine approximating rectangles even for a zero reading.

Here is the local splitting consequence of (7). Partition $\mathcal Y$ into finitely many groups by gaps on the $y$ line, ordering the groups by increasing $y$. Enlarge each group to a disjoint closed interval $I_i$ with room at its ends, and take a small closed convex neighborhood $C_i$ of
$$
                  \operatorname{conv}\{(y,y^2/2):y\in I_i\}.
$$
The boxes can be chosen so small that $D$ is there a continuous selection among a finite list of Lipschitz functions $f$ each assigned to a single group $i$, with
$$
 \min_{\xi\in C_i}\xi\cdot(z'-z)
       \le f(z)-f(z')\le
                  \max_{\xi\in C_i}\xi\cdot(z'-z).               \tag{8}
$$
The neighborhoods can be taken as small as needed before shrinking the boxes. Missing groups can be omitted. A single group also gives (8) by the same argument with no split.

We include the details of the extension from one parameter, since the directional form of (8) is useful. On a fixed box about $(z,d)$ every late nonzero covector of $V_n$ is in one of the prescribed smaller groups by compactness. Use one copy of $(s,k,t)$ for each group and split the movie as in L238 §4. Namely for each group beyond the first apply the three parameter Hamiltonians
$$
                    -P\chi_i(P),\quad -Q\chi_i(P),\quad
                    -\chi_i(P)
$$
on the cotangent bundle of the parameter plane, with common cutoffs equal to one on the working compacta. The smooth $\chi_i$ are one near group $i$ and zero near every other group. The three times are the differences of its copy's coordinates from the first copy's. The momentum entries are bounded, and both the spatial and translation velocities are uniformly bounded for these fixed cutoffs. Shrink to a smaller product box so all reverse trajectories stay in the larger box on its cutoff plateau. Thus the graph action gives just one nonzero factor $(P,Q,1)$ up to a positive factor, in the designated group, and pure zero in all other factors. The diagonal restriction is the original sheaf. These are the estimates of L237 §3 and L238 §4, with the additional time covector for $-Q\chi_i$ and the old $k$ covector in place of a passive parameter.

Use the order in each factor defined by $\Delta t+\xi\cdot\Delta z\ge0$ for all $\xi\in C_i$. For a shared lower diagonal stalk below the selector, the image at this stalk from a higher diagonal point equals the intersection of the images from moving one factor at a time. For two groups this is the exact middle of the ordered rectangle in L238 §§5–6. For more groups regard the first as one block and the rest, moved together, as the second. Apply the same ordered rectangle along the two segments, then iterate for the second block with the first fixed low. Affine restrictions preserve purity by the characteristic pullback rule in the ordered rectangle supplement. The ordered arrows compose as before.

Choose a fixed small positive vertical gap below the working levels, entirely inside $(0,\pi)$ and the splitting box, and the two lower anchor points as in L238 §5. The images lie in a uniformly finite set by the fixed-gap interleaving argument there. The change across $D_n$ is visible in the image at the lower anchor. Otherwise take a witness at a level just below $D_n$ and a preimage from strictly above it with the same image at the lower anchor. Lower both on the original vertical to a common further point still in $(0,\pi)$, using composition along ordered chains. The two images under $\rho_{E_n,H_n}$ at that common lower level agree. They are nonzero for the witness by the isomorphisms of $P_{E_n}$, so the higher class would violate (4). The [right-germ calculation](germ.md) of L238 (7) concerns the same smooth movie and applies unchanged. In particular there is no need for the varying-parameter arrows to respect the chosen continuation.

Now for each element of the finite set the separate membership thresholds have the secant bounds (8) by the order, with clipping to the vertical box. Joint membership has their minimum as its threshold. The visible change therefore makes $D_n$ a selection among that finite list. Pass to a subsequence with uniform limits of the list, using the uniform Lipschitz bounds. Discard functions different from $D$ at the central point and shrink once more to avoid clipping. This proves (8). The conclusion applies equally on **every subsequence**, with its own limiting set $\mathcal Y$.

A useful consequence is that at any interior $k$ on a fixed positive $s$ line where $D(s,\cdot)$ is differentiable, the negative derivative is $y^2/2$ for some $y\in\mathcal Y$. If the derivative were missing, split at a gap in $y^2/2$ about that value, also allowing a single group if all readings were on one side. The repeated-formula argument in L238 §6 contradicts differentiability. If $\mathcal Y$ were empty at the level, the same positive-microsupport gap would contradict visibility, or one can apply L234 §2 directly to the fixed smooth levels and take a subsequence.

## 5. Existence of the switch

Fix $0<s<s_0$. For $k<1$ put $r(k)=s/(1-k)$. The number $y=r(k)$ is forbidden among the limiting readings by square exclusion, since $s>0$. The same exclusion holds in a closed gap about it on a small neighborhood of each parameter, by compactness. Call the two kinds $y<r(k)$ and $y>r(k)$ low and high.

There must be a high derivative reading at some differentiability point of the vertical line $k_1<k<k_2$. Otherwise absolute continuity and §4 give
$$
      D(s,k_1)-D(s,k_2)
                \le (k_2-k_1)\frac{s^2}{2(1-k_2)^2},
$$
contrary to (6) after a uniform shrinking of $s_0$. Near $k=1$ there are only low readings since $r(k)>M$.

Locally on each vertical line, use (8) with the gap at $r(k)$ and the coefficient intervals for the second entry strictly separated. The difference of a high and a low formula is strictly decreasing in $k$, so each pair meets at most once. Off the finitely many crossings on a smaller interval a continuous selection cannot change kind. This also proves the existence of a high interval from the high derivative just found. A finite cover of the compact segment from there to the low interval now supplies a high-to-low switch $k=K$ with a whole high interval immediately to its left and a whole low interval to its right. Equivalently the negative derivatives, wherever defined on the two open sides sufficiently close, are separated above and below $r(K)^2/2$ by a fixed margin. This intrinsic description is independent of the list of formulas. It describes an upward corner, allowing variable one-sided slopes.

Both kinds occur in $\mathcal Y$ at the switch. If one were missing, the one-group bound (8) on a sufficiently small box would contradict the derivative readings on that side. The same proof applies to every subsequence. For $s\notin N$ in the setting of L276 §2 a zero reading would contradict its exclusion (1), since (6) and (2) keep the phase distance from zero positive when $y\to0$. This proves the stated noncollapse there.

For a single chosen sequence, simultaneous readings in the sense of subsequential limits suffice for (1)–(2). To prescribe particular readings along the **whole** sequence use the one-sided secants. For each side choose a limit of the negative vertical secants to the switch, which lies strictly in the required slope range by (8). If that limit $v$ were absent in the form $y^2/2$ on a subsequence, splitting at the resulting gap in §4 would put all sufficiently close one-sided secants on one side of a fixed gap about $v$, by the finite-crossing argument again. Thus $y=\sqrt{2v}$ occurs on every subsequence in the limiting sense. Nested tolerances give choices along the full sequence, separately for the two sides and then simultaneously.

## 6. Differential law on the switching graphs

In a two-dimensional box about any switch use (8) split just at the square gap. Both entries of each high negative-gradient range are strictly larger than the corresponding entries of every low range. A switch in this box lies on an equality locus of one high and one low function. Their difference is strictly decreasing in each variable at rates bounded above and below in magnitude. Hence its zero locus is locally a strictly decreasing Lipschitz graph $k=K(s)$, by monotonicity, the intermediate value theorem and the two secant bounds. Use a countable subcover and the finite lists in the boxes to get countably many such graphs on open intervals. We may use smaller boxes so that $r(k)$ stays strictly in the same gap on each box.

For each graph discard the null set where it or $d(s)=D(s,K(s))$ fails to be differentiable. Discard also the isolated points of the subset of its offsets giving actual high-to-low switches, a countable set. This makes one null exclusion overall. At any remaining switch on a graph, take distinct offsets $s_j\to s$ on the graph also giving switches.

We claim that in **each** group there is a reading $y\in\mathcal Y$ such that
$$
                       -d'=y+K' y^2/2 .                         \tag{9}
$$
If this fails for one group, the continuous quadratic in (9) stays a positive distance from $-d'$ on its compact set of readings. Refine that group into finitely many intervals separated by gaps so that on each its values stay strictly on one side of $-d'$. This is possible since the equality has at most two roots, all absent in this group. Apply (8) with the refined intervals and sufficiently small convex neighborhoods, retaining the low/high separation in the second coordinate. Convexification is harmless because the test on $(P,Q)$ is linear, $P+K'Q$.

At each nearby switch $z_j=(s_j,K(s_j))$ at least one formula of the specified group agrees with $D$ there. Indeed approach from that group's side on the vertical and use its separated derivative ranges. More explicitly on the open side sufficiently close, a differentiability point with a derivative in that range has a touching formula from that group by the repeated-formula argument. Then pass to the switch using finiteness. The kind on these sides is fixed by the forbidden square value throughout the box. Pass to a subsequence on which the same formula occurs at $z_j$. It agrees at $z=(s,K(s))$ by continuity. Apply (8) to $z,z_j$ and let $j\to\infty$, obtaining (9) in the convexified range of this formula, contrary to the strict separation. This proves the claim.

Subtracting the two equations in (9) gives (3) because $H>L$. The roots of (9) are now uniquely determined in the two groups, so the same subsequence argument as in §5 gives the phase limits for these particular readings on the entire sequence. Only countably many switch graphs were used for differentiability. The refined split is local at an already chosen switch and introduces no additional exceptional offsets.

## 7. A necessary failure of the viscosity supersolution test

At almost every offset the switches above actually violate the viscosity supersolution inequality
$$
                         D_k+D_s^2/2\ge0
$$
for tests touching from below. This is stronger than the observation of a corner on the vertical slice alone. Here are details to permit nonsmooth graphs and nearby switches.

On each of the countably many graph charts let $E_n$ consist of the offsets where the following vertical secant bounds hold. Write $r=s/(1-K(s))$, $q(s)=r^2/2$. On $[K(s)-1/n,K(s)]$ all negative secants of $D(s,\cdot)$ are at least $q(s)+1/n$, and on $[K(s),K(s)+1/n]$ all are at most $q(s)-1/n$. Require both intervals to stay in the coefficient range of (6). These are measurable conditions by continuity, taking rational relative displacements first. The union over $n$ covers the actual switches on this graph by §5. Exclude the null sets of non-density points in each $E_n$. At any remaining switch take $n$ for which it is a density point.

For offsets $s'$ in that $E_n$ near $s$ and all nearby $k'$,
$$
 D(s',k')\ge d(s')-q(s')(k'-K(s'))+|k'-K(s')|/n .
$$
Every sufficiently nearby offset is within $o(|s'-s|)$ of $E_n$ by density at $s$. Thus local Lipschitz continuity gives the inequality for arbitrary nearby offsets with an $o(|s'-s|)$ error. At the switch put $q=q(s)$. Differentiating the graph and its trace now gives the lower first-order support
$$
        D(s',k')\ge d(s)-p_0(s'-s)-q(k'-K(s))
                              +o(|s'-s|+|k'-K(s)|),\qquad
        p_0=-d'-qK'=\frac{HL+2q}{H+L}.
$$
This is a viscosity subjet, equivalently one can subtract a $C^1$ radial majorant of the absolute error vanishing to first order to obtain an actual lower test. But
$$
   q-\frac{p_0^2}{2}
      =\frac{(2q-L^2)(H^2-2q)}{2(H+L)^2}>0 .
$$
Hence at this lower test the left side of the supersolution inequality is strictly negative.

The almost-everywhere equality of L275 applies to this survival selector under the same phase-volume hypothesis, by §4 and the directional and area arguments of L273–275. Indeed (8) applied along any fixed direction gives a reading at a differentiability point by splitting the compact set at the missing roots of the directional quadratic. This is the only derivative input to those arguments. Almost-everywhere equality alone does not imply the missing viscosity inequality. It would suffice to establish that inequality for this selector, or to exclude the common corrected residue (2) for opposite orders at an upward switch. Neither exclusion has been obtained here.
