# The same rectangle component carries the phase on every approximation

Status: Proof draft

## 1. What can be required at once

Take the setting of [L242](localangles.md), including the small positive scale $r$ and the selected angle $p$ from either one-sided interval in [L240](persistentangles.md). Let $K$ be the exact compact set of labeled rectangles at $(r,p)$ on $\Gamma$. Retain the clockwise convention and area normalization $\pi$.

**Claim.** A single connected component $D$ of $K$ has **both** properties below for every neighborhood $\mathcal O$ of $D\times\{p\}$ in $\mathbb C^4\times(0,\pi/2)$.

1. All four-loop tests of L242 hold in $\mathcal O$, with independent small errors, including the crossing consequence there.
2. For every $\epsilon>0$, on **every sufficiently close** smooth regular or polygonal positive Jordan traversal of area $\pi$, for **every sufficiently small** $d_1,d_2\in\mathbb C$, one can solve
$$
 \begin{split}
   W&=m+e^{-i\beta}v+d_1,\qquad Y=m-e^{-i\beta}v+d_2,\\
   m&=(X+Z)/2,\quad v=(X-Z)/2,\qquad
                  (X,Z,W,Y,\beta)\in\mathcal O
 \end{split}                                                     \tag{1}
$$
with distinct points of that traversal and
$$
      d_{\mathbb R/\pi\mathbb Z}
      \big(f(W)+f(Y)-f(X)-f(Z),-C(r)-rp\big)<\epsilon .          \tag{2}
$$
Here $f$ is the primitive of $(x\,dy-y\,dx)/2$ on the approximant. The two smallness bounds in item 2 can be taken uniformly for fixed $\epsilon,\mathcal O$. At zero errors this selects actual rectangles. Even for a finite set of exact rectangles, [L238](splitangle.md) and L242 separately would allow the approximation or the test to determine which one survives.

We use two parameters. Varying the cutoff scale reads the angle. A second Hamiltonian, constant near each group of candidate pairs, marks the groups with different covectors without moving the pairs. We alternate comparisons with different tests while forming one limiting sheaf. Its microsupport must be visible on **each** subsequence of tests. We use Asano and Ike as in L241, in particular D, [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

## 2. A family with two parameters

Take a finite clopen partition $K_j$ of $K$ refining the cuts of L242 §2, with no empty pieces. The images of the pieces in the physical output pair $(W,Y)$ are disjoint compact sets by invertibility of the rotation at $p$. Choose a smooth compactly supported Hamiltonian $G$ on the pair space equal to distinct constants $g_j$ on open neighborhoods of these images.

Start with reference movies $V_n$ as in L238 §3, using the smooth product charts of L241 §4 with dilation one. Translation choices on both inputs agree. Vary the smooth transition of width $w_n\to0$ and center $s$ as there. Apply the extra Hamiltonian $G$ for small signed time $z$ **after** the varying rotation, in the second Hom slot. Include this parameter in the ordinary sheaf $V_n$ on $(s,z,t)$, with $t$ the translation level. Use the same operations on the other input pairs specified below. The spatial and parameter estimates of [L237 §3](angleinterval.md#3-microsupport-and-slice-comparisons) apply with both parameters. At any nonzero covector
$$
    \tau>0,\qquad P=\sigma_s/\tau=b_{w_n}(J-s)\in[0,\Theta],
           \qquad Q=\sigma_z/\tau=-G(\text{rotated pair}).       \tag{3}
$$
The first parameter covector is transported through the last motion unchanged. The second is the time covector for an autonomous Hamiltonian. Spatial pairs match after this last motion. All inputs below have compact spatial support, bounded reduced supports in a common compact set, and nonzero covectors entirely in $\tau>0$ before the rotation. We choose the plateau for the rotation accordingly.

When $(s,z,P)\to(r,0,p)$ the scale $J$ tends to $r$, since $p$ is interior and $|J-s|\le w_n$. If the input and output supports approach the two copies of $\Gamma\times\Gamma$ in the sense of upper limits, every limiting match is in $K$. Thus along any subsequence converging to a match in $K_j$, eventually $Q=-g_j$, and the extra motion has **zero spatial displacement** and translation increment $zg_j$. In particular an approach with $z\to0$ need not require solving equations with perturbed target errors.

## 3. Comparisons between the reference movies

We need actual sheaf maps in the two parameters. A forward cost $u$ means a map $V\to T_u V'$ inducing arrows from $t$ to $t-u$ on stalks. All our maps commute with directed stalk arrows, by [the segment construction](rectglue.md). On the slice $z=0$ we use the order for slopes $[0,\Theta]$ in $(s,t)$.

Changes of the two spatial inputs at a fixed width work by [L241 §2](mixedangles.md#2-full-sheaf-comparisons). For two references take an interleaving between their translated smooth products and compare both slots by L234 (7). The costs tend to zero by convergence of those products. The forward and reverse maps compose in either order to vertical level lowering on the degree-zero stalks at $z=0$. This follows from the right-germ identification there. Only these identities on stalks will be needed.

For a width change with inputs fixed, interpolate linearly between the two smooth Hamiltonians for the moving transition, with interpolation parameter $y\in[0,1]$ extended to a small open interval. Keep the common cutoff and apply $G$ afterward. Form the ordinary sheaf including $y$. By the parameter graph estimate in L237 §3, on this family
$$
               |\sigma_y|\le\Theta(w_n+w_{n+1})\tau .
$$
Indeed this bounds the time integral of the absolute change of Hamiltonian since both smooth functions are uniformly within their respective $\Theta w$ of the same sharp function. The later motion leaves the $y$ covector unchanged. Apply D Proposition 3.9 with $(s,z)$ passive to the **full** sheaves. D (3.4) turns the weak comparison into a two-map comparison at twice the costs, still tending to zero. D Lemma 3.7 identifies the closed-interval kernels with negative translations here. More directly, sections over $[t-c,t+c]$ evaluate isomorphically at $t+c$ by the positive sign and [the interval calculation](rectglue.md#2-closed-intervals-and-ordered-simplices). This proves the identification by proper base change, and restriction to a smaller interval gives the directed stalk arrow. The identifications also compose, by evaluation at the upper endpoints in the two successive intervals. This gives the required full maps and both stalk identities for a width change.

Compose the two comparisons, reversing their order for the return. By taking charts and widths approaching their limits fast enough we have summable total costs between successive references. For example require the input distances to the limit, the widths and all excess costs at stage $n$ to be at most $2^{-n}$, discarding any initial terms needed for the working boxes.

## 4. A common covector for alternating tests

At stage $n$ allow a detour from $V_n$ to another movie $U_n$ of §2 and back, with summable outgoing and returning costs and with composite on the reference degree-zero stalks at $z=0$ the vertical level lowering. We do **not** need a composite identity starting at $U_n$. Use as forward map between references the detour followed by the forward comparison of §3. Use the return comparison of §3 alone in the other direction. Write $u_n,v_n$ for the resulting costs. On the degree-zero stalks at $z=0$ the two composites are the vertical arrows for the total cost. This follows also for the composite starting on $V_{n+1}$ because the detour composite on $V_n$ is a vertical lowering and the comparison maps commute with such arrows.

Put $a_n=\sum_{l\ge n}u_l$ and $b_n=\sum_{l\ge n}v_l$. Form the sequential homotopy colimit
$$
         V_\infty=\operatorname{hocolim}_n T_{-a_n}V_n ,           \tag{4}
$$
using the forward maps, since $-a_n+u_n=-a_{n+1}$. The sequence can equally include every intermediate detour object with the corresponding translation, still tending to zero. In particular one can compute the **same** colimit along any infinite subsequence of those intermediate objects. This is cofinality for a sequence, or follows from the telescope by retaining just the composite arrows between successive chosen terms. Representatives of the generating arrows suffice since a sequence is freely generated by those arrows.

By D Lemma 2.9, applied separately on every such subsequence, the microsupport of (4) is contained in the closed upper limit of their translated microsupports. The same estimate for unbounded sheaves follows from the telescope triangle and the direct sum estimate of Kuo, [arXiv:2102.06791v3](https://arxiv.org/pdf/2102.06791v3), Proposition 2.46. In particular (3) gives the **closed bounds**
$$
           0\le\sigma_s\le\Theta\tau,\qquad
                 |\sigma_z|\le\|G\|_\infty\tau .
$$
So the restriction $V_\infty^0$ to $z=0$ is noncharacteristic, with all nonzero covectors having $\tau>0$ and ratio in $[0,\Theta]$.

We verify that the reference selector remains detectable on this slice. Write $D_n(s,t)$ and $D_\infty(s,t)$ for degree-zero stalks there. Stalks and cohomology commute with filtered colimits, so
$$
              D_\infty(s,t)=\operatorname{colim}_k D_k(s,t+a_k).
$$
The arrows to this colimit commute with ordered stalk maps by naturality. There are comparisons
$$
 D_n(s,t)\longrightarrow D_\infty(s,t-a_n)
                 \longrightarrow D_n(s,t-a_n-b_n)               \tag{5}
$$
with composite the vertical lowering. In fact for the return at level $l$ of $D_\infty$ send a representative in $D_k(s,l+a_k)$, $k\ge n$, back to stage $n$ at level $l+a_k-b_n+b_k$ and lower to $l-b_n$. These maps agree under the colimit arrows since traversing one more forward and return pair lowers by $u_k+v_k$. For the representative at $n$ this is just padding. This proof needs no claim about an individual microlocal stalk commuting with a colimit.

It follows that $V_\infty^0$ has a covector with $(s,t,P)=(r,C(r),p)$. Otherwise there is an open gap, and the proof of [L241 §3](mixedangles.md#3-testing-just-the-inherited-classes) applies with (5) and the **same** second sheaf $V_\infty^0$ at every stage. To specify why it applies, the splitting and exact rectangles use only the full sheaf, the cone bound and the gap, which we have. Finiteness and the witness in that proof use only $D_n$ on the smooth references. The other uses of the second movie are precisely naturality of the forward maps for ordered segments and the vertical composite in (5). In particular no right-germ formula on a rough spatial input is required.

By noncharacteristic restriction there is a covector upstairs over $(r,0,C(r))$ with $P=p$ and some $Q$. The closed bounds ensure compactness of possible normalized lifts. Applying the upper limit estimate to the references and using §2, necessarily $Q=-g_j$ for some **one** $j$. On every infinite subsequence of detours the very same covector must be approached. The distinct constants ensure all corresponding limiting matches belong to $K_j$.

## 5. Testing a finite partition

Suppose each piece $K_j$ of the partition fails at least one of the two requirements of §1. Fix its failing neighborhood and, for item 2, a failing tolerance. Shrink the neighborhoods with compact closure inside the given ones, keeping away from repeated vertices and angle endpoints. Visit each piece infinitely often in turn. We specify the detours for these visits.

**Phase failure.** Take smooth approximants converging as positive traversals with errors tending to zero that fail (1)–(2) in the piece's neighborhood. A sequence of polygonal failures gives such smooth failures after shrinking the neighborhood and tolerance. Indeed smooth each fixed polygon with the primitive convergence of L238 §7. If the smaller test held arbitrarily far in this smoothing, a converging subsequence of clocks and angles would give the original forbidden solution on that polygon. Preserve area normalization throughout.

Use the same approximant on both slots of $U_n$, translating its output pair by $-(d_1,d_2)$ with the compact cutoff as in L241 §4. The two-way comparison via L241 §2 has summable costs by choosing terms sufficiently late, using AI Proposition 5.1 and the error cost bound. A limiting covector of §4 on this subsequence with the mark of the failing piece is impossible. Indeed §2 gives (1) **exactly** on late approximants since the mark has no spatial motion there. At the covector level the formula [L238 (3)](splitangle.md#3-a-uniform-gap-on-the-smooth-families) becomes
$$
       t\equiv -B_n-sP+zg_j+
                  O\big(w_n+|d_1|+|d_2|\big)\pmod\pi .           \tag{6}
$$
Here $B_n$ is evaluated on the unshifted vertices from (1). The error translation has Hamiltonian and vector field bounded by a constant times the error size on a fixed compact set. Its contact increment in the symmetric gauge has the same bound by L234 §5. The two common input translations cancel. Since $t\to C(r)$ and $P\to p$, (6) gives (2), contradicting failure.

**Four-loop failure.** Take tests converging in collar width to zero, with both errors tending to zero, missing the specified neighborhood of the piece. As in L242 §3 work with analytic model loops after shrinking the neighborhood. At fixed tests, solutions in its compact closure along arbitrarily fine intermediate contours would give a solution on the original loops. Use the construction of L242 §3 with these same four loops and errors assigned to **all** pieces. The smooth product chart is that of the stage $n$ reference. Use the summand comparisons of L241 §4, with costs summable by choosing the collar bounds and errors sufficiently small. The construction allows any positive angular tolerance below twice the collar bound and arbitrarily large chart indices. Here the constructed matches need to be exact at each stage on the failing loops. We specify the approximation choices below.

For each fixed failed analytic test, take the chart index sufficiently large and angular tolerance sufficiently small that no spatial match of the following kind exists. Require that both angle pairs are on the prescribed plateaus for the failed piece, the restored tuple and angle are in the smaller closed neighborhood, and (1) holds after the errors are restored, with the points on the chart images of the model loops allowing the angular tolerance at unchanged heights. This exclusion follows by compactness at fixed test, sending chart error and angular tolerance to zero. The chart index for the stage can be increased **after** selecting the loops, meeting also the summable bounds in §3. For the other stages use any sufficiently large chart indices. These choices can all be made before forming (4).

If the mark of this failed piece occurred in §4, take the corresponding approaching covectors along its visits. All heights go uniformly to zero by the support calculation of L242 §3. After passage to a convergent subsequence both pairs tend to the marked piece by (3), so the local couplings and height corrections are on the prescribed plateaus. The extra Hamiltonian has zero spatial motion there. The spatial matches therefore violate exactly the fixed-stage exclusion just imposed. This rules out the mark in this case too.

Every mark has now been ruled out, contradicting §4. Thus in every such partition **one piece satisfies both requirements**. Passing to nested finite partitions as in [L242 §4](localangles.md#4-passing-to-one-component) proves the claim. The crossing there follows by applying the first requirement and the same planar separation argument.

The assertions use different tests on the same component. An arbitrary four-loop test has no prescribed primitive phase. In item 2 both the permitted approximation distance and the size of the error ball may depend on the neighborhood and the phase tolerance. This leaves open how surviving components at different scales are related.
