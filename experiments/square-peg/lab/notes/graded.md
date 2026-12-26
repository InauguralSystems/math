# The real tangent turns of a selected square

Status: Proof draft

## 1. A condition on the same four points

The phase condition of [L209](squarephase.md) forgets an integer. We recover it up to a short interval from four **lifted tangent angles**. The proof uses the degree of a threshold witness on each smooth approximation.

Use the field and conventions of [L234](selector.md), including §5 on signs. Write AI for Asano and Ike, [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5), D for [arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4). Let $\gamma$ be a smooth regular positively oriented Jordan curve enclosing area $\pi$. On its lifted clock take
$$
 df=(x\,dy-y\,dx)/2,\qquad \alpha=\arg\gamma'
$$
with continuous real values. The increments per circuit are $\pi$ and $2\pi$ by Green's theorem and the turning theorem. Thus $g=\alpha-2f$ is single-valued up to an additive constant. Write $[u]=u(W)+u(Y)-u(X)-u(Z)$, where $(X,Z)$ rotates **clockwise** about its midpoint to $(W,Y)$. Put $B=[f]$, $\mathcal T=[\alpha]$, using the same clock lifts for both.

**Claim.** Let $E$ be the smooth product object sufficiently close after translation to the reference for a null Jordan curve in L234. Put $c=c(E,I)$. There is an actual square on $\gamma$ satisfying
$$
 k=(B+c)/\pi\in\mathbb Z,\qquad
          |\mathcal T+\pi/2-2k\pi|\le\pi .                     \tag{1}
$$
Equivalently $|[g]+\pi/2-2c|\le\pi$ along with the phase condition. Changing a vertex lift changes both integer corrections consistently. This applies to **each** late smooth approximation as in L234. A square-free limit would force these squares to collapse with $c\to a>0$.

For a smooth transition [L236 (3)](realdiam.md) take its selector $c=c(E,K_H)$, angle $\beta=\Theta+h'(J)$, contact increment $D_0=h-Jh'$ and $J=|X-Z|^2/4$. Then one matching pair satisfies
$$
 k=(B+c-D_0)/\pi\in\mathbb Z,\qquad
             -2\pi\le\mathcal T+\beta-2k\pi\le\pi .            \tag{2}
$$
Below the band a match at the required level is impossible since $0<c<\pi$. Above the band (2) has the sharper lower bound $-\pi$. Thus a band lying above every square on the approximant selects a genuine rectangle **in** the band. This by itself makes no assertion about getting a particular derivative angle in the sharp limit.

## 2. An index for one transverse match

Consider a smooth compactly supported Hamiltonian isotopy $\Phi_t$ of the two-plane product, acting by its quantized graph. One may cut off on the swept compact set as in AI Remark 3.9. For $L=\gamma\times\gamma$ take
$$
                   i\in L,\qquad e=\Phi_1(i)\in L,
               \qquad D\Phi_1(T_iL)\pitchfork T_e L .
$$
Write $i=(X,Z)$, $e=(W,Y)$ even for a general map. Let $D_0$ be the real symmetric-gauge increment along the orbit and $c=D_0-B+k\pi$ one lifted level. Here $c$ need not be a selector. For a unique match at this level the positive microlocal Hom of $E,T_{-c}K_\Phi E$ lives on a single ray, with one copy of the field in some cohomological degree $d$, by AI p. 5 and Lemma 2.6. A shift $[j]$ of the second object decreases $d$ by $j$.

For equal levels we need only an index defined by **separating the value**. Choose a smooth output Hamiltonian equal to $-1$ in a ball about $e$ and zero outside a slightly larger ball. There are no other matches in the closed larger ball. Use its flow for time $z$ after $\Phi$. For small $|z|$ this changes the distinguished level to $c-z$, leaves the match spatially unchanged and introduces no matches on the transition annulus by compactness. Choose $z$ arbitrarily small so no other match has the new level. Indeed the other levels form a closed set by compactness, null by Sard. For local parametrizations $a(u),b(v)$ of the two Lagrangians with lifted primitives $A,B_1$ of the symmetric form $\lambda$, the function
$$
        B_1(v)-A(u)-\lambda_{a(u)}(b(v)-a(u))
$$
has zero differential wherever $a=b$, and there gives the required difference. Countably many charts and period shifts suffice. Define $d$ by the unique-match calculation at the separated level.

### Why the index is independent of the separation

Allow a smooth parameter $s$ varying the data, tracking a transverse match and real level $c(s)$. Work locally with fixed balls, shrinking the interval of $s$ so the inner ball still contains precisely the tracked match and the closed annulus remains free. Use the ordinary family of translated internal Hom on the translation line as in [L237 §3](angleinterval.md), subtracting $c(s)$ from the second slot and including the marking flow. Thus the distinguished level is now $t=-z$. If the curve varies by a smooth Hamiltonian chart, first conjugate both slots back to the fixed circle product by the inverse chart. AI Lemma 2.7 preserves the level systems. The contact increments of the inverse chart cancel at matched outputs. The cutoffs, properness and nonzero covector estimates of L237 apply on compact parameter intervals.

In the variables
$$
                       x=t+z,\qquad (s,y)=(s,t)
$$
there are only two kinds of nonzero covectors. The marked ones are positive multiples of $dx$ at $x=0$. Indeed their time $z$ component equals the translation covector by D (3.21), and their $s$ component is zero by differentiating the level along the matched branch after subtracting $c(s)$. In this differentiation the endpoint terms cancel because the two lifts have the same spatial covector there. The others live entirely in $(s,y)$ with positive $y$ component and bounded ratio of the $s$ to the $y$ component. They come from the region where the marker vanishes. These statements follow by the graph formula of D Appendix A as in L237.

By the [exact rectangle argument](rectglue.md), the cofiber between stalks at $x_+>0$ and $x_-<0$ with the same $(s,y)$ is unchanged by an ordered change of $(s,y)$. Locally any two sufficiently close points have a common upper bound for this order, using the bounded covector ratio. The cofiber is therefore constant up to isomorphism on a smaller box. The passive coordinate in a singleton factor in that argument may just be omitted.

At fixed $s$ choose $y$ missing the other levels. Near $(0,s,y)$ on this slice only $dx$ can occur. Crossing $x=0$ at fixed $z$ gives the same cofiber as crossing at fixed $y$, by ordered stalk maps in both directions in the passive coordinate. Shrinking $x_\pm$ changes nothing since away from zero the $x$-direction is passive. By the [right germ calculation](germ.md) the cofiber shifted by $[-1]$ is the level cofiber of [L235 (3)](attain.md) for this unique match. This proves independence and local constancy of its degree. If the original level already isolates the match, one may take $z=0$. Two choices of marker are compared by interpolating them with a smaller common plateau and no other match in the union of their supports. Compactness keeps the rest of the transition region free for small times.

## 3. Measuring the index

Let $\rho$ be the continuous change in the argument of the complex determinant of the two tangent columns under $D\Phi_t$ at $i$. The determinant is nonzero since every Lagrangian plane is totally real. In the positive unitary tangent frame at $e$, the final plane is uniquely
$$
                       (S+iI)\mathbb R^2
$$
where here $i$ in the matrix means the imaginary unit. Transversality gives a graph over the imaginary plane, and the Lagrangian condition makes $S$ real symmetric. Set
$$
    A=\sum_{j=1}^2\arg(\lambda_j(S)+i)\in(0,2\pi),\qquad
    m=(\rho-\mathcal T-A)/\pi\in\mathbb Z .
$$
The last assertion follows by taking determinants, since a real change of basis can have either sign.

We claim
$$
                             d=2+m+2k .                           \tag{3}
$$
Here is a reduction to two calibration constants.

* Move the output $e$ back to the input $i$ along the two chosen lifted clocks. Postcompose by translations and coordinate rotations that carry the output point and its two tangent directions to the moving ones. Append these motions to the Hamiltonian path, smoothing the time concatenations. The relative plane stays transverse. Both $m$ and $k$ stay fixed, tracking $c$ by the real lift formula. Now $B=\mathcal T=0$.
* Reduce the resulting path $\Psi_t$ to its linearization about the input $i$. For $0<h\le1$ use
$$
 i+h(\Psi_t(i)-i)+
        \frac{\Psi_t(i+h(z-i))-\Psi_t(i)}{h}.
$$
This is symplectic with smooth limit $i+D\Psi_t(i)(z-i)$ at zero. Its final map fixes $i$ with unchanged derivative. On Euclidean space the generating Hamiltonians can be taken smoothly by integrating the contracted symplectic form, interpolating their time-dependent constants so the original normalization holds at one and the Hamiltonian vanishes at the center at zero. Cut off on a ball containing the swept torus for this compact family. Thus at the linear end $D_0=0$ and $c=k\pi$.
* In the unitary tangent frame, paths of symplectic matrices starting at the identity with final plane transverse to the real plane are classified up to such deformation by $m$. Indeed the space of complementary planes above is contractible. Close the plane path to the imaginary plane inside it, then compare two paths by concatenation. The winding of the squared unitary determinant on the resulting loop is the difference of the integers $m$. This winding identifies $\pi_1(U(2)/O(2))$ with $\mathbb Z$ since the fiber of the squared determinant is $SU(2)/SO(2)\simeq S^2$. The symplectic group acts transitively with closed stabilizer, so the homotopy of plane paths lifts starting with the given matrix path and identity initial matrices. A difference of lifts of the same plane path is a path in the stabilizer starting at identity and contracts by shortening that path. Smooth the homotopies relative to the fixed ends as needed, using openness of terminal transversality. A representative rotates the first line counterclockwise through $\pi/2+m\pi$ and the second through $\pi/2$, fixing the input throughout.
* Carry these rotations with the point and its tangent frame through a smooth area chart isotopy back to the unit circle, then to a fixed point on its product. Here we use the smooth product charts as in [L236 §3](realdiam.md). The match remains transverse, the generating quadratics vanish at the moving center and the level stays $k\pi$.

Thus $d=d_m+2k$, where $d_m$ is the degree for that representative at level zero. Indeed $T_{-k\pi}=[-2k]$ by AI p. 6 and Corollary 3.7, also after separating the match. Changing just one output clock lift by a positive circuit changes $(m,k)$ to $(m-2,k+1)$ without changing the data or the index. Hence $d_m=d_{m-2}+2$.

### Calibration on the circle

On the product of unit circles use the small Hamiltonian
$$
                 \epsilon(\cos\theta_1+2\cos\theta_2)
$$
in polar angles, cut off outside an annular neighborhood in each factor. In coordinates $q_j=|z_j|^2/2,\theta_j$ the angles stay fixed and $\dot q_j=\partial_{\theta_j}H$. For small positive $\epsilon$ there are precisely four matches, the critical points, with levels the four critical values near zero and $k=0$. They are transverse. A positive second derivative tilts the tangent clockwise, hence contributes $-1$ to $m$ with our positive half-circle convention for $A$. A negative one contributes zero. The four $m$ values are $-2,-1,-1,0$.

Choose fixed small levels $\pm\delta$ bracketing the cluster throughout this deformation. The cofiber of the map from $\delta$ to $-\delta$ is unchanged. Indeed in the comparison family the two endpoint stalks are locally constant and their vertical map is transported with them. Explicitly use the bounded covector ratios on the compact parameter interval and the ordered maps of [the stalk argument](rectglue.md). For two nearby parameters lower both endpoint heights of the second vertical segment by slightly more than the ratio bound times the parameter distance. The resulting square commutes and both arrows across parameters are equivalences in the endpoint gaps. Return the heights there by equivalences. The right germs shifted by $[-1]$ give the level map since both ends are in gaps.

At zero perturbation AI Lemma 2.6 and the simple self-intersection give $H^*(S^1\times S^1)$ for this cofiber, in degrees $0,1,1,2$ with multiplicity. At positive perturbation subdivision filters it by the four single-ray tests, each of total dimension one. Since the total dimension is four, no exact sequence can lose a dimension. The multiset of degrees agrees. Together with the recurrence this gives $d_{-2}=0,d_{-1}=1,d_0=2$, proving (3).

## 4. Taking the selector and removing transversality

First perturb the final map by a tiny translation of the product, cut off on the swept compact set. Almost every such translation makes all spatial matches transverse by Sard applied to the difference map of the two compact tori. For this fixed perturbation there are finitely many matches. Separate all levels modulo $\pi$ by arbitrarily small independent constant Hamiltonian values on disjoint balls around them as in §2. The transition annuli are free of matches for small times. No derivative changes at a matched point.

Compute the L234 selector for this perturbed kernel. Its value changes by arbitrarily little by L234 (1) and D Theorem 5.11. At the new level there is one match and it has $d=1$. Indeed the discrete spectrum gives a witness right at the threshold by the level equivalences from the threshold down to nearby smaller levels. In the cofiber of [L235 (3)](attain.md) its degree-one image is nonzero, since otherwise exactness would lift it from strictly above the threshold with the same reference class. This also explains why an arbitrary transverse match at the correct phase would not suffice.

By (3),
$$
                     \mathcal T-2k\pi=\rho+\pi-A .               \tag{4}
$$
For the square rotation $\rho=-\pi/2$ since the map is unitary with this lifted determinant angle. For the transition use the path rotating by $t\beta(J)$ in the relative plane. This path computes the same lift of the derivative as the consecutive rotation and radial Hamiltonian, by commuting the two motions on the swept ball. In unitary midpoint and relative coordinates put
$$
 v=(0,(X-Z)/\sqrt2),\quad J=|v|^2/2,\quad
 U=\text{unitary input tangent frame},\quad a_1=U^*v.
$$
After removing the rotation, each tangent column gains $-it\beta'(J)v$ times the derivative of $J$ along that column. The rank-one determinant formula gives the determinant ratio along the path
$$
 e^{-it\beta}\big(1-it\beta'\operatorname{Re}(a_1)^T a_1\big).
$$
The imaginary part in parentheses equals $-t\beta'|\operatorname{Re}(a_1)|^2\le0$. When it vanishes the parenthesis is one. Hence $-\beta-\pi<\rho\le-\beta$, with $\rho=-\beta$ off the shear. The tiny translations and constant markers leave $\rho$ unchanged.

Let both perturbations tend to zero at fixed smooth input and fixed rotation profile. The extra contact increments tend uniformly to zero. Take a convergent subsequence of the four clocks in a compact fundamental interval, keeping their real endpoint lifts. The integers $k$ are bounded there by the real level identity and may be fixed along a further subsequence. All terms in (4) except possibly $A$ pass continuously to the limit. Use $0\le\lim A\le 2\pi$ after extraction. This proves (1) and (2), allowing nontransverse limits. For (1) the matched pair cannot be diagonal since $0<c<\pi$. In (2) the same observation excludes angle zero.

## 5. A check against the reflected spirals

Take the designated rectangles of [L246](spiralpairs.md) and use common clock lifts through the pair. On the left spiral the tangent angle at parameter $t$ equals $t+\arg(g'(t)+i(1+g(t)))$, where here $g(t)=\exp(-100e^t)$ is L246's radial excess. Reflection and reverse traversal negate the angle up to an additive constant. Consequently
$$
       \mathcal T=2(\alpha(W)-\alpha(X))=-4\pi N+O(1).
$$
The real $B$ on the scaled module is $-C-r\beta$. A sharp transition with that action and correction $-r\beta$ would have $k=0$. Thus (2) excludes these particular contacts, even for smoothings converging with tangents on the four patches and with the same intervening turns. Such smoothings exist at each fixed module by rounding its finitely many joins without extra rotations and truncating the tail farther out. The expression is insensitive to the lifts used.

This does not preclude another rectangle of that angle or a different arrangement of spirals. An alternating sum can cancel large individual turns. Nor do we pass the degree restriction through the angular gap argument of [L238](splitangle.md), which uses **all** nonzero covectors. The general problem remains to exclude collapse of the selected squares or to force a noncollapsing family by another argument.

## 6. An additional sign and a polygon test

For a square let $U,V$ have the two positive unit tangent columns at the input and output respectively, in the original product coordinates. Write $R$ for the clockwise quarter turn about the diagonal. At the very same match in (1) we also have
$$
                          \det\operatorname{Im}(V^*RU)\le0 .       \tag{5}
$$
Indeed in the transverse calculation $V^*RU=(S+iI)P$ with $P$ real invertible. The sign of $\det P$ is $(-1)^m$, negative by (3) at degree one. Take limits as above. Conversely for a transverse square at a specified level in $(0,\pi)$ the strict angle and sign tests together give degree one. In fact $\rho-\mathcal T+2k\pi$ lies strictly between $-\pi$ and $\pi$ and equals $A+(m+2k)\pi$ with $m$ odd. Only $m+2k=-1$ works.

The tests extend to a positively oriented simple polygon of area $P_0$. In (1) use $B=\pi[f]/P_0$ for the unscaled polygon primitive and keep $c$ in the normalization of area $\pi$. Lift edge directions by the signed turns of magnitude below $\pi$. At vertices allow the full closed interval swept by the turn. There is some labeled square satisfying (1) and (5) with a common choice of directions and $0<c\le\pi/2$. Indeed use the polygon itself after area normalization as the L234 reference. Smooth on the clock with a positive mollifier supported on intervals shorter than half the shortest edge clock. Near a vertex the velocity is a convex combination of adjacent velocities, and the lifted angle stays between the indicated endpoints. Embeddedness and uniform convergence of primitives follow as in [L209 §5](squarephase.md). Area renormalization preserves directions. Pass to a limit as in §4 with $c$ tending to the reference action. If a clock approaches the first vertex from the previous edge use the same lap correction for its angle and primitive.

On sequences of polygons converging to a common reference, one may use that reference instead. For each late polygon take a limit along its smoothings. This gives $0<c<\pi$ on the individual polygons with $c\to a$ along the sequence by L234. The individual values in this version could lie slightly above $\pi/2$.

### Replaying the polygon test

~~~sh
python3 graded.py examples/fourgood.json --summary
python3 graded.py examples/fourgood.json
python3 -m unittest test_graded
~~~

The [checker](../graded.py) reads the same rational polygon input as [the phase calculation](../squarephase.py). It normalizes the traversal to positive orientation. In counterclockwise geometric order starting at the lexicographically first point, it tries both possible input diagonals. For each it takes $c/\pi=(-[f]/P_0)\bmod 1$, $k=[f]/P_0+c/\pi$, and requires positive $c$. The reference column also requires $c/\pi\le1/2$.

The reported corrected turn is $\mathcal T+\pi/2-2k\pi$. Each endpoint is a pair giving the integer floor in quarter turns and the nonnegative rational tangent of the residual angle. Addition uses the complex product, carrying a quarter turn when the real part becomes nonpositive. Thus the comparisons involve no floating point angles.

Condition (5) uses the determinant of the matrix of crosses between each output direction and the corresponding block of $R$ applied to each input direction. Dropping positive normalizing factors, this determinant is multilinear in the four real vectors. At a vertex every intermediate direction is a positive scaling of a convex combination of the two incident directions of travel. Checking the minimum sign over the endpoint choices therefore suffices for this sign test. The angle interval and sign are checked **separately**, so a retained vertex case may require incompatible choices of directions. For transverse edge interiors the inequalities are strict. A passing result only identifies a candidate. Nonisolated families get one sample each, excluded from the isolated counts.

On [fourgood](../examples/fourgood.json) all 13 isolated squares have positive phase gap. Ten pass for some labeling and seven pass as candidates for the polygon's own reference action. There are no nonisolated families here. Among the individual labels there are cases failing only the sign and cases failing only the turn interval.
