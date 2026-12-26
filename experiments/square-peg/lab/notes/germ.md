# Right germs of the smooth comparison movie

Status: Proof draft

Supplement to [the angle selection argument](splitangle.md).

Use the full sheaves of L237 §3 on the translation line, before passing to a Tamarkin quotient. Let $S$ be the moving parameter interval. Write $V=\mathcal V_j$ for a smooth comparison movie, $V_s$ for its slice and
$$
 \mathcal Q_s(r)=R\Gamma_{[r,\infty)}(\mathbb R;V_s),\qquad
 Q_s(r)=H^1\mathcal Q_s(r).
$$
The identification with the twisted Hom modules is AI (2.1). For the smooth movie we have the following natural identifications
$$
 (V[-1])_{s,t}\simeq
     \mathop{\rm colim}_{\epsilon\downarrow0}\mathcal Q_s(t+\epsilon),
 \qquad
 H^1((V[-1])_{s,t})\simeq
     \mathop{\rm colim}_{\epsilon\downarrow0}Q_s(t+\epsilon).
$$
The maps go from higher $t$ to lower $t$. The shift does not change any microsupport. We use AI for Asano–Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), D for Asano–Ike [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4), and KS for Kashiwara–Schapira, *Sheaves on Manifolds*.

## 1. A line calculation

Let $E$ be any complex of sheaves on the real line without negative covectors in its microsupport. For $c<b$, restriction induces
$$
 R\Gamma(\mathbb R;E)\simeq R\Gamma((c,\infty);E),\qquad
 R\Gamma((-\infty,b);E)\simeq R\Gamma((c,b);E).
$$
For the first assertion, D Proposition 2.2 applied to the proper function $-t$ gives equivalences between the sections on all open right rays by restriction. Exhaust the line by such rays and take the derived inverse limit. For the second assertion use Mayer–Vietoris on the cover by $(-\infty,b)$ and $(c,\infty)$.

Consequently
$$
 \mathop{\rm colim}_{\epsilon\downarrow0} R\Gamma((-\infty,t+\epsilon);E)
     \simeq E_t.
$$
Indeed restrict to $(t-\epsilon,t+\epsilon)$ and use the stalk formula. All the maps are restrictions. Taking the filtered colimit of the local cohomology triangles yields a canonical fiber sequence
$$
 \mathop{\rm colim}_{\epsilon\downarrow0} R\Gamma_{[t+\epsilon,\infty)}(\mathbb R;E)
    \longrightarrow R\Gamma(\mathbb R;E)
    \longrightarrow E_t.                                      \tag{1}
$$
This statement also describes the maps. For $t_1<t_2$ the arrow $E_{t_2}\to E_{t_1}$ is induced by restricting the open left rays with endpoints $t_2+\epsilon$ and $t_1+\epsilon$. Equivalently choose a common lower endpoint $c<t_1$ and restrict $(c,t_2+\epsilon)$ to $(c,t_1+\epsilon)$ before taking the two colimits. Changing $c$ makes no difference by the second equivalence above. This gives the canonical directed stalk arrows for this microsupport sign. In (1) the middle vertical map for such a comparison is the identity. In particular if the middle term vanishes, these directed arrows shifted by $[-1]$ give the right-germ level maps exactly. Filtered colimits commute with cohomology over the field.

For arbitrary representatives keep the middle term in (1). The constant sheaf on the line shows that the microsupport sign by itself cannot remove it.

## 2. Vanishing of the middle term for the smooth movie

The smooth movie of L237 §3 satisfies $R\Gamma(\mathbb R;V_s)=0$. Here is an argument using the first slot alone. Let $\ell:\mathbb R\to\mathbb R/\pi\mathbb Z$ be the translation cover, $q$ the spatial projection to the translation circle and $C=\ell_!\mathbf k_{\mathbb R}$ with the twist of AI §2.2. Take $G_s$ to be the smooth second slot of the comparison. In the full sheaf category, by adjunction and the displayed convolution and internal Hom formulas on AI p. 6,
$$
 \begin{aligned}
 R\Gamma(\mathbb R;V_s)
 &\simeq R\operatorname{Hom}(C,q_*\operatorname{Hom}^{\star}(F_j,G_s))\\
 &\simeq R\operatorname{Hom}(q^* C\star F_j,G_s).
 \end{aligned}                                                 \tag{2}
$$
All direct images and Homs are derived. The convolution in the first slot of the last line is already zero as an ordinary twisted sheaf.

Indeed $C$ is a twisted local system. On any short arc the cover splits into disjoint copies, so the proper-support image is the direct sum of shifted copies of the constant sheaf. Now use coordinates $(x,t=t_1+t_2,t_2)$ in the convolution. It is the proper pushforward in $t_2$ of
$$
                      C(t-t_2)\otimes F_j(x,t_2).
$$
The twists combine to the pullback of the output twist, so the estimate is local in the output. The first factor has only zero covectors. By L237 §3 the second has only zero covectors or covectors with strictly positive $t_2$ component. The tensor product estimate therefore leaves the same restriction, and the proper direct image estimate requires vanishing $t_2$ component. The output is consequently locally constant. It vanishes outside the compact spatial support of $F_j$ on the connected base $\mathbb R^2\times(\mathbb R/\pi\mathbb Z)$, hence vanishes everywhere. These are the usual microsupport estimates for a tensor product with a local system and for a proper direct image, in the unbounded setting of AI §2.1. Equivalently one can make the tensor calculation in the original variables, where it is an exterior product with the local system on the first translation circle.

This proves (2) is zero. Apply (1) with $E=V_s$, whose microsupport sign follows from L237 (3) by noncharacteristic restriction. The conclusion is a statement about the chosen sheaf representative. No deduction about ordinary global sections from vanishing in a quotient is needed.

## 3. Comparison on the diagonal

Use the [closed segment description](rectglue.md#2-closed-intervals-and-ordered-simplices) on a diagonal segment with fixed spatial parameter. Its inverse image is exactly the corresponding restriction of the original family. To compare the segment description with §1, restrict sections from the open left rays ending just after the high endpoint to the whole closed segment. Evaluation at the high endpoint is the stalk isomorphism from §1, and evaluation at the low endpoint factors through the smaller open left rays ending just after it. This identifies the higher-to-lower maps with the right-germ level maps. The ordered triangle argument in the linked supplement identifies their composites along either pair of sides.
