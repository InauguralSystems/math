# Keeping the tangent turns when the action selects the angle

Status: Proof draft

## 1. The bound at a prescribed angle

Use [L238](splitangle.md) with the positive orientation, area $\pi$ and $s_\Gamma<r<r_0$. Take any positive $p$ in either closed one-sided interval of [L240](persistentangles.md), in particular $p=-C'(r)$ when this derivative exists and is positive.

**Claim.** On every uniformly convergent sequence of smooth regular approximations as in L238 there are rectangles on all sufficiently late terms with
$$
 \begin{split}
 J_n&\to r,\qquad \beta_n\to p,\\
 B_n+C(r)+rp-k_n\pi&\to0,\\
 -3\pi\ \le\ \mathcal T_n+\beta_n-2k_n\pi&\ \le\ 5\pi .
 \end{split}                                                     \tag{1}
$$
Here $k_n$ are integers and we use the same lifted clocks for the primitive and angle in [L247](graded.md). The same conclusion holds on polygons with the vertex intervals in L247 §6.

This result allows several degrees. Knowing just that one contact has degree one at each smooth threshold does not put that contact at the limiting slope. The issue is rapid switching. We replace the exact splitting of [L238 §§4–5](splitangle.md) by an integral with two extra variables. Its two angular parts may overlap. A local cohomology calculation bounds the degrees that can affect the argument in that overlap.

## 2. The smooth families and a gap

Write $\Theta=\pi/2$. Start with the smooth transition movies $\mathcal V_n(s,t)$ of L238 §3, of widths tending to zero. We allow postcomposition of the rotated product by an arbitrarily small smooth Hamiltonian perturbation independent of $s$, tending to the identity with its derivative and contact increment. For fixed $n$ use the same perturbation along the entire movie. The comparison with the original threshold is uniform by [L234](selector.md). The nonzero covectors still have $\tau>0$ and ratio $\sigma/\tau=P=\beta(J)\in[0,\Theta]$ at a match, since the perturbation contributes no parameter covector. Every matching branch, including its real action $t$, satisfies along its parameter
$$
                             dt=-P\,ds.                          \tag{2}
$$
This is the graph calculation of [L237 §3](angleinterval.md) with the endpoint terms canceling.

We use the following generic properties on a compact working interval in $s$, extending slightly past it.

1. Spatial matches form a smooth one-manifold. The subset failing fixed-$s$ transversality is discrete.
2. Distinct simultaneous spatial matches with the same action modulo $\pi$ form a discrete set of pairs off the coincidence diagonal. In particular only countably many match parameters are exceptional.

Here are details of genericity. Vary a small compactly supported time-dependent Hamiltonian by smooth terms on an output ball containing all the relevant trajectories in its interior. The endpoint at any fixed image point can be varied freely. With this endpoint fixed, the derivative can be varied through all infinitesimal symplectic matrices. With the first jet of the map fixed, the increment can be varied freely. Indeed postcompose with a small flow, using respectively the linear, quadratic and constant parts of a Hamiltonian about the image. This variation can be made within the original path space by composing at time $t$ with the extra flow for a smooth fraction of its time, starting at zero and ending at one. At two distinct image points the variations are independent by disjoint supports.

Thus in the three variables of $s$ and the two input clocks, matching the output torus imposes two transverse conditions. Among these matches the transported tangent plane meets the output tangent plane in a line in codimension one and agrees with it in codimension three. In coordinates as symmetric graphs over the output plane using a common Lagrangian complement, these are the rank-one and zero strata of symmetric two by two matrices. The symplectic group acts transitively on the planes. For two distinct inputs there are five variables, four matching conditions and one additional transverse condition for equal action. Apply parametric transversality in each case. Explicitly one may exhaust the charts and the strata by countably many compact pieces, separating distinct inputs by at least $1/j$. On each piece finitely many of the local variations suffice by compactness, so ordinary Sard in the finite parameters gives density, and transversality there is open. Intersect in the Baire space of smooth Hamiltonians supported in the fixed closed ball, restricted to a small open neighborhood of zero. This proves the stated properties with arbitrarily small perturbations.

Suppose (1) fails along a subsequence. Thus there are fixed positive tolerances on scale, angle and residual phase within which no such rectangle passes the last inequality. In a fixed open box about $(r,C(r))$, for $P$ in a fixed closed interval $D$ about $p$ inside $(0,\Theta)$, we may arrange that **no unique transverse match has degree $-3\le d\le2$**. Indeed before postcomposition the angle is $P$, $|J-s|\le w_n$ and $t=-B-sP+k\pi+O(w_n)$ by L238 (3). For the perturbed map use its actual contact increment in $t$ and the four clocks at the actual match. By L247 (3) its degree satisfies
$$
 \mathcal T+P-2k\pi=(\rho+P)-A+(2-d)\pi ,
          \qquad 0<A<2\pi,\quad -\pi-o(1)\le\rho+P\le o(1).
$$
The small derivative perturbation changes the argument of the tangent determinant by $o(1)$ uniformly even on very sheared planes. Orthonormalize the two real columns first by a positive determinant change of basis. If arbitrarily small perturbations at fixed late $n$ gave such a degree in the smaller closed box and angular interval, pass to a limit with that $n$ and its width fixed. Compact lifted clock intervals then bound $k$. This gives an unperturbed rectangle within the original tolerances satisfying the closed inequalities, a contradiction. Thus we can take the generic perturbation sufficiently small at each $n$. In the rest of the proof $V$ denotes one of these movies.

## 3. Splitting a slope with an overlap

Choose $0<b_-<p<b_+<\Theta$ strictly inside $D$. On $L\le q\le H$, for $L<0<\Theta<H$, write smoothly
$$
     (q,1)=(p_1(q),w_1(q))+(p_2(q),w_2(q)),\qquad
       w_i\ge0,\quad p_i=w_i v_i .
$$
Require $v_1\in[0,b_-]$, $v_2\in[b_+,\Theta]$ for $0\le q\le\Theta$, and $w_1 w_2=0$ outside the interior of $D$. For example convolve $\min(q,b_-)$ and $\max(q,b_+)$ separately in $q$ with a small even probability bump, giving $v_1,v_2$. They bracket $q$ by concavity and convexity. Use the unique barycentric weights of $q$ between them.

Take $a_0<r<a_1$ close enough that the interval lies inside the scale box of §2. For $z_i=(S_i,T_i)$ near $(r,C(r))$ set
$$
       K(s,q,z_1,z_2)=\sum_i (p_i(q)S_i+w_i(q)T_i)-sq ,
 \qquad
       W(z_1,z_2)=R\pi_!\big((s,K)^*V\otimes
           \mathbf k_{(a_0,a_1)\times[L,H]}(s,q)\big)[1].        \tag{3}
$$
Here $\pi$ forgets $s,q$. Work on boxes small enough that $\partial_q K+s$ is strictly between $a_0,a_1$ and $(s,K)$ is in the working box throughout the integration. On the diagonal the first expression is $S$ and $K=T+(S-s)q$, so these choices are uniform in $n$ after shrinking the auxiliary interval first.

The nonzero covectors of $W$ lie in the product of the two positive order cones of [L238 §5](splitangle.md), with slope intervals $[0,b_-]$ and $[b_+,\Theta]$. To see this, a contributing covector before integration has $s,q$ entries proportional to $P-q,\partial_q K$ plus the endpoint conormals. At $s=a_0$ the open lower endpoint adds a nonpositive entry, requiring $q\le P$ for cancellation. But $\partial_qK>0$ there, requiring $q=H$ at the closed upper endpoint, impossible. At $a_1$ the signs reverse and would require $q=L\ge P$. With $s$ interior cancellation requires $q=P$, hence $q$ interior. Thus the output direction is proportional to $(p_1,w_1,p_2,w_2)$ at $q=P$. The tensor and proper image estimates apply directly, since the two $T_i$ entries sum to the positive translation covector, ruling out cancellation to zero. This also justifies the estimate for restriction to either ordered segment via the [affine pullback bound](rectglue.md).

**The diagonal is $V$ as a sheaf.** On the diagonal first integrate in $q$. For $s\le S$ closed interval evaluation gives the value at $H$, and for $s\ge S$ the value at $L$, by the nonnegative covector rule in the [stalk argument](rectglue.md) and proper base change. These are maps of sheaves on the respective closed halves by restriction to the indicated endpoints. At fixed $(S,T)$ the two resulting sheaves in $s$ have nonpositive covectors on the left and nonnegative ones on the right by $P-H<0<P-L$ (use the endpoint formulas extended across $S$). Their sections with compact support on $(a_0,S]$ and $[S,a_1)$ vanish by evaluation at the omitted endpoints on the full closed intervals. Closed Mayer–Vietoris therefore gives the value at $s=S$ shifted by $[-1]$, canceled by (3). This is a sheaf identification by the same triangle over the diagonal and vanishing on every fiber of the two half terms.

## 4. The one degree of gluing needed

Let $z_1(x),z_2(y)$ be the two ordered segments of the square in L238 (9), parametrized from their lower ends by $0\le x,y\le1$. We may work strictly inside the boxes. The pullback of $W$ has nonnegative covectors in each coordinate. Its sections over the square give the highest stalk. Its sections over the two lower edges give the homotopy pullback of the other three stalks, by [the closed-box and edge argument](rectglue.md). We need only exactness in the middle at degree zero of
$$
       H^0W_{11}\to H^0W_{10}\oplus H^0W_{01}\to H^0W_{00}.
$$
A pair agreeing at $00$ lifts to degree zero on the two lower edges by Mayer–Vietoris. It suffices that relative sections on the square have zero $H^1$. By (3), base change and projection formula this asks for
$$
 H^2 R\Gamma(\mathbb R^4;F)=0,\quad
 F=(s,K)^*V\otimes
   \mathbf k_{(a_0,a_1)\times[L,H]\times(0,1]^2},               \tag{4}
$$
using coordinates $(s,q,x,y)$ and substituting the segments in $K$. Extend by zero from a slightly larger box. We first allow a generic common small upward translation $\eta$ of the two segment levels. This just adds $\eta$ to $K$.

### Where a linear test can contribute

Take a generic linear function $f$ with gradient sufficiently close to $(0,0,1,1)$. At a possible contribution $df\in\operatorname{SS}(F)$ its direction is
$$
             \tau(P-q,K_q,K_x,K_y)+\nu,\qquad \tau>0,            \tag{5}
$$
where $\nu$ is an allowed conormal of the box in (4). Both $\nu_x,\nu_y$ are nonpositive, at **either** end of each segment. Consequently both weights must be positive, since a zero weight gives zero derivative in its segment variable. In particular $q$ lies in a fixed compact subinterval of the interior of $D$. Also $\tau$ has a positive lower bound by boundedness of $K_x,K_y$. Now $K_q$ is bounded away from zero at both ends of the $s$ interval and $q$ is interior. Hence $s$ is interior as well, and $|P-q|$ is arbitrarily small for sufficiently small perturbation of the gradient. Thus $P\in D$. The zero covector of $V$ alone could not give the required positive entries.

### Genericity and the estimate (5)

We justify the ordinary covector sum, including restriction to faces. Call a matched level exceptional when it has a nontransverse match or more than one match. These give only countably many base points and rays by §2, including all period lifts. Elsewhere a matched level is locally a single smooth graph $t=l(s)$ by the implicit function theorem and compactness. Its only possible nonzero direction is the positive multiple of $dt-l'(s)\,ds$.

On every open face of the $x,y$ square, including its interior, keep $s,q$ free. For generic $\eta$ the map $(s,q,x,y)\mapsto(s,K)$ on that stratum is transverse to the regular graphs and to each exceptional base point. Indeed with $\eta$ free this map is a submersion. Apply Sard on countably many coordinate patches. At an auxiliary endpoint in $s$ or $q$ there can be no cancellation of a positive ray against the box conormals, by the $s,q$ sign argument in §3, which is unchanged by the segments. With both auxiliary coordinates interior, the face transversality just proved excludes cancellation, including a zero pullback of a nonzero ray. This proves the noncharacteristic inverse image and tensor estimates giving (5). Equivalently in the limiting estimates of [the stalk argument §1](rectglue.md) the multipliers cannot diverge, since normalization would give the excluded cancellation.

At an exceptional base point on a stratum of codimension $j$ in the square, the preimage has dimension $2-j$. For each possible ray there are $1+j$ multipliers in (5), including the normal coefficients. The possible gradients thus form a null set in dimension four, by Sard. On a regular graph the preimage has dimension $3-j$. The same count now gives four. A generic gradient has isolated preimages for the map giving (5) and avoids all images with any active face coefficient zero. These statements use countable charts and ordinary smooth maps, with coefficients allowed to vary over the whole line for the dimension argument.

There are only finitely many possible test points. Otherwise extract a convergent subsequence in the compact box including the match clocks. The coefficients stay bounded by the no-cancellation argument, and $\tau$ stays positive. The limit is again a possible match with (5), hence regular and interior in the auxiliary variables. Approach from a larger face would give a zero coefficient on a new boundary. Within the same face the local single graph and isolation of the full parameter preimage exclude accumulation.

### Local degrees and the global vanishing

Near each of these points $V$ is locally constant on either side of the smooth graph and has only its positive conormal. After straightening to $u=t-l(s)$ we have a triangle
$$
       \mathbf k_{\{u\ge0\}}[-d]\longrightarrow V
                      \longrightarrow \text{constant complex}\xrightarrow{+1}.
$$
Indeed take sections with support in $u\ge0$ and restrict to the open lower side. The direct image of that lower side is locally constant across the graph. The supported term is constant along the graph and on the closed upper side with the same value by the one-dimensional nonnegative covector calculation and the passive coordinate rule. Its value is the fiber from upper to lower stalk, hence precisely the single-ray test in degree $d$ by [the right germs](germ.md) and L247 §2.

Pull this triangle back and tensor with the box sheaf. The constant term contributes nothing to the local test with support in $f\ge f(z)$ at $z$, since the box alone has no such covector. The first term is an ordinary sheaf shifted by $[-d]$. Before shifting, the local support test has cohomology only in degrees $0$ through $5$. Indeed take the fiber from the stalk to the direct image from the open lower half-space, and use sheaf cohomological dimension at most four on open subsets of $\mathbb R^4$ (the covering dimension bound for paracompact spaces). Its shifted test can therefore contribute to degree two only if $-3\le d\le2$, excluded in §2.

Finally push the compactly supported $F$ forward by $f$. The positive tests on the line are sections over the fibers of the local support tests just calculated, by proper base change and the support triangle. They are supported on finite sets in each fiber. The positive covectors can occur only at the finitely many test values by proper direct image. Between them the level maps are equivalences. Subdividing across the finitely many levels gives (4), since each level cofiber has zero degree two, and the system starts at zero above the support. This is the half-line argument of L234 §2 without needing vanishing of all degrees.

To remove $\eta$, take the decreasing right germ of the corner diagrams. Along the common upward direction the stalks have only nonnegative covectors. The colimit as $\eta\downarrow0$ recovers the original stalk by closed interval evaluation on $[0,\eta]$ and continuity of sections on shrinking compact neighborhoods of the endpoint in that half-line. The directed maps commute by ordered rectangles. Generic positive shifts contain a cofinal sequence, and filtered colimits preserve exactness. This gives the required middle exactness for the original square.

## 5. From gluing to angles on every approximation

Apply [L238 §§5–6](splitangle.md) with (3) in place of the two GKS actions there. We spell out why the hypotheses suffice.

* The diagonal is the original movie for the perturbed smooth model. Ordered maps exist in the product order, and the vertical maps on the diagonal are the right-germ level maps. The maps are taken directly by closed segment evaluation, so restriction to the diagonal gives these same maps.
* The common image space $U_n$ below the thresholds has uniformly bounded dimension as in L238 §5. The extra perturbations have interleaving cost tending to zero, so the factorization across a fixed positive gap through one late model still applies. The visible change in image on either side of the perturbed threshold follows from the same L234 comparison to the reference.
* For each diagonal point $z$ above the fixed anchor $z_0$ in that proof, the image in the degree-zero anchor stalk from $(z,z)$ equals the intersection of the images from $(z,z_0)$ and $(z_0,z)$. This is precisely the middle exactness of §4. No splitting in the other degrees is required.

Each element of the finite set $U_n$ now gives two thresholds for the two separate memberships. Joint membership takes the smaller threshold. Thus the perturbed selector is a selection among uniformly finitely many functions whose negative secant slopes, away from clipping, belong to either $[0,b_-]$ or $[b_+,\Theta]$ per function. The Arzelà–Ascoli and finite crossing arguments of L238 §6 give the same alternative for $C$ and only one kind on each sufficiently short open side of $r$. The one-sided derivative cluster interval on that side must then lie wholly in its corresponding slope interval. This contradicts the choice of $p$. We have proved (1) for smooth sequences.

For polygons smooth each fixed input with the turn intervals of L247 §6 and normalize area. Failure along a subsequence with fixed tolerances would persist on sufficiently close smoothings with smaller tolerances. Indeed at fixed polygon the primitives and real lifted angles are uniformly bounded on a compact clock interval, using the same lap adjustment for both. A subsequential limit of matches would give an actual polygonal rectangle and allowable limiting angles with the closed inequalities in (1). Choose the smoothing errors also tending to zero in the sequence and apply the smooth result.

The integers in (1) need not stay bounded. Even when they do, a bound on the **alternating** turn does not bound four separate turns. The proof does not choose the component in [L243](samecomponent.md) simultaneously with this extra condition.
