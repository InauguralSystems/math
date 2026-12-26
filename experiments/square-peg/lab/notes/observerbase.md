# A short rectangle side through an observer

Status: Proof draft

## 1. The two degrees

Let $\gamma$ traverse a Jordan curve $\Gamma$ positively with period one. Let $\Omega$ be the interior and $\delta$ signed distance, positive inside. As in [L175](fourgood.md), call a corner good when the directions to the other three lifted through the closed disk minus that corner have range less than $\pi$. Require all four corners good throughout. At boundary targets the lifts can be computed along arcs missing the pole. These tests are locally constant at strictly convex configurations and imply positive cyclic order by [L174 §6](sidefan.md).

Fix $O\in\Omega$ off the four edges of every such inscribed square. Write
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad w=R-V,
 \quad S=V-i(1+t)w,\quad Q=S+w .
$$
Let $J(O)$ be the signed local degree at zero, on the selected class, of
$$
 \big(\delta(S),\delta(Q),(1-u)R+uV-O\big)
 \quad\text{in } (p,g,t,u),\qquad 0<g,u<1,\quad t>0.              \tag{1}
$$
The last output is planar in standard orientation. Thus $V,S,Q,R$ form a positive rectangle and the marked short side $RV$ passes through $O$. An inscribed polygon here has vertices on the curve. Its segments may leave the disk.

Let $C(O)$ count inscribed square orbits enclosing $O$ strictly inside the square, by mod-two degree on the cyclic quotient as in L175 §2. Then
$$
                    J(O)+C(O)\equiv1\pmod2 .                     \tag{2}
$$
If no all-good square exists, we have the signed identity
$$
 J(O)=Y_A\quad\text{for every }0<A<A_*,
 \qquad A_*=\min_p|\gamma(p+1/2)-\gamma(p)|^2 .                    \tag{3}
$$
Here $Y_A$ is the degree of $(\delta(S),\delta(Q))$ in $(p,g)$ after putting $1+t=A/|w|^2$, with $g<1/2$ and $t>0$.

For compactness put $d=\operatorname{dist}(O,\Gamma)$. In (1) we have $|w|\ge2d$. Thus $g$ stays off both ends, $t$ is bounded above by size and $u$ stays off its ends. A limit at $t=0$ violates the square-edge exclusion. Any square containing $O$ has side at least $\sqrt2 d$, since each point of a square lies within half a diagonal of a vertex. Thus both selections are compact and isolated among the respective zeros.

The same argument permits homotopies of (1) with the observer depending continuously on the variables, provided the image stays in a compact subset of $\Omega$ and there are no selected square incidences throughout.

## 2. Straightening an arc

First assume a smooth regular traversal. For a square labeling $(p,g)$ let
$$
 \beta=\operatorname{wind}_O\big(\gamma|_{[p+g,p+1]}*[V,R]\big).
$$
The path follows the complementary arc from $R$ to $V$, then the straight segment back. Write $B(f)$ for the signed degree of
$$
                  (\delta(V-iw),\delta(R-iw))\quad\text{in }(p,g)
$$
weighted by $f$ on labeled all-good square zeros. Sum the degrees of compact classes of constant integer weight, multiplied by that weight. We claim
$$
                              J(O)=B(\beta).                     \tag{4}
$$

Introduce a last variable $s\in[0,1]$ and replace the planar output in (1) by
$$
 (1-s)\gamma(p+g+u(1-g))+s((1-u)R+uV)-O.                        \tag{5}
$$
Include $t=0$. The faces $s=0$ and $u=0,1$ miss zero. For $g$ near one the entire straightening lies near $R$ and misses $O$. For $g$ near zero the chronological arc from $V$ to $R$ contains the other two corners on a single strictly monotone graph piece. Projection in increasing order contradicts $V+Q=S+R$. Compactness gives a uniform cutoff. Restrict $g$ first, then truncate $t$ by the diameter bound.

The boundary sum of degrees is zero on the selected class. Indeed its zeros are isolated as a set from all other classes, so one can regularize in a neighborhood and count the oriented endpoints of a compact one-manifold. The face $s=1$ gives $J(O)$ and the face $t=0$ has orientation minus $(p,g,u,s)$. The two faces have no common zeros. At each square the degree of (5) in $(u,s)$ is $\beta$ by the positive boundary traversal, which goes forward along $s=0$. The fiber boundary misses zero uniformly near the square selection. Perturbing the first two outputs there to regular values and using the product rule gives $-B(\beta)$ on this face. This proves (4), including the sign.

## 3. Modulo two and over the integers

For each cyclic square orbit,
$$
                \sum_{\rm four\ labels}\beta
                   =1-\mathbf1_{\{O\ {\rm inside\ square}\}}.     \tag{6}
$$
The four arcs trace $\Gamma$ once and the four return segments trace the square backwards. Modulo two the two-output labeling degree equals the degree on the labeled four-clock space, by the tubular-coordinate elimination in L175 §3. The weights extend locally constantly near the compact selection. Perturb the square section on the free cyclic quotient and lift it to that space. Each perturbed orbit has four lifts and (6) still holds in the chosen neighborhoods. Since the full smooth all-good orbit degree is odd by L175 §4, (4) gives (2).

For the signed refinement assume also that no all-good square has area $A$, with $0<A<A_*$. Set
$$
       b=\mathbf1_{\{|w|^2<A,\ g<1/2\}},\qquad
       J(O)=Y_A+B(\beta-b).                                      \tag{7}
$$
For smooth curves the identity follows from $Y_A=B(b)$ in L175 §3 and (4). The $A_*$ bound excludes the half-lap ambiguity at small areas.

On a general Jordan curve use the continuous smooth approximation of L175 §4. The selections in (2) stay compact and isolated uniformly on a sufficiently short tail by §1 and preservation of the good tests at separated clocks. The same holds for $Y_A$ under its additional assumptions. Degree is unchanged on that tail.

For (7) only use $B$ on the **nonzero weights**. Suppose squares shrink to zero along the tail or on the limit. The four clocks coalesce on the circle by injectivity of the limit. At the unique labeling with $g$ near zero the arc $V$ to $R$ and its chord lie in a small disk missing $O$. Thus $\beta=1=b$. At the three other labelings the arc $R$ to $V$ is small and $\beta=0=b$. Hence the nonzero weights stay away from collapse. They persist by winding stability and the two cut exclusions. This proves (7) on the limit without assigning a separate degree to all its small squares. Equations (2) and (3) follow, with no area assumption required for (2).

## 4. Consequences and checks

Either an all-good square contains $O$ in its closed hull or an all-good nonsquare rectangle has a short side through $O$. For any compact connected set of observers disjoint from every closed all-good square, one compact connected family of marked incidences projects onto the entire set. Indeed the degree on each relatively clopen part of the compact incidence set is locally constant in the observer by isolation, hence constant. If every component missed a fiber, each would have a clopen neighborhood missing that fiber, since components equal quasicomponents in compact Hausdorff spaces. A finite disjoint clopen refinement would give total degree zero, contradicting (2).

The [direct checker](../OBSERVERBASE.md) solves (1) and the fixed-area equations independently of the square predictions on the six-vertex example of L175. Seven all-good square orbits give the following results. The containment and hit columns are unsigned.
$$
\begin{array}{c|r|r|r|r}
 O & \text{containing} & B(\beta)& J(O)& \text{hits}\\\hline
 (296,478)&0&-1&-1&5\\
 (491,706)&0&1&1&3\\
 (413,535)&1&2&2&6\\
 (452,573)&2&1&1&3\\
 (413,288)&3&0&0&2\\
 (387,478)&4&1&1&1\\
 (374,421)&5&0&0&0
\end{array}
$$
At $A=15000,20000,23000$ the direct area degrees are $0,1,0$, as predicted in L175 §6. The observer degrees are constant on components off the square edges, but can differ even between points with equal containment counts. Neither the incidence calculation nor the area comparison forces the L104 parities to agree.
