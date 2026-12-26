# Holding the diameter fixed when several rectangles are possible

Status: Proof draft

## 1. An angle budget

Assume $\Gamma$ is a square-free Jordan curve enclosing area $\pi$. Write $J=|X-Z|^2/4$ and $\Theta=\pi/2$, and use either of the sharp levels $C=L,U$ of [L257](twoangles.md). At a differentiability point $r$ in the small interval suppose $p=-C'(r)>0$. Let $A(r)\subset[0,\Theta]$ be the set of clockwise acute rectangle angles at $J=r$ on $\Gamma$, together with zero. This is compact by square exclusion. Write $|\cdot|$ for angular Lebesgue measure.

**Claim.** If $0\le q<p$ and
$$
                    q+|A(r)\cap[q,\Theta]|<p,                   \tag{1}
$$
then on **every** sequence of normalized simple positive polygons tending to $\Gamma$ as traversals, at **every prescribed** $r_n\to r$, we have matches on the late polygons with
$$
             J=r_n,\qquad P>q,\qquad
                  -B-r_n P\longrightarrow C(r)\pmod\pi.        \tag{2}
$$
Here $P$ is the clockwise rotation from the input diagonal to the output, and $B=f(W)+f(Y)-f(X)-f(Z)$ is the alternating primitive of [L252](tworectangles.md). One can increase $q$ slightly while keeping (1), so the angle stays separated from $q$.

In particular if $A(r)$ has measure zero the limiting angles can be taken at least $p$ in the sense $\liminf P_n\ge p$, by diagonalization. This includes a unique angle with multiple geometric rectangles and gives another proof of the exact selection of [L259](exactpositive.md). Conversely failure of all exact positive-angle selections with the prescribed residue forces at least $p$ radians of genuine angles at $r$ on the original curve.

## 2. An optional change of the output

The same assertion holds with an additional smooth compactly supported Hamiltonian map $T_n$ of the output pair, provided the generating Hamiltonians have integrated absolute suprema tending to zero and the maps tend uniformly to the identity on the working ball. Choose the path as part of the data. Write $b_n$ for the map's translation increment in the symmetric gauge of [L234 §5](selector.md). The matching equations and the expression in (2) then become
$$
   u=R_P(X,Z),\qquad (W,Y)=T_n u,\qquad
                  -B-r_nP+b_n(u)\longrightarrow C(r)\pmod\pi. \tag{3}
$$
Here $R_P$ keeps the midpoint fixed and turns the half-difference clockwise by $P$. Only the input squared half-diagonal is prescribed. All four named points are on the polygon. We do not require $b_n$ to be uniformly small. The integrated absolute supremum controls the comparison cost, which is a separate quantity.

Examples include independent small translations of the two output points, with a linear Hamiltonian cut off outside the working ball. In this case $b_n=o(1)$ on that ball too. One can also apply a Hamiltonian map of the midpoint $m$ while keeping the half-difference $v$ fixed, with $X=m+v$, $Z=m-v$. The product symplectic form splits as twice the plane form in each of $m,v$. Thus for midpoint Hamiltonian $k$ use $2k(m)$ with a cutoff in $v$ identically one on the working range. The contact increment in (3) is then twice the plane increment at the midpoint.

## 3. Mixing two steps

Use the smoothed steps $h_{s,w}$ of [L237 §2](angleinterval.md), obtained by averaging $-\Theta\min(J,s)$ with center $s$ and half-width $w$. For smooth normalized inputs approximating the polygons, rotate by $\Theta$, apply the Hamiltonian
$$
       H_\alpha=\alpha h_{r_n-b,w}+(1-\alpha)h_{r_n,w},
                        \qquad 0\le\alpha\le1,                  \tag{4}
$$
then apply $T_n$ (the identity for (2)). Use a common large spatial cutoff for the two steps. We take $0<w\ll b$ with $b\to0$. On the working ball the step conserves $J$. The total clockwise opening before $T_n$ is $P=\Theta+\partial_J H_\alpha$.

For the smooth comparisons $c$ and $\pi-d$ of [L251](twosided.md) the derivative of the lifted level along a branch of matches is
$$
       D(J)=h_{r_n-b,w}(J)-h_{r_n,w}(J),\qquad
                           0\le D(J)\le\Theta b .              \tag{5}
$$
This follows by the matched endpoint calculation of L259 §2, with the final map independent of $\alpha$. More explicitly the contact increment in (4) is $H_\alpha-J\partial_J H_\alpha$. The angular velocity term cancels in the matched variation, and the reverse comparison has its sign reversed again by subtraction from $\pi$. The bound by the largest $D$ at selected matches applies to the almost everywhere derivative of the selector itself by the translation and Sard argument of L259 §2. That proof works after the final map as well. The maximum is measurable by compact projection at the fixed smooth input, using equality of lifts modulo the period.

Below the lower transition and throughout it, $D\le2\Theta w$. In the open middle region
$$
         r_n-b+w<J<r_n-w
$$
the opening equals $\alpha\Theta$. On or above the upper transition it is at least $\alpha\Theta$. Above that transition the opening is $\Theta$, which is impossible for late inputs even with $T_n$ since a subsequential limit would give a positive square with $J\ge r$.

## 4. Integrating the change

If (3) fails, there is a subsequence missing a fixed tolerance $\epsilon>0$ in the residue for all matches at $J=r_n$ with $P>q$. Pick $q'>q$ still satisfying (1). Smooth each polygon as in L259 §4 with convergence of primitives at that fixed polygon. We can require the smooth input to miss tolerance $\epsilon/2$ for $|J-r_n|\le w$, $q'\le P\le\Theta$, taking sufficiently fine smoothing and $w$ sufficiently small. Indeed otherwise pass to a limit at this fixed polygon, where $T_n$ and $b_n$ are fixed smooth data.

Call the selected level along (4) $C_n(\alpha)$. Choose $b=b(n)\downarrow0$ so slowly that $|r_n-r|$, the cost of $T_n$ and the comparison distances of the translated smooth product inputs to the limiting object are $o(b)$. This is possible by AI Proposition 5.1 as used in [L236 §4](realdiam.md). The preceding exclusions persist when further decreasing the widths, so take $w=o(b)$. The Lipschitz comparisons of L251 and the uniform $O(w)$ error of smoothing a step give
$$
   C_n(1)-C_n(0)=C(r-b)-C(r)+o(b)=p b+o(b).
$$
Also $C_n(\alpha)\to C(r)$ uniformly by (5) and the comparison at zero.

Let $M_n(\alpha)$ be the maximum in (5) at selected matches divided by $b$. For each fixed $\alpha$ with $\alpha\Theta>q'$ and $\alpha\Theta\notin A(r)$, the open middle region has no match for all sufficiently large $n$, by compactness. The upper transition cannot have a selected match either. There $P\ge\alpha\Theta$ and
$$
               H_\alpha-J\partial_J H_\alpha
                       = -r_n P+O(\Theta(b+w)).
$$
The selected level agrees modulo $\pi$ with $-B$ plus this expression plus $b_n(u)$, contradicting the exclusion on the smooth input. Hence $M_n(\alpha)\to0$ for every such $\alpha$, by the lower transition estimate. Since $0\le M_n\le\Theta$, integration and reverse Fatou give
$$
       p\le\limsup_n\int_0^1 M_n(\alpha)\,d\alpha
                   \le q'+|A(r)\cap[q',\Theta]|,
$$
contrary to the choice of $q'$. This proves (2) and (3). The argument makes no claim that the angles of the two selections are different.
