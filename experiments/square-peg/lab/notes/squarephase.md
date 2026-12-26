# A nonzero area phase for squares on every approximation

Status: Proof draft

## 1. A test using just the four corners

Let $\Gamma$ be a positive Jordan traversal of trace area zero
enclosing area $A>0$. Take any sequence of positively oriented smooth
regular Jordan curves or simple polygons converging uniformly as
traversals to $\Gamma$. Allow also regular piecewise smooth Jordan
curves with finitely many joins and no opposite one-sided tangents.
Write $A_j$ for their enclosed areas. Along each curve put
$$
   \lambda=(x\,dy-y\,dx)/2,\qquad f(P)=\int^P\lambda\pmod{A_j}.
$$
Choose any common starting point on that curve. Label a square
$P,Q,R,S$ in counterclockwise **geometric** order, independently
of traversal order. Define
$$
   \Phi=f(Q)-f(P)+f(S)-f(R),\qquad
   d_j(\Phi)=\min_{k\in\mathbb Z}|\Phi-kA_j|.
$$
Cyclic relabeling can change the sign. The distance is independent
of the labeling and origin, since $P+R=Q+S$.

There is a number **$0<\sigma\le1/2$ depending only on $\Gamma$**
such that on every such sequence one can choose squares on all
sufficiently late curves satisfying
$$
                       d_j(\Phi)/A_j\longrightarrow\sigma.        \tag{1}
$$
In particular it suffices for a square on $\Gamma$ to exhibit
**one** sequence on which $d_j(\Phi)$ tends to zero for every
sequence of collapsing squares, including along subsequences.
No estimate on arbitrary pairs of boundary points is required.

The nonzero critical value used here is due to Asano and Ike.
We spell out the passage from their limit object to **actual squares
on each approximant**. We do not assume a continuous limiting
primitive. For positive-area traces existence of squares follows
separately by translation continuity of area. No phase prescription
for those traces is made here.

## 2. A consequence of the Asano–Ike argument

We use [Asano and Ike, *The Rectifiable Rectangular Peg Problem*,
version 5](https://arxiv.org/pdf/2412.21057v5), abbreviated AI.
We give the precise sheaf-theoretic input because simply taking
limits of the four lifted vertices could lose a whole phase fiber.

By convergence of winding numbers off the null trace and bounded
convergence of the domain indicators, $A_j\to A$. Scale the target
and each approximant separately to area $\pi$. The resulting
parametrized convergence persists and the ratios in (1) are
unchanged. Begin with smooth approximants.

Use AI's twisted Tamarkin category and its translations $T_s$.
Write $F$ for the sheaf quantization of the product of the limit
curve with itself. This object exists without Liouville regularity.
Indeed by the null trace and area normalization, the argument of
AI p. 28 using Schönflies and Oxtoby–Ulam realizes the curve as the
image of the circle by a compactly supported area-preserving
homeomorphism. AI use uniform approximation by Hamiltonian
diffeomorphisms in this step. By AI Proposition 5.1 the smooth
quantizations $F_j$ converge to $F$ in interleaving distance after
translations.

For $\theta=\pi/2$ let $\mathcal R_\theta$ be AI's quantized
rotation about the diagonal and put
$$
       V(E)=\ell^!q_*\operatorname{Hom}^{\star}
                      (E,\mathcal R_\theta E)
$$
in the ordinary Tamarkin category of a point, as in AI §4. In the
notation of AI, $q$ projects to the translation circle and $\ell$
is its covering by the real line.
AI Lemma 4.9, inequality (4.7) and the first sentence of the final
paragraph of the proof of Theorem 4.1 give
$$
           0<a=a(\theta,\Gamma)\le\pi/2,\qquad
           (a,1)\in\operatorname{SS}(V(F)).                      \tag{2}
$$
The bound and this positive microsupport point precede the use of
the separation hypothesis in the last step of that theorem. In
particular we are not applying its conclusion to the rough curve.
Fix this choice of $a$ and put $\sigma=a/\pi$.

## 3. Why the same phase is approached on every sequence

First $V(F_j)\to V(F)$ in interleaving distance. The common translation
of the two arguments cancels since translating by $u,v$ respectively
translates the internal Hom by $v-u$. In detail let
$E\to T_u E'$ and $E'\to T_v E$ be interleaving maps. Precompose
with the second map and postcompose with the rotation of the first.
This gives $V(E)\to T_{u+v}V(E')$. Exchanging roles gives the reverse
map with the same shift. The composites are the structure maps for
$2(u+v)$ since precomposition and postcomposition by structure maps
induce the same translation action. These are the translation and
composition operations of AI §2.2, with rotation commuting with
translation. Hence the distance is at most twice the original
distance.

By the microsupport estimate of AI Proposition 2.3 and its untwisted
analogue following (2.1), **every** neighborhood of $(a,1)$ meets
the microsupport of $V(F_j)$ for all sufficiently large $j$. Indeed
a subsequence avoiding it would still converge to the same object.

On the line a positive microsupport point is in the closure of the
points $s$ where
$$
               (R\Gamma_{[s,\infty)} V(F_j))_s\ne0 .
$$
This follows directly from the definition of microsupport, since a
test function with positive derivative defines just this local
half-line. The identification in the proof of AI Lemma 2.6, applied
after translation by $-s$, gives for this group the global sections
of $\mu\operatorname{hom}(F_j,T_{-s}\mathcal R_\theta F_j)$ over
positive covectors. Thus we can take $s_j\to a$ with
$$
 \operatorname{SS}^{\bullet}(F_j)\cap
 T_{-s_j}\operatorname{SS}^{\bullet}(\mathcal R_\theta F_j)
                       \ne\varnothing .                          \tag{3}
$$
Here one uses the inclusion of the support of microlocal Hom in
the intersection of the two microsupports, as in AI §4. This step
only uses smooth-level microlocal Hom. It does not commute that
functor with a limit.

## 4. Reading (3) in planar coordinates

On a smooth curve the lift of the product has one translation
coordinate modulo $\pi$ over each pair, given up to sign and a
constant by the sum of the two primitives. This follows from
AI (3.1) and smooth quantization of the product isotopy in §3.1.
Equivalently, the Legendrian equation determines the differential
of that coordinate, and the product is connected.

Use the symmetric primitive $\lambda$ on each plane for this
calculation. The change from $-y\,dx$ to $\lambda$ adds $d(xy/2)$.
Change the contact coordinate by the corresponding endpoint
correction on **both** lifts. In this gauge the rotation is unitary
linear and preserves the sum of the two symmetric primitives, so
its contact lift fixes the translation coordinate. The constant
is zero because the rotation Hamiltonian vanishes on the fixed
diagonal. Conventions reversing the primitive or translation have
no effect on distance to $\pi\mathbb Z$.

Thus a pair $P,R$ and its rotation $Q,S$ in (3) obey
$\Phi=\pm s_j$ modulo $\pi$, up to the choice of starting vertex.
Since $s_j$ stays away from $\pi\mathbb Z$, the pair is off the
diagonal. A quarter-turn of the two opposite vectors about their
midpoint gives precisely the required square. Taking distances to
$\pi\mathbb Z$ and undoing the area normalization proves (1).

## 5. Curves with corners

For a fixed piecewise smooth approximant choose a piecewise regular
clock. Smooth it by periodic convolution at scales tending to zero.
In neighborhoods of the joins, projection onto a direction making
positive dot product with both one-sided velocities has strictly
positive derivative almost everywhere, bounded away from zero.
Such neighborhoods also exist at regular points. They give
regularity and local injectivity of the smoothings. Compactness and
separation off these charts give global injectivity. Uniform convergence
and $L^1$ convergence of the derivatives give uniform convergence of
the primitives in this clock and convergence of the total area.

If phases of squares on a subsequence of the original approximants
miss a fixed neighborhood of $\sigma$ in normalized distance, choose
for each of them a sufficiently fine smoothing missing a smaller
closed neighborhood. Indeed otherwise a limit of squares for
**that fixed approximant** would have its phase in the smaller
closed neighborhood, chosen away from zero. A collapsed limit has
all four clocks coalescing modulo a lap by injectivity, hence phase
distance zero. Any other limit gives a square on that approximant.
Retiming the chosen smoothings to converge uniformly to the target
now contradicts the smooth case. This proves (1) including polygons.

## 6. Two adjacent sides with large signed areas

For an oriented side $UV$ choose either boundary path from $U$ to
$V$, reversing the complementary one if necessary, and close it by
the straight chord back to $U$. Its signed area satisfies
$$
       H(U,V)=f(V)-f(U)-\tfrac12\det(U,V)\pmod{A_j}.
$$
If the side length is $b$, direct expansion about the square center
gives
$$
\begin{aligned}
 H(P,Q)+H(R,S)+b^2/2&=\Phi\pmod{A_j},\\
 H(Q,R)+H(S,P)+b^2/2&=-\Phi\pmod{A_j}.                            \tag{4}
\end{aligned}
$$
The two determinants in each row sum to $b^2$.

If $\Gamma$ has no square, every approximating square collapses
uniformly in size by compactness. All four clocks cluster uniformly
by injectivity of the limit. Use the shorter clock paths, which then
have diameters tending to zero. For the selections in (1), at least
one side from **each** opposite pair satisfies, for all late $j$,
$$
             |H(U,V)|\ge d_j(H(U,V))\ge\sigma A/4.              \tag{5}
$$
This follows from (4) and the triangle inequality on the translation
circle. The two selected sides meet at a common corner. The paths
used in (5) need not be disjoint in clock order.

This gives a sufficient condition. On one approximation, for each
collapsing square it suffices to find **one opposite pair** for which
the distances modulo $A_j$ of both chord areas tend to zero. The pair
may depend on the square. Even cancellation of the sum for one
opposite pair modulo $A_j$ suffices, by (4).

## 7. Computing phases on entire polygonal families

In a cell with fixed edges at the four corners, the square equations
are affine in the four edge coordinates. Along a segment of this cell
write the square as $m+v,m+iv,m-v,m-iv$. The sum of $\lambda$ on
the first and third velocities is
$\det(m,\dot m)+\det(v,\dot v)$. The other two give the same value
since rotation preserves determinants. Thus the derivative of
$\Phi$ vanishes. Continuity modulo the area passes the identity
across joins. The polygon solver gives a finite union of convex
cells, so a single sample gives the phase distance of an **entire
connected component**, regardless of variations in side length.

[Exact polygonal phase calculations](../SQUAREPHASE.md)
