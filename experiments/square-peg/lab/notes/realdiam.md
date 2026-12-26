# Genuine rectangles on a set of positive measure in each small interval

Status: Proof draft

## 1. Statement

If a Jordan curve contains no square, **every sufficiently small open interval of positive diameters contains a set of positive length of diameters of genuine inscribed rectangles on that curve**. On a positive-measure subset of each such interval the acute angle between the diagonals has a positive lower bound, allowed to depend on the interval.

Here is a quantitative version. A positive-area trace already has a square by intersecting four small translates using continuity in measure. Thus for the conditional assertion we can assume a null trace. More generally let $\Gamma$ be *any* null-trace Jordan curve, rescaled to enclose area $\pi$. Put $\Theta=\pi/2$. We use
$$
 X=m+v,\quad Z=m-v,\quad W=m+e^{-i\beta}v,\quad Y=m-e^{-i\beta}v,
 \qquad J=|v|^2,\quad 0\le\beta\le\Theta.
$$
At $J=r>0$ let $B_\Gamma(r)$ be the largest such $\beta$ with all four points on $\Gamma$, or zero for an empty set. Zero allows repeated pairs. The maximum on a nonempty fiber exists, and $B_\Gamma$ is upper semicontinuous by compactness. Write $s_\Gamma$ for the maximum $J$ of a square, or zero when there is none.

With $a$ from [L234](selector.md), there are $r_0>0$ and one nonincreasing $\Theta$-Lipschitz function $C:[0,r_0]\to\mathbb R$ with $C(0)=a$ such that
$$
  0<C(l)-C(u)\ \le\ \int_l^u B_\Gamma(r)\,dr\ <\ \Theta(u-l)
          \qquad (s_\Gamma<l<u<r_0).                           \tag{1}
$$
The interval condition can be vacuous for curves with squares. For a square-free curve take any $0<l<u<r_0$. If $D=C(l)-C(u)$, every $0<\delta<D/(u-l)$ gives
$$
 \big|\{r\in[l,u]: B_\Gamma(r)\ge\delta\}\big|
                 \ \ge\ \frac{D-\delta(u-l)}{\Theta-\delta}>0 . \tag{2}
$$
This follows by splitting the integral at $\delta$. The change from $r$ to the diameter $2\sqrt r$ is bi-Lipschitz on this interval. In particular a sequence of open intervals tending to zero on which the genuine rectangle diameters have measure zero suffices for a square. No regularity off an exceptional set is required.

The proof has two separate inputs. Disjoint bands of squared half-diagonals force a **strict** change of the action by [L235](attain.md). On polygons the rate of change is a diagonal angle. An integral bound survives uniform limits even if the realizing angles jump, as they can in the [crossing example](../ACTIONCROSS.md).

## 2. A rotation that starts outside a given radius

Use the notation of L234 with $p<a/100$. Choose $\Theta r_0<p/4$. Fix one smooth spatial cutoff $\chi$ valued in $[0,1]$, equal to one on a large ball and zero outside a larger ball. Take the first ball large enough to contain neighborhoods of all products used below and their rotations. This is possible since the input pairs stay bounded and rotation preserves $|X|^2+|Z|^2$. Use the same cutoff throughout.

Apply the following perturbation **after** the clockwise quarter turn, with Hamiltonian time one.
$$
            h_r(J)=-\Theta\min(J,r),\qquad H_r=\chi h_r .
$$
For the object $F$ of L234 set $C(r)=c(F,K_{H_r})$, interpreting the right hand side by uniform smooth approximation of the Hamiltonian. Only the scalar limit is needed. L234 (3) gives its existence, independence and the claimed monotonicity and Lipschitz bound. In particular
$$
                   0<a-\Theta r_0\le C(r)\le a\le\pi/2.
$$

For a smooth probability density $\rho$ supported inside $(d,e)\subset(0,r_0)$ put
$$
 h_\rho(J)=\int h_t(J)\rho(t)\,dt,\qquad H_\rho=\chi h_\rho .
$$
This is a smooth perturbation with $H_e\le H_\rho\le H_d$. On the ball the total clockwise angle and the translation increment in the symmetric gauge of L234 §5 are respectively
$$
 \beta(J)=\Theta+h_\rho'(J)=\Theta\int_{t<J}\rho(t)\,dt,\qquad
 h_\rho-Jh_\rho'=-\Theta\int_{t<J}t\rho(t)\,dt.                \tag{3}
$$
The full motion preserves $J$. Below the band the combined map is the identity, with **zero** translation increment. Above the band it is spatially the quarter turn.

## 3. Why two separate bands cannot have the same value

Suppose $C(l)=C(u)=x$ in the range of (1). Take two densities with disjoint closed bands $[d_1,e_1]$, $[d_2,e_2]$ in $(l,u)$, with $e_1<d_2$. The Hamiltonians are ordered, $H_{\rho_2}\le H_{\rho_1}$, and both selectors equal $x$ by the sandwich in §2. We will use L235 in the **circle chart**. A single translation value above each point of the rough product is neither known nor assumed.

Write $L=S^1\times S^1$ for the unit product torus, $\phi$ for the compactly supported area-preserving chart carrying $S^1$ to $\Gamma$ and $\Phi=\phi\times\phi$. Write $U$ for its action and $F_0$ for the circle object, so $F=UF_0$ as in Asano–Ike (AI, [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5)), pp. 15 and 28. For either band put
$$
                  G_\rho=U^{-1}K_{H_\rho}\mathcal R U F_0 .
$$
We claim that every point of
$$
          \operatorname{SS}^{\bullet}(F_0)\cap
                     T_{-x}\operatorname{SS}^{\bullet}(G_\rho)   \tag{4}
$$
has spatial coordinate $z\in L$ satisfying $J(\Phi z)\in[d,e]$.

For details take smooth compactly supported Hamiltonian diffeomorphisms $\phi_j$ tending uniformly with inverses to $\phi$ with support in one compact set. Use $\Phi_j=\phi_j\times\phi_j$ and the corresponding $U_j$. The plane kernels and inverse kernels converge in interleaving distance by AI §2.3. The product action uses the two plane kernels acting in separate factors, with translation coordinates added, as in the product notation of AI p. 15. Interleaving legs in one factor act with the same costs with the other factor fixed. Composing the two comparisons adds the costs. This gives convergence for both product actions and then for $G_{\rho,j}$ obtained by replacing $U$ with $U_j$ throughout. It also gives the inverse equivalence by applying the inverse actions in each factor. This argument avoids a compact support assumption on $\Phi$ in four dimensions.

By AI Proposition 2.3 a point of the second set in (4) is approached by translated smooth lifts along a subsequence. Their spatial projections before translation are of the form
$$
                  \Phi_j^{-1} S_\rho\Phi_j z_j,\qquad z_j\in L ,
$$
where $S_\rho$ is the physical combined motion of (3). This uses the quantized graph action as in L234 §5. These projections stay in a common compact set, so the reduced microsupports required for L235 are compact. Passing to a subsequence gives $z_j\to z_*$ and $\Phi z=S_\rho\Phi z_*$, where the first set of (4) requires $z\in L$. The two physical pairs have the same $J$. Above $e$ they would give a square on $\Gamma$ with $J>s_\Gamma$. Below $d$, for all large $j$ the motion on $\Phi_j z_j$ is the identity with zero correction. The forward and inverse chart corrections cancel exactly there. Thus the unshifted output lift is the original smooth lift at $z_j$, and in the limit it is the unique circle lift at $z$. It cannot match that lift after translation by $-x$ since $0<x<\pi$. This proves the claim.

The two sets (4) for our chosen bands are disjoint. The positive microlocal Hom supports are contained in their conifications. L235 applied after $U^{-1}$ contradicts equality of the values. This proves the strict lower bound in (1).

## 4. Computing the rate on polygons

Take arbitrary simple polygons $P_n$ converging to $\Gamma$ as positive traversals, normalized individually to area $\pi$. Such approximations exist, for instance by polygonally approximating the smooth curves $\phi_j(S^1)$ of §3. Area normalization of uniformly convergent approximations preserves convergence by the null trace, as in [L209](squarephase.md).

Smooth each fixed polygon as in L209 §5, with positive area renormalized to $\pi$. Choose the smoothings $P_{n,k}$ within $1/n$ of $P_n$ for all $k$, tending to it as $k\to\infty$ with boundary primitives converging uniformly on a common clock. Denote their translated objects by $E_{n,k}$. By AI Proposition 5.1 the translations can be chosen so that
$$
                   \epsilon_n=\sup_k d(E_{n,k},F)\longrightarrow0 .
$$
Indeed any contrary subsequence, taking translations within $1/n$ of the infimum, would give a smooth sequence converging to $\Gamma$ in contradiction to that proposition.

For large $n$ form $C_{n,k}$ as in §2 with $E_{n,k}$ replacing $F$. They are nonincreasing, $\Theta$-Lipschitz and within $\epsilon_n$ of $C$ uniformly by L234. For each fixed such $n$ take a subsequential uniform limit $C_n$ as $k\to\infty$. These limits converge uniformly to $C$ as $n\to\infty$. We need no uniqueness of the subsequential choices.

Fix $[l,u]$ as in (1). By compactness $\limsup_n s_{P_n}\le s_\Gamma$, so $s_{P_n}<l$ eventually. Fix such a late $n$. For every $r\in[l,u]$ there is a rectangle on $P_n$ with $J=r$ and $0<\beta<\Theta$ for which
$$
 C_n(r)\equiv -B-r\beta\pmod\pi,\qquad
 B=f_n(W)+f_n(Y)-f_n(X)-f_n(Z),                               \tag{5}
$$
where $f_n$ is the primitive of $(x\,dy-y\,dx)/2$ on the polygon modulo $\pi$.

Indeed take densities in §2 on bands shrinking to $r$ along the chosen smoothing subsequence. L234 (2), (13) and (3) above give intersections with real selector tending to $C_n(r)\in(0,\pi)$. Below a band the lift is unchanged so the selected phase is impossible. Above it a subsequence would limit to a square with $J\ge r$ on $P_n$. In the band the correction differs from $-r\beta$ by at most $\Theta$ times the band width. Take a convergent subsequence of all four clocks and the angle. Uniform primitive convergence gives (5). If $\beta=0$ the two pairs agree and $B=0$ modulo $\pi$, impossible. If $\beta=\Theta$ there is a square at $r$, also impossible. This argument is at fixed $n$, before taking any rough limit.

On a smooth family with fixed edge assignments,
$$
 dB=\det(e^{-i\beta}v,d(e^{-i\beta}v))-\det(v,dv)
              =-r\,d\beta,\qquad d(-B-r\beta)=-\beta\,dr .     \tag{6}
$$
The midpoint terms cancel. As in [the polygon crossing calculation](../ACTIONCROSS.md#a-finite-consequence-for-polygons), decompose each semialgebraic rectangle set into cylindrical cells over $r$ and choose sections, subdividing the base finitely for smoothness. Use the cosine and sine as semialgebraic variables. The angle itself is smooth on each open section. The action is constant on each fixed-$r$ cell fiber by piecewise smooth connectivity and (6). The finitely many sections thus give all possible lifts on open subintervals after allowing finitely many multiples of $\pi$, since all terms are bounded for this fixed $n$. A continuous choice follows these formulas almost everywhere with their derivatives. Indeed at a differentiability point of $C_n$ which is an accumulation point of coincidence with a formula, their derivatives agree. Isolated coincidences for a given formula are countable. Consequently
$$
         -C_n'(r)=\beta\quad\text{for some realization of (5)
                            at almost every }r\in[l,u].          \tag{7}
$$
The action in the crossing calculation differs by $\Theta r$ from (5). Subtracting this common linear term does not remove a switch.

## 5. The rough limit

Absolute continuity and (7) give $C_n(l)-C_n(u)\le\int_l^u B_{P_n}(r)\,dr$. At each fixed $r$ a subsequence realizing the upper limit of the angles has a further subsequence of converging vertices whenever that upper limit is positive. Thus $\limsup_n B_{P_n}(r)\le B_\Gamma(r)$. Apply reverse Fatou with the bound $\Theta$. This proves the middle inequality in (1), and the last is strict since $B_\Gamma$ attains its maximum on $[l,u]$ and there is no square there.

We can retain the phase information for **each chosen polygon sequence**. In place of $B_{P_n}$ use the largest angle satisfying (5) at $r$. This is measurable by compactness and continuity of the primitive modulo $\pi$. In place of $B_\Gamma$ use the largest angle among limits at that same $r$ along subsequences satisfying (5), namely the pointwise upper limit of those maxima. The same integral bound holds. At positive angles these are genuine rectangles on $\Gamma$ and the polygonal phases converge modulo $\pi$ to $-C(r)-r\beta$. This says nothing about a single-valued primitive on $\Gamma$.

A positive drop on every interval still allows $\beta$ to become arbitrarily small as $r$ decreases. The result gives neither a square nor a continuous choice of rectangles. In particular it does not replace the almost-everywhere conclusion under the additional hypotheses of [L227](tipdiameter.md).
