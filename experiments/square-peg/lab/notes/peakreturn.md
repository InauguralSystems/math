# Thin rectangles near an interior extremum of distance

Status: Proof draft

## 1. A local test on two arcs

Let $\Gamma$ be a Jordan curve of trace area zero and $A,B$ two disjoint proper closed subarcs. On their product set
$$
                 J(X,Z)=|X-Z|^2/4 .
$$
Suppose the maximum of $J$ is strictly above the maximum on the boundary of the clock rectangle $A\times B$, or its minimum strictly below the boundary minimum. Write $j_*$ for that extreme value.

**Claim.** In any open neighborhood of the extremizing pairs, the set of positive angles $\beta$ realized by rectangles with both paired diagonals in that neighborhood and on $A\times B$ has density one at zero. More explicitly we use
$$
 X=m+v,\quad Z=m-v,\qquad W=m+e^{\pm i\beta}v,\quad Y=m-e^{\pm i\beta}v .
$$
The two diagonal orders are interchangeable. The density assertion means the measure of the realized angles in $(0,T)$ divided by $T$ tends to one as $T\downarrow0$. We may pass to a smaller compact neighborhood within the relative interior, where the realized angles with zero adjoined form a compact set in $[0,\pi/4]$ by projection. Thus there are genuine rectangles with $\beta\to0$, $J\to j_*$ and their two ends on each arc converging together. No square exclusion, uniqueness of the extremum or regularity of the arcs is assumed.

The argument uses a finite-dimensional minimax for returns to the zero section. The small parameter is the time of a rotation. In the coordinates straightening a rough arc the Hamiltonians may acquire unbounded derivatives. The estimates that survive depend on their **values** near the zero section.

## 2. A finite-dimensional return estimate

Use coordinates $(q,p)\in T^*\mathbb R^2$, symplectic form $dp\wedge dq$ and $\iota_{X_H}\omega=-dH$. Let $H$ be smooth, compactly supported and nonnegative. Set $M_H=\max_q H(q,0)$. A return of duration $t$ means a trajectory from $p=0$ to $p=0$ under $H$. The starting and ending positions need not agree.

Suppose $H$ dominates a fixed smooth nonnegative compact bump
$$
                H_0(q,p)=b(q)\eta(p)
$$
where $b$ has maximum $c>0$ at $q_*$, and this is its only positive critical value. Take $0\le\eta\le1$ identically one near $p=0$. For $0<T<T_0$ with $T_0$ depending only on the bump, there is a Lipschitz function $S$ on $[0,T]$ such that
$$
 S(0)=0,\quad S(T)\le -cT,\qquad
 S'(t)\ge-\max\{H(q,0):q\text{ starts a return of duration }t\}  \tag{1}
$$
almost everywhere. In particular $S'\ge-M_H$. Stationary points outside the support ensure the maximum is defined.

Use the broken action construction of [L245 §2](transversephase.md) with the terminal position **free**. Take $k\ge2$ sufficiently many equal steps on the unit time interval for the Hamiltonians $t((1-u)H_0+uH)$, simultaneously over $0\le t\le T$, $0\le u\le1$. We may choose $k$ separately for each $H$. For one step from $(q,p)$ to $(Q,P)$ with incoming momentum and outgoing position prescribed, put
$$
                 G_i(Q,p)=p\cdot(Q-q)-\int_i(p_\sigma\,dq_\sigma-H_\sigma\,d\sigma)
$$
with $H_\sigma$ the scaled Hamiltonian. The step has a unique such orbit by the short-time derivative estimate of L245. Its differential in $(Q,p)$ is $(p-P,Q-q)$. Its derivative with respect to a parameter at fixed $(Q,p)$ is the integral of the Hamiltonian's partial derivative along the step. Indeed variation of the action has endpoint term $P\cdot\delta Q-p\cdot\delta q$ which cancels here. In particular the step functions are nondecreasing in $u$, and the sum of the absolute bounds on their $t$ derivatives is at most $\max(\|H\|_\infty,\|H_0\|_\infty)$.

Put $p_0=0$, use $q_k$ and $(q_i,p_i)_{1\le i<k}$ as variables, and set
$$
     \mathcal S_{t,u}=\sum_{i=1}^k
            \big[p_{i-1}\cdot(q_i-q_{i-1})-G_i(q_i,p_{i-1})\big] .
$$
The $q_0$ variable drops out. Critical points give precisely the trajectories with the two zero momenta by the derivative formulas, the last $q_k$ equation imposing the outgoing zero. At $u=1$ the partial $t$ derivative at a critical point is $-H(q,0)$ at its starting point by conservation of energy.

## 3. The minimax and its speed

In the variables $q_k$ and $z=(q_{i+1}-q_i,p_i)_{1\le i<k}$ the quadratic part is a nondegenerate split form $Q$ in $z$ only. The rest and its first derivatives are bounded, and it vanishes when $z$ is bounded and $|q_k|$ sufficiently large, since the steps there are stationary. These facts hold uniformly over the compact parameter set at fixed $H,k$.

Take a large closed disk in the negative subspace of $Q$ with $q_k=q_*$ and positive component zero. Minimize the maximum of $\mathcal S_{t,u}$ over continuous maps of that disk into the entire variable space which fix its boundary. At zero time the value is zero by the inclusion and degree of the negative projection at zero. At all parameters it stays in $[-C,C]$ for a fixed bound $C$ on the nonquadratic part, by the same argument. Take the boundary low enough to be below $-C-2$ at all times. The minimax is Lipschitz in $t$ by the uniform partial derivative estimate.

This value is critical. Zero is always critical, and on a compact band of values away from zero containing no critical value, the gradient has a positive lower bound. Indeed its $z$ part grows at infinity in $z$. For bounded $z$ and escaping $q_k$ the gradient is that of $Q$ and can tend to zero only at values tending to zero. Thus ordinary cutoff negative gradient descent on a small band about a putative noncritical minimax lowers a near-minimizer, fixing the boundary.

For $u=0$ and $t>0$ the inclusion already has strictly negative maximum. The $G_i$ are nonnegative by the parameter derivative starting at $t=0$. The quadratic term is strictly negative on this disk except at its center, where the trajectory is stationary at the bump maximum and $\mathcal S=-tc$. For $T_0$ small enough all trajectories of $H_0$ from zero momentum keep constant position and momentum changing linearly, since $\eta=1$ on their entire sweep. A return then requires $db=0$. Thus the only negative critical value is $-tc$, proving that this is the minimax. Pointwise comparison in $u$ bounds the minimax $S(t)$ for $u=1$ above by $-tc$.

For clarity, fix $t_0>0$ and a number $d$ strictly larger than the maximum in (1) there. We show the lower derivative bound $-d$. Put $f_t=\mathcal S_{t,1}$. In a small negative band around $S(t_0)$ and for $t$ close to $t_0$, the partial time derivative is at least $-d$ wherever $|\nabla f_t|$ is sufficiently small. Otherwise a sequence with vanishing gradients would converge after extraction to a critical point at $t_0$ violating the strict choice of $d$, using the compactness argument above. In a smaller band flow the variables in increasing parameter time by a nonnegative multiple of the gradient so the total time derivative is at least $-d$. Explicitly use a constant multiple of $\nabla f_t$ large enough where the gradient is bounded below, cutting off smoothly in the larger band. This flow exists in both directions by at most linear growth and fixes the boundary.

Transport a near-minimizer at $t_0+\delta$ backward to $t_0$. Values can rise by at most $d\delta$ while in the smaller band. Points starting below its lower edge cannot pass above that edge by more than $d\delta$, and the maximum starts close to $S(t_0)$ by Lipschitz continuity. For sufficiently small $\delta>0$ the transported maximum is therefore at most $S(t_0+\delta)+d\delta$ plus the minimization error. Sending the error to zero proves the bound at every interior differentiability point, which proves (1).

## 4. Localizing the physical rotation

Rescale the curve to enclose area $\pi$. Use the area-preserving chart $\phi$ taking the unit circle to $\Gamma$, with smooth Hamiltonian charts $\phi_n$ converging uniformly with inverses as in [Asano–Ike, p. 28](https://arxiv.org/pdf/2412.21057v5) and [L236 §3](realdiam.md). On the product of two annular sectors use the two angle coordinates $q$ and $p_i=(1-|z_i|^2)/2$. With the plane convention of §2 this is a symplectic chart. Choose the sectors to contain the two closed clock intervals in their interiors. Use $\Phi=\phi\times\phi$ and $\Phi_n=\phi_n\times\phi_n$.

Let $e=1$ for a maximum, $e=-1$ for a minimum. Take $d<e j_*$ strictly above the boundary maximum of $eJ$. The compact set
$$
                    K=\{(X,Z)\in A\times B:eJ\ge d\}
$$
lies in the relative interior. Choose a smooth function $f\ge0$ on the real line, zero up to $d$, strictly increasing after $d$ and with $f'=1$ on a neighborhood of $ej_*$. Multiply $f(eJ)$ by a smooth cutoff in $[0,1]$ equal to one on an open neighborhood of $K$. Support it compactly in the physical image of the sector chart, meeting $\Gamma^2$ only in the relative interior of $A\times B$. This is possible by compactness and the embedding. Call the resulting Hamiltonian $H^{\rm phys}$. On $\Gamma^2$ its maximum is $M=f(ej_*)>0$, attained precisely at the specified extremizing pairs.

Pull back by the smooth product charts in sector coordinates, extending by zero to $T^*\mathbb R^2$, to obtain $H_n$. For late $n$ the supports lie in one compact subset of the sector chart by inverse convergence. The functions converge uniformly to the continuous pullback. Hence $M_{H_n}\to M$. For every $0<\epsilon<M$ choose a bump as in §2 of height $c=M-\epsilon$ in a sufficiently small neighborhood of a maximizing pair on the zero section. Then $H_n\ge H_0$ for all large $n$.

Fix a compact neighborhood of the extremizing set in the relative interior as in §1. Choose $0<\delta<M/3$ small enough that on $\Gamma^2$ all points with $H^{\rm phys}\ge M-2\delta$ are in the interior of this neighborhood and in the region where the cutoff and $f'$ are one. For all late $n$, any return with $H_n(q,0)\ge M-\delta$ for a sufficiently small time $t$ is therefore a physical rotation by the signed angle $et$ in the clockwise convention. Indeed the starting points are uniformly inside the indicated open region and the physical vector field is fixed and bounded, so the entire short trajectory stays there. Its endpoints are pairs on $\phi_n(S^1)$ and all limits lie in the chosen neighborhood. Nonzero momentum during a step is allowed. Only the two endpoints must have momentum zero.

## 5. Frequency of the angles

Take $0<\epsilon<\delta$, fix $0<T<\pi/4$ small enough for the preceding bounds, and apply (1) to $H_n$. Write $P_n\subset[0,T]$ for the compact set of return times with energy at least $M-\delta$, compact by the common support. On its complement the derivative bound is $-(M-\delta)$, and on the whole interval it is $-M_{H_n}$. Thus
$$
        (M-\epsilon)T
             \le -S_n(T)
             \le M_{H_n}|P_n|+(M-\delta)(T-|P_n|).
$$
Every limit of times from $P_n$ lies in the closed set of angles on the original arcs in the compact neighborhood, including zero, by §4 and the convergence of the charts. Hence that set has length at least $(1-\epsilon/\delta)T$, by taking arbitrarily small open neighborhoods of it before passing to the limit. Here $\delta$ was fixed before $\epsilon$, and this works for every sufficiently small $T$ depending on $\epsilon$. This proves the density claim.

A band of squared half-diagonals admitting a uniform positive lower bound on all genuine angles therefore has **no such product maximum or minimum** on any two disjoint closed subarcs with all pair values in the band. The angle conclusion alone gives no control on how far the diameters are from the extremal one.

[Check both distance gaps on rational polygon arcs with a uniform error allowance](../PEAKRETURN.md).
