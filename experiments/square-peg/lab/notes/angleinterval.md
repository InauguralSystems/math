# Connected sets of rectangle parameters on the original curve

Status: Proof draft

## 1. A dichotomy on every interval

Suppose a Jordan curve has no square. Write $r$ for squared half-diagonal, $\beta$ for the acute angle between diagonals and $\Theta=\pi/2$, with the notation and area normalization of [L236](realdiam.md). Take any open interval $I\subset(0,r_0)$, with $r_0$ as there. At least one of the following holds **on the curve itself**.

1. There is a compact connected set of genuine rectangle parameters in $I\times(0,\Theta)$ whose projection to $I$ is a nontrivial interval.
2. On a set of positive measure of $r$ in $I$, every angle in some interval $(0,d]$ is realized at that same $r$. One $d>0$ works on this set.

In particular, if there is no interval of genuine diameters in $I$ (using the coordinate $r$), every subinterval admits the second conclusion. The range of aspect ratios may depend on the subinterval. The proof yields no choice of vertices continuous in either parameter.

Here is the quantitative claim. Let $K$ be the set of realized $(r,\beta)$ including angle zero for repeated pairs, adding the zero edge everywhere for convenience. Set
$$
 d(r)=\max\{b\in[0,\Theta]:\{r\}\times[0,b]\subset K\}.
$$
The set $K$ is relatively closed in $I\times[0,\Theta]$ by compactness. Thus $d$ is upper semicontinuous. If alternative 1 fails, then for $[l,u]\subset I$, $l<u$, the same function as in L236 satisfies
$$
                  0<C(l)-C(u)\le\int_l^u d(r)\,dr .             \tag{1}
$$
This gives alternative 2 as in L236 (2). Whereas L236 uses the largest angle, here only the unbroken interval of angles from zero counts. The proof uses displacements in the cotangent plane of a moving parameter. It does not require a path of rectangles on the polygonal approximants.

We cite Asano and Ike as in [L234](selector.md), with AI denoting [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5) and D denoting [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4).

## 2. A moving smooth transition

Fix $[l,u]\subset I$. Use a smooth probability density $\rho_w$ positive on $(-w,w)$ and zero elsewhere. For the moment take $w>0$ fixed with $[l-6w,u+6w]\subset I$. On $S=(l-5w,u+5w)$ use L236 §2 with density $\rho_w(t-s)$ centered at $s$. Denote the new Hamiltonian after the rotation by $H_s$, its radial part by $h_s$ and the selector by $c_w(s)$. Then
$$
 \begin{split}
 h_s(J)&=-\Theta\int\min(J,s+z)\rho_w(z)\,dz,\\
 b_w(J-s)&=\Theta\int_{z<J-s}\rho_w(z)\,dz
                  =-\partial_s h_s(J)=\Theta+\partial_J h_s(J).
 \end{split}                                                     \tag{2}
$$
By L234 the selectors $c_w$ are nonincreasing and $\Theta$-Lipschitz, with $|c_w-C|\le\Theta w$. We distinguish the angle $b_w$ from the level $b=12p$ in L234.

Use smooth approximations $\Gamma_j=\phi_j(S^1)$ from L236 §3. Write $F_j$ for their quantizations and $\mathcal V_j$ for the family over $S$ whose slice is
$$
     \ell^! q_* \operatorname{Hom}^{\star}
                     (F_j,K_{H_s}\mathcal R F_j) .
$$
This is the family version of AI §3.3, on the translation line. For its nonzero covectors $(s,t;\sigma,\tau)$ we use the following bounds, proved in §3.
$$
 \tau>0,\qquad P=\sigma/\tau=b_w(J-s)
 \quad\text{at some pair on }\Gamma_j
 \text{ whose rotation by }P\text{ is also on }\Gamma_j .        \tag{3}
$$
Here $J$ is the squared half-diagonal of the pair, and $P$ is the cotangent coordinate in the parameter plane. We impose no other condition on the phase $t$ in (3).

Let $g_w:[0,\Theta]\to[-w,w]$ invert the increasing part of $b_w$, including its limiting endpoints. Extend it constantly on both complementary rays. Every limit in $T^*S$ of the projected covectors of (3) as $j\to\infty$ belongs to
$$
  \{P=0\}\ \cup\
  \{0<P<\Theta:\ (s+g_w(P),P)\in K\}.                          \tag{4}
$$
Indeed for $0<P<\Theta$ the equation $J=s+g_w(P)$ passes to the limit. A limit at $\Theta$ would give a square with $J\ge s+w>0$. This also gives uniform clearance near $\Theta$ on compact subintervals. The map $(s,P)\mapsto(J,P)=(s+g_w(P),P)$ is a homeomorphism preserving area by horizontal translation on each line. We will only use it to locate planar regions. Its derivative at the ends is unnecessary.

## 3. Microsupport and slice comparisons

We work with smooth families before taking any limit. Control of covectors with $\tau=0$ for these representatives matters.

Start with the circle representative of AI Proposition 3.1 and Lemmas 3.3–3.4. It is compact in the spatial base and its nonzero microsupport is entirely in $\tau>0$. To make explicit the use of the full sheaf in that construction, the doubled sheaf on $-1<x_2<1$ has its nonzero microsupport in the prescribed cone. It vanishes for $|x_1|>1$ by local constancy there and the initial doubling construction. The boundary term pulled back to the translation line at $x_2=1$ in the proof of Lemma 3.3 is a local system with bounded spatial support, hence zero even before the Tamarkin quotient. At the other end it is zero by construction. The estimates for extension by zero and direct image therefore both apply. At a boundary point they allow opposite half-lines of extra $x_2$ conormals. The limiting $x_2$ momentum there is zero at $\tau=1$ and the momenta stay bounded, so their intersection adds no nonzero horizontal covectors.

Use smooth quantized graphs on this object, cutting off the rotation as in AI Remark 3.9 on a neighborhood of the swept compact set. A smooth plane chart on the two factors can likewise be implemented with cutoffs on the swept compact or by the separate actions of L236 §3. The full microsupport estimate follows by using the unprojected kernel of D (3.20)–(3.26) in the action. Spatially it is the identity kernel far outside a compact set and the translation difference stays in a bounded slab. Indeed (3.22) bounds that difference on the nonzero microsupport, so on the exterior rays the sheaf is locally constant and zero by the initial condition. Off the spatial support of the motion its time covector is zero on the movie, hence it is pulled back from the initial identity there. These facts make the convolution proper on the relevant support. The kernel graph at $\tau=0$ is the identity, so it cannot have a nonzero pure input covector. The noncharacteristic tensor and proper image estimates give the graph action with no new nonzero covectors at $\tau=0$. The same bounds hold with passive parameters on compact subintervals. For the parameter-dependent graph use D Appendix A (A.3)–(A.4), or differentiate the action in (3.22). The additional parameter covector divided by $\tau$ is minus the time integral of $\partial_s H_s$ on a trajectory. Indeed in differentiating the lift increment the spatial variation terms give just the canonical one-form at the endpoints with the opposite signs to the spatial graph covectors. By invariance of $J$ this gives (2).

Write $G_j$ for the resulting family in the second slot of the internal Hom. In AI §2.2 use the sheaf formula
$R q_{1*} R\mathcal{H}om(q_2^*F_j,m^!G_j)$
before spatial projection, with $F_j$ constant in $s$. The two translation covectors of the first input are $(0,\tau_1)$ and of the second $(\tau_2,\tau_2)$. Thus the microsupports have no common nonzero covectors. The internal Hom estimate gives their difference, and projection in the second translation variable requires $\tau_1=\tau_2$. Projection in space requires matching spatial momenta. The projections are proper on the relevant support by the translation circle and the spatial support of $F_j$. A nonzero output covector therefore has $\tau=\tau_2>0$ and satisfies (3). These are the usual noncharacteristic and direct image estimates of Kashiwara–Schapira, *Sheaves on Manifolds*, §§5.4 and 6.4, in local trivializations. Restriction to $s$ commutes with this formula. For the internal Hom use
$i^! R\mathcal{H}om(A,B)=R\mathcal{H}om(i^*A,i^!B)$
for a slice $i$. Neither $B$ nor the internal Hom admits a nonzero pure $s$ covector by the same estimates, so both extraordinary restrictions are ordinary restrictions shifted by $-1$. Cancel these shifts and use proper base change. Pullback to the translation line preserves the estimates. This proves the slice assertion and (3).

We will use the following consequence. On the parameter plane $T^*S$, apply a smooth compactly supported autonomous Hamiltonian $G$ of absolute value at most $\eta$ and time-one map $\psi$ to $\mathcal V_j$. For the new sheaf the projected positive microsupport is contained in the image under $\psi$ of the old one, and every nonzero covector still has $\tau>0$. This is the same full graph calculation, now on the translation line. During the deformation the time covector is bounded by $\eta\tau$ in absolute value. At fixed $s$ the restriction is noncharacteristic. D Proposition 3.9 on this time interval gives comparisons of the corresponding slice modules at costs at most $\eta+\epsilon$ in each direction for every $\epsilon>0$, using its weak interleavings. We only need one forward and return pair composing to the structure map on the starting module. The same holds in reverse, possibly with a different pair. Use the ordinary Tamarkin projection if needed, then take the level groups of L234 (4). For the slice modules this means applying the functor $\operatorname{Hom}(\mathbf k_{[r,\infty)},-)$ and degree-one cohomology in the line category. The test half-line is itself left projected, giving precisely sections with support in $[r,\infty)$ on representatives. This identification is natural for the translation maps.

If on a neighborhood of $[l,u]$ the new projected covectors satisfy $0\le P\le D_0$, apply D Proposition 3.9 again, this time to $s$. Between any $s,t\in[l,u]$ the sum of the two comparison costs is at most $D_0|s-t|+2\epsilon$. Rescale the segment to unit length and use the bounds $0$ and $D_0|s-t|$ in D (3.17). Returning from the moved family gives a composite pair on the original slice modules with total cost at most
$$
                     D_0 |s-t|+4\eta+6\epsilon .                 \tag{5}
$$
Forward legs are composed in order and the return legs in reverse order. Naturality gives the composite equal to the structure map on the starting module. No compatibility of these comparisons with the reference class of L234 is assumed.

## 4. Removing the part above the first gaps

Assume alternative 1 fails. Fix
$$
               \max_{[l-2w,u+2w]} d < D_0 < \Theta .
$$
Such a choice exists since $K$ misses $\beta=\Theta$ on this compact band. For each arbitrarily small $\eta>0$ we will obtain a **single** $G$ as in §3 so that for all sufficiently large $j$ the moved covectors satisfy $0\le P\le D_0$ near $[l,u]$.

First work in the $(J,P)$ plane. For every $J$ in the compact band choose a height strictly between zero and $D_0$ missing $K$. This horizontal gap persists on an open neighborhood of $J$. Take a finite subcover and choose $\delta>0$ smaller than every chosen height.

We need arbitrarily narrow columns whose sides miss $K$. In every closed subinterval $[v_1,v_2]$ of positive length in the band, some simple polygonal arc in
$$
                  (v_1,v_2)\times[\delta,\Theta]
$$
joins the bottom to the top missing $K$. Indeed the compact part of $K$ in the closed rectangle has no connected component meeting both sides, by failure of alternative 1. Split it into disjoint compact sets containing its left and right traces respectively, by compactness and equality of components and quasicomponents. Adjoin the full corresponding sides. Take a continuous function with opposite strict signs on these two sets. A sufficiently fine piecewise affine interpolation retains the signs and can avoid zero at vertices. The zero segments form loops and arcs with ends on the bottom or top. There are odd numbers of ends on each, giving a through arc. This is the separation argument of [L229 §6](angledetour.md).

Take equally spaced vertical grid lines across the band with mesh $h$ tending to zero. Use strips of width $h/3$ around the interior lines. Consecutive strips fit in an interval of width $2h$. For small $h$ each such interval lies in one neighborhood of the finite subcover, by a Lebesgue number. Assign its gap height to the column between those two strips.

Choose one through arc per strip. Require it to cross the one or two assigned neighboring gap heights **exactly once each**. Indeed in the whole strip a thin closed horizontal band about each such height misses $K$. Take these bands disjoint for distinct heights. Apply the preceding through-arc construction separately between the bands, including the bottom and top pieces, and join the ends by straight segments across the empty bands. All intermediate rectangles have positive bottom, so the same separation proof applies. Extend the arcs vertically above $\Theta$ to $\Theta+1$.

For each column retain the two sides above its assigned height, closing horizontally at that height and at $\Theta+1$. These closed Jordan disks have disjoint interiors and boundaries missing $K$. Their union contains all of $K$ with $J\in[l-3w/2,u+3w/2]$ and $P\ge D_0$ for small $h$. Indeed the full arcs separate the rectangle into successive regions, and each horizontal bottom cuts off only the part below its own height. The two outermost arcs lie beyond the smaller band.

Pass back to $(s,P)$ by the inverse shear of §2. The disks lie in $[l-3w,u+3w]\times(0,\Theta+2)$. They have area at most $2h(\Theta+1)$ each. Work with the closed set in (4) in $T^*S$, denoted by $M$. Each disk boundary has positive clearance from $M$. Shrink to a smooth closed disk $D_i$ in each interior still containing all its points of $M$ in the new interior. This follows by using a homeomorphism of the closed disk, taking a slightly smaller concentric disk in the model, then surrounding the compact set inside by a smooth domain and filling holes in the original open disk. For instance one can approximate an intermediate circle by a simple polygon and round it inside the annular margin. Each $D_i$ can also retain an interior point above $\Theta+1/2$ connected to the top edge in the original disk above $\Theta$. In that open top part the inverse shear is simply a translation, so one can leave a smooth straight exit near the top. The resulting disks are disjoint, including their boundaries.

We give the exchange details, since displacing a column without clearing its bottom could bring in points through the boundary. Put $a_i=\operatorname{area}(D_i)$. In a rectangle above $\Theta+3$ with $s$ in $(u+3w,u+4w)$ reserve disjoint round disks $E_i$ of areas $8a_i$, stacking them as high as needed. They fit for small $h$ since $\max a_i\to0$. Let $D_i'$ be the concentric disk of area $a_i$ in $E_i$. Join each $D_i$ to its $E_i$ by a disjoint thin tube missing $M$. For clarity, make the exits go vertically to height $\Theta+2$ from distinct points of the top edges, using disjoint clean collars. Above this height there is a free half-strip. The exits can be extended to the prescribed disks by successive disjoint simple arcs. An arc from the bottom boundary to an interior disk, thickened with that disk, is just a boundary indentation and does not separate the remaining open region. One can avoid the other finitely many interior disks by detouring around their boundaries. Choose smooth arcs with normal ends and then tubes, rounding and slightly enlarging the marked disks in their clean collars. This yields disjoint smooth closed disks $\Omega_i\Subset T^*S$ satisfying
$$
  D_i\cup E_i\subset\operatorname{int}\Omega_i,\qquad
  9a_i< A_i=\operatorname{area}(\Omega_i)<10a_i,\qquad
  \Omega_i\cap M\subset\operatorname{int}D_i .
$$
The tubes may be arbitrarily thin after the finitely many arcs have been fixed. All the disks and tubes stay in $P>0$.

Identify each $\Omega_i$ by an area-preserving chart with a round disk of radius $R_i=\sqrt{A_i/\pi}$, with $D_i,D_i'$ going to disks of radius $\sqrt{a_i/\pi}<R_i/3$ centered at $(\pm R_i/2,0)$. To justify this, first take a smooth orientation-preserving diffeomorphism matching the three disks, by planar smooth Schoenflies and isotopy extension. The difference of the pulled-back and source area forms is exact, say $d\alpha$, and has integral zero on every marked disk and on the outer disk. Thus $\alpha$ has zero period on each boundary. Subtract the differential of an extension of its circle primitives in disjoint collars. The resulting form vanishes on tangent vectors to all three boundaries. For the linear interpolation $\omega_t$ of the forms the Moser field $\iota_{X_t}\omega_t=-\alpha$ is tangent to these boundaries, yielding the required correction.

Generate a half-turn up to radius $5R_i/6$ and smoothly reduce the angular speed to zero near $R_i$, keeping it between zero and $\pi$. Normalize the Hamiltonian to zero near the outer boundary. Its absolute value is bounded by $\int_0^{R_i}\pi r\,dr=A_i/2$. Pull back and add these autonomous Hamiltonians with disjoint supports. The resulting $G$ has absolute value at most $5\max_i a_i$, as small as desired. Its time-one map $\psi$ exchanges each marked pair of disks. Every point of $M$ affected by it goes to a partner disk outside the tested $s$ interval. All other points of $M$ stay fixed.

Consequently $\psi(M)$ over $[l-w/4,u+w/4]$ misses $P\ge D_0$, since there $J=s+g_w(P)$ lies in the smaller band. For this fixed motion the same holds for the projected covectors of the moved families for all large $j$. Otherwise take a subsequence in the compact range of their original $P$ and use (4), the compact support of the motion and continuity. No negative $P$ is introduced because the motion is supported in $P>0$. This proves the claim needed for (5).

## 5. Recovering a bound for the fixed selector

Write $Q_s(r)$ for the degree-one module at level $r$ for $F$ and $K_{H_s}$ in L234, reserving the subscript for the moving parameter. These are modules on the rough curve. At each parameter the smooth modules of §3 interleave with $Q_s$ at costs tending to zero, by the two object legs of L234 (7) and AI Proposition 5.1. Common translations of the two arguments cancel. Fix $s,t\in[l,u]$. Choose the motion of §4 first and then take $j$ sufficiently large. Equation (5) gives maps
$$
 Q_s(r)\longrightarrow Q_t(r-\lambda)\longrightarrow Q_s(r-\lambda-\nu)
$$
commuting with level maps and composing to the structure map, with nonnegative $\lambda,\nu$ and total cost as close from above to $D_0|s-t|$ as desired. These maps need only preserve the structure maps.

Here is why this still controls $c_w$. Fix $t$ and consider the decreasing family of images
$$
         L_t(x)=\operatorname{im}\big(Q_t(x)\to Q_t(a/2)\big),
                \qquad 3a/4\le x\le 5a/4 .
$$
All lie in one finite-dimensional space by [L235 §1](attain.md). Thus the set $T_t$ of points of non-local-constancy in this interval is finite. For $s$ near $t$ put $c=c_w(s)$. When $\lambda+\nu<a/16$ we have
$$
                     T_t\cap[c-\lambda,c+\nu]\ne\varnothing .   \tag{6}
$$
In fact $|c-a|<p<a/100$. Send a witness at $c$ to $Q_t(c-\lambda)$ and then to $Q_t(a/2)$. The witness exists by L235. If its image belonged to $L_t(c+\nu+\epsilon)$ for small $\epsilon>0$, return a preimage there to $Q_s(c+\epsilon)$. Its image at $a/2-\nu$ agrees with the original witness lowered to that level, by the composite identity and commutation. Since $a/2-\nu>b=12p$, the fixed reference map of L234 would send this higher witness to the required class, contradicting the definition of $c$. Thus the nested images change between the indicated levels. Let $\epsilon\downarrow0$ to get (6).

Taking costs down to the bound gives $\operatorname{dist}(c_w(s),T_t)\le D_0|s-t|$. In particular $c_w(t)\in T_t$. Continuity and finiteness now give
$$
                    |c_w(s)-c_w(t)|\le D_0 |s-t|
$$
for all $s$ sufficiently close to $t$ at this fixed $t$. The original Lipschitz bound ensures absolute continuity, so integrating the almost-everywhere derivative gives $c_w(l)-c_w(u)\le D_0(u-l)$.

Let $w\downarrow0$. By upper semicontinuity of $d$, any $D_0$ strictly between $\max_{[l,u]} d$ and $\Theta$ works eventually. Thus
$$
               C(l)-C(u)\le (u-l)\max_{[l,u]} d .
$$
Apply this on every subinterval. At any interior differentiability point the shrinking interval maxima tend to the point value by upper semicontinuity. Hence $-C'\le d$ almost everywhere. Integration and the strict drop in L236 prove (1).

## 6. What is still missing

The first alternative may stop short of either angle face. The second requires arbitrarily thin rectangles at common diameters, but the permitted upper end of the angle interval can tend to zero with scale. Neither statement implies a square. A path of parameters can also have different vertices at a shared parameter, as in the [angle crossing](../ANGLECROSS.md). This argument does not identify such vertices.
