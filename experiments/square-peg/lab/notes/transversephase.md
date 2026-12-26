# A transverse rectangle keeps its real phase on arbitrary polygonal arcs

Status: Proof draft

## 1. Statement

Let a simple oriented arc have a piecewise smooth regular subarc containing four distinct rectangle vertices in its interior. Use finitely many pieces, smooth regular patches at the four vertices, and no opposite one-sided traversal tangents at the intervening joins. Only this subarc needs regularity. Fix a clockwise angle $0<\beta<\pi$ and put
$$
 X=m+v,\quad Z=m-v,\qquad R_\beta(X,Z)=(m+e^{-i\beta}v,m-e^{-i\beta}v).
$$
Assume the derivative of
$$
                        (W,Y)-R_\beta(X,Z)                        \tag{1}
$$
in the four real patch coordinates is invertible at a zero. Write $\lambda=(x\,dy-y\,dx)/2$, let $f$ be a primitive on this subarc and write $B_*=f(W)+f(Y)-f(X)-f(Z)$.

**Claim.** On every sufficiently close simple polygonal approximation of the arc as a traversal, and for every sufficiently small pair of prescribed complex errors, (1) equals that pair at a tuple arbitrarily close to the original tuple with
$$
                 |f_j(W)+f_j(Y)-f_j(X)-f_j(Z)-B_*|<\epsilon      \tag{2}
$$
for any prescribed $\epsilon>0$. Here $f_j$ is an ordinary real primitive along the approximating arc. The approximation and error tolerances may depend on the neighborhood and $\epsilon$. The angle in (1) stays **exactly** $\beta$. There is no regularity bound on the approximants. In particular there is no hypothesis of convergence of their primitives.

For position alone one can put the four vertices on independent essential Jordan loops in a sufficiently thin collar of any Jordan completion of the arc. See §6.

We give a finite-dimensional argument. The challenge is that an approximating polygon can turn so often inside an arbitrarily small box that its primitive there is huge. We choose the four intersection points together, controlling just their alternating sum. We use the planar area correction of [L223 §4](localenergy.md#4-connected-sets-of-balanced-squares-in-two-coordinates) and prove the needed generating function estimate below. This argument does not use a limiting sheaf or square exclusion.

## 2. A small-action intersection

On the product of two planes take the sum of the forms $\lambda$ and continue to call it $\lambda$. Write $q$ for the real coordinates and $p$ for the imaginary ones. Use
$$
       \omega=dp\wedge dq=-d\lambda,\qquad
       \iota_{X_H}\omega=-dH,\qquad
       \lambda=-p\,dq+d(p\cdot q/2),
$$
summing over coordinates. Let $L_0,L_1$ be transverse linear Lagrangian planes. A smooth Hamiltonian $H$ on $[0,1]$ with bounded values and bounded spatial derivatives through order two admits an orbit $c$ from $L_0$ to $L_1$ such that
$$
           \left|\int_c\lambda+\int_0^1 H_t(c(t))\,dt\right|
                    \le E=\int_0^1\sup |H_t|\,dt .               \tag{3}
$$

By a linear symplectic change take the planes to $p=0$ and $q=0$, using bases dual under the symplectic pairing. Such changes preserve the symmetric form $\lambda$ by its formula using the radial vector. Subdivide time into $k\ge2$ intervals so each partial flow within one step is uniformly $C^1$ close to the identity, using the derivative bound and the variational equation. With incoming momentum $p$ fixed and outgoing position $Q$ prescribed, there is a unique incoming position $q$ for every partial step. Indeed the map $q\mapsto Q$ differs from identity by a function of Lipschitz constant less than one. For a step ending at time $t$ with outgoing momentum $P$, put
$$
       G(Q,p,t)=p\cdot(Q-q)-\int_{\rm step}(p_s\,dq_s-H_s\,ds).
$$
Varying the path and integrating by parts, the interior terms vanish by Hamilton's equations, and
$$
       dG=(p-P)\,dQ+(Q-q)\,dp+H_t(Q,P)\,dt .
$$
Since $G=0$ at the start, the complete step functions $G_i$ satisfy $\sum_i\|G_i\|_\infty\le E$. Their spatial gradients are bounded by the bounded velocities.

Set $p_0=0,q_k=0$ and use the $k-1$ interior positions and momenta as variables of
$$
 S=\sum_{i=1}^k\big[p_{i-1}\cdot(q_i-q_{i-1})-G_i(q_i,p_{i-1})\big].
$$
The first $q_0$ drops out. The derivative equations identify the incoming positions and outgoing momenta of consecutive steps, so critical points give orbits with the required ends. At such a point $S$ is the integral of $p\,dq-H\,dt$, the negative of the expression in (3) since $p\cdot q=0$ at both ends.

The quadratic part $Q_0$ displayed in the sum without the $G_i$ is nondegenerate. The differences $q_{i+1}-q_i$, $1\le i<k$, are invertible coordinates since $q_k=0$. Minimize the maximum of $S$ over continuous maps of a large closed disk in the negative eigenspace into the full space fixing its boundary. The inclusion gives an upper bound $E$. Projection back to the negative eigenspace has degree one at zero, so each image meets the positive eigenspace, giving the lower bound $-E$. Choose the radius so all boundary values are below $-E-1$. The minimax value is critical. Indeed the gradient grows to infinity at infinity by nondegeneracy and the bounded perturbation gradient. In the absence of a critical point at that value, the gradient has a positive lower bound on a small closed band about it. Flow by $-\nabla S/|\nabla S|^2$ with a cutoff in the band, equal to one on a smaller band. This bounded flow fixes the boundary and lowers a near-minimizing maximum below the infimum, a contradiction. This proves (3).

## 3. Replacing small parts of four lines

Take the four oriented tangent lines through the origin, translating each original vertex separately to zero. Suppose each line is modified to a smooth embedded line in a box of dimensions $O(\rho)$, unchanged near the boundary of the box, and that the total integral of $\lambda$ on each modified line is zero. This means integration from one unchanged end to the other. Use the primitive $F_i$ initialized at zero on the negative end.

Each modification can be implemented on its line by a compactly supported planar Hamiltonian with $\int\sup|H_t|\,dt=O(\rho^2)$, uniformly in the complexity of the modified line. Here and below the boxes can be taken to be rectangles centered at the origin in tangent coordinates. First take an area-preserving diffeomorphism $g$ supported in a slightly larger rectangle matching the two arcs. This is exactly the planar relative Moser construction in L223 §4. The condition on $\lambda$ gives equality of the two side areas by Stokes. Translate the supporting rectangle off the original line in the normal direction by a large constant times $\rho$, using a linear Hamiltonian times a cutoff on the swept rectangle, in a box of size $O(\rho)$. Call the resulting map $\chi$. The generator has absolute bound $O(\rho^2)$. Then $g\chi g^{-1}\chi^{-1}$ agrees with $g$ on the line since $\chi g^{-1}\chi^{-1}$ is supported off the line. Concatenating the inverse translation and the conjugated translation gives the stated bound, since conjugation preserves the supremum. Smooth time changes can flatten the ends of the paths.

Apply this construction to the two input lines, conjugated together by $R_\beta$, and to the two output lines. Call the paths $A,B$ respectively. The rotation is unitary in midpoint and relative coordinates, so preserves $\lambda$. Transversality in §1 says that the rotated input plane and the output plane are transverse. Each is Lagrangian as a product of lines or a unitary image of one. Use (3) first following $A$ and then the reverse flow from the end of $B$ to its start. More explicitly the second path of maps on the intermediate point is $B_{1-t}B_1^{-1}$. The product Hamiltonians are sums of the planar Hamiltonians and have bounded spatial derivatives for each fixed construction. Compact support in the product is unnecessary.

The intermediate point is an intersection of the two modified planes. Write $x,z,w,y$ for the corresponding centered points on the four modified lines. By (3)
$$
        (w,y)=R_\beta(x,z),\qquad
          |F_W(w)+F_Y(y)-F_X(x)-F_Z(z)|=O(\rho^2).               \tag{4}
$$
Indeed the primitive of $\lambda$ on a Hamiltonian image of a line starting with primitive zero is the orbit integral $\int(\lambda(X_H)+H)\,dt$. This follows by differentiating the pullback using $\mathcal L_{X_H}\lambda=d(\lambda(X_H)+H)$. The normalization is zero on the unchanged ends by compact support of the planar generators. Reversing the second motion negates its orbit integral.

The conclusion (4) holds also for simple polygonal replacements with total integral zero. At a fixed polygon round the corners in small neighborhoods preserving simplicity, the straight tails and convergence of the integrals in the common traversal coordinates. For instance, parametrize by arclength and convolve with a smooth even mollifier. Near a corner a common strictly increasing projection exists and is preserved. Correct the small total integral error by a smooth bump on an unused straight tail in a slightly larger box. The bump height tends to zero with the rounding scale at fixed $\rho$. Intersections stay bounded since both modified planes are uniformly bounded perturbations of transverse planes. Taking a convergent subsequence proves (4) by the uniform primitive convergence in this fixed-polygon step.

## 4. Preparing the polygonal lines

Fix a small number $\nu>0$ to be specified by transversality. In oriented orthonormal tangent coordinates $(u,v)$ at each original vertex, with $v$ pointing to the left, the curve near zero is a smooth graph $v=O(u^2)$. Take $\rho>0$ small enough that the four patches are disjoint and the graphs on $|u|\le 2\rho$ have $|v|<\nu\rho/4$. The patch intervals extend beyond these cuts.

Given a close polygonal arc, use its input patches centered at the original vertices. For output patches subtract the original vertex **and** the respective prescribed error before using tangent coordinates. For all sufficiently close approximations and sufficiently small errors, in the chosen patch intervals the portion at $|u|\le 3\rho/2$ has $|v|<\nu\rho$. At $u=-\rho$ and $u=\rho$ choose the topmost crossings in the patch. They occur in this order by uniform convergence and the strictly increasing reference projection. The subarc between them stays in $|u|<3\rho/2$, $|v|<\nu\rho$ for the same reason, allowing arbitrary backtracking.

From each chosen crossing go vertically up to height $2\nu\rho$, then horizontally outward to $u=\pm2\rho$ on the corresponding side, then down to the tangent axis, continuing outward along it. These extensions avoid the retained subarc by the topmost choice and the box bounds. They give a simple line oriented from left to right. Its total integral is $O(\nu\rho^2)$ with an absolute constant. Close it between the two axis ends by going below the strip at height $-2\nu\rho$. The simple polygon bounds area $O(\nu\rho^2)$ and the closing path has the same integral bound. Cancel the integral exactly by inserting a triangular bump on the positive axis between $3\rho$ and $7\rho$, of signed height $O(\nu\rho)$. All four lines are in strips $|v|\le C\nu\rho$ for an absolute $C$ and in boxes of the required dimensions wherever modified.

By invertibility of (1) on the tangent directions, every solution of the first equation of (4) on these lines has all four $|u|\le C'\nu\rho$, where $C'$ depends only on the inverse linear map and the strip constant. Indeed project each point to its tangent line and bound the residual by the four normal errors. Choose $\nu$ at the outset so $C'\nu<1/2$. Every intersection therefore uses the retained polygonal subarcs. Undoing the centering and the output translations gives exactly (1) with the prescribed errors.

## 5. Comparing the four entry constants

The primitives in (4) were separately initialized, whereas (2) uses a single primitive. Let $E_i$ be the four entry points at $u=-\rho$, now in the original physical coordinates on the approximating arc. For fixed $\rho$, as the approximation and errors tend to zero these points converge to the four reference graph points $e_i$ at $u=-\rho$. We claim
$$
             f_j(E_i)-f_j(E_l)\ \longrightarrow\ f(e_i)-f(e_l)  \tag{5}
$$
for every pair. This step needs the choice of the **same** side at all four cuts.

For clarity, complete a compact regular subarc containing these patches to a simple closed curve with the subarc oriented positively, using a thin return path on its left. One can take a narrow strip along the embedded subarc, using graph charts at the finitely many corners and ordinary normal strips on the remaining smooth pieces, or use planar Schoenflies for an arc and a parallel return in the model. We need only that its interior be on the left and that the completion misses the subarc except at its ends. Take a simple polygonal crosscut of this interior from $e_l$ to $e_i$ starting and ending along the short positive $v$ rays of the respective frames. Such a path is obtained by joining interior points on the rays in the open connected domain by a polygonal path, adjoining the access segments and erasing loops as in [L53 §2](crosscuts.md#2-crosscut-identities).

Retain fixed short initial and final straight segments of this crosscut. For the approximating arc begin and end instead with the parallel rays from $E_l,E_i$, adjusting the path near the interior ends of those segments by short polygonal connectors. One can use a small transverse section inside each end segment and interpolate linearly back to the original segment a little farther in. The parts bounded away from the two entry points have positive clearance from the reference subarc. Near each entry only its own patch can occur, and the initial ray is clear by the topmost choice at the actual, possibly shifted, abscissa. This gives simple closing paths meeting the intervening polygonal subarc only at its ends. Their integrals converge to that of the crosscut. The simple loops formed with that intervening subarc converge as traversals. Their signed areas converge by winding off the null limiting loop and bounded convergence. Subtract the closing integrals to obtain (5). This proof uses only the finite piecewise smooth portion between and around the chosen patches.

For points supplied by (4), the integral from entry along the retained part differs from the corresponding $F_i$ by $O(\rho)+O(\nu\rho^2)$. Indeed its artificial entry path has integral $O(\nu\rho^2)$, and restoring a bounded translation changes the integral by half the determinant of that translation and the endpoint difference, of size $O(\rho)$. Rotation of the frame preserves $\lambda$. Consequently the alternating sum on the polygon differs from $B_*$ by $O(\rho)+o(1)$ by (4), (5) and the ordinary increments along the reference patches from the $e_i$. Take $\rho$ small first, then the approximation and errors small at this fixed $\rho$. This proves (2), including the uniform quantifiers by the sequential criterion.

## 6. Independent essential loops

On a small product of four parameter intervals the reference residual (1) has local degree $\pm1$ and avoids zero on the boundary. Use any collar coordinates for a Jordan completion of the arc, retiming the intervals by their angular coordinates. The degree stays nonzero. Each essential loop in a sufficiently thin collar contains a path crossing its assigned interval in the angular coordinate, remaining in that interval. Indeed lift the angle over repeated positive traversals and take the first trip to the upper end after a visit to the lower one, trimming back to the last lower visit. Move the height of each path to zero and then interpolate its lifted angle to linear traversal of the interval with the same endpoint values. In the first homotopy no boundary zero arises for small enough thickness and errors by compactness and the reference boundary clearance. In the second the angular endpoints are fixed and the same clearance applies. Degree gives a solution on the paths. This also gives the fourth-position crossing by [L242 §5](localangles.md#5-a-continuum-of-possible-fourth-corners).

At a transverse solution this is stronger than allowing the angle to vary near a selected value. It makes no assertion about the existence of a transverse rectangle on a given rough curve.

## 7. An angle depending on the diameter

The proof also works when $R_\beta$ in (1) is replaced by a smooth symplectic map $R$ near the input pair, provided the derivative of the resulting residual is invertible. In particular one can use a smooth angle law $\beta=\beta(J)$, $J=|X-Z|^2/4$, and then (1) uses the angle at the resulting input. The relative coordinate rotates by an angle depending only on its radius, so this map preserves area on the relative plane and is symplectic on the product.

Indeed center the map at the prescribed match, writing $M(U)=R(U_0+U)-R(U_0)$ and $L=DM(0)$. Use $L$ for the linear rotation in §3. Every linear symplectic map preserves $\lambda$. Insert after the first path a local Hamiltonian correction for $\psi=M L^{-1}$, tangent to the identity. The symplectic maps $\psi_s(y)=s^{-1}\psi(sy)$ extend smoothly at $s=0$ from the identity by Taylor's formula. On a common small ball their generating vector field is $O(|y|^2)$. Integrating its closed contracted one-form radially gives a Hamiltonian vanishing at zero of size $O(|y|^3)$. Cut it off to $B_{3\rho}$ identically on $B_{2\rho}$. The extra path has cost $O(\rho^3)$, displacement $O(\rho^2)$ and orbit integral $O(\rho^3)$ since $\lambda$ is linear in position. The bound in §4 becomes $C'\nu\rho+O(\rho^2)$. Choose $\nu$ small enough also for the image under $L$ of the two centered input points to lie in $B_\rho$. The correction then acts by its exact germ and the same estimate (2) follows. For polygonal lines take the rounding limit as in §3 including this fixed correction.

For instance in [L239 §2](actiontower.md#2-a-polygonal-piece-and-its-exact-contacts) a common radial scaling is in the kernel at fixed angle. Prescribe instead $\beta(J_*)=\beta_0$ and $\beta'(J_*)\ne0$ at a designated scale. The input midpoint and relative variations are parallel to $(-4,-1)$, and the output ones to $(-4,1)$. Midpoint matching forces its variation to vanish. A nonzero radial variation of the input relative vector contributes a nonzero transverse term from the angle derivative, so is impossible. Thus the derivative is invertible. All four patches and their intervening subarc lie in a finite piece, so (2) applies there with the prescribed real phase. This example still has squares in each piece.
