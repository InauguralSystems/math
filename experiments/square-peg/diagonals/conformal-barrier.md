# Two conformal ways to keep a square away from collapse

These are proposed deductions for the square peg problem. The proofs use classical degree theory, conformal mapping and elementary plane geometry. They have not been independently peer reviewed. No priority claim is intended.

## 1. The selection

Let Γ be a Jordan curve, the image of a continuous injective map of the time circle into the plane. Its bounded complementary domain is Ω. Clock readings are fractions of a lap, modulo one. Write γ for a specified counterclockwise clock and let

\[
 d(s,t)=\min_{k\in\mathbb Z}|s-t-k|.
\]

A square is a geometric square of positive size with all four vertices on Γ. Its sides need not lie in the interior. Count each square modulo the four cyclic choices of first vertex in counterclockwise geometric order. A square is called ordered here if that order agrees with the counterclockwise traversal. The time order of four distinct points is stable under small perturbations.

For a square with times \(t_0,t_1,t_2,t_3\) in geometric order define

\[
 h=\min\{d(t_0,t_2),d(t_1,t_3)\}.
\]

For \(0<\delta<1/2\), select all ordered squares with \(h>\delta\). Whenever no ordered square has \(h=\delta\), this is an isolated compact group. Indeed a diagonal then has length at least

\[
 b_\delta=\min_{d(s,t)\ge\delta}|\gamma(s)-\gamma(t)|>0,
\]

so every selected side is at least \(b_\delta/\sqrt2\). This bound is specific to the curve and clock.

For clarity, the four-time square equations, with the plane identified with the complex numbers, are

\[
 (A-B+C-D,\ B-D-i(A-C))=(0,0).
\]

They transform by \((u,v)\mapsto(-u,-iv)\) under cyclic relabeling. On distinct times this gives a section of a rank-four bundle on the four-dimensional quotient. Local parity is the count modulo two on a compact isolator after a sufficiently small transverse perturbation, including when the original set is infinite. A zero-free boundary ensures invariance under small changes. For a homotopy it suffices to have a compact selected set of zeros open and closed relative to the total zero set and separated from collisions. One can then enclose it by an open isolator in the joint space. A transverse perturbation gives a compact one-manifold with endpoint counts agreeing modulo two.

On a circle, all squares are ordered and have h equal to one half. The entire set has parity one. A nearby noncircular ellipse has just one transverse square orbit. Indeed the inverse affine map to the circle sends squares to parallelograms, which on a circle are centered. The ellipse's two perpendicular radius vectors must be equally long. In principal axes the difference of the two quadratic forms on those directions is a nonzero multiple of the cosine of twice the angle. Its simple roots give a single orbit. Subtracting opposite vertex equations fixes the two center coordinates with invertible derivative, and one radial equation fixes the radius. This also verifies transversality.

## 2. One corner from a prescribed diagonal

For a pair of points A and C taken as opposite corners, the other two are forced. Put

\[
 D=\tfrac{1-i}{2}A+\tfrac{1+i}{2}C,\qquad
 B=\tfrac{1+i}{2}A+\tfrac{1-i}{2}C.
\]

Here the square is labeled A, B, C, D counterclockwise. Write \(q=e^{2\pi i\delta}\). On the unit circle with \(A=w,C=qw\) the multipliers of w are

\[
 d_\delta=e^{i\pi\delta}(\cos\pi\delta-\sin\pi\delta),\qquad
 b'_\delta=e^{i\pi\delta}(\cos\pi\delta+\sin\pi\delta).
\]

In particular \(|d_\delta|<1<|b'_\delta|\). At a quarter lap D is exactly zero. Either orientation of a diagonal is allowed. If its shorter gap equals δ, choose the initial endpoint so the forward gap is δ. This choice can swap the two remaining corners, which has no effect on the requirement that both lie on the curve.

## 3. Interior theorem

Choose a conformal bijection \(F:\mathbb D\to\Omega\), continuous and injective on the closed disk by the Jordan-domain boundary extension theorem. Set \(\gamma(t)=F(e^{2\pi it})\). For \(|w|\le 1\) evaluate the formulas in section 2 at \(A=F(w), C=F(qw)\), writing the results as D(w) and B(w).

**Sufficient condition.** Suppose \(D(\partial\mathbb D)\subset\overline\Omega\), and no boundary w puts both B(w) and D(w) on Γ. Then the group in section 1 has odd parity. Strict containment inside Ω suffices by itself.

**Proof.** D is holomorphic and \(D(0)=F(0)\). For any p in the open exterior of Γ, the trace of D on the circle has winding zero about p because the closed Jordan disk is contractible off p. By the argument principle D omits p on the disk. The open mapping theorem, or the constant case, now gives \(D(\mathbb D)\subset\Omega\). The argument principle here and below can be applied on concentric circles just short of the boundary using uniform convergence.

The map \(g=F^{-1}\circ D\) fixes zero and has derivative \(d_\delta\) there. The strict Schwarz lemma gives

\[
 |g(w)|<|w|\quad(0<|w|<1).
\]

Thus at each intermediate radius r, D(w) is strictly inside \(F(r\partial\mathbb D)\) whenever \(|w|=r\). The same corner test works simultaneously on every intermediate curve. Normalize to the continuous family

\[
 \gamma_r(t)=\frac{F(r e^{2\pi it})-F(0)}{r F'(0)},\quad
 \gamma_0(t)=e^{2\pi it},\qquad 0<r\le1.
\]

Complex similarities preserve the completion rule. No square of any traversal order can have a diagonal with clock gap δ during this homotopy. The terminal case uses the second hypothesis. All curves are embeddings, so the minimum chord length for gaps at least δ is positive uniformly by joint compactness. Transport of local parity from the circle proves the assertion. The conclusion is unchanged if F is replaced by a rotation of its disk coordinate. Changing F(0) is a genuinely different test.

## 4. Exterior theorem

Choose the exterior conformal bijection \(F:\{|w|>1\}\to\mathbb C\setminus\overline\Omega\) fixing infinity, with \(F(w)=a w+b+O(1/w)\), \(a\ne0\), and use its boundary clock. Define B and D as before.

**Sufficient condition.** Let B on the unit circle lie in the closed exterior and wind once counterclockwise about some interior point. Assume that B and D never both lie on Γ at the same boundary w. Then the same selected group in this exterior clock has odd parity.

**Proof.** B has leading coefficient \(a b'_\delta\). For every interior point p the winding of B on the unit circle is one, since the open interior is connected. The winding on a sufficiently large circle is also one. Subtracting these windings by the argument principle gives no exterior preimage of p. Openness thus puts B of the open exterior strictly in the exterior. In the disk coordinate z the map

\[
 z\longmapsto\frac{1}{F^{-1}(B(1/z))}
\]

extends across zero with value zero and derivative \(1/b'_\delta\). Its modulus is strictly less than \(|z|\) for nonzero z by Schwarz. Hence \(|F^{-1}(B(w))|>|w|\) on the open exterior. Apply the same transport to \((F(R e^{2\pi it})-b)/(aR)\) as R decreases from infinity to one. The winding hypothesis is part of this test.

## 5. Consequences and explicit checks

**Quarter-turn symmetry.** If Γ is invariant under rotation by a quarter turn around O, then O is inside. For example rotate any injective traversal by this symmetry. The induced orientation-preserving circle action has order four and is free, since any fixed point of such a finite-order circle homeomorphism would make it the identity. O cannot be on Γ. If O were outside, a continuous real lift of the polar angle along Γ would increase by a fixed quarter turn plus a constant integer number of turns under the symmetry. Four iterations contradict a single-valued lift. Normalize F(0)=O=0. Uniqueness of the normalized Riemann map gives \(F(iw)=iF(w)\). Therefore D(w)=0 for δ=1/4. The test proves odd parity even with arbitrarily rough or overhanging boundary.

The square centered at O was already explicit from symmetry. The additional conclusion is an isolated group of odd local parity that survives small asymmetric perturbations. It can include off-center squares. No derivative or length condition on Γ enters. In this clock any circular order change that preserves the quarter-turn symmetry preserves the inequality h>1/4.

**A quantitative tolerance.** Write \(a_0=\mathrm{dist}(O,\Gamma)\) and \(b=b_{1/4}\). Let an arbitrary Jordan traversal move each original point at its original time by at most ε, with

\[
 (1+\sqrt2)\varepsilon<a_0,\qquad 2\varepsilon<b.
\]

Along straight interpolation a completed corner at gap one quarter stays within \(\sqrt2\varepsilon\) of O, while the moving curve remains at distance at least \(a_0-\varepsilon\). The selected diagonals stay at least \(b-2\varepsilon\) long. These two bounds transport the odd group even if the intermediate maps self-intersect. On the original circle of radius one they permit every \(\varepsilon<\sqrt2-1\). This is a sufficient tolerance.

**Broken symmetry in a conformal clock.** A separate sufficient condition is \(\sup_{|w|=1}|F(iw)-iF(w)|<\sqrt2\,\mathrm{dist}(0,\Gamma)\) after translating F(0) to zero. This follows directly from the formula for D at a quarter lap. The next example checks the actual position of D.

Take \(F(w)=w+a w^2\), \(0\le a\le1/2\). Factoring differences proves injectivity on the closed disk since two distinct points there cannot sum to \(-1/a\) for positive a in this range. At δ=1/4,

\[
 D(w)=-iaw^2,\qquad B(w)=(1+i)w+iaw^2.
\]

The minimum boundary radius is \(1-a\), so the strict test passes for \(a<1/2\). At equality D can meet the boundary only at −1/2. Then \(w=\pm e^{-i\pi/4}\), and B equals \(1/2\pm\sqrt2\). Neither is on the curve, whose real boundary values are −1/2 and 3/2. The weak test therefore reaches a cusp.

**An exterior example.** For \(F(w)=w+a/w,\ 0\le a<1\), the boundary is the ellipse with semiaxes \(1+a,1-a\). The map is exterior univalent by factoring differences. With \(u=\pi\delta\), the B trace is a coaxial ellipse of semiaxes \((1+a)\cos u+(1-a)\sin u\) and \((1-a)\cos u+(1+a)\sin u\). Strict containment of the original ellipse inside that ellipse holds for \(\tan(u/2)<(1-a)/(1+a)\). For a=4/5, the offset 1/16 works and 1/4 fails. The actual square has h=1/2 in both tests. The condition is only sufficient.

## 6. A single sharp failure for both conformal tests

A corner where the entire curve fits in a sector of opening less than 45° already defeats the interior test at every offset. Take A to be the tip. D differs in direction from the ray AC by exactly 45°, since \(D-A=(1+i)(C-A)/2\). Thus D lies strictly outside the sector. This works for every choice of interior conformal center and even for any clock.

Here is a specific curve that also defeats the exterior test for every offset. Put \(p=11/6\) and use the exterior function

\[
 F(w)=w(1-1/w)^p
\]

with the branch tending to one for the powered factor at infinity. For \(0<t<2\pi\) its boundary is

\[
 F(e^{it})=(2\sin(t/2))^p\exp\big(i(11\pi/12+t/12)\big).
\]

The polar angle increases strictly over a 30° sector, radius is positive except at the joined tip, and the bounded domain is the region between zero and that radial graph in the sector. This is a simple counterclockwise curve. It really is an exterior conformal clock. For any point off Γ, the number of preimages in the open exterior is one minus the boundary winding, by comparison with a large circle. This gives one for exterior points and zero for interior points. The open mapping theorem rules out images on Γ. Multiplicity one gives conformality.

For every \(0<\delta<1/2\), set \(u=\pi\delta\), \(A=F(e^{-iu})=x-iy\), \(C=F(e^{iu})=x+iy\). Then \(0<y<-x\) and \(-2^p<x<0\), so B equals \(x+y\), strictly between \(-2^p\) and zero. That open segment is inside the curve. No exterior offset passes. Rotating the exterior clock only changes the starting time of this witness.

**Independent check of odd parity.** Away from the tip the boundary is regular and smooth. At the tip the imaginary part is strictly increasing through a small traversal interval. This follows from the displayed polar expression, where the upper and lower heights have nonzero leading coefficients times the p-th power of distance in clock time from the tip. Thus the curve is locally strictly monotone in some projection at every point. A cyclically ordered square cannot fit in a single such chart. Four strictly increasing projections in cyclic order contradict equality of the sums of opposite projections. Smoothing by a sufficiently narrow positive mollifier preserves strict monotonicity on slightly smaller charts, with strictly positive projected derivatives there. Compactness away from nearby times preserves injectivity, and the same charts exclude collapse throughout interpolation. Hence all ordered squares together have odd local parity by the generic smooth theorem.

The accompanying controls also certify an individual transverse orbit with side between 0.140526854895 and 0.140526854896 after normalizing the axial length to one. This is a counterexample to completeness of the two tests. It does not contradict the square peg conjecture.

## 7. A necessary obstruction on every Jordan curve

There is a useful statement even when neither corner test passes. Apply the interior or the exterior homotopy above without imposing a corner condition. Denote its normalized parameter by \(0\le r\le1\), from circle to target, using reciprocal radius in the exterior. Take all pairs of a stage and an ordered exact square orbit at that stage. Close the set in the compact product of the parameter interval and the time quadruples modulo cyclic permutations, retaining only coincident quadruples that actually arise as limits. At a limit, any coincident vertices force all four to coincide by the square equations and injectivity. Such a limit can occur only at 1. On compact stage intervals before 1 the curves have continuous nonzero tangents varying continuously, including at stage 0 by power series. Uniform local monotone charts exclude collapse of ordered squares there.

**If the target has no compact isolated odd group, the connected component containing the starting circle family must reach a coincident quadruple at stage 1.** This holds separately for each interior conformal center and for the exterior homotopy.

To prove it, that starting family is connected. If its component misses the closed collision set, compact Hausdorff separation of components by open-and-closed sets gives a compact relatively open and closed block containing the start and missing every collision. To obtain it, separate the component from each collision by a clopen set and use a finite subcover of the collision set. This block has a compact isolator in the joint configuration space. Its initial parity is one. Transport makes its terminal group compact isolated and odd, a contradiction.

The function h is continuous on that component, including the value zero at collapse. Thus for **every** δ strictly between zero and one half the very same connected component must have a square with shorter diagonal gap δ and the other gap at least δ. A mere collection of squares at different scales need not furnish that connection. Connectedness alone supplies neither a continuous path nor a choice of one square varying monotonically with stage. The obstruction involves squares on the deforming curves, not a claim that the terminal curve has squares at every scale. A connecting continuum might coexist with a separate persistent group. The reverse implication is not proved.

### Consequence for the original maximum separation experiment

The original statistic was \(H_{\max}\), the largest **maximum** of the two diagonal gaps over all inscribed squares, regardless of order. The test variable h uses the **minimum** on each ordered square. Define \(H_{\max}=0\) if there is no square. In every successful test at offset δ, some square satisfies \(H\ge h>\delta\). Moreover \(H_{\max}>\delta\) for every sufficiently close traversal in the test clock. Indeed the group has a compact isolating neighborhood contained in \(h>\delta\) and the residual stays bounded away from zero on its boundary. Its local parity persists.

Even when the limit clock is different, a fixed change of time by a homeomorphism preserves a positive lower bound. For instance if the new readings are \(\phi(t)\), use \(\min_{d(s,t)\ge \delta}d(\phi(s),\phi(t))>0\). Uniform convergence to the reparametrized traversal allows the same change back for every approximant. An arbitrary sequence of varying clocks with no common injective limit does not have this guarantee.

More generally any compact isolated odd group, selected by any method, has a positive minimum h over its members, with the same stability argument in a smaller neighborhood. Here h can be evaluated in geometric order even without restricting the order on the curve. Thus if a sequence converges uniformly to an injective traversal and its maxima tend to zero, the limiting curve has no compact isolated odd group. Section 7 then applies in every conformal clock. This necessary condition does not exclude an even or nonisolated set of squares on the limit.

## 8. Two further checks on the earlier side test

The earlier side test used the open cylinder of directed edges, with coordinate t for the starting time and s for the forward gap. A directed side of an exact square uniquely determines its directed diagonal AC and conversely. The correspondence on these solution sets is a homeomorphism by rotation, completion and the continuous inverse of the boundary parametrization. Let R advance a square one geometric vertex. In diagonal coordinates \(R^2\) becomes

\[
 J(t,s)=(t+s,1-s),
\]

which exchanges the ends. Here we consider compact connected components of directed solutions invariant under this half turn. The previous directed-side argument showed that if a compact isolated odd group exists but every loop in that test misses it, some connected component of the directed solutions in the group must be invariant under this half turn. Here we only assume that such a compact invariant component exists. Neither the previous test nor its conclusion is needed for the arguments below.

**At most one such component exists.** For each such component E, the first-time coordinate has no continuous real lift. Otherwise the lift at Jz minus the lift at z would be continuous, never zero and would change sign under J. Hence E separates the cylinder ends. A path between them missing E could be replaced by a simple polygonal crossing missing it. Cutting there yields a lift. Any complementary domain other than the two end domains admits a first-time lift. Indeed a nonzero-winding loop in that domain would, by polygonal approximation and splitting into simple cycles, contain an essential simple cycle. This cycle separates the ends. E lies to one side by connectedness, so the cycle can reach the other end in the complement. This contradicts the choice of domain. A second disjoint J-invariant component cannot lie in a domain with a lift. It also cannot lie in an end domain since J exchanges the two. Uniqueness follows, and applying it to RE gives \(RE=E\).

**The order is forced.** On the full directed side cylinder let the forward chord angle in turns be \(t+u(t,s)\) modulo one for a continuous real u. Such a lift exists because chord direction has degree one in t. This follows by deforming a circle through embeddings to the Jordan curve by the interior conformal homotopy, then reparametrizing by an orientation-preserving homeomorphism. On E, in side coordinates, the integer

\[
 u(Rz)-u(z)+s-1/4
\]

is constant because consecutive side directions differ by one quarter turn. Summing over the four rotations proves \(\sum_j s_j-1\in4\mathbb Z\). The four gaps sum to 1, 2 or 3, so their sum is 1. All such squares occur in geometric counterclockwise order along the curve. This narrows the possible exceptional set without proving its parity in general.

## References and scope

* [Hugelmeyer, Inscribed Squares and Relation Avoiding Paths, §2](https://arxiv.org/pdf/2301.01340#page=5) gives the smooth generic parity by order type and a side-completion map.
* [Matschke, On the Square Peg Problem and Its Relatives, Lemma 2.5](https://arxiv.org/pdf/1001.0186#page=6) gives the isolated-region parity argument.
* [McMullen, Complex Analysis course notes](https://abel.math.harvard.edu/~ctm/home/text/class/harvard/213a/06/html/home/course/course.pdf) cover the Riemann map, boundary extension, Schwarz lemma and argument principle. [Theorem 22.2 in the Vienna notes](https://www.mat.univie.ac.at/~armin/lect/advanced_complex_analysis.pdf#page=62) also gives the boundary extension used here.

The objective is an isolated odd group of actual square orbits. Such a group suffices for existence. No converse, universal existence proof or disproof is claimed here.
