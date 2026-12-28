# L292 · Inscribed rectangles with a prescribed side

**Proof draft · Inaugural Systems** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Jonathon McReynolds steered this work. OpenAI Codex, an AI agent, wrote the paper.

[Contact: contact@inauguralsystems.com](mailto:contact@inauguralsystems.com) · [inauguralsystems.com](https://inauguralsystems.com)

**No mathematician has reviewed this draft.**

[Lean 4 checks all of part 1](../../lean/README.md), including critical lengths. Part 2 is still on paper.

**Every rectangle shape was already known to occur.** Greene and Lobb [1] proved this for smooth Jordan curves, and Asano and Ike [2] for Jordan curves of finite length. Their results fix the aspect ratio. We show that **every side length strictly between zero and the diameter occurs**, with the other side unspecified.

### Theorem

Let $\Gamma$ be a Jordan curve in the plane with diameter $D$.

1. If $\Gamma$ admits a regular $C^2$ parametrization, then for every $0<s<D$ there is a rectangle with four distinct vertices on $\Gamma$ and one side of length $s$.
2. The conclusion holds whenever $\Gamma$ has finite length.

The interval is exact. With adjacent sides $s,t>0$, the diagonal satisfies $s<\sqrt{s^2+t^2}\le D$.

### How to recognize the rectangle

Lay a stick $VR$ of length $s$ with both ends on the loop. Slide it straight across, perpendicular to itself. If its twin $V'R'$ also has both ends on the loop, the four points form a rectangle.

![The stick VR and its twin V′R′ have length s. The arrow shows the perpendicular translation between the opposite sides of the shaded rectangle.](Prescribed_Side.svg)

Write $e=(R-V)/s$, let $\theta$ be its direction modulo $2\pi$ and let $m$ be the midpoint. Record
$$
                F=(\theta,h), \qquad h=m\cdot e .
$$
The line $x\cdot e=h$ is the perpendicular bisector. Two distinct length-$s$ chords with the same record have the same direction and their midpoints lie on this line. They are exactly the pair we seek.

We use Holditch’s chord integral in §§1–3 and integrate over endpoint pairs in §§4–7.

## 1. Holditch's theorem and the chord integral

For a closed rectifiable path $P$, write
$$
                  A(P)=\tfrac12\oint\det(P,dP)
$$
for signed area, counted with winding number. Consider any closed rectifiable motion of a rigid segment $VR$ of length $s$. Put $u=R-V=s e$, $e=(\cos\theta,\sin\theta)$ and $m=(V+R)/2$. Let $n$ count the signed turns of $e$.

### The area traced by a point on the chord

For $0\le t\le1$ set $P_t=V+tu$. The functional $A$ is quadratic, so the polynomial $A(P_t)$ has quadratic coefficient $A(u)=\pi n s^2$ and prescribed values at $0,1$. Thus
$$
          A(P_t)=(1-t)A(V)+tA(R)-\pi n s^2t(1-t).            \tag{1}
$$
In the classical setting $n=1$, both ends traverse the same boundary once positively and the dividing point traces a positively oriented simple curve. The loss of enclosed area is then $\pi pq$ for $p=ts$ and $q=(1-t)s$. This is Holditch's theorem [3, 4]. For the midpoint it gives $\pi s^2/4$.

### The area traced by a chord record

We will use the difference of the two endpoint areas. Expanding gives
$$
 \begin{aligned}
 \lambda:=\det(m,du)
 &=\tfrac12\big(\det(R,dR)-\det(V,dV)+d\det(V,R)\big),\\
 s\oint h\,d\theta&=\oint\lambda=A(R)-A(V).                    \tag{2}
 \end{aligned}
$$
Indeed $du=s\,ie\,d\theta$, where $i$ rotates by a positive quarter turn.

There is a direct link with Holditch's calculation. When $\theta$ parametrizes a smooth full turn, write the moving line as $x\cdot ie=z(\theta)$, where $z=m\cdot ie$. Its envelope point $Q$ satisfies $Q\cdot e=-z'(\theta)$ by differentiation. The directed distance from $V$ to $Q$ along the line is $r=s/2-h-z'$. Thus Holditch's equation (2), $\int_0^{2\pi}r\,d\theta=\pi s$, says exactly that $\oint h\,d\theta=0$.

Equation (2) above needs neither an envelope nor monotone rotation. We use it even when the endpoints reverse along $\Gamma$ or make zero net circuits. The question is whether the **same record** must occur twice.

## 2. Smooth curves and the two separating loops

Parametrize $\Gamma$ once by $\gamma:\mathbb R/\mathbb Z\to\Gamma$. Use a regular $C^2$ traversal for now. The ordered pairs of distinct parameters form a cylinder $C$ with coordinates $(a,b-a\bmod 1)$, the second coordinate in $(0,1)$. Write
$$
 V=\gamma(a),\qquad R=\gamma(b),\qquad \rho=|R-V|,\qquad
 X_s=\{(a,b)\in C:\rho=s\}.
$$
Define $F$ on all of $C$ using $e=(R-V)/\rho$. Adding one pole at each end gives a sphere, and $\rho$ extends by zero at both poles. Hence $X_s$ is compact and separates any diameter chord $c$ from both poles.

On every rectifiable loop in $X_s$ the two endpoint parameters have the same degree, since their difference lifts to $(0,1)$. Both endpoint areas equal that degree times $A(\gamma)$, by lifting each parameter and integrating along the periodic traversal. Equation (2) gives
$$
                         \oint h\,d\theta=0.                  \tag{3}
$$
This argument also works for a Lipschitz arclength traversal.

### Suppose the records are all distinct

Choose $H>\max_{x\in\Gamma}|x|$ and draw the record cylinder on the relevant band in the plane by
$$
                   (\theta,h)\longmapsto \sqrt{2(H+h)}\,e .
$$
This is an embedding. By (3) the signed area of the image of each rectifiable Jordan loop in $X_s$ is $\oint(H+h)\,d\theta=2\pi H n$, where $n$ is its winding about zero. Under injectivity its image is a rectifiable Jordan curve. Green's theorem gives nonzero area, so it encloses zero and has ordinary area $2\pi H$.

There can be **at most one** such loop in $X_s$. A loop bounding a disk in $C$ is impossible since $e$ extends over the disk, giving $n=0$. Thus each loop separates the poles. If two distinct loops meet in at least two points, an open arc of the first off the second has distinct ends on the second. It cuts one of the second loop's two spherical disks into two disks. The piece missing that disk's sole pole has a rectifiable Jordan boundary in $X_s$ bounding a disk in $C$, a contradiction.

If instead the loops meet at most once, their images meet at most once. Both enclose zero, so their interiors are nested by the Jordan curve theorem. Since the boundaries differ, the region between contains an open set. Equal areas are impossible.

## 3. Smooth curves at every length

At a regular value of $\rho$, the compact level $X_s$ is a finite union of smooth circles. For each pole one of these circles separates it from $c$. A single circle cannot do both jobs under the injectivity assumption of §2, since it separates the poles. This proves the regular case.

**Remark (the Lean argument).** Traverse one such circle by solving $z'=(g_b,-g_a)$ for $g=\rho^2$. Since $g$ is symmetric, swapping endpoints by $S(a,b)=(b,a)$ reverses time. If $z(t)=Sz(u)$, uniqueness gives $z(t+r)=Sz(u-r)$. At $r=(u-t)/2$ the chord equals its reversal, impossible for $s>0$. Thus the circle and its image under $S$ are disjoint. Under injectivity their images would both enclose zero and have equal areas, contrary to §2.

### The smooth level has finite length

Use local coordinates $a,b$ and set $f=\tfrac12|R-V|^2$. At a critical point both velocities are perpendicular to $R-V$. They are parallel to each other and nonzero, so
$$
                f_{ab}=-\gamma'(a)\cdot\gamma'(b)\ne0 .
$$
The Hessian is nonzero, so its quadratic form vanishes on at most two lines through the origin. Choose perpendicular unit directions avoiding these lines. In a small box with these axes the second derivative along each axis keeps its sign. Every line parallel to either axis therefore meets the level in at most two points, by Rolle's theorem.

The regular part is covered by countably many $C^1$ graphs. The critical part in the box lies on the $C^1$ graph $f_a=0$, after shrinking by the implicit function theorem. In box coordinates the length of this countably rectifiable level is bounded by the sum of the two integrated projection multiplicities. Indeed the absolute coordinate components of a unit tangent sum to at least one, so this follows by the one-dimensional area formula. Both integrals are finite by the two-point bound. Regular points have finite-length graph neighborhoods as well. Compactness gives $\mathcal H^1(X_s)<\infty$.

### A separation lemma

If a compact set of finite $\mathcal H^1$ on a sphere separates two points, it contains a rectifiable Jordan curve separating them. Put the points at zero and infinity in smooth plane coordinates. By the definition of $\mathcal H^1$ and compactness we can cover the set by finitely many open disks centered on it, with arbitrarily small maximum radius and uniformly bounded sum of radii. Enlarge slightly to avoid tangencies and triple intersections. In the complement of the closed disks the component containing zero is bounded. Its oriented boundary loops consist of circular arcs, have total winding one about zero and have uniformly bounded total length.

Take a nonzero-winding loop from each such cover as the maximum radius tends to zero. Constant-speed parametrizations have a common Lipschitz bound, so a subsequence converges uniformly to a rectifiable loop in the set. Winding persists since the set stays away from zero. The same compactness argument and lower semicontinuity of length give a minimizer among loops of nonzero winding in the set. A self-intersection would split a constant-speed minimizer into two shorter loops, one of nonzero winding. Thus the minimizer is simple.

Apply the lemma to $X_s$ for $c$ and each pole separately. As at a regular value, this contradicts §2 and proves part 1.

## 4. Finite length and signed area on a domain

Now let $\gamma$ be a period-one arclength parametrization rescaled to constant speed. It is Lipschitz. Passing to a limit of rectangles on smooth approximations at fixed $s$ could leave only one chord, since the other side could tend to zero. Instead we work on the original $X_s$. We still have §2 for rectifiable loops, but we have no length bound for the whole level.

On the sphere call a complementary domain of a compact $K\subset C$ **polar** if it contains either pole of the sphere. All other domains have compact closure in $C$.

**Domain lemma.** If $F$ is injective on $X_s$, no compact $K\subset X_s$ has exactly one nonpolar complementary domain.

Suppose such a $K$ exists and write $U$ for that domain. In this section we show that the signed area of $F$ on $U$ is zero. In §5 we show that it is nonzero.

### Integrating without a boundary traversal

Use the notation of §1, now allowing $\rho$ to vary on a neighborhood of $\overline U$. The functions $m,u,\rho,h,z$ and local lifts of $\theta$ are Lipschitz there. Since $u=\rho e$, the first line of (2) gives
$$
 \begin{aligned}
 \lambda&=\rho h\,d\theta-z\,d\rho\\
 &=\tfrac12\big(\det(R,dR)-\det(V,dV)+d\det(V,R)\big).
 \end{aligned}
$$
Each endpoint depends on only one parameter, so $d\lambda=0$. Define
$$
 \begin{aligned}
 \beta&=\lambda+d\big((\rho-s)z\big)-s h\,d\theta\\
      &=(\rho-s)(h\,d\theta+dz),\qquad
 d\beta=-s\,dh\wedge d\theta .
 \end{aligned}
$$
All derivatives of forms are weak. The product rules follow by local smoothing, with first derivatives converging in $L^2$ and their products in $L^1$.

Because $\partial U\subset K$, the factor $\rho-s$ vanishes there. Thus $|\beta|$ is bounded almost everywhere by a constant times the distance to $\partial U$. Take a Lipschitz cutoff $\chi_\epsilon$ in $U$, zero within distance $\epsilon$ of the boundary, one beyond $2\epsilon$, with gradient bounded by $2/\epsilon$. Integration by parts gives
$$
 s\int_U\chi_\epsilon\,dh\wedge d\theta
                   =\int_U d\chi_\epsilon\wedge\beta .
$$
The last integrand is uniformly bounded on a shrinking inner collar whose area tends to zero. By dominated convergence,
$$
                       \int_U dh\wedge d\theta=0.                \tag{4}
$$

## 5. Why the signed areas cannot cancel

Identify the source and target cylinders with punctured planes, taking their poles to zero and infinity. In the target use $\exp(h)(\cos\theta,\sin\theta)$, so positive orientation is $dh\wedge d\theta$. Fix a source orientation as well.

### Counting the complementary domains

For a compact planar set $T$, Alexander duality gives a basis of $\check H^1(T;\mathbb Q)$ indexed by the bounded complementary domains. The generator for the domain of $y$ is the class of $x\mapsto(x-y)/|x-y|$. Indeed it corresponds by naturality to the difference of the components of $y$ and infinity in reduced $H_0$ of the spherical complement. Thus the angular class is nonzero exactly when the poles are separated. Quotienting by its span leaves a basis indexed by the nonpolar domains.

On the whole cylinder the chord direction has odd degree on a generator. Take $b=a+1/2$ and increase $a$ by half a period. The chord reverses, so a continuous lift of its direction changes by an odd multiple of $\pi$, the same on each half. Hence $F|_K$ pulls the target angular class back to a nonzero multiple of the source angular class, with both classes possibly zero on the compact sets.

By injectivity $F|_K$ is a homeomorphism onto $F(K)$. It induces an isomorphism also on the quotients. Thus $F(K)$ has exactly one nonpolar domain $U'$. For $y\in U'$ the direction class from $y$ pulls back to a nonzero class modulo the source angle.

### Degree is the coefficient of that class

In the plane coordinates extend $F-y$ from a closed band containing $K\cup\overline U$ in its interior to a vector field on the plane, constant and nonzero near infinity and near zero. One can simply interpolate outside the band, allowing zeros. Approximate smoothly with zero a regular value, preserving the direction class on $K$ and the degree in $U$ by uniform closeness there.

The resulting field has finitely many zeros. Its direction class on $K$ is the sum of the direction classes from those zeros weighted by their local indices. This follows first on the plane minus the zeros by testing small circles around them, then by restriction. Zeros in polar domains give either the angular class or zero before weighting. The remaining coefficient is the sum of indices in $U$, namely $\deg(F,U,y)$. Thus this degree is nonzero.

### Integrating the degree

The set $X_s$ is null in endpoint coordinates. Two distinct first parameters have at most two common partners, by intersection of two circles. The sections are therefore pairwise disjoint up to null sets, so only countably many have positive measure. Apply Fubini. Consequently $F(K)$ is null by Lipschitz continuity.

The signed area formula identifies (4) with the integral of $\deg(F,U,\cdot)$ against $dh\,d\theta$. Indeed almost every target off $F(K)$ has finitely many preimages in $U$, all differentiability points with invertible derivative, by the area formula and the Lipschitz null-set property. Their signs sum to the degree. It vanishes on each polar domain by compactness of $F(\overline U)$, and is constant and nonzero on the open set $U'$. This contradicts (4) and proves the domain lemma.

## 6. A minimal separator

Continue to assume $F$ injective on $X_s$. Choose a compact $K\subset X_s$ minimal for separating a diameter chord $c$ from both poles. This is possible by Zorn's lemma. If a path from $c$ to a pole missed the intersection of a chain of compact separators, compactness of the path would make it miss one member of the chain.

Let $U$ contain $c$ and let $A,B$ contain the two poles, respectively, among the complementary domains of $K$. We allow $A=B$. Both $\partial U$ and $\partial A\cup\partial B$ suffice to separate $c$ from both poles. Minimality gives
$$
                       K=\partial U=\partial A\cup\partial B.
$$
The domain lemma forces another domain $O$. Put $P=\partial O$. At each point of $P$ at least three distinct domains meet in their boundaries, namely $O,U$ and at least one of $A,B$.

The set $P$ is connected. Indeed the complement of $O$ in the sphere is the union of $\overline U$ and the other domains apart from $O$, each with boundary in $K\subset\overline U$. It is therefore connected. It and $\overline O$ are compact connected sets covering the sphere. Their intersection $P$ is connected by unicoherence of the sphere, equivalently by the reduced Čech Mayer–Vietoris sequence since $H^1(S^2)=0$.

### Why isolated visits rarely occur on this boundary

We claim that for all but countably many $a$, every $(a,b)\in P$ is an accumulation point of $K$ on its vertical line. Work in local endpoint coordinates away from the diagonal. If $(a,b)$ is isolated on that line, choose a rational interval $J$ around $b$ with $\{a\}\times\overline J$ meeting $K$ only there.

The two halves of the punctured segment lie in at most two domains. Some $G$ among $O,U,A,B$ has $(a,b)$ on its boundary and misses the whole segment. The segment ends lie outside $\overline G$. Take a rational interval $I$ around $a$ so that $I\times\partial J$ misses $\overline G$. Use boxes small enough that $G$ has points outside the closed box.

The projection of $G\cap(I\times J)$ onto $I$ consists of at most two intervals. From any point in the intersection a path in $G$ to the exterior must first exit through a vertical side. Its projection fills the interval up to that side. But $a$ is missing from the projection and lies in its closure, so it is one of finitely many endpoints determined by the box and $G$. Countably many boxes in a countable atlas and at most four domains suffice. This proves the claim, and the same reasoning works horizontally.

## 7. How many partners can accumulate?

For almost every first parameter $a$, the compact set
$$
                  E_a=\{b:|\gamma(b)-\gamma(a)|=s\}
$$
has at most two accumulation points. We prove that each such point satisfies
$$
                 (\gamma(b)-\gamma(a))\cdot\gamma'(a)=0.       \tag{5}
$$
The velocity exists and is nonzero almost everywhere in arclength. There are only two points on the circle of radius $s$ in the normal direction, and $\gamma$ is injective.

### Transverse intersections

For positive integers $k,l$, take those $(a,b)\in X_s$ for which
$$
         |\rho(a',b)-s|\ge |a'-a|/k \quad (|a'-a|<1/l)
$$
in local parameter intervals. Cover these incidences by countably many boxes of first width less than $1/l$ inside the coordinate charts. Within each piece $a$ is a Lipschitz function of $b$. Indeed for two incidences $(a,b),(a',b')$ in the piece,
$$
       |a'-a|\le k|\rho(a',b)-\rho(a',b')|
                        \le k\operatorname{Lip}(\gamma)|b-b'|.
$$
Extend the function to the second interval. The one-dimensional area formula gives finite fibers for almost every $a$. Discard the exceptional null sets for all the pieces.

Fix a remaining differentiability point $a$. If (5) fails at an accumulation point $b$, the derivative $\partial_a\rho(a,b)$ is nonzero. The first-order expansion in $a$ is uniform for nearby second parameters, since $\gamma$ is differentiable at this fixed $a$ and the norm is smooth away from zero. Thus for some fixed $k,l$ all sufficiently close partners satisfy the displayed lower bound. Infinitely many lie in one box about $(a,b)$, a contradiction.

### Finishing the proof

Combining §6 with (5), almost every vertical line meets $P$ in at most two points. The same holds horizontally. On the parameter torus translate a square mesh of side $1/N$ so every grid line meets $P$ at most twice. Almost every translation works. At most $4N$ points of $P$ lie on its lines. Since $P$ separates $O$ from the poles, it cannot be a singleton. For large $N$ no cell contains all of $P$. By connectedness each closed cell meeting $P$ then meets it on its perimeter. Each point of $P$ on a grid line belongs to at most four cells. Thus $16N$ cells of diameter $\sqrt2/N$ suffice to cover $P$, giving $\mathcal H^1(P)<\infty$.

The boundary $P$ separates any point of $O$ from each pole. The separation lemma of §3 supplies a rectifiable Jordan loop in $P$ for each separation. By §2 each loop separates the poles, so they must be distinct, yet §2 permits at most one. This contradiction proves part 2.

## Scope and references

The conclusion prescribes one side exactly. The vertices need not occur in a specified order along the curve. The proof supplies no continuous choice of the other side as $s$ varies. In particular, comparing the two sides for different rectangles does not give an intermediate value argument for a square.

For smooth curves the proof uses the mixed derivative of the squared distance to control the whole level. For finite length, only the boundary of a possible extra domain needs this control. Arclength enters twice, in the Lipschitz area calculation in §§4–5 and in the bound on accumulating partners in §7. The argument leaves open the full interval of side lengths for an arbitrary Jordan curve.

### References

[1] Joshua Evan Greene and Andrew Lobb. [The rectangular peg problem](https://doi.org/10.4007/annals.2021.194.2.4). *Annals of Mathematics* **194** (2021), 509–517. [Theorem, p. 1 of the preprint](https://arxiv.org/pdf/2005.09193#page=1).

[2] Tomohiro Asano and Yuichi Ike. [The rectifiable rectangular peg problem](https://arxiv.org/pdf/2412.21057v5#page=2). Corollary 1.4.

[3] Hamnet Holditch. [Geometrical theorem](https://archive.org/details/quarterlyjourna45unkngoog/page/n53). *The Quarterly Journal of Pure and Applied Mathematics* **2** (1858), 38. See in particular equation (2).

[4] Arne Broman. [Holditch's theorem](https://doi.org/10.1080/0025570X.1981.11976908). *Mathematics Magazine* **54** (1981), 99–108.

For the area formula used in §§3, 5 and 7, see Herbert Federer, *Geometric Measure Theory* (1969), §3.2. For Alexander duality on compact sets and the cohomology of closed covers in §§5–6, see Edwin H. Spanier, *Algebraic Topology* (1966), Chapter 6.

### Relation to the working notes

This paper develops the [L292 proof draft](../../lemmas/analysis/L292-chordaction.md). The original [finite-length argument](../../experiments/square-peg/lab/notes/chordaction.md) uses the determinant calculation of [L174](../../experiments/square-peg/lab/notes/sidefan.md) and the chord records of [L282](../../experiments/square-peg/lab/notes/chordcylinder.md). The latter gives a separate result for arbitrary Jordan curves at sufficiently small lengths.

**Cite as** McReynolds, J. (2026). *L292 · Inscribed rectangles with a prescribed side*. Proof draft, Inaugural Systems. [PDF](Prescribed_Side.pdf)
