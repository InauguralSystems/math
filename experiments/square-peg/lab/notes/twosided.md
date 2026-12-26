# Two thresholds through the same intermediate object

Status: Proof draft

## 1. A product that must survive

Use the reference $F$ of [L234](selector.md), over $\mathbb F_2$, and write $R$ for the clockwise quarter-turn functor. We use AI, Asano and Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), in particular (2.1), (3.2), (4.3) and Lemmas 4.5–4.9. Write $u\in H^1\operatorname{Hom}(F,RF)$ for their continued generator, $0<a\le\pi/2$ for its threshold. The two successive reference arrows are $u$ and $Ru$. The second has the same threshold since $R$ is a translation-linear equivalence.

Take an object $E$ close to $F$, and $G$ close to $RF$. We take $E$ to be a translated AI product quantization, with a chosen area chart, and allow $G$ to be any interleaving limit of smooth Hamiltonian images of translated smooth products. Take both distances below $p<a/100$, decreasing $p$ if necessary. We construct thresholds
$$
             c=c(E,G),\qquad d=d(G,R^2E)
$$
for lifting the respective reference arrows. At $(F,RF)$ they are both $a$. The names refer to **levels** in the sense of L234, so a class at $s$ goes to a target translated by $-s$.

**Claim.** There are degree-one witnesses
$$
           E\xrightarrow{w} T_{-c}G[1],
        \qquad G\xrightarrow{z} T_{-d}R^2E[1],
$$
where the arrows displayed include the degree shifts. For **any** two threshold witnesses their translated composite is nonzero. In particular
$$
                                c+d\le\pi.                       \tag{1}
$$
There is a spatial test for equality. Use the inverse product chart, undoing the common translation, to take $E$ to the circle object $F_0$ and $G$ to $\widetilde G$. In the model torus $L=S^1\times S^1$ let $K$ be the projection of
$$
       \operatorname{SS}^{\bullet}(F_0)
               \cap T_{-c}\operatorname{SS}^{\bullet}(\widetilde G).
                                                                    \tag{2}
$$
If equality holds in (1), the class $v_1+v_2\in H^1(L;\mathbb F_2)$, the sum of the two circle generators, restricts to **zero on $L\setminus K$**. In particular $K$ meets every coordinate circle. If $K$ lies in a finite disjoint union of embedded open disks with disjoint closures in $L$, (1) is strict.

The inequality is relative to a single global class on each side. Two unrelated elements of the action spectrum do not have to satisfy it.

## 2. Defining the two thresholds

Here are details of the variant of L234 used below. For each of $E,G,R^2E$ take comparison legs in both directions to the respective reference $F,RF,R^2F$ of total interleaving cost below $p$. Pad each leg to cost $4p$ and write $i_A$ for the arrow from the reference to $A$ and $j_A$ for the arrow back, with these translations understood. For any of the two pairs $(A,B)$ a class $h$ at $s\ge8p$ maps to the reference by composing
$$
                         j_B\,h\,i_A
$$
at level $s-8p$, then lowering to zero. Take the supremum of levels giving $u$, respectively $Ru$.

These thresholds are independent of the comparisons. They differ from $a$ by at most the sum of the two distances and obey the same Lipschitz estimate between any two pairs in the stated neighborhoods. Indeed the coherence argument of [L234 §3](selector.md) applies to each slot separately. The one-dimensional degree-zero endomorphism statement there holds at all three references by the equivalence $R$. Precomposition and postcomposition use one leg each. A detour through another input costs less than $3p$ in either slot before padding, so it agrees with the direct comparison once padded, exactly as in L234 (10). This transports witnesses in either direction at the cost of the two legs whenever the new level remains above $8p$. Applying this first to levels approaching $a$ at the reference gives room for all later comparisons. In particular $a-2p\le c,d\le a+2p$.

When $G=K_H R E$ with $\operatorname{dist}(E,F)+\operatorname{dist}(K_H,I)<p$, the first threshold is the selector of L234. Take the target leg by composing the kernel and rotated object legs and move all extra padding into the lowering to zero. This recovers exactly L234 (7), (11) at the relevant levels.

Both suprema are attained by the argument of [L235 §§1–2](attain.md). In detail the images across a positive level gap have finite rank by interleaving with a smooth transverse pair of arbitrarily small total error. Smooth transverse pairs are obtained by a tiny output translation. Their finite-dimensional levels follow by subdividing across the finitely many actions in a period and using the zero structure map across a period. For a sequence of levels increasing to a threshold, the affine sets mapping to the specified class therefore have stabilizing nonempty images at each earlier level. Lift a compatible sequence by the surjection from the threshold group to the inverse limit, L235 (5).

## 3. The composition

Translating and shifting as needed, take the product $z w$. At the reference the two padded classes $j_G w i_E$ and $j_{R^2E}z i_G$ are at positive levels $c-8p,d-8p$. They lower to $u,Ru$. Their translated product has nonzero image in the germ at $0+$ of the degree-two group for $(F,R^2F)$. Indeed apply $R^{-1}$ to the second class to obtain a second lift of $u$. This is exactly AI (4.3) and the nonzero $\omega$ of Lemmas 4.5 and 4.8 in the circle chart, with the two angles both $\pi/2$.

But the middle composite $i_G j_G$ is the structure map of cost $8p$ on $G$. By naturality the product just calculated is the comparison of $zw$ with this additional cost. Thus $zw$ is nonzero already at $c+d$.

Recall $R^2 E\simeq E[1]$ and $T_\pi=[2]$ by AI pp. 6, 12–15. The rotation by $\pi$ exchanges the coordinates and commutes with applying the same area chart to both. Since $c,d\le a+2p$ we have $c+d<2\pi$. If $c+d>\pi$, conjugate by the inverse product chart. The two circle lifts can match only at integer multiples of $\pi$. By [L234 §2](selector.md), the product group at $c+d$ is therefore isomorphic to the one at $2\pi$, since there is no match on $[c+d,2\pi)$. But
$$
 H^2\operatorname{Hom}(F_0,T_{-2\pi}F_0[1])
            =H^{-1}\operatorname{End}(F_0)=0
$$
by the circle endomorphism calculation of AI §3. This contradicts nonvanishing at the original level, before the comparison costs are incurred. This proves (1).

## 4. Equality forces a topological obstruction

At $c+d=\pi$ the product belongs, in the chart, to
$$
             H^2\operatorname{Hom}(F_0,T_{-\pi}F_0[1])
                         = H^1\operatorname{End}(F_0).
$$
It is its nonzero generator. Its microlocal image is $v_1+v_2$ by AI (3.2). Microlocal composition in the chart factors through the microlocal Hom from $F_0$ to $T_{-c}\widetilde G$ by AI Remark 2.5 and the discussion following it. The latter vanishes off the conification of the intersection (2). Restriction to the lift of $L\setminus K$ therefore gives zero. This uses the two arrows **after** applying the chart equivalence. We have not transported any individual microlocal stalk by a nonsmooth chart.

The sum of the generators pairs to one with either coordinate circle. Also a degree-one class supported inside finitely many disjoint disks must vanish. Indeed for a compact subset inside them, enclose it in smaller closed disks and use excision and $H^1(D^2,\partial D^2)=0$. This proves the tests in §1.

For example, at the unperturbed reference, **if $a=\pi/2$ and the curve is square-free**, (2) must project onto the entire model diagonal. Its containment there follows by smooth chart approximation as in L236 §3, since a nondiagonal point would give a square. Every coordinate circle meets the diagonal only once. This conclusion concerns the actual microlocal factorization. A large set of heights in a limiting graph by itself would not establish it.
