# A39 · All limiting primitives on a regular Jordan curve

Status: Proof draft

[Asano–Ike, Remark 6.4 and §7](https://arxiv.org/abs/2609.11598v3) discuss uniqueness for a null trace and give a positive-area example with different primitives. We classify the possible primitives of a regular Jordan curve by measures supported on its trace. The extremal choices arise from the interior and exterior conformal maps. As a consequence the area-zero assumption can also be removed from the conformal tests of [A35](geodesics.md) and [A37](conjugate.md).

## 1. Statement

Let $\gamma$ be a positively oriented Jordan curve of period one, with trace $\Gamma$ bounding $\Omega$. Define the measure $\mu$ on the parameter circle by
$$
 \mu(E)=|\gamma(E)|
$$
for Borel sets, where the right side is planar area. This is a finite nonatomic Borel measure because $\gamma$ is a homeomorphism of the circle onto its trace. We use half-open intervals when a parameter lift is needed.

A normalized primitive is a locally uniform limit on the real line of the functions $\int_0^t y_n\,dx_n$ of $C^1$ embeddings $\gamma_n$ converging uniformly to $\gamma$. It has value zero at zero and periodic increments. Assume the curve admits at least one such primitive, meaning it is Liouville regular.

**Theorem.** There are two normalized primitives $f_+$ and $f_-$ obtained by approximation from the bounded and unbounded side respectively. Every normalized primitive, and no other function, has the form
$$
 f(t)=f_+(t)-\nu([0,t)),\qquad 0\le t\le1,\qquad 0\le\nu\le\mu , \tag{1}
$$
extended by periodic increments. The order on measures means domination on every Borel set. The choice $\nu=\mu$ gives $f_-$. In particular,
$$
 f_+(1)=-|\Omega|,\qquad f_-(1)=-|\overline\Omega|.
$$
The primitive is unique exactly for a null trace. On a positive-area trace every intermediate total increment is possible, and (1) specifies where the differences may occur along the curve.

## 2. Two conformal approximations

For a regular Jordan curve of **any** trace area, every shrinking simple piecewise smooth crosscut with straight access segments has integral tending uniformly to zero, on either side. Indeed join it to the short parameter arc of $\Gamma$ and use the closing argument in [A38 §1](gates.md). For one fixed crosscut the total integrals of embedded approximations to the joined loop tend to the primitive increment minus the crosscut integral. The absolute value is bounded by the squared diameter of the loop, by Green's theorem on the approximations. This works also for exterior crosscuts. Only disjointness of the open crosscut from the curve enters the trimming argument. The two end parameters approach one another uniformly on the shorter interval.

The geodesic proof of [A35 §2](geodesics.md) therefore applies without assuming a null trace. In particular the signed integrals on interior conformal radii are uniformly Cauchy, and the primitives of the image circles converge by A35 (2). Retiming to the original traversal and normalizing at the given base point produces $f_+$. More explicitly, use the increasing lift of the boundary correspondence, approximating it uniformly by smooth increasing diffeomorphisms of the same period as in Asano–Ike Lemma 2.3. This retimes each approximating curve and its primitive together. The latter changes by the corresponding composition and subtraction of the initial value. The enclosed domains exhaust $\Omega$, proving the stated total increment.

For the other side use a conformal map of $\{|z|>1\}$ onto the open exterior, fixing infinity on the sphere. It extends to a homeomorphism of the closures. Increasing angles give the positive traversal of $\Gamma$, as can be seen from large circles about the simple pole at infinity. The image circles of radii $r\downarrow1$ enclose bounded sets decreasing to $\overline\Omega$ in the sense that their closed interiors have this intersection.

For clarity we check that the radial argument still works on this side. Fix $p\in\Omega$ and invert the image by $w\mapsto1/(w-p)$ and the source by $z\mapsto1/z$. The composite extends to a conformal map of the disk onto a bounded Jordan domain. The inverted images of radial subsegments are hyperbolic geodesics. In a fixed sufficiently small collar of $\Gamma$ the image inversion and its inverse have bounded length distortion, since the collar stays bounded and separated from $p$, and its image stays away from zero. The two short straight competitors used for trimming at nearest boundary points in A35 lie in this collar for all sufficiently short radial tails, as does the geodesic in original coordinates. Apply Gehring–Hayman in the inverted domain, then transfer the length bounds back. Thus the two discarded pieces have lengths at most a constant times the original endpoint distances. The retained crosscut has vanishing integral by the preceding closing argument, or is a small simple loop as in A35. This gives the uniform Cauchy estimate on exterior radial integrals. For the exterior circles use Green's theorem on **annular** sectors between two nearby radii. The area term tends uniformly to zero by continuity of finite area on the decreasing bounded interiors. We obtain $f_-$ by the same retiming, with total increment $-|\overline\Omega|$.

In particular all equivalences in A35 and A37 hold on arbitrary Jordan curves. Their necessity used the null trace only to justify the shrinking-crosscut estimate. We do not claim the exact increment formula of A30 for every limiting primitive on a positive-area trace.

## 3. Bounds on every increment

Take distinct boundary parameters $u,v$ in positive order less than a period apart. First assume straight access from inside at both points. Choose an interior polygonal crosscut $\beta$ between them, oriented from $\gamma(u)$ to $\gamma(v)$. Let $C$ be the corresponding arc, and let $U$ be the bounded domain of the Jordan loop $C-\beta$. The orientation is positive by the two-loop argument of A38 §2. For every normalized primitive $f$,
$$
 I(\beta)-|U|-\mu([u,v))\ \le\ f(v)-f(u)\ \le\ I(\beta)-|U| . \tag{2}
$$
Indeed close the approximations on this arc with the reversed crosscut, trimming and joining as in §2. They converge uniformly after retiming to the simple loop. At every point off the limiting loop the winding stabilizes by straight-line homotopy. At a fixed point of $U$ it eventually equals one, so the approximations are eventually positively oriented. The indicator integrals of their interiors have lower limit at least $|U|$ and upper limit at most $|\overline U|$ by Fatou on a fixed containing box and its complementary indicators. The difference between these bounds is exactly $\mu([u,v))$, since the polygonal crosscut has area zero. Green's theorem and convergence of total integrals yield (2).

Apply (2) also to the complementary arc with the opposite crosscut. The two domains partition $\Omega$ off the crosscut, so the upper bounds sum to $-|\Omega|$ and the lower bounds to $-|\overline\Omega|$. By §2 the sums are attained by $f_+$ and $f_-$ respectively. Both increments of $f_+$ must therefore attain their upper bounds and both increments of $f_-$ their lower bounds. In consequence
$$
 0\le (f_+-f)(v)-(f_+-f)(u)\le\mu([u,v)),
 \qquad
 (f_+-f_-)(v)-(f_+-f_-)(u)=\mu([u,v)). \tag{3}
$$
Straight-access points are dense by nearest-point projection from interior points. Continuity and the absence of atoms extend (3) to every ordered interval of length at most a period. The nondecreasing continuous function $f_+-f$ defines a nonatomic Stieltjes measure $\nu$ dominated by $\mu$, since the interval inequality implies domination on open sets and then on Borel sets by outer regularity. This proves necessity in (1).

## 4. Realizing any dominated measure

Fix $0\le\nu\le\mu$. Use a finite partition of a period into short intervals $[a,b]$. On each interval choose $c\in[a,b]$ so that
$$
 \mu([a,c))=\nu([a,b)).
$$
Such a cut exists because the left side varies continuously from zero to $\mu([a,b))$. Use the increments of $f_-$ from $a$ to $c$ and of $f_+$ from $c$ to $b$, with constants chosen to join the values continuously, starting at zero. Empty portions can be omitted. These are genuine primitives on the corresponding subarcs by restriction. The resulting function $g$ is a normalized primitive on the whole curve. Indeed the finite concatenation and closing construction of Asano–Ike Propositions 2.6–2.7 trims approximating arcs in disjoint small disks at the joins and connects them by short segments. For a fixed partition the discarded primitive increments and the new segment integrals all tend to zero, so the primitive limit is just the joined function. Use partitions fine enough that no piece is an entire period.

By (3), $g$ agrees at every mesh node with the proposed $f$ in (1). On a mesh interval of area mass $M=\mu([a,b))$ and target mass $n=\nu([a,b))$, the difference $f-g$ starts at zero and increases by the mass of $\mu-\nu$ up to $c$. It then decreases by the mass of $\nu$ back to zero. Hence
$$
 \max_{[a,b]}(f-g)=\nu([c,b))\le\min(n,M-n)\le M/2.
$$
For fixed $M,n$ the first bound is sharp. Take $\nu$ to be the restriction of $\mu$ to a terminal interval of mass $n$. The global error is at most half the largest mesh interval mass. The bound tends to zero with the mesh by uniform continuity of the cumulative mass. All $g$ have the same period increment as $f$, so there is convergence on compact intervals as well. Taking a diagonal sequence of the smooth approximations defining these $g$ realizes $f$ as a normalized primitive. This proves the theorem.

## Scope

The classification presupposes regularity. In particular a positive-area trace already gives every rectangle shape by translation, independently of its primitives. The theorem gives no square construction for a nonregular null trace.

[Finite measures and the switching construction](../PRIMITIVES.md)
