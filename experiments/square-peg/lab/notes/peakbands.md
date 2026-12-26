# When a distance extremum forces a positive measure of diameters

Status: Proof draft

## 1. Which extrema work

Use two disjoint compact Jordan subarcs $A,B$ of a null-trace Jordan curve. Write $J=|X-Z|^2/4$ on their product, and use rotations
$$
 R_\alpha(X,Z)=(m+e^{-i\alpha}v,m-e^{-i\alpha}v),
 \qquad m=(X+Z)/2,\quad v=(X-Z)/2 .
$$
Suppose $E=eJ$ with $e\in\{1,-1\}$ has maximum $M$ strictly above its maximum on the boundary of $A\times B$. Let $K$ be the maximizing set. For an **interior minimum of distance** ($e=-1$) impose no additional condition. For a **maximum** assume one of the following.

* Arbitrarily small $t>0$ satisfy $R_t K\cap K=\varnothing$.
* The directions of $X-Z$ lie in an open cone of width less than $\pi$ on the product, and the interior of $A$ has no nonempty open subarc on the boundary of its convex hull.

**Claim.** For every $\eta>0$ a set of **positive measure** of values $s\in(M-\eta,M)$ have a pair $P$ in the relative interior of the product with $E(P)=s$ and $R_{e\beta}P$ also in that interior for some $0<\beta<\min(\eta,\pi/2)$. Both pairs can be required to lie in any prescribed relative neighborhood of $K$. The conclusion passes to ordinary diameters $2\sqrt{es}$, by staying in a compact band of positive lengths.

[L258](peakreturn.md) gives density one of small **angles** for either type of extremum with no extra assumption. For the present claim the maximum needs attention. Two short antipodal subarcs of a circle can have many rectangles, all of the same diameter. This example illustrates the issue with matches at full rotation. With equal opposite ranges of directions the maximum on these arcs also reaches the product boundary.

## 2. Preparing a rotation with no return at full time

Use the physical product chart of L258 §4, rescaling first to area $\pi$ and adjusting the tolerance on $s$ accordingly. Choose a smooth compactly supported cutoff $\chi_0\in[0,1]$ inside its image, equal to one near $K$, whose support meets the product of the entire curve with itself only in the relative interior of $A\times B$. All rotations $R_{e u}$ of $K$ for $0\le u\le t$ stay in the open plateau for $t$ sufficiently small. Take $0<t<\min(\eta,\pi/2)$ sufficiently small throughout.

At a minimum $R_{-t}K\cap K$ is empty. Otherwise switching one endpoint between the two minimizing pairs gives distance $2\sqrt{-M}\cos(t/2)$, strictly smaller than the minimum. In this case and the first maximum case choose $t$ with $R_{et}K\cap K=\varnothing$ and put $\chi=\chi_0$.

For the second maximum case, measure the direction $\theta$ in the cone increasing clockwise. Each maximizing direction determines **one** maximizing pair. Indeed two pairs of the same direction have identical half-difference $v$, and for a nonzero difference $h$ of their midpoints at least one of $|2v\pm h|$ exceeds $2|v|$, by summing squares. The pair depends continuously on the direction by compactness.

Let $F$ be the compact set of maximizing directions, $b=\max F$, and $[a,b]$ the connected component of $b$, possibly a point. The first endpoint is constant on this entire component. Each such endpoint lies on the boundary of $\operatorname{conv}(A)$ since $A$ is contained in the closed disk about the opposite point through it. A nonconstant continuous image in the Jordan arc would contain a nonempty open subarc there. This is excluded by hypothesis. In particular no two different pairs over this component have the same midpoint.

Fix $t$ as above, small enough that a direction coordinate is still available past $b+t$. For some $\delta>0$, no maximizing pair with direction in $[a-\delta,b]$ rotates by $t$ to another maximizing pair. Otherwise take a limit. Both directions would be in $[a,b]$ and the midpoint unchanged. Choose a small closed interval with nonempty interior disjoint from $F$ in $(a-\delta,a)$, possible by the definition of the component. Multiply $\chi_0$ by a smooth angular cutoff rising from zero to one inside this gap and falling back to zero strictly beyond $b+t$. Define it with support inside the extended direction chart, cutting off near $v=0$ as well, away from the sweep of $K$. This defines $\chi$. Only the maximizing directions above the gap can meet its support. Their whole forward sweep up to time $t$ is in the open plateau of $\chi$. The size of the gap puts no upper bound on $t$ since this sweep goes away from it.

In all cases $K'=K\cap\operatorname{supp}\chi$ is nonempty, its sweep stays in the open plateau, and $R_{et} K'$ misses $\Gamma^2$. For the last assertion any such endpoint would be in the interior of the product by the original cutoff, hence in $K$ by conservation of $E$.

## 3. Moving the cutoff

Let $f_w$ be the convolution of the positive part with a smooth probability density supported on $[-w,w]$. Thus $0\le f_w'\le1$, with $f_w=f_w'=0$ below $-w$ and $f_w'=1$ above $w$. Use the physical Hamiltonian
$$
                  H_{s,w}=\chi f_w(E-s)
$$
and its smooth pullbacks $H_{n,s,w}$ to $T^*\mathbb R^2$ by the approximating product charts of L258 §4. Write $\Gamma_n$ for the smooth approximating curves. All supports of the pullbacks are in one compact chart region for late $n$. The time of the motion is $t$.

Take $s_0<M$ sufficiently close to $M$, $w$ sufficiently small and $n$ sufficiently large. Uniformly in $s_0\le s\le M$, every trajectory from the zero section starting in the physical support of $\chi$ with $E\ge s-w$ is in the open plateau for its entire duration. Its motion is exactly rotation by the signed angle
$$
                         et f_w'(E-s).
$$
In particular if it returns to the zero section it cannot have $f_w'=1$. To see both statements, as $s_0\uparrow M$, $w\downarrow0$, $n\to\infty$, all possible starts in question limit into $K'$. Their entire rotations up to time $t$ stay in the plateau by compactness, so uniqueness of the flow gives the stated formula there. The limits of endpoints of full rotations miss $\Gamma^2$ by §2. All other starts are stationary with zero parameter derivative. Also take $s_0>M-\eta$ sufficiently close that on $\Gamma^2$ all the indicated starts and returning endpoints are in the prescribed neighborhood. This follows from the maximum property on the support.

Apply the free-end minimax of L258 §§2–3 to this family. At each fixed $n,w$ use a common sufficiently fine subdivision and a common negative disk for all $s$, including the time and bump comparisons below. Denote the value at time $t$ by $S_{n,w}(s)$.

1. **Uniform negativity at $s_0$.** In a fixed neighborhood of a preimage on the zero section of one point in $K'$, $H_{n,s_0,w}$ has a uniform positive lower bound for late $n$ and small $w$. It dominates a fixed bump $b(q)\eta_0(p)$ as in L258, with height $c>0$. After choosing the support we can take the height so small that the vertical momentum excursion $t\|db\|_\infty$ stays within the plateau of $\eta_0$. Hence $S_{n,w}(s_0)\le -ct$ by comparison. This order of choices permits a fixed $t$ even for $s_0$ very close to $M$.
2. **Vanishing at the extreme.** At $s=M$ the maximum of $H_{n,M,w}$ on the zero section tends to zero as $n\to\infty$ and $w\downarrow0$, by uniform convergence and the support choice. The time derivative estimate of L258 gives $S_{n,w}(M)\ge-o(1)$. The nonnegative Hamiltonian gives $S_{n,w}\le0$ by comparison to zero. For this time estimate apply L258 on the open set of negative values. At a differentiable interior zero the derivative vanishes since the value is a maximum.
3. **Speed in $s$.** Let $B_{n,w}(s)$ be the largest $t f_w'(E-s)$ at returning starts covered by the rotation formula, adjoining zero. Then
$$
               0\le S_{n,w}'(s)\le B_{n,w}(s)\le t
                              \quad\text{a.e.}                 \tag{1}
$$
Indeed the minimax sum is nondecreasing in $s$ by the negative sign of $\partial_s H$. The Lipschitz bound follows by the step formula of L258. At a critical point the partial derivative is the integral of $-\partial_s H$ along the trajectory, equal to the angle magnitude for the indicated returns and zero otherwise. The upper derivative bound follows by the gradient argument of L258 §3 with parameter reversed. More explicitly on a small band about a negative selected value the parameter derivative near zero gradient is bounded above by any fixed number strictly above $B_{n,w}(s)$ for nearby parameters. Flow forward along a sufficiently large negative multiple of the gradient on a smaller band to impose that bound everywhere in the band and transport a near-minimizer forward. If the selected value is zero, monotonicity and the upper bound zero give zero right derivative. These arguments apply for each fixed smooth family, without any common derivative estimates on the approximating charts.

## 4. Passing to diameters

The bounds $B_{n,w}$ are measurable by compact projection, using the closed start conditions in §3. At any fixed $s\in[s_0,M]$ a positive limit of such angles gives a genuine rectangle on the original arcs with that **exact** $E=s$. Indeed full rotations are excluded, so a positive angle requires $|E-s|\le w$. Now pass to limits of the endpoints. The limit angle cannot equal $t$ by the same exclusion, taking $s_0$ as in §3. Let $B(s)$ be the largest angle up to $t$ on the original product with energy $s$ and both pairs in the product, adjoining zero. We can restrict to a fixed compact neighborhood of $K$ inside the prescribed neighborhood and the relative interior, by making the choices in §3 for its interior. This too is measurable by compactness.

Integrate (1) and use the reverse Fatou inequality on any sequence $n\to\infty$, $w\downarrow0$. This gives
$$
            0<ct\le\limsup \int_{s_0}^M B_{n,w}(s)\,ds
                           \le\int_{s_0}^M B(s)\,ds .
$$
This proves the claim. It gives no uniform lower bound on the proportion of the diameter interval covered.

## 5. A local consequence at an uncontrolled point

Use the open set $G$ of [L260 §3](densepair.md) on a null Jordan curve. Suppose in an open band of diameters the diameters admitting an angle between zero and $\tau>0$ form a null set, with both angle inequalities strict. Fix $x\notin G$ and a sufficiently small opposite open arc $Z$ with distances to $x$ inside this band and directions in a narrow cone.

Distance to $x$ along $Z$ has **no trough** strictly below both ends of a compact subinterval $Z_0$. Indeed if there were one, it would persist for centers $y$ in a small arc about $x$. The lower envelope $g(y)=\min_{z\in Z_0}|y-z|$ has no such trough there. Otherwise we have a product minimum strictly below the product boundary, contrary to §1 with $\eta<\tau$. Thus on a compact neighborhood of $x$ the envelope is monotone on both sides of a maximum. In the bi-Lipschitz coordinates $(g,y_2)$ of L260 §4 these pieces are controlled, including at their join. To check the join split a small subarc there, adding the two chord-closed windings and a triangle of area at most half the squared diameter. This would put $x$ in $G$.

Consequently distance to $x$ is itself monotone on either side of a maximum on each compact subinterval of $Z$. The same coordinates with $z\mapsto |z-x|$ show that $Z\subset G$. **No two points outside $G$ can be at a distance in this band.** If $x$ is in an open arc disjoint from $G$, the upper envelope argument also applies by the second maximum case, since a convex boundary subarc is rectifiable and controlled. Then distance to $x$ is monotone along $Z$, as in L260 §4.

In particular if almost every diameter in some sufficiently small open interval on a square-free curve has at most one rectangle, the initial argument of L260 §2 still gives a smaller open band with the null thin-angle property above. Use L257 to get constant gap, then choose a unique positive-angle differentiability point with $-L'>0$. The one-sided cluster argument and integration give angles bounded below at almost every scale on a neighborhood. At almost every diameter there the rectangle is unique and both selections of L259 have the genuine angle. There must be **exactly two** vertices outside $G$, and they must be adjacent. Indeed opposite ones are impossible by the preceding paragraph. With zero or one, L260 §§6–7 at this single diameter already contradict the gap. This conclusion does not supply a continuous choice of vertices across the exceptional diameters.
