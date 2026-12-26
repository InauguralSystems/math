# A112 · An area bound from angles away from the square

Status: Proof draft

**Question.** How much area can the nonsquare rectangle data account for, if one also imposes the symplectic triangle inequality? The bound below uses the curve itself as input. It is independent of the parity argument and makes no assumption about inscribed squares. It is sharp on a circle. Even on an ellipse it can leave room for an entire missing interval around the square.

## 1. The quantity and a test for a square

Normalize an angle to $t=\theta/\pi$. For a Jordan curve $\Gamma$ with closed Jordan disk $K$ put
$$
 a=|K|/\pi,\qquad
 m(t)=\max\{|v|^2:\ c+v,c-v,c+e^{i\pi t}v,c-e^{i\pi t}v\in\Gamma\}.
$$
Allow $v=0$. For $0<t<1$ a positive value gives a rectangle of squared circumradius $m(t)$. The function is symmetric about $1/2$ by exchanging the diagonals, bounded by the squared half-diameter, and upper semicontinuous by compactness.

For a bounded nonnegative measurable function $b$ on $[0,1]$ let $C_b$ be the **largest** function $F$ with
$$
 \begin{aligned}
 F(0)&=0,\\
 0\le F(t)-F(s)&\le\int_s^t b(u)\,du &&(s\le t),\\
 F(s+t)&\le F(s)+F(t) &&(s+t\le1).
 \end{aligned}                                                    \tag{1}
$$
The pointwise supremum works since zero is admissible and each inequality passes to the supremum. Section 3 constructs $C_b$ recursively from its own values on shorter intervals.

For $0<h<1/2$ put $W_h=[1/2-h,1/2+h]$ and set $b_h=m$ off $W_h$, zero on $W_h$. Then
$$
 \boxed{\quad a\le C_m(1),\qquad
 m(1/2)\ \ge\ \limsup_{h\downarrow0}
          \frac{(a-C_{b_h}(1))_+}{2h}.\quad}                       \tag{2}
$$
Here $x_+=\max(x,0)$. The right side of the second inequality needs **only angles strictly outside the deleted interval**, plus area. A positive result forces a square with the stated lower bound on its squared circumradius. Upper bounds on the retained data suffice by monotonicity in $b$.

## 2. Independent symplectic input and passage to the limit

We use [Greene and Lobb, *Jordan curves inscribe a positive measure of rectangles*, §2 and Theorem 5.1](https://arxiv.org/pdf/2604.17116). For a generic smooth curve $\gamma$ their degree-two spectral invariant $\ell(\gamma,\theta)$ is increasing, Lipschitz and subadditive in angle, with endpoint values zero and the enclosed area. At almost every angle its derivative equals the squared circumradius of an inscribed rectangle of that angle. This is the smooth input. No extension of the Floer complex to rough curves is assumed.

Approximate from outside by smooth positive curves converging uniformly as traversals and enclosing areas tending to $|K|$. For instance use circles of radii decreasing to one in an exterior conformal chart, with the Jordan boundary extension. The compact enclosed disks decrease to $K$. Perturb each analytic curve into the open dense class of the derivative theorem, making the changes in traversal and enclosed area tend to zero. This choice includes the area of the trace even if it is positive.

For these curves let $F_n(t)=\ell(\gamma_n,\pi t)/\pi$. Their Lipschitz constants are uniformly bounded by squared half-diameters. Take a uniformly convergent subsequence with limit $F$. It is nondecreasing and subadditive with $F(0)=0,F(1)=a$. Write $m_n$ for their squared radius maxima. For each $t$, compactness of centers and radii gives $\limsup_n m_n(t)\le m(t)$. Hence
$$
  F(t)-F(s)\le\limsup_n\int_s^t m_n(u)\,du\le\int_s^t m(u)\,du
$$
by the derivative theorem and reverse Fatou with a common bound. Thus $F$ satisfies (1) with $b=m$. This proves the first inequality of (2). Only $C_m$ is intrinsically specified here. We make no uniqueness claim for the subsequential limit $F$.

For the deletion estimate set $H(t)=|[0,t]\cap W_h|$ and $q=\max_{W_h}m$. The function $H$ is superadditive for sums at most one. With $l=1/2-h$ this is immediate if one summand is at most $l$. Otherwise $H(s)+H(t)\le s+t-2l$ and the latter is bounded above by both $s+t-l$ and $2h$.

Consequently $G=F-qH$ is subadditive. Its increments are bounded above by the integrals of $b_h$. It may decrease, so take $G^*(t)=\max_{0\le u\le t}G(u)$. This preserves subadditivity because any $u\le s+t$ splits into two parts bounded by $s,t$. It preserves the upper increment bound by comparing any new maximum after $s$ with $G(s)$. Now $G^*$ is admissible and
$$
            a-2hq=G(1)\le G^*(1)\le C_{b_h}(1).
$$
The maxima $q$ decrease to $m(1/2)$ by compactness. This proves (2).

## 3. The recursion and its exact finite version

Start with $V_0(t)=\int_0^t b$. Repeat the two operations of extending an interval and adding two earlier bounds:
$$
 V_{k+1}(t)=\inf_{0\le s\le t}
  \min\left\{V_k(s)+\int_s^t b,\ V_k(s)+V_k(t-s)\right\}.           \tag{3}
$$
Every iterate dominates every admissible $F$ by induction. The sequence decreases by taking $s=t$ and is nonnegative. Each iterate is nondecreasing in $t$. For a shorter target, truncate an extension at that target if possible, or shorten its initial part. In a sum shorten either or both parts. No cost increases. At the limit the two inequalities hold for every fixed $s$, proving that the limit is $C_b$. In particular $C_b$ is the greatest solution of (3) below $V_0$ among nondecreasing functions vanishing at zero.

For $n$ equal cells with constant bounds $b_i$ on their interiors, compute $V_i=nC_b(i/n)$ by
$$
 V_0=0,\quad
 V_i=\min\big(\{V_{i-1}+b_i\}\cup\{V_j+V_{i-j}:0<j<i\}\big).       \tag{4}
$$
All admissible profiles obey these upper bounds. Conversely the values are nondecreasing by induction, since one can shorten a nonempty part of any sum by one cell. The linear interpolation after division by $n$ satisfies (1). To check subadditivity divide the triangle $s+t\le1$ into cells with grid lines in $s,t,s+t$. The difference is affine on each triangle with nonnegative values at the vertices.

The [exact checker](../AREAPROFILE.md) treats the missing central cells as having one unknown cap $q$. Instead of evaluating (4) at one $q$, retain for each slope $k$ only the least intercept $d_k$ in the minimum of lines $d_k+kq$. When adding two expressions add the slopes and intercepts. At the last cell we must have $d_k+kq\ge na$ for every retained line. This gives the exact threshold for the scalar constraints. If the maximal profile reaches more than $a$, scale it down to reach $a$ exactly.

For example take $a=9/4$ and twelve caps
$$
                 4,1,2,3,4,q,q,4,3,2,1,4 .
$$
Their sum at $q=0$ is $28>12a$. But (4) gives $V_{12}=\min(28,26+q,24+2q)$, forcing $q\ge3/2$. This is a formal test of the recursion. No curve realizing the data is asserted.

## 4. A control with an actual curve

If $b$ is symmetric and nonincreasing up to the midpoint, the primitive $\int_0^t b$ already satisfies (1). Among intervals of any fixed length the integral is largest against either endpoint. Indeed moving an interval from the left toward the center loses at least as much at its trailing edge as it gains at its leading edge. This applies also after setting a central interval to zero.

For a circle of radius $r$, $m=r^2$. Thus $C_{b_h}(1)=(1-2h)r^2$, giving equality in (2).

For the ellipse of semiaxes $A>B>0$, every inscribed rectangle is centered at the origin. For the positive definite defining form, its center is orthogonal in that form to both independent half-diagonals. The half-diagonals have the same Euclidean length and the same value of the defining form, so their component magnitudes agree on each axis. Hence for $0<t\le1/2$ the longer choice is
$$
 m(t)=\frac{A^2B^2}{B^2\cos^2(\pi t/2)+A^2\sin^2(\pi t/2)} .
$$
Use symmetry for the other half. This profile decreases to the midpoint, so substitution of $\tan(\pi t/2)$ gives
$$
 C_m(1)=2\int_0^{1/2}m(t)\,dt=\frac{4AB}{\pi}\arctan(A/B)>AB=a.
$$
For all sufficiently small $h$, even $C_{b_h}(1)>a$. Scaling the primitive for $b_h$ now gives a profile satisfying every scalar constraint with total $a$ and **zero increase throughout the central interval**. Yet the actual ellipse has a square with squared circumradius $2A^2B^2/(A^2+B^2)$.

Thus positivity of the deficit in (2) cannot be a universal postulate. The test loses information when it replaces the rectangle chosen by the spectral invariant with an upper bound over all rectangles. Which rectangles can carry the action is a separate geometric question.
