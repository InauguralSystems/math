# One component survives independent changes of all four curves

Status: Proof draft

## 1. Statement

Use the notation and selected $(r,p)$ of [L241](mixedangles.md), reducing $r_0$ once more as in §2 below. Write $K$ for the compact set of labeled rectangles on $\Gamma$ with $J=r$ and $\beta=p$ in the clockwise convention. By [L240](persistentangles.md) it is nonempty.

**Claim.** Some connected component $D$ of $K$ has the following property. For every open neighborhood $\mathcal O$ of $D\times\{p\}$ in $\mathbb C^4\times(0,\Theta)$, there is $h>0$ such that for **any** four essential Jordan loops $C_X,C_Z,C_W,C_Y$ in $A_h$ and **any** $|d_1|+|d_2|<h$, there are distinct points on the respective loops with
$$
 \begin{split}
   &(X,Z,W,Y,\beta)\in\mathcal O,\qquad m=(X+Z)/2,\qquad v=(X-Z)/2,\\
   &W=m+e^{-i\beta}v+d_1,\qquad Y=m-e^{-i\beta}v+d_2 .             \tag{1}
 \end{split}
$$
The loops have **no area constraint**. By shrinking $\mathcal O$ one can insist on any fixed positive tolerance in squared half-diagonal and angle. In particular, if $K$ is totally disconnected, there is a single labeled rectangle with this property. We give a crossing consequence in §5.

The key to discarding the area constraint is a cut in the angular variables for each group of configurations. A large turn of the entire configuration around the original curve would obstruct such a cut. We exclude it using a disk contact. We then let different groups face different tests at the same time. Throughout, $p$ and the positive scale are fixed **before** the tolerance is chosen.

## 2. Two cuts for the middle point

This step uses just a Jordan curve and small genuine inscribed rectangles. Fix one supporting point $H$ of the curve and one contact $T$ of an open interior disk of radius $R>0$ centered at $O$. For instance use any interior point and a nearest boundary point. Use a positive traversal of period one, here given by the area chart.

For small enough $r_0$ all four clocks of any rectangle with $0<J<r_0$ fit in an arc of length less than $1/4$ and their shortest containing arc has image diameter less than $R$. Indeed all four mutual distances are at most $2\sqrt J$. Use uniform continuity of the inverse traversal followed by uniform continuity of the traversal. There is a unique largest complementary clock gap. Order the four labels along the short containing arc from $A$ to $B$ and denote the second point by $M$. These roles are locally constant among configurations of distinct labeled vertices.

Write $\Delta$ for the change of argument about $M$ on the long complementary arc $B\to A$ in positive time. This is a continuous real reading locally, since the compact arc misses $M$. Its distance to $2\pi\mathbb Z$ is at most $\pi/2$, because the angle between the rays to $B,A$ at a third rectangle vertex is at most a right angle. Call the case $|\Delta|\le\pi/2$ principal. This case and its complement are relatively open and closed.

* At $M=H$ the whole long arc lies in a closed supporting half-plane through $M$. The reading is in $[-\pi,\pi]$, hence principal.
* At $M=T$ it cannot be principal. The short containing arc stays in $B(T,R)$, so its argument change about $O$ is strictly between $-\pi$ and $\pi$. The long arc thus has increment greater than $\pi$ about $O$. If its reading about $T$ were principal, continuity along $TO$ would give increment $\pi$ about some $Z_0$ in the open segment. Then $Z_0$ lies strictly between $A$ and $B$. Its unique nearest boundary point is $T$, by the disk inequality and strictness of the triangle inequality off that ray. Thus
$$
       |Z_0-T|<\min(|Z_0-A|,|Z_0-B|).
$$
  Adding the distance from $Z_0$ to the midpoint of $AB$ puts $T$ strictly inside the disk of diameter $AB$. This contradicts $\angle ATB\le\pi/2$. This is the contact argument of [L180 §3](rhombfan.md#3-a-disk-contact-keeps-the-angle-cut-open), using just one reading and allowing any ordering of the geometric rectangle.

Partition $K$ by the ordered labels and these two cases. On each compact piece $M$ misses a fixed point of the curve, $T$ or $H$, so its model angle has a continuous real lift. Each other label has one too by adding the signed short angular difference. **Both** projections
$$
     (X,Z,W,Y)\longmapsto (X,Z),\qquad
     (X,Z,W,Y)\longmapsto (W,Y)
$$
are homeomorphisms onto their images on $K$. This follows from the fixed angle and invertibility of the rotation. Hence every finite partition refining these cuts into relatively open and closed pieces has pairwise disjoint compact images in each pair of model angles. Each angular coordinate has a smooth real lift on an open neighborhood of each such image. Indeed extend its continuous real lift from the compact image to the torus, then add the principal difference to the actual angular coordinate on a sufficiently small neighborhood. A continuous lift there is automatically smooth. Choose the neighborhoods disjoint in each torus, with smaller neighborhoods still containing the compact images.

## 3. Independent tests for every piece

Fix a finite partition $K_1,\ldots,K_k$ as at the end of §2. Assign a neighborhood $\mathcal O_j$ of $K_j\times\{p\}$ to each piece. We claim that for all sufficiently small $e$, if for **each** $j$ we give four tests in $A_e$ and two errors of total size below $e$, there is some $j$ satisfying (1) in $\mathcal O_j$ with **its own** tests and errors. We can use smaller closed neighborhoods inside the given open ones, insisting also on distinctness.

Here are details of the simultaneous construction. Use first analytic regular loops in the model and work separately with each of the two pairs of labels. For every label $i$ of the pair and piece $j$ let $\Lambda_{ij}$ be its model loop, $b_{ij}$ its enclosed area minus $\pi$ divided by $2\pi$, so $|b_{ij}|\le e$. Use the auxiliary exact loop of [L228 §2](annular.md#2-an-auxiliary-exact-loop) with corrected height $u-b_{ij}$, bounded by $2e$. No dilation is used. Prepare **all** $2k$ auxiliary variables of this pair together by the external product and convolution of L228 (4). The reference projection has a summand $F_0$ by using one half-line summand from every auxiliary projection and translating and shifting once. The full representative estimates of L241 §4 are unchanged for this finite product.

### Localizing the coupling

Use the same planar motion $A_t$ of L228 §3 for every variable, with height parameter $h=2e$ and angular tolerance $0<\alpha<h$. Denote its generator in the convention of L228 by $H_t$. We record useful support choices. Write $u(z)=(|z|^2-1)/2$ and $a(z)=\arg z$ modulo $2\pi$.

1. The initial graph translation of L228 can be cut off in $|u|<K_0\sqrt h$, identically uncut along its prescribed graph trajectories, with fixed large $K_0$. Its primitive is $O(h)$ and its derivative is $O(\sqrt h)$. With radial cutoff derivative $O(1/\sqrt h)$ both velocities are $O(\sqrt h)$.
2. The remaining commutator there can have its entire isotopy supported in a rectangle of width and height $O(\sqrt h)$. Indeed the vertical displacement and its cutoff fit in such an enlarged rectangle. The displacement isotopy and its conjugate by the arc adjustment stay supported there, as does their concatenation. Thus any angular displacement during that stage is $O(\sqrt h)$, irrespective of derivatives inside the rectangle.

In particular the relative motions from any time to any other move planar points near the circle by $O(\sqrt h)$, uniformly in $\alpha$. The integrated supremum of $|H_t|$ is $O(h)$ as in L228, with generators zero outside the indicated regions.

Take disjoint angular cutoffs $\chi_j$ on the pair of model angles, supported in the §2 neighborhoods and equal to one near the corresponding compact images. Use the Hamiltonian on the enlarged space
$$
 \zeta_h(u(z_1),u(z_2))\sum_j \chi_j(a(z_1),a(z_2))
             \sum_{i=1}^2 H_t(\rho_{-\theta_{ij}}z_i),           \tag{2}
$$
where $\rho_\theta z=e^{-i\theta}z$ and indices $1,2$ mean the chosen pair. The smooth radial cutoff $\zeta_h$ is one for both $|u|\le K_1\sqrt h$ and supported in both $|u|<2K_1\sqrt h$, for fixed $K_1>K_0'$, with $K_0'$ bounding both planar support constants. Extend by zero. As in L228 add a compact momentum cutoff equal to one on all relevant trajectories. Indeed before this last cutoff the auxiliary angles are constant and the rates of change of their momenta are bounded for each fixed smooth construction. Uniformity of the momentum bound is unnecessary. The oscillation cost is $O(h)$.

In fact the radial cutoff is always on its plateau for trajectories from L228 (4), for small enough $h$. Whenever one of the two heights is beyond the support bound $K_0'\sqrt h$ for the planar motions, its rate of change can come only from differentiating the angular cutoffs $\chi_j$. The integrated absolute value of that term is $O(h)$ since the cutoffs are fixed and $\int\sup|H_t|\,dt=O(h)$. Starting at height zero, the maximum absolute height is therefore at most $K_0'\sqrt h+O(h)$, strictly below $K_1\sqrt h$. This argument permits arbitrarily large derivatives of the arc adjustment on its support.

Suppose the final model angles tend to the compact image of piece $j$ along a sequence $e\to0$. On the **entire** corresponding trajectory $\chi_j=1$ for late terms. Indeed run backward up to the first exit from this plateau. Until then the motions are precisely the rotated planar motions with the active auxiliary angles fixed. Their relative angular displacements are $O(\sqrt h)$, too small for an exit. This proves that the unmodified coupling for $j$ applies throughout.

After projection off all auxiliary angles only zero final auxiliary momenta can contribute. For the active variables the conservation law and narrow entrance argument of L228 (5)–(6) put the resulting points within angular error $\alpha$ of the corrected loops, at exactly their heights. The unused variables can only restrict this set further.

### Restoring the heights and applying the tests

On each angular plateau use the potential
$$
                 \sum_{i=1}^2 b_{ij}\,\widetilde a_{ij}
$$
where the tildes are the local lifts in §2. Multiply by $\chi_j$, sum over $j$ and insert fixed radial cutoffs identically one near zero height. Take the Hamiltonian sign giving a positive height shift for a positive slope, as in [L221 §2](balancedlevels.md#2-the-local-hamiltonian) with the symplectic convention changed as in L228. This costs $O(e)$ and has first derivatives $O(e)$ throughout. On the projected supports it preserves both angles and changes heights by $O(e)$. Near piece $j$ it restores both heights exactly. The use of local lifts permits the two coefficients to be chosen independently even when they have nonzero sum.

Apply the same smooth product chart $\phi_n\times\phi_n$ to both pairs as in L241 with dilation one. On the output pair $W,Y$ apply the negative error translations for the individual pieces with smooth compact cutoffs in disjoint physical pair neighborhoods. The projected compact images are disjoint by §2. A linear Hamiltonian for each translation times its cutoff has cost and first derivatives $O(e)$, and the translations are exact near the images for small $e$.

The references use the unmodified auxiliary projections with the product chart alone. Each has a summand the same smooth $F_n$. By the cost bounds the comparisons (3) of L241 exist with total cost $O(e)$, for the same reasons as there. The constants can depend on the fixed partition. Apply [L241 §3](mixedangles.md#3-testing-just-the-inherited-classes) along any sequence with $e\to0$, charts converging and transition widths tending to zero. The moving rotation gives matches at $J\to r$, $\beta\to p$. Since **all** heights tend uniformly to zero and the final errors tend to zero, any limiting match belongs to $K$, hence to some $K_j$. Both angular pairs therefore lie on the plateaus for the **same** $j$ along that subsequence. All restorations and translations are exact there.

As in L241 §4, it follows that for all sufficiently small upper bounds on $e$, chart errors and widths, some match is on the prescribed plateaus in one of the smaller closed neighborhoods, including the translation back to the original output points. Otherwise take a sequence of failures and the preceding limit. Now fix the analytic tests and errors, let $\alpha$ and the widths tend to zero and the charts converge. Pass to a fixed $j$ and use compactness. This puts the points exactly on that piece's test loops and gives (1). For arbitrary loops use the intermediate analytic contours of L228 §6 and compactness again. There are finitely many pieces throughout. This proves the simultaneous claim.

## 4. Passing to one component

Call a compact subset of $K$ stable here if it satisfies the assertion of §1 in place of $D$. For each finite relatively open and closed partition refining §2 there is a stable piece. Indeed otherwise fix a failing neighborhood for each piece. Choose tests and errors defeating each neighborhood at arbitrarily small common upper bounds on width and error. These tests can be different for every piece. This contradicts §3.

Take nested finite partitions refining §2, by successively splitting with a countable basis of the relatively open and closed sets in the following sense. There are only countably many clopen subsets, since each is compact and is a finite union from a countable open base of the compact metric space $K$. Enumerate them, allowing repetitions. A parent of a stable piece is stable by inclusion. Finite branching thus gives a nested sequence of stable pieces with nonempty intersection. The intersection is exactly a component, since in a compact Hausdorff space the intersection of all clopen neighborhoods of a point is its connected component. Every neighborhood of this intersection times $\{p\}$ contains some member times $\{p\}$ by compactness. Its stability gives the required $h$. This proves §1.

## 5. A continuum of possible fourth corners

Fix a neighborhood as in §1 and take a compact neighborhood $N$ of $D\times\{p\}$ inside it, staying away from repeated points and the angle endpoints. Use §1 with the interior of $N$. Choose $0<d<h$ and fix **three** of the loops in $A_d$ and the two errors with total size less than $d$. Leave any one label free. Record the positions of that label in the closed collar $|u|\le d$ arising from (1) in $N$ with the other three points on the chosen loops. This is a compact set by projection.

**One connected component of these positions meets both boundary circles of the collar.** Otherwise separate the lower and upper traces into two disjoint compact parts by the component criterion used in §4 and adjoin the full corresponding boundary circles. In model annular coordinates take a continuous function of opposite strict signs on these two compact sets. Interpolate on a sufficiently fine periodic triangular mesh, preserving the signs and keeping vertices off zero. The zero set is a union of disjoint polygonal loops missing the recorded positions, with some loop essential. Indeed a generic transverse arc from bottom to top crosses the zero set oddly, and every contractible loop contributes evenly. Its essential loop in physical coordinates contradicts §1 as the fourth test. This proves the crossing.

In particular with the three original copies and no errors, possible fourth corners reach both sides through a single connected set, near the same component for all four choices of label. The collar width may shrink with the neighborhood. The crossing concerns the projected positions. It gives neither a continuous choice of the other points nor continuation of the chosen component up to the square angle.
