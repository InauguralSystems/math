# A transverse rectangle also controls the lifted turns on arbitrary approximations

Status: Proof draft

## 1. A stronger local stability result

Take a **fixed** clockwise angle $\beta$ and the transverse rectangle on a finite regular arc of [L245](transversephase.md). Use the signed turns in $(-\pi,\pi)$ at the finitely many joins. With the same notation as [L247 §3](graded.md), put
$$
         m_*=\frac{-\beta-\mathcal T_*-A_*}{\pi}\in\mathbb Z .
$$
Here $\mathcal T_*=\alpha(W)+\alpha(Y)-\alpha(X)-\alpha(Z)$ on the open traversal. $A_*$ is the sum of the two relative angles chosen in $(0,\pi)$ for the rotated input tangent plane against the output plane. There is no period or deck adjustment on this arc.

**Claim.** The nearby solutions in L245 (2) can be chosen with the same real primitive tolerance and also
$$
             0\le -\beta-\mathcal T-m_*\pi\le 2\pi.             \tag{1}
$$
The angle at a polygonal corner can be any value in its closed turn interval, with the choice made together with the solution. At a transverse smooth solution obtained in this way we can retain $m=m_*$. The independent small target translations in L245 are allowed. This proof concerns the fixed-angle case.

## 2. Which critical point to use

Use the broken Hamiltonian trajectory argument of L245 §§2–3. The starting and ending Lagrangian planes $L_0,L_1$ are the rotated input tangent plane and the output tangent plane. We first use smooth modifications and require their intermediate intersection to be transverse. This can always be arranged by an arbitrarily small translation on a ball containing all intersections, with a cutoff on a larger ball. Outside the smaller ball the unperturbed distance is bounded below after excluding that ball, since the individual lines have bounded deviations from the original transverse planes. Sard applied to the difference map gives transversality. Insert the translation between the two paths, with cost and primitive correction tending to zero. Remove it at fixed smooth modification by taking a limit.

For $k$ sufficiently short steps the function $S$ of L245 is a nondegenerate quadratic form $Q_0$ plus a bounded term with bounded gradient. Let $b$ be the negative index of $Q_0$, equal to $2(k-1)$. There is a critical point of **exact index $b$** with $|S|\le E$, for $E$ the sum of the Hamiltonian bounds including any tiny translation.

Here are the details. Write $S^u=\{S\le u\}$ and similarly for $Q_0$. Choose $M$ large enough to contain all critical values in $(-M,M)$, possible by the gradient bound. For any $\epsilon>0$ small, the map
$$
 H_b(S^{E+\epsilon},S^{-M})\longrightarrow
                          H_b(\mathbb R^{2b},Q_0^{-M+E})
$$
carries the large negative disk to the nonzero generator by projection to the negative space. But the map from $H_b(S^{-E-\epsilon},S^{-M})$ to that target is zero because it factors through $H_b(Q_0^{-\epsilon},Q_0^{-M+E})=0$ by radial retraction. Thus $H_b(S^{E+\epsilon},S^{-E-\epsilon})\ne0$ by the exact sequence of the triple. The Morse handle theorem forces an index $b$ critical point there. The ordinary deformation proof applies to these noncompact sublevels since the gradient grows at infinity and normalized descent on closed bands away from critical neighborhoods is bounded. Transversality implies nonsingularity of every Hessian by the linearized step equations below. There are finitely many critical points, so let $\epsilon$ decrease to zero.

## 3. Reading the index from the linearized path

We give the needed finite-dimensional index comparison to fix its normalization. Along a critical orbit consider the path $D_t$ of symplectic derivatives starting at identity. The endpoint $D_1 L_0$ is transverse to $L_1$. If the Hessian of $S$ has index $b$, the plane path $D_t L_0$ deforms to the constant path at $L_0$, keeping the start fixed and the end transverse to $L_1$.

Indeed the Hessian is exactly the quadratic broken action of the linearized step matrices. Differentiate $G_Q=p-P,\ G_p=Q-q$ at the step data in L245. Their differentials are the linear generating equations for that step matrix. The Hessian kernel consists precisely of the linearized paths starting on $L_0$ and ending on $L_1$. The dropped first position and last momentum are recovered uniquely by those same equations.

The Hessian index **minus $b$** is unchanged by refinement into sufficiently small steps. Splitting one step inserts a position and momentum, with Hessian block a small perturbation of the nonsingular mixed pairing between them. It has two negative and two positive directions. Eliminating the pair by stationarity gives the coarse quadratic action by composition of the linear generating equations, or by adding the two orbit integrals on the stationary path. The Schur complement therefore gives the assertion. For uniformly short pieces the same argument splits off any shorter initial piece. Common refinement compares any two sufficiently fine meshes. This difference of indices stays constant in a homotopy with transverse endpoints by taking a common fine mesh and using the kernel calculation.

Use the linear symplectic coordinates of L245 with $L_0$ horizontal and $L_1$ vertical. The classes of such paths are represented by rotation of the first coordinate through $j\pi$, $j\in\mathbb Z$, leaving the second fixed. This follows as in L247 §3, closing the final plane to $L_0$ inside the contractible set transverse to $L_1$ and measuring squared determinant winding. Changing symplectic coordinates preserves the trivial class.

At total angle zero the index difference is zero. As the total angle increases from zero the Hessian has a one-dimensional kernel only at odd multiples of $\pi/2$ and crosses with the same nonzero sign each time. In fact in the standard $q+ip$ coordinate a counterclockwise rotation by parameter $\theta$ in unit time has Hamiltonian $-\theta(q_1^2+p_1^2)/2$. On a kernel orbit the derivative in $\theta$ of the broken action, keeping the mesh variables fixed, equals the integral of minus the parameter derivative of this Hamiltonian. The endpoint terms in each partial action cancel with its generating boundary term since the mixed data are fixed (differentiate the formula for $G$ in L245 §2). This is positive on the nonzero kernel. Hence all crossings change the index by one in the same direction, and the reverse path reverses the changes. Only $j=0$ can have the original index. This proves the comparison.

## 4. Comparing the actual four tangent lifts

Use the path which first modifies the input lines, rotates the modifications into the output frame by conjugation as in L245, then unwinds the output modification. Write $L'_0,L'_1$ for the two intermediate tangent planes at the intersection. A tiny intermediate translation has identity derivative. Keep track of tangent bases continuously from the original lines along their modifying isotopies.

The integer
$$
      \frac{\text{lifted determinant angle of the first plane}
        -\text{lifted determinant angle of the second plane}
        -A}{\pi}
$$
is constant through any simultaneous deformation of transverse endpoint planes with their lifted angles. At the intermediate point transport both planes through the reverse output isotopy, starting with the actual lifted bases there. The second basis returns to its original lift, since its path is retraced. The first is transported through the remaining linearized trajectory. By §3 for our index $b$ orbit the resulting first-plane path deforms to the constant one with endpoint transverse to the original second plane. Thus the intermediate integer equals $m_*$. The angle lifts from each modifying isotopy agree with those obtained by following the modified oriented line from its unchanged negative tail. The derivatives of the isotopy along the original line give a continuous lift fixed at that tail. The rotation contributes the same $-\beta$ throughout.

It remains to compare these four separate lifts with one traversal through all four patches. First do the polygonal construction of L245 §4, moving each of the two cut abscissas by arbitrarily little if needed so that all crossings are interior and transverse on edges. At a topmost cut the edge points toward increasing abscissa. To see it, close the patch well below the strip, taking its ends beyond the cut on opposite sides and away from the cut line except for the bottom closing segment. One can use the first and last suitable outer sections of the patch by uniform convergence to the increasing graph. The resulting simple loop runs clockwise and the topmost crossing has the claimed direction by alternating entry and exit.

Let $\alpha_i^*$ be the lifted reference tangent at patch center $i$, and $v_i$ its positive normal direction. At the left entry $E_i$ write $\delta_i\in(0,\pi)$ for the turn from $-v_i$ to the incoming polygon direction. The modified line lift there, continued just onto that edge, is $\alpha_i^*-\pi/2+\delta_i$ by the artificial entry path. For entries $E_l,E_i$ in traversal order, close the intervening polygonal arc by the same-side crosscut of L245 §5. The turn entering the crosscut is $\pi-\delta_i$ and that leaving it is $\delta_l$. If $D$ is its internal turning, the turn along the intervening arc is therefore
$$
                       2\pi-D-\pi+\delta_i-\delta_l,
$$
since the loop is positive as in L245. Use parallel end segments and small linear adjustments preserving the crosscut's internal turn, possible because the end directions are fixed and the intervening signed turns vary continuously with total fixed modulo $2\pi$. The identical calculation on the reference arc gives $\alpha_i^*-\alpha_l^*=2\pi-D-\pi$ after canceling the two offsets between the actual entry tangents and their patch frames. Hence the separate lifts differ from a single traversal lift by one common additive constant on the retained portions. This cancels in $\mathcal T$.

Round the fixed polygonal lines as in L245 §3. Apply §§2–3 and the lift calculation, then pass to the rounding limit. At a vertex the angles limit into its closed turn interval. The estimate $0<A<2\pi$ gives (1). The same points satisfy the real area estimate by the action bound of §2 and L245 §§4–5. On transverse interior patches the integer equality survives by continuity. For arbitrary smooth approximating arcs apply the polygon assertion first on fine inscribed polygons of each fixed smooth approximation. Their secant lifts and turn intervals converge to the smooth lifts by regularity and their primitives converge uniformly. Taking a limit proves the assertion on those arcs too.
