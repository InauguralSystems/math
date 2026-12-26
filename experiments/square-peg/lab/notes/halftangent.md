# Half-area equality at a controlled point or a tangent point

Status: Proof draft

## 1. Two local tests

Let $\Gamma$ be a Jordan curve of trace area zero and enclosed area $\pi$. Write $a=a(\pi/2,\Gamma)\in(0,\pi/2]$ for the Asano–Ike quarter-turn action as in [L234](selector.md). Take a positive traversal $\gamma$ and $P=\gamma(t_0)$. Consider the following two conditions separately.

1. **Local primitive bound.** There is a sequence of smooth regular positive Jordan curves $\gamma_j$ enclosing area $\pi$, converging uniformly as traversals to $\gamma$, such that for real primitives $df_j=(x\,dy-y\,dx)/2$ on their lifted clocks,
$$
         \lim_{\delta\downarrow0}\limsup_{j\to\infty}
          \operatorname{osc}_{[t_0-\delta,t_0+\delta]} f_j
                        <\pi/4.                                  \tag{1}
$$
   Timings can be changed by orientation-preserving homeomorphisms, carrying the primitives along. Equicontinuity at $t_0$ suffices.
2. **Two-sided tangent.** Along the two arms ending at $P$, the unit vectors $(z-P)/|z-P|$ tend to opposite unit vectors. This only controls secants based at $P$. Each arm may backtrack in projection.

**Claim.** If $a=\pi/2$, each point satisfying either condition is a vertex of a positive square on $\Gamma$. The first test includes every point of the open set $G$ of [L260 §3](densepair.md), in particular the graph points of [L253](graphhalf.md). The second uses no bound on the real primitives of approximations near the point.

Throughout the proof suppose $a=\pi/2$ and no positive square has $P$ as a vertex. Squares elsewhere are allowed.

## 2. Two comparisons on smooth products

Use $F$, the reference product for $\Gamma$, and $R$, the clockwise quarter turn fixing the midpoint and rotating the difference vector. Use the two levels $c(E,G)$ and $d(G,R^2E)$ of [L251 §§1–3](twosided.md) for translated smooth products $E$ close to $F$ and objects $G$ close to $RF$. At $E=F,G=RF$ the levels are $a,a$. Each varies by at most the sum of the two interleaving distances. We stay inside the fixed neighborhoods there, with all costs sufficiently small compared to $p<a/100$.

For any sequence as in test 1, even without (1), translations can be chosen so that the product objects converge to $F$ in interleaving distance. This is Asano–Ike [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), Proposition 5.1 and p. 28, as in [L236 §§3–4](realdiam.md). If the common timing is only continuous, smooth positive reparametrizations approximating the clock changes give the same conclusion for the images. The product of a smooth area chart with itself gives a representative up to translation. In particular one can use different approximating sequences in the two comparisons below.

### Increasing the first level

For $E$ on a smooth curve $\Lambda$ and a compactly supported smooth Hamiltonian $0\le\chi\le1$ on the physical product write
$$
           C_E(t)=c(E,K_{t\chi} R E),\qquad 0\le t\le h.
$$
Here $K_{t\chi}$ acts by the time-$t$ flow of $\chi$. This is the first selector of L234 by L251 §2. It is continuous and respects pointwise ordering of the Hamiltonians by L234 (3). By L234 (2) and §5 it has a spatial match
$$
 i=(X,Z)\in\Lambda^2,\qquad o=(W,Y)=\varphi_\chi^t R i\in\Lambda^2,
 \qquad C_E(t)\equiv -B+b_t(R i)\pmod\pi,                       \tag{2}
$$
where $B=f(W)+f(Y)-f(X)-f(Z)$ and $b_t$ is the real contact increment of the added motion. In the symmetric gauge of L234 (13) the rotation has zero increment. The added increment is the time integral of $\chi$ plus the integral of the sum of the two symmetric forms $(x\,dy-y\,dx)/2$ along the trajectory. Thus on a fixed ball we have
$$
                   |b_t|\le t+C\,\operatorname{length}.
$$

If at every $t$ there is a match in (2) with $\chi(o)=1$, then
$$
                      C_E(h)=C_E(0)+h.                           \tag{3}
$$
Indeed $d\chi(o)=0$, so this trajectory is stationary and $b_t=t$. Consequently $C_E(t)-t$ belongs to the fixed unperturbed spectrum, including all period shifts. This set has measure zero by [L247 §2](graded.md). In local coordinates on the two smooth Lagrangians with parametrizations $u,v$ and primitives $A_u,A_v$ of the symmetric form $\lambda$, the function
$$
                   A_v-A_u-\lambda_u(v-u)
$$
has zero differential at every coincidence $u=v$. Apply Sard's theorem in countably many charts. Continuity now proves (3), including for degenerate intersections.

### An upper bound by testing a product against its own image

For a small Hamiltonian kernel $K$ use [L255 §2, (3)](diskcompare.md) with intermediate object $RE$. It gives
$$
 \begin{split}
 H^1\operatorname{Hom}(E,T_{-\delta}KE)=0
       \quad(0<\delta<\pi/4)
 \quad\Longrightarrow\quad
              c(E,KRE)+d(RE,R^2E)\le\pi .                       \tag{4}
 \end{split}
$$
That section uses the translated product of witnesses of L251 and does not require square exclusion. We use both the model disk bumps of L255 and the following instance of the same argument.

Suppose the self-pair $(E,KE)$ has only level zero and one positive level $b<\pi/8$ modulo $\pi$, with a single transverse match there. Assume it comes from a stationary nondegenerate maximum of a function of the two base coordinates in a symplectic collar of $\Lambda^2$, acting by the corresponding normal shear for positive time. The level is the actual positive increment, with no period added. This match has degree two by the negative Hessian case of L247 §3, with $m=k=0$, as in L255 §2. Indeed the derivative path at a stationary point is conjugate to the model shear by the collar frame, and both copies of the tangent plane use this same frame. The common translation cancels.

For total interleaving cost below $\pi/8$ the degree-one structure map for this self-pair from $\pi/2$ down by the cost is an isomorphism by the gap in matches. It factors through the unperturbed self-pair at an intermediate level, where the group is $H^{-1}\operatorname{End}(E)=0$ by L255 §2. Descending past $b$, the local cofiber of L234 (5) is concentrated in degree two, so the degree-one map from just above $b$ onto the group at $b$ is surjective. The other positive gaps have isomorphisms. This proves the vanishing in (4). For a uniform limit of Hamiltonians satisfying (4) we use continuity of the first selector to retain the inequality.

## 3. Local primitive control

Assume (1). Choose a short closed clock interval about $t_0$ on which the oscillations are eventually at most $\pi/4-\epsilon$ for some $\epsilon>0$. Let
$$
                    Q=\Gamma^2\cap R\Gamma^2
$$
be the compact set of unperturbed spatial outputs. Choose an open neighborhood $O$ of $(P,P)$ so small that for $o\in Q\cap O$ all four clocks of $o,R^{-1}o$ lie in the interior of that interval. This follows from continuity of the inverse traversal. Neither coordinate of any point of $Q\setminus O$ equals $P$, by the hypothesis on squares through $P$.

Take the area chart $\phi:S^1\to\Gamma$ extended to the plane as in L236 §3, and put $\Phi=\phi\times\phi$, $q=\phi^{-1}(P)$. The compact set $\Phi^{-1}(Q\setminus O)$ lies in $(S^1\setminus\{q\})^2$, hence in the interior of one smooth closed disk in the model torus. Take the nonnegative model bump $V$ of L255 §2 larger than two on the set, extended in the momenta as there. Take $0\le\chi\le1$ smooth, equal to one on a neighborhood of $Q\setminus O$, with compact support in $\{V\circ\Phi^{-1}>1\}$. For an empty set one can take both functions zero.

The smooth approximating charts $\Phi_n$ of L236 §3 converge with inverses. Thus $\chi\le V\circ\Phi_n^{-1}$ for all late $n$. On the products $E_n'$ of these charts use signed comparison and then (4) with the conjugated bump. For all sufficiently small $h>0$,
$$
            C_{E_n'}(h)\le c(E_n',K_{hV\circ\Phi_n^{-1}}R E_n')
                         \le \pi-d(R E_n',R^2 E_n').
$$
The allowed time for the model bump is independent of $n$ by L255. Passing to the limit at fixed $h$ gives $C_F(h)\le\pi-a=a$.

Now use the products $E_j$ of the approximations in (1). For all sufficiently small $h>0$, all late $j$ and all $0\le t\le h$, every match in (2) has $\chi(o)=1$. Otherwise take $j\to\infty$, $t\to0$ with offending matches and pass to a subsequence. The limiting output lies in $Q$, hence in $O$ since $\chi=1$ near $Q\setminus O$. All clocks are eventually in the chosen interval. Using those lifts gives $|B|\le\pi/2-2\epsilon$, while $b_t\to0$ and $C_{E_j}(t)\to\pi/2$, contradicting (2). Thus (3) and convergence at fixed $h$ give $C_F(h)=a+h$, a contradiction.

For the assertion about $G$, use the contour approximations of [L51 §§2–3](depth.md). On a compact subarc of a controlled open arc, the $L^1$ norms of the chord-closed winding functions tend uniformly to zero on shrinking subarcs. For nearby contour clocks tending to $t_0$, the bridge endpoints have clocks tending to $t_0$. By L51 (2) the contour winding differs in $L^1$ from the corresponding original winding by $o(1)$ uniformly. Its signed integral plus $\det(z_1,z_2)/2$ for contour endpoints $z_1,z_2$ equals the primitive increment, which therefore tends to zero. Fine polygonal interpolation followed by smooth rounding preserves this estimate by uniform primitive approximation at each fixed contour, as in L260 §7 and [L209 §5](squarephase.md). Area normalization tends to the identity by the null trace. This proves (1).

## 4. Making a flat segment at a tangent point

Assume the second test. Use oriented orthonormal coordinates $(x,y)$ centered at $P$ with the tangent horizontal. Keep the original symmetric gauge in (2). We construct smooth positive area-$\pi$ curves $\Lambda_r$ for $r\downarrow0$ whose translated products $E_r$ satisfy
$$
 \begin{split}
 \operatorname{dist}(E_r,F)&=o(r^2),\\
 \Lambda_r\cap B(P,r)&=\{(x,0): |x|<r\}.                        \tag{5}
 \end{split}
$$
The changed portion can have horizontal displacement of order $r$. The estimate on the product distance will use the much smaller vertical width.

Choose $\eta_r>0$ tending to zero so that $\Gamma\cap B(P,10r)$ lies in $|y|\le\eta_r r/2$. Fix two short arms on which $x$ has strict opposite signs off $P$. The complementary closed arc misses $B(P,10r)$ for all small $r$.

First, for **fixed** $r$ take a smooth positive area-$\pi$ approximation $C_r$ with traversal error below $\eta_r r/4$, product distance to $F$ after translation below $\eta_r r^2$, and some $0<\delta_r<r/10$ such that
$$
             C_r\cap B(P,6r)\cap\{|x|\le\delta_r\}
                    =\{(x,0): |x|\le\delta_r\}.                \tag{6}
$$
Here are details of the simultaneous choice. Approach $P$ from the two outer ends up to the first hits of $x=\pm 2d$, respectively, for $d\downarrow0$. The discarded clocks shrink to $t_0$ by the strict signs and compactness away from $P$. Insert a graph joining the hits by straight links to the horizontal core $|x|\le d$. It lies in the open intervening slab except at the hits and misses the complementary arc for small $d$. This gives Jordan curves tending to $\gamma$ as traversals.

At each fixed small $d$ approximate this curve arbitrarily closely by simple polygons as traversals, for instance by L51 and fine interpolation. A shorter straight core can be retained as follows. Trim the two polygonal arms at their first hits of $x=\pm 3d/4$ from the outer ends and reconnect by graph segments to the horizontal core $|x|\le d/2$. The hits tend to the corresponding points of the straight part, since the modified arms strictly cross those lines there and stay on their outer sides before that part. The retained arms miss the open slab and the complementary arc stays far away. The replacement can be timed uniformly close to the straight portion. Round corners in disjoint tiny neighborhoods, keeping the core $|x|\le d/3$ and the separation in (6) on a slightly narrower slab. Normalize area by a homothety about $P$. Along a diagonal sequence as $d\to0$ this factor tends to one by the null trace and convergence of the traversals. Thus (6) holds for some shrinking $\delta_r$ on each late member. Proposition 5.1 as in §2 gives the required product distance by choosing sufficiently late at this fixed $r$.

In particular $C_r\cap B(P,9r)$ lies in $|y|\le\eta_r r$. Choose a smooth increasing diffeomorphism $u$ of the line which is linear through zero on $|x|\le\delta_r$, maps this interval to $[-2r,2r]$, equals the identity for $|x|\ge4r$, and has $u'\ge1/4$. One can interpolate the derivative on $[\delta_r,4r]$ with integral $2r$, taking very short collars for the prescribed end slopes and reflecting evenly. Put $u_s=(1-s)\mathrm{id}+su$ for $0\le s\le1$. The area-preserving maps
$$
                 (x,y)\longmapsto (u_s(x),y/u_s'(x))
$$
are generated by $y\,(\partial_s u_s)(u_s^{-1}(x))$ in the convention $\omega=dy\wedge dx$, $\iota_{X_H}\omega=-dH$. Indeed the horizontal velocity is $v_s=(\partial_s u_s)\circ u_s^{-1}$ and the vertical velocity is $-y v_s'$. Cut off in $y$ outside $|y|<10\eta_r r$, keeping the Hamiltonian unchanged for $|y|\le5\eta_r r$. Its Hofer cost is $O(\eta_r r^2)$ since the horizontal velocity before cutoff is $O(r)$. Every point of $C_r$ in the support box starts with $|y|\le\eta_r r$ and follows the displayed motion, since $u_s'\ge1/4$. Points outside the box stay fixed. Every original point inside $B(P,r)$ lies in the box.

Let $\Lambda_r$ be the resulting image. By (6) and monotonicity of $u$ it satisfies the flat segment assertion. Act on the two product factors separately as in L236 §3. Their interleaving costs add, giving (5). The curves still converge as traversals, with displacement $O(r)$ from $\gamma$ and vertical error $O(\eta_r r)$. In particular whenever $D\to0$ and $D\ge r$, points of $\Lambda_r$ at distance $O(D)$ from $P$ satisfy $|y|=o(D)$ by the original tangent condition.

## 5. Reading the first level on the flat approximation

Take a smooth function $b$ on the plane with values in $[0,1]$ of the form
$$
                       b(x,y)=1-\zeta(x/r)\xi(y/r).
$$
Both cutoffs have values in $[0,1]$ and support in $(-1/5,1/5)$. Take $\xi=1$ on $[-1/8,1/8]$. Take $\zeta$ even, identically one on a small central interval, then strictly decreasing with negative derivative up to the end of its positive interval on the right. Thus $b=1$ outside $B(P,r/3)$. Set $\chi(z_1,z_2)=b(z_1)b(z_2)$ times a fixed compact cutoff equal to one on a large ball containing the products and their rotations with a margin. We have $|\nabla\chi|\le C/r$ with $C$ independent of $r$.

Use $h=\kappa r^2$ for a sufficiently small fixed $\kappa>0$. All trajectories in question move by at most $C\kappa r$, stay inside the large ball, and have contact increment $O(r)$. By (5) and L251,
$$
       C_{E_r}(0)=a+o(r^2),\qquad d(RE_r,R^2E_r)=a+o(r^2).       \tag{7}
$$
Uniformly over $0\le t\le h$ we have $C_{E_r}(t)\to\pi/2$.

Suppose along a sequence $r\to0$ a match in (2) has $\chi(o)<1$. One output is then within $r/3$ of $P$. Write $D=|X-Z|$. A positive limiting diameter would give a square through $P$, so $D\to0$. If $D/r\to\infty$ along a subsequence, all four points are at distance $O(D)$ from $P$, by the common midpoint before the added motion. Their vertical coordinates are $o(D)$ by §4. A clockwise quarter turn takes the input difference to a vector of vertical component of magnitude $D-o(D)$, whereas the added motion changes that component by at most $2C\kappa r$. This is impossible.

Hence $D=O(r)$, so all vertical coordinates are $o(r)$. The same rotation gives
$$
             |X_x-Z_x|\le |W_y-Y_y|+2C\kappa r,
             \qquad D\le 2C\kappa r+o(r).
$$
All four points lie within $r/3+D+2C\kappa r$ of $P$ by comparison with the output near $P$ before the added motion. Choose $\kappa$ with $4C\kappa<1/2$. All four are then on the one straight patch of (5). Taking lifts on it gives $B=O(r)$, since the original symmetric form is bounded there. This contradicts (2) at a level tending to $\pi/2$. Thus for all sufficiently small $r$, (3) gives
$$
                         C_{E_r}(h)=C_{E_r}(0)+h.                \tag{8}
$$

## 6. The upper bound for this same motion

We verify (4) for the marker of §5 by approximation at **fixed** $r$. Use an area collar $(q,p')$ of $\Lambda_r$, with $q$ arclength on a circle and $p'=0$ on the curve. One obtains it by normal coordinates, integrating the area Jacobian in the normal variable. On the straight segment $q$ is $\pm x$ plus a constant and $p'=\pm y$ close to the curve. Use variable width, including the strip $|y|\le r/8$ over $|x|\le r/3$ on that segment. This is possible by (5). For instance first use that width over a slightly longer flat interval inside $B(P,r)$, taper it on the straight part, and take a sufficiently narrow ordinary tubular neighborhood elsewhere by compact separation.

Near the curve $b=g(q)$, where $g$ has a closed zero interval and is positive on the complementary open interval. It increases from zero to one, has a plateau and decreases to zero. The formula holds throughout the collar strip just specified and, by shrinking the collar elsewhere, on an open neighborhood of the zero section. Thus on the product the motion from $\Lambda_r^2$ is a normal shear by the differential of $g(q_1)g(q_2)$ times time, with the sign from the chosen collar coordinates. The base coordinates are fixed. Each moving component lies over a transition in the straight patch, with displacement at most $C\kappa r$. Decrease the fixed $\kappa$ so this is less than $r/16$. The product formula holds on a neighborhood of all these trajectories through time $h$.

Choose a smooth bump on the same positive interval of $g$, flat at its endpoints, with a nondegenerate maximum of value one inside the plateau and nonzero derivative elsewhere in the interval, increasing then decreasing. Replace $g$ by its convex combination $g_\epsilon$ with this bump, giving the bump weight $\epsilon>0$. The two changes of monotonicity agree in the sense that $g$ is nondecreasing before the chosen peak and nonincreasing after it. Thus $g_\epsilon$ has just that one critical point in its positive interval. In the product collar add to $\chi$ the difference
$$
             g_\epsilon(q_1)g_\epsilon(q_2)-g(q_1)g(q_2)
$$
times a smooth cutoff supported where the product formula holds and equal to one near the compact family of self-pair trajectories above. Extend the addition by zero. For sufficiently small $\epsilon$ the perturbed trajectories still lie where this cutoff is one by smooth dependence at fixed $r$. This requires no lower bound uniform in $r$ on the collar width elsewhere.

Consequently the only self-matches are stationary critical points of the new product on the base. Its zero set has level zero, and the unique positive critical point is a nondegenerate maximum, giving a transverse match at level $h$. For small $r$ the cost and height are below $\pi/8$. Apply §2 and let $\epsilon\to0$ to obtain
$$
                       C_{E_r}(h)+d(RE_r,R^2E_r)\le\pi.
$$
By (7) and (8) the left side is $\pi+\kappa r^2+o(r^2)$, a contradiction. This proves the second test.

The conclusion is conditional on equality of the reference action with half the enclosed area. A square-free curve would have to satisfy a strict gap if it has even one point of either kind.
