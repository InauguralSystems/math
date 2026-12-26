# Attainment and strict comparison of the local spectral selector

Status: Proof draft

This supplements [L234](selector.md). The supremum in that construction is attained. If two ordered Hamiltonians in the small ball give the same value, their positive microlocal Hom supports at that level meet. One can make the comparison after changing both arguments by the same translation-linear equivalence. The proof applies also to limits of ordered Hamiltonians. Use the same notation, field $\mathbf k=\mathbb F_2$, and references

* AI, Asano–Ike, [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).
* D, Asano–Ike, [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

Fix the input $E=F=F_\Gamma$, where $\Gamma$ has null trace and area $\pi$, and put $R=\mathcal R F$. Fix $0<p<a/100$, $b=12p$, the reference class $u\in H^1\operatorname{Hom}(F,R)$ and the ordinary identity kernel $I$ of [L234](selector.md). Use kernels $K$ in $d(K,I)<p$ which are interleaving limits of quantizations of smooth compactly supported Hamiltonian diffeomorphisms. Overall translations of those approximating kernels are allowed. Write $U_K=KR$ and $c_K=c(F,K)$. In the assertions involving positive microlocal Hom assume the $U_K$ have compact reduced microsupports, or impose that condition after applying the fixed equivalence in §4. The attainment argument itself only needs the stated approximation, without compactness of the limiting microsupports.

With the $F$ legs taken to be identities, a comparison to the reference can be described by choosing an interleaving of $K$ with $I$ of total cost $<p$ and using its leg $K\to T_e I$. Pad this arrow to cost $4p$ and act on $R$, obtaining
$$
                j_K:U_K\longrightarrow T_{4p} R .
$$
Pad further to $b$ to obtain $p_K:U_K\to T_bR$. The maps in (11) of [L234](selector.md) are
$$
 P_K(s): H^1\operatorname{Hom}(F,T_{-s}U_K)
 \xrightarrow{T_{-s}p_K}H^1\operatorname{Hom}(F,T_{b-s}R)
 \xrightarrow{\tau_{b-s,0}} H^1\operatorname{Hom}(F,R),
                    \qquad s\ge b .                              \tag{1}
$$
This is exactly the same padding because a translation structure map on the source slot can be moved to the target by naturality. The selector is the supremum of the levels admitting a class with image $u$. We have $a-p\le c_K\le a+p$, so $c_K>b$.

## 1. Finite rank across every positive level gap

For objects $A,B$ put
$$
  \mathcal Q_{A,B}(s)=\operatorname{Hom}(A,T_{-s}B),\qquad
  Q^i_{A,B}(s)=H^i\mathcal Q_{A,B}(s).
$$
For $A,B$ each chosen from $F,R$ and the objects $U_K$ above, every map
$$
                  Q^i_{A,B}(s')\to Q^i_{A,B}(s),\quad s'>s       \tag{2}
$$
has finite rank. No uniform rank bound is asserted.

By AI Proposition 5.1 one can approximate $F$ by translated smooth product quantizations of area $\pi$. Smooth approximations exist, for instance by inner conformal exhaustion, boundary extension and rescaling to area $\pi$. Rotation acts by a translation-linear equivalence. Kernel action in either variable preserves interleavings, by AI §2.2. Thus the objects in question are limits of translates of smooth Hamiltonian images of such products. Each smooth model is simple along its positive microsupport, which is the conification of a graph of one translation coordinate modulo $\pi$ over a smooth compact product torus or its Hamiltonian image. For this use AI Proposition 3.1, pp. 12–13 and the homogeneous graph action in D §3.3, especially (3.20)–(3.25). Simplicity is preserved by the invertible quantized graph action. The fixed linear rotation can be cut off on the swept compact sets as in AI Remark 3.9.

For a pair of smooth models perturb the second by an arbitrarily small spatial translation of $T^*N=\mathbb R^4$ on a ball containing its reduced microsupport. This is realized by a cut off linear Hamiltonian with arbitrarily small oscillation, so it costs arbitrarily little by D Theorem 5.11. Almost every such translation makes the two spatial tori transverse. Indeed regular values of the difference map on the product of the two tori suffice, by Sard's theorem. Then their spatial intersection is finite. Whenever graph lifts match, the intersections at normalized covectors are clean isolated points since their spatial tangents intersect trivially. Conification adds the common scaling direction. There are only finitely many matching translation levels on any bounded level interval.

For these transverse smooth models the cofiber
$$
 \operatorname{cofib}\left(
 \mathop{\rm colim}_{\epsilon\downarrow0}\mathcal Q_{A,B}(s+\epsilon)
                 \longrightarrow\mathcal Q_{A,B}(s)\right)
 \simeq R\Gamma(\{\tau>0\};\mu\operatorname{hom}(A,T_{-s}B))       \tag{3}
$$
has finite-dimensional cohomology, by AI Lemma 2.6 and the clean-intersection calculation of AI p. 5, applied in the positive open set. Only finitely many positive rays occur, with a shift of the constant rank-one sheaf on each. Where no lifts meet this cofiber vanishes. By the local half-line criterion and Morse argument of [L234](selector.md) §2, a level map over $[l,h)$ avoiding all matching levels is an equivalence. In a short interval with one matching level $s$, the map from a nearby higher level to $s$ has the cofiber (3), since the system immediately above $s$ is constant. The map from $s$ down to a nearby smaller level is an equivalence, by D Proposition 2.2 with the **upper** endpoint excluded. Subdivide to see that every finite level map has cofiber with finite-dimensional cohomology.

The map across a full $\pi$ is zero, because $\tau_{0,\pi}$ on the smooth model is zero by AI Corollary 3.7 and translation-linearity of the actions. The cone of this zero map contains the target and shifted source as summands. Thus each level of each transverse smooth pair has finite-dimensional cohomology.

Finally interleave $A,B$ with a sufficiently close transverse pair $A',B'$. The forward and reverse comparisons, by precomposition in the first slot and postcomposition in the second, have combined cost equal to the sum of the two interleaving costs. Their composite is the structure map. If that sum is below $s'-s$, (2) therefore factors through a single level of the smooth transverse pair, with any remaining shift applied afterward. This proves finite rank. The perturbation argument concerned approximating Hom groups only. It imposed no transversality on the actual pair.

## 2. The endpoint witness

For $s_i\uparrow s$ strictly, one has
$$
        \mathcal Q_{A,B}(s)\simeq
                   \operatorname{holim}_i\mathcal Q_{A,B}(s_i).
                                                                    \tag{4}
$$
In AI (2.1) these complexes are sections with supports in $[s,\infty)$ of the same sheaf on the line. Take the fibers of restriction from the whole line to the open rays $(-\infty,s_i)$ and use sheaf descent on their increasing union $(-\infty,s)$. In particular
$$
          Q^j_{A,B}(s)\longrightarrow\lim_i Q^j_{A,B}(s_i)
                                                                    \tag{5}
$$
is surjective. This is the Milnor exact sequence for a countable tower, also immediate by realizing the homotopy limit as the fiber of identity minus shift on the product of complexes. Only surjectivity is needed. By (2) the images at any fixed stage stabilize in each degree, so the derived inverse limit obstruction to injectivity vanishes as well.

Choose $b<s_i\uparrow c_K$. The sets
$$
             Z_i=\{w\in Q^1_{F,U_K}(s_i): P_K(s_i)w=u\}
$$
are nonempty affine subspaces. Nonemptiness follows from the supremum and the downward compatibility in (1). They form an inverse system. For fixed $i$, the images of all later $Z_j$ in $Z_i$ are nested nonempty affine subspaces in a finite-dimensional vector space, namely the image of the next full level by (2). Thus they stabilize. The stabilized images map onto one another. To lift a point of the stable image at $i$, take a preimage at any stage late enough for stabilization at both $i$ and $i+1$, and project it to stage $i+1$. Recursively choose a compatible sequence. By (5) it lifts to
$$
      w_K\in H^1\operatorname{Hom}(F,T_{-c_K}U_K),
                    \qquad P_K(c_K)w_K=u .                       \tag{6}
$$
The second identity follows by projecting to any $s_i$. This proves attainment. Every such witness has **nonzero** image in degree one of (3) at $c_K$ whenever (3) applies. Otherwise exactness and commutation of cohomology with filtered colimits would lift it to some $c_K+\epsilon$, giving the same $u$ there, a contradiction.

## 3. Exact comparisons for ordered limits

Here is a sufficient condition for an exact arrow
$$
        m:U_K\longrightarrow U_{K'},\qquad p_{K'}m=p_K .           \tag{7}
$$
Assume $K,K'$ are simultaneous interleaving limits of quantizations of ordered pairs of smooth Hamiltonians $H_n\le G_n$ on the same time interval. Compact support suffices. One may also allow smooth Hamiltonians constant outside a compact spatial set, with this set uniform over time for each individual Hamiltonian. Use the normalization
$$
        K_H=T_{\int_0^1 h(t)dt}K_{H-h}
$$
when the exterior value is $h(t)$. In this convention the small-ball condition on the limits is still required. A bound on oscillation alone need not control the exterior translation. All limits here are for the interleaving distance. A filtered colimit of expanding cutoffs requires a separate convergence argument before using this assertion.

First consider any ordinary arrow $\alpha:K\to T_\delta K'$ with $0\le\delta<p$ that remains nonzero under all further positive shifts. In particular this holds for any leg of an interleaving, even when the reverse cost is large. Indeed $K$ and $K'$ are each interleaved with $I$, so they become isomorphic to $I$ after passing to the torsion quotient of D (5.2), where all structure maps become isomorphisms. In this quotient $I$ is nonzero by D (5.3)–(5.4). Nonvanishing after all further shifts is exactly nonvanishing there, by the filtered colimit in (5.2).

Write $i:I\to T_dK$, $j:K\to T_eI$ for the chosen interleaving, $d+e<p$, and $j':K'\to T_{e'}I$ similarly. Then
$$
       I\xrightarrow{i}T_d K\xrightarrow{T_d\alpha}T_{d+\delta}K'
                    \xrightarrow{T_{d+\delta}j'}T_{d+\delta+e'}I
$$
is nonzero in the quotient, hence equals the canonical structure map already before taking the quotient, by D (5.3)–(5.4) over $\mathbb F_2$. Precompose the translated equality with $j$. By $T_e i\circ j=\tau_{0,d+e}(K)$ and naturality, the composite $T_\delta j'\circ\alpha$ and $j$ agree when padded to cost $d+e+\delta+e'<3p$. Consequently the arrow $m_\delta:U_K\to T_\delta U_{K'}$ obtained by acting on $R$ satisfies
$$
     \tau_{4p+\delta,b}(R)\circ T_\delta j_{K'}\circ m_\delta=p_K.   \tag{8}
$$
All use of non-torsion and one-dimensionality took place on **ordinary kernels**, before acting on the twisted object. For $\delta=0$ this proves (7) directly.

To obtain arbitrarily small forward costs, first take an ordered smooth compact pair $H\le G$. D Theorem 5.1, applied to the relative Hamiltonian $(G_t-H_t)\circ\varphi_H^t$ of (3.19) and composed on the left by $K_H$ as in D (3.23), (5.8), gives an interleaving with forward cost $\epsilon$ and reverse cost $E^+(G-H)+\epsilon$. For ordered Hamiltonians constant outside a compact set write $H_0=H-h$, $G_0=G-g$, $D_0=\int_0^1(g-h)\,dt\ge0$. The compact forward cost $E^-(G_0-H_0)+\epsilon$ is at most $D_0+\epsilon$. Pad it to that value. Passing to the translated kernels gives forward cost $\epsilon$ and reverse cost $D_0+E^+(G_0-H_0)+\epsilon$. The two interleaving identities are preserved, since the two translation adjustments cancel in the sum.

Compose with the interleavings to $K,K'$. This produces interleaving legs with forward costs tending to zero and finite reverse costs. Now choose any $p>\delta_1>\delta_2>\dots\to0$. Pad the forward costs to $\delta_i$ as needed. The affine sets
$$
  Y_i=\{m_i\in Q^0_{U_K,U_{K'}}(-\delta_i):
          \tau_{4p+\delta_i,b}(R)\circ T_{\delta_i}j_{K'}\circ m_i=p_K\}
$$
are nonempty by (8). They form an inverse system by naturality. Apply §§1–2 at levels $-\delta_i\uparrow0$ to this pair, now in degree zero. The same stabilization and (5) yield an exact $m$ satisfying (7). This constructs an arrow on the twisted objects. There is no need to take a limit of microlocal Hom sheaves or to specify an ordinary continuation arrow between the limiting kernels.

## 4. Strictness and a common point for constant ordered chains

Use the identity functor or any one fixed translation-linear equivalence $C$ on the twisted objects. Assume $A=CF$ and $B_K=CU_K$ for the kernels considered have compact reduced microsupports. For example, the inverse of the fixed product area chart action taking the circle product to $F$ takes $F$ back to the smooth circle product, by AI §2.3, Lemma 2.7 and p. 15. When using such a chart, check the compact reduced microsupport assumption on the transformed objects. No claim about transporting individual microlocal stalks through a nonsmooth chart is needed.

Any arrow satisfying (7) takes witnesses to witnesses at the same level $s\ge b$, by (1). Therefore $c_K\le c_{K'}$. Suppose equality holds at $c$. Take the witness (6) at $c$ and push it forward by $T_{-c}m$. The resulting witness at $K'$ has nonzero image in (3), applied **after** the equivalence. Indeed $C$ identifies the level systems and the images from all higher levels, so the endpoint argument of §2 applies unchanged. Write
$$
            M_K(c)=\mu\operatorname{hom}(A,T_{-c}B_K)|_{\{\tau>0\}} .
$$
Naturality of (3) in the second argument implies that the sheaf map $M_K(c)\to M_{K'}(c)$ induced by $T_{-c}Cm$ is nonzero on degree-one global cohomology. See AI Remark 2.5, the paragraph following it, and Lemma 2.6 and its proof. In particular
$$
         \operatorname{supp} M_K(c)\cap\operatorname{supp}M_{K'}(c)
                               \ne\varnothing .                    \tag{10}
$$
Thus disjoint supports at the putative common value force strict inequality. Disjointness of the two corresponding full positive microsupport intersections suffices as well, by AI p. 5.

In fact, for any finite chain with arrows (7) and constant selector $c$, propagate one witness through the entire chain. The composite of the induced sheaf maps on $M_i=M_{K_i}(c)$ must act nontrivially on global cohomology. It factors in the following sense. Each arrow is a section of $R\mathcal Hom(M_i,M_{i+1})$, and their composite is the product of these sections followed by the internal composition map
$$
 \bigotimes_i R\mathcal Hom(M_i,M_{i+1})
                  \longrightarrow R\mathcal Hom(M_1,M_{\rm last}) .
$$
The tensor product is supported on the common intersection of all the closed supports. If that intersection were empty, the tensor product would be zero and so would the composite. Hence all these supports have a common point. Here support means closed sheaf support in $\{\tau>0\}$. The supports are conic. Normalizing $\tau=1$ puts them in a fixed compact set, the normalized positive microsupport of $A$, since the translation coordinate belongs to a circle and the reduced microsupport is compact. The finite intersection property now gives a common point for an arbitrary totally ordered family of constant selector for which (7) exists for each comparable pair. No functorial choice of the arrows between different pairs was needed.

These conclusions concern ordered comparisons preserving the common reference class. For two unrelated perturbations, equality of their real selector values alone gives no such assertion.
