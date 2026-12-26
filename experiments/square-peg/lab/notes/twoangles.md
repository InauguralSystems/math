# When two different angles survive on the original curve

Status: Proof draft

## 1. The gap between the two levels

Suppose $\Gamma$ is a square-free Jordan curve, normalized to enclose area $\pi$. Let $r=|X-Z|^2/4$, $\Theta=\pi/2$, and use the clockwise acute angle $\beta$ of [L252](tworectangles.md). Write $L,U$ for the sharp levels of [L256](sharpcompare.md) on $(0,r_0)$, extended to zero with values $a,\pi-a$ respectively. Put
$$
                g(r)=U(r)-L(r).
$$

**Claim.** On any open subinterval $I$ where $g$ is nonconstant, a set of positive measure of $r$ have **two different positive rectangle angles on $\Gamma$ at the same $r$**. The corresponding side ratios differ. In particular if $a=\pi/2$, this holds in every $(0,l)$ with $0<l<r_0$.

Thus if there is at most one positive angle for almost every small $r$, then necessarily
$$
          a<\pi/2,\qquad U(r)-L(r)=\pi-2a
                 \quad\text{for every sufficiently small }r.    \tag{1}
$$
Neither a graph patch nor control of any exceptional vertices is assumed. The positive-measure conclusion transfers to full diameters $2\sqrt r$ by working on closed intervals bounded away from zero. The set in question is measurable by compact exhaustion with positive lower bounds on both angles and on their separation.

There are two issues. We must read the derivative of the **upper** level by an actual angle. Even so, a difference between the two slopes at one scale could come from just one genuine rectangle and one repeated pair.

## 2. Reversing the comparison

Both $C=L,U$ are strictly decreasing and $\Theta$-Lipschitz on $(0,r_0)$. At differentiability points put $b_C=-C'$. For either side of any interior $r$, take the closed interval between the lower and upper limits of $b_C$ along that side on the differentiability set. **Every positive member** $p$ of this interval is the angle of a genuine rectangle at $r$. On every converging sequence of normalized smooth or polygonal approximations we can take rectangles satisfying
$$
         J_n\to r,\quad \beta_n\to p,\quad
         B_n\to -C(r)-rp\pmod\pi,                              \tag{2}
$$
where $B=f(W)+f(Y)-f(X)-f(Z)$ as in L252. In particular $p<\Theta$ by compactness and square exclusion. At any differentiability point both intervals contain $b_C(r)$ by absolute continuity and averaging.

For $L$ these assertions are [L236](realdiam.md), [L238](splitangle.md) and [L240](persistentangles.md). For $U$ we give the reduction, including the changes of sign. Write $R$ for the quarter-turn functor and $h_s=-\Theta\min(J,s)$ with the common cutoff of L236 chosen invariant under relative rotation. For a smooth averaged step $h$, set $K=K_h$. We have
$$
                  d(KRF,R^2F)= c(F,K_{-h}RF)                    \tag{3}
$$
in the two-object notation of [L251](twosided.md). Indeed apply $R^{-1}K^{-1}$ to both arguments. Conjugating the inverse by $R$ gives $K_{-h}$ by invariance and kernel composition, using smooth graphs with compactly supported perturbations as in L234 §4. If $i:I\to T_\lambda K$ is a forward interleaving leg, then $R^{-1}(K^{-1}i)R$ is a reverse leg from the new kernel to the identity at the same cost. Composing the transformed witness with this leg gives exactly the transform by $R^{-1}$ of the original witness precomposed by $i$ on $RF$, by naturality of $i$. This takes the reference class $Ru$ to $u$. Padding to the same level does not change the comparison. Thus the equivalence identifies the two lifting conditions. Passing by interleaving continuity gives (3) for the sharp step as well.

Take $x=-s$. The left selector for $K_{-h_s}$ is therefore
$$
                     D(x)=\pi-U(-x).
$$
It is nonincreasing in $x$ and $-D'(x)=-U'(-x)$. Monotonicity and the Lipschitz bound follow by [L234 (3)](selector.md).

For strictness, if two distinct sharp positions gave the same value, insert two disjoint smooth transition bands strictly between them as in L236 §3. The corresponding selectors would be equal by order. Use [L235 §4](attain.md) after applying the inverse product chart. Below a band the total rotation now exchanges the two inputs by a half turn with zero symmetric contact correction. The two copies of the chart are identical, so the input and inverse corrections cancel in the sum, even before taking limits of the charts. The circle lift is unchanged modulo $\pi$ under exchange. This excludes a match at a level strictly between $0$ and $\pi$. Above the band a match would give a positive square. Thus all matches in the circle chart must project to pairs with physical $J$ in the closed band, by exactly the compactness argument of L236. The two bands are disjoint, contradicting L235.

For smooth transitions let $P=\Theta+\partial_J h_s$ denote the original clockwise opening. The total rotation for the sign-reversed step is by $\pi-P$. With the variable $x$ its Hamiltonian derivative is
$$
                 \partial_x(-h_{-x})=-P
$$
on the working ball, using L237 (2). In the movie of [L237 §3](angleinterval.md) the nonzero covectors therefore have positive translation entry and parameter ratio $P\in[0,\Theta]$ as in L238, unchanged. For $0<P<\Theta$ the match is in the shrinking band. Relabel the input as $(W,Y)$ and the output as $(Z,X)$, so $(X,Z)$ rotates through $P$ to $(W,Y)$. Its alternating primitive in rotation order is $-B$. Its symmetric correction is the negative of the original one, $sP+O(\Theta w)$ for transition half-width $w$. Consequently its level is
$$
                        t\equiv B+sP+O(\Theta w)\pmod\pi .
$$
At $t=D(-r)$ and in the limit this is (2). On compact subintervals at large approximation indices $P=\Theta$ is impossible, since it requires a square of positive size. The case $P=0$ is the exchanged pair with zero residue. Uniform exclusion of angles near $\Theta$ on these bands follows by compactness. The derivative bound strictly below $\Theta$ locally follows also from the L252 polygon formulas for $U_n$. Away from finitely many scales these are continuous selections among finitely many branches of derivative $-\beta$, with angles uniformly bounded away from $\Theta$ on a fixed compact interval. At differentiability points a recurring branch gives the derivative. Integrate and pass to the uniform limit.

These are the inputs for L238 §§3–6 with $x$ as the first coordinate. A missing neighborhood in (2) gives the same gap in normalized parameter covectors around the proposed slope. The two ordered tests need only the stated covector bounds, convergence of the translated inputs and kernels, and the comparison to the fixed reference, which here is the left comparison of L234. Their finite lists of functions thus have the same separated slope ranges. Polygonal inputs follow by the same smoothing at fixed index as in L238 §7. The one-sided argument of L240 §1 applies, interchanging the two sides when returning from $x$ to $s$. This proves §2.

## 3. Eliminating the zero-angle alternative

Suppose almost every $r\in I$ has at most one genuine angle. Take a point with this property where both functions are differentiable. If both negative derivatives are positive, they agree by §2. Suppose just one is positive, say $b_L(r)=p>0$ and $b_U(r)=0$.

Every one-sided interval of §2 for either function is contained in $\{0,p\}$. Being an interval it is a singleton. Thus in a neighborhood of $r$ all differentiability values of $b_L$ exceed $2p/3$ and all those of $b_U$ are below $p/3$. Strict decrease and absolute continuity of $U$ give a set of positive measure in this neighborhood on which $b_U>0$ and both derivatives exist. On this set the angles are both positive and different, a contradiction. The reverse case uses strict decrease of $L$.

Hence $L'=U'$ almost everywhere on $I$. The gap is constant by absolute continuity. This proves the main implication. At half area, $g(0)=0$ but $g>0$ on a dense open set of small scales by L256, so it cannot be constant on any $(0,l)$. This also proves (1).

The argument does not say that $g'(r)\ne0$ by itself gives two genuine angles at that exact $r$. Nor does a positive constant gap preclude two rectangles of the same shape. The remaining case concerns the two different limiting phase requirements in (2) when the selected angles agree.
