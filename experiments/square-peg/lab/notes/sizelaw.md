# A168 · Four corners with size

Status: Proof draft

A nonnegative size test is available on compact inner annuli. It retains the physical side of every simultaneous hit of the two half-square equations at the specified offsets. A separate limit of moments gives the largest square on the original boundary, including solutions that first appear there. Neither identity supplies a positive lower bound for arbitrary Jordan curves.

Sections 1–3 collect the exact identities and bounds. Sections 4–6 prove the two formulas and give examples. See [L191](../../../../lemmas/analysis/L191-sizelaw.md) for the short statement.

## 1. What each tool gives

**Equalities**

* The fixed-seat gap in §2 detects collapse along a specified sequence. The logarithmic chord law averages over all starting angles, which can give a different answer from an average over triangle hits.
* Under square exclusion [L104](route.md) gives $S+D=1$ modulo two on the support loop. An independent proof of $S=D$ on one such loop would suffice.
* Under the calibration hypotheses of [L141 §5](smallturn.md) the difference of two cut counts equals the labeled square degree in a length band. Opposite signs can cancel.
* [L142](levelgap.md) and [L143](thirdtime.md) relate changes in positive triangle counts to signed degrees, including a correction by level squares. Section 3 gives the fixed-time winding and Jensen formulas.
* [L146](lengthbins.md), [L149](typetable.md) and [L150](quartercut.md) count by size. L149 gives larger signed types at a clean cut and geometric type parities with the additional clearance test. L150 gives total larger-square parity at any clean cut.
* In [L152 §4](chordrise.md) the interior mean turn is $1+N+A$, the exterior one $1-N-A$, with a common-zero term and a nonnegative area term in each clock.
* [L166](pairarea.md) equates multiplicity-weighted areas swept by the two completions on open sets of clock pairs.
* [L174](sidefan.md) and [L175](fourgood.md) give fixed-area rectangle degrees and angle-class identities, including an independent odd all-good count under exclusion. These leave the aspect ratio open.

**Bounds and sufficient conditions**

* Koebe's quarter and distortion theorems compare the scale at the seat with the boundary distance and control individual chords. They give no lower bound here on a chord selected by both square equations.
* Schwarz–Pick for the twice-punctured plane bounds the rate of change of the triangle shape in §3. [L197](../../../../lemmas/analysis/L197-trianglespeed.md) gives an explicit lower bound on disk speed and an example with zero radial speed.
* [L183](capchain.md) through [L190](cuspfold.md) constrain limiting contacts and give geometric tests that exclude some returns at tips.

For example, at a length $\ell$ with no square of exactly that size, L150 gives
$$
 T_+ + P_+\equiv G_{>\ell}\equiv T_-+P_-\pmod2 .
$$
Here $T_\pm$ count triples through a quarter-turn and $P_\pm$ count pairs at its angular boundary, with the remaining vertices on the specified side. $G_{>\ell}$ is geometric parity. A zero bit need not mean an empty set. This is the difference between a signed or modular size law and a positive size test.

## 2. Fixed seat and the two-corner law

Let $f$ map the open unit disk conformally onto a bounded Jordan domain, with its homeomorphic closed-disk extension. Use radians for offsets, turns for reported gaps. The seat is $f(0)$.

For four distinct points $z_j$ on $|z|=r$ with $0<r<1$, let $m$ be the shortest of the four circular gaps in source order, in turns. Set
$$
 H=\min_{i<j}\frac{|z_i-z_j|}{\sqrt{(1-|z_i|^2)(1-|z_j|^2)}}.
$$
The closest pair is consecutive, so
$$
 H=\frac{2r\sin(\pi m)}{1-r^2},\qquad
 \frac{H}{H_{\rm pair,max}}=\sin(\pi m),\qquad
 H_{\rm pair,max}=\frac{2r}{1-r^2}.
$$
The denominator is the antipodal maximum for a **pair**. The maximum possible minimum for four points is $\sqrt2\,r/(1-r^2)$ because $m\le1/4$. Under that normalization the ratio is $\sqrt2\sin(\pi m)$.

For squares on levels $r\to1$ of one fixed map, side $\to0$ iff $m\to0$, and positive lower limit of side iff positive lower limit of $m$. Indeed uniform continuity works in both directions on the compact source disk and its image. One coalescing image pair forces a square's side to vanish. These statements also give the corresponding subsequence tests. Oscillation is possible in a selected sequence. [L195](../../../../lemmas/analysis/L195-crowded.md) gives a single continuous collapsing family with $H\to\infty$.

For $0<a<2\pi$ put $v=e^{ia}$ and $\Delta(z)=f(vz)-f(z)$. The function $\Delta(z)/z$ is holomorphic and zero-free after filling in $(v-1)f'(0)$ at zero. Its log modulus is harmonic. Hence for $0<r\le1$,
$$
 \boxed{\frac1{2\pi}\int_0^{2\pi}
    \log|f(re^{i(\theta+a)})-f(re^{i\theta})|\,d\theta
 =\log\!\left(2r|f'(0)|\sin(a/2)\right).}
$$
At $r=1$ continuity and nonvanishing on the closed disk justify passage to the limit. This is a geometric mean over all starting angles. Conditioning on triangle or square contacts can change it. The normalized quotient also has a continuous logarithm on the closed disk, so its lifted average argument is the center argument in the same branch.

## 3. Three corners, winding and Jensen

For $0,a,b$ distinct modulo $2\pi$, define
$$
 \Phi_b(z)=\frac{f(e^{ib}z)-f(z)}{\Delta(z)},\qquad G_b=\Phi_b-c,
 \qquad c\in\{i,1+i\}.
$$
The removable value of $\Phi_b$ is $(e^{ib}-1)/(e^{ia}-1)$. It omits $0,1$. Thus the means of $\log|\Phi_b|$ and $\log|1-\Phi_b|$ are exactly their center values, including on the boundary.

Assume $G_b$ is not identically zero. For $0<R<1$ with $G_b\ne0$ on the circle, the L143 fixed-time count is
$$
 N_b(R)=\operatorname{wind}(G_b(Re^{i\theta}),0)
 =\frac1{2\pi i}\oint_{|z|=R}\frac{G_b'}{G_b}\,dz
 =\sum_{|z_j|<R}\nu_j.
$$
The last sum counts complex multiplicities. A boundary free of contacts also permits the winding statement at $R=1$ by uniform approximation. It does not require differentiating the Jordan boundary.

Write $G_b(z)=z^k g(z)$ with $g(0)\ne0$. Jensen's formula gives
$$
 \left\langle\log|G_b(Re^{i\theta})|\right\rangle
 =\log|g(0)|+k\log R
  +\sum_{0<|z_j|<R}\nu_j\log\frac R{|z_j|}.
$$
This follows by factoring the finite zeros and applying the harmonic mean law to the remainder. Differentiating in $\log R$ at a clean radius recovers $N_b(R)$. A center zero contributes to the analytic count, and its physical side is zero. Do not count it as a square. For $a\ne\pi/2$ the center is clean for either target. The annulus in §4 allows the quarter gap too.

L143 further varies the third time on one chronological interval for a nonquarter forward gap. In its notation, with $\sigma=-1$ inside and $+1$ outside, at clean cuts $u,v$ it gives
$$
 \sigma E=N(v)-N(u),\qquad
 \eta D_{\rm level}=\sigma E^++N^+(u)-N^+(v).
$$
$E$ counts signed boundary entries. Superscript $+$ requires the other corner strictly inside its own contour. $\eta$ is $+1$ for the $1+i$ target and $-1$ for $i$. The second identity excludes boundary squares in the closed strip and level squares at the cuts. The signed count $D_{\rm level}$ has a different meaning from the diagonal parity of L104.

## 4. Recovering the sides of simultaneous hits

**Statement.** Fix offsets $0,a,b,c$ distinct modulo $2\pi$ and a compact inner band with open annulus $U=\{r_-<|z|<r_+\}$, $0<r_-<r_+<1$. Introduce
$$
 A=f(z),\quad B=f(e^{ia}z),\quad C=f(e^{ib}z),\quad D=f(e^{ic}z),
 \qquad \Delta=B-A,
$$
$$
 P=D-A-i\Delta,\qquad Q=C-A-(1+i)\Delta .
$$
These are the two L143 residuals multiplied by the same nonzero chord. A common zero in $U$ is precisely a counterclockwise geometric square with these marks, of side $|\Delta|$. Source order is prescribed by the offsets. Taking $0<a<b<c<2\pi$ restricts to positive cyclic order. Angular lifting is an additional test.

**The simplest case.** Suppose the first residual $P$ has exactly one zero in the open band, that zero is simple, and there are no zeros on the cuts. By the residue theorem,
$$
 E=\frac{1}{2\pi i}\oint_{\partial U}Q\frac{P'}{P}\,dz,\qquad
 V=\frac{1}{2\pi i}\oint_{\partial U}\Delta\frac{P'}{P}\,dz
$$
give the fourth-corner error and the side vector at that one triangle. There is a square in this band at the chosen marks iff $E=0$. If so its side is $|V|$. With more triangles the summed errors can cancel. The polynomial construction below retains their pairing.

**Any finite count.** Suppose $P$ is nonzero on both cuts. Orient the outer circle counterclockwise and the inner circle clockwise. Compute $N=\oint_{\partial U}(P'/P)\,dz/(2\pi i)$ and the following $N$ polynomials of the auxiliary variable $t$.
$$
 p_j(t)=\frac1{2\pi i}\oint_{\partial U}
           (Q(z)+t\Delta(z))^j\frac{P'(z)}{P(z)}\,dz,\qquad 1\le j\le N.
$$
These are mixed moments. The fourth-corner error and the chord are evaluated at the **same** starting position. No location of an interior root is required as input. From $e_0=1$ use Newton's identities
$$
 j e_j(t)=\sum_{k=1}^{j}(-1)^{k-1}e_{j-k}(t)p_k(t),\qquad
 \chi(t,w)=\sum_{j=0}^N(-1)^j e_j(t)w^{N-j}.
$$
Expand $\chi(t,tX)$ in powers of $t$. Take the **lowest power whose coefficient is not the zero polynomial in $X$**. Divide that coefficient by its leading coefficient in $X$ and call the monic result $R(X)$.

**Proof.** Write the $P$ zeros in $U$ as $z_1,\ldots,z_N$, repeating them by their multiplicities. Residues give the power sums of $Q(z_j)+t\Delta(z_j)$. Consequently
$$
 \chi(t,tX)=\prod_{j=1}^N\left[-Q(z_j)+t(X-\Delta(z_j))\right].
$$
Every unpaired hit contributes a nonzero constant at lowest order. Every paired hit contributes one power of $t$ and one linear side factor. Thus if $d$ is the lowest exponent just selected,
$$
 \boxed{R(X)=\prod_{P(z_j)=Q(z_j)=0}(X-\Delta(z_j)),\qquad \deg R=d.}
$$
The product is over the repeated list once. If there are no joint hits then $R=1$. The weight is the multiplicity of the first residual. It need not be the minimum multiplicity in L152. For that convention replace $P$ by $P+\alpha Q$ with generic constant $\alpha$, using clean cuts. At each common zero only a leading-coefficient cancellation can raise the order above the minimum. There are finitely many such exceptional constants in a compact band with no joint zeros on the cuts. A geometric square can also appear under several clock markings. Neither convention changes the existence or maximal size test.

**The size law.** For $L>0$ define $\log^+ x=\max(0,\log x)$. Applying the scalar circle mean separately to every factor gives
$$
 \boxed{\mathcal J(L)=\frac1{2\pi}\int_0^{2\pi}\log |R(Le^{i\theta})|\,d\theta
             -d\log L
     =\sum_{\rm joint}\log^+\frac{|\Delta(z_j)|}{L}.}
$$

* $\mathcal J(L)>0$ iff a marked square in this band has side **strictly greater** than $L$.
* $\mathcal J(L)=0$ iff every such square has side at most $L$, including an empty list.
* The negative right derivative in $\log L$ counts sides $>L$. The negative left derivative counts sides $\ge L$. A root on the test circle contributes an integrable logarithmic singularity.
* The constant term gives $|R(0)|=\prod_{\rm joint}|\Delta(z_j)|$. The maximum is the largest root modulus, with value zero for $R=1$.

Replacing $\Delta$ in the moments by $\Delta+u z$ records the starting coordinates together with the sides. The resulting monic coefficient is $\prod(X-\Delta(z_j)-u z_j)$. This separates two levels with the same side and allows a return to the original marks.

If necessary swap the residuals to use a first residual that does not vanish identically. If it has zeros on the cuts, move the cuts slightly into the open band without passing any interior zeros. This is possible by isolation on a compact neighborhood. For a closed band check the two cut levels separately. If both residuals vanish identically, every noncentral point is a marked hit and the maximum on a closed band comes directly from $|\Delta|$. For a single inner level one can isolate it in a thin clean annulus when the roots are discrete, or retain the location variable. An exact zero-coefficient decision is ill-conditioned in floating point. A small coefficient does not certify an exact common root.

## 5. Same separate readings, different joint answer

Take quarter-turn marks $(z,iz,-z,-iz)$ and the annulus $1/10<|z|<3/4$. Put
$$
 f_\tau(z)=z+\tfrac1{20}z^2 F_\tau(z),\qquad
 F_\tau(z)=z^4-\tfrac1{16}+\tau z,\qquad \tau=0,\ 1/100 .
$$
Both are injective on the closed disk. The absolute derivative of the perturbation is bounded by $(6+2/16+3/100)/20<1$, and the disk is convex. Direct substitution gives
$$
 P=\tfrac{-2+2i}{20}z^2 F_\tau(z),\qquad
 Q=\tfrac{2+2i}{20}z^2 F_\tau(iz).
$$
On the inner cut the constant term of the quartic dominates. On the outer cut the fourth power dominates. Both half-square counts in the annulus are four for both maps. For every $3/4\le r\le1$ the geometric means of both normalized residuals $|P/\Delta|,|Q/\Delta|$ are $r^5/10$ for both maps, since all four quartic roots are enclosed and the chord mean is $\sqrt2 r$. On $0<r\le1/10$ both normalized geometric means are $r/160$. The center zero is outside the measured annulus.

* For $\tau=0$ the two counts are four and four, $R(X)=X^4+1/4$ and $\mathcal J(1/2)=2\log 2$. One square of side $1/\sqrt2$ has four markings.
* For $\tau=1/100$ the two counts are still four and four, $R(X)=1$ and $\mathcal J(1/2)=0$. There is no square in the band at these offsets.

Indeed for $\tau=0$ the four roots satisfy $z^4=1/16$ and $\Delta=(i-1)z$. For $\tau\ne0$, $F_\tau(z)-F_\tau(iz)=\tau(1-i)z$ excludes nonzero common roots. The second curve can have squares at different offsets. This example disproves the inference from the two separate counts and means at the measuring contours. It does not compare every possible radius or all offset choices.

The checker also includes a nonquarter L143 case. For $f(z)=z/(1-z/2)$ and marks $(1,(8+15i)/17,-1,(8-15i)/17)$ multiplying $z$, the two normalized residuals each have one simple root at $z=1/2$. Thus $E=0$ and $V=8(i-1)/15$ in the simple case of §4. The physical side is $8\sqrt2/15$.

**A boundary-only control.** Replace the quartic by $z^4-1$ in the unperturbed example. The marked square first appears at $|z|=1$. Every strictly inner band gives $R=1$ for these offsets. This is why an inner-band zero cannot establish a negative answer on the original boundary.

## 6. The original boundary, with all offsets allowed

Here is a separate exact expression for the largest side on a compact curve. Its cost is two ordered limits. It uses only mixed moments of a single point distribution on the curve, and needs no differentiability or isolated contacts.

Take any probability measure $\mu$ of full support on $\Gamma$, for instance the distribution of $f(e^{i\theta})$ for uniform $\theta$. Choose a fixed $B>0$ at least the diameter. Draw four independent points $Z_0,\ldots,Z_3$ from $\mu$ and form
$$
 U_j=\tfrac14\sum_{a=0}^3 i^{-ja} Z_a,\quad j=0,1,2,3,\qquad
 X=2|U_1|^2,\qquad Y=1-\frac{|U_2|^2+|U_3|^2}{B^2}.
$$
The inverse transform is $Z_a=\sum_{j=0}^3 i^{ja}U_j$. Thus $Y=1$ exactly when $Z_a=U_0+i^aU_1$. These are positive geometric squares or the fully collapsed tuple. On this set $X$ is the squared side. Every geometric square has an admissible marking in the support of the product measure. The marking need not have positive probability. Also
$$
 \sum_{j=1}^3 |U_j|^2
 =\frac1{16}\sum_{a<b}|Z_a-Z_b|^2\le\frac38 B^2,
 \qquad 5/8\le Y\le1.
$$

Let $M$ be the largest square side on $\Gamma$, with $M=0$ if necessary. Then
$$
 \boxed{\displaystyle
 M^2=\inf_{k\ge1}\ \sup_{n\ge1}
        \left(\mathbb E_{\mu^4}\,[X^nY^{kn}]\right)^{1/n}.}
$$
Both indices are positive integers. For fixed $k$ the inner limit as $n\to\infty$ is the maximum of $XY^k$ on $\Gamma^4$. The upper bound is immediate. Every neighborhood of a maximizer has positive product measure and gives the matching lower limit. The resulting maxima decrease with $k$ and are at least $M^2$. If their limit is positive, choose convergent maximizers along a subsequence. Their $Y$ values must tend to one, since $X$ is bounded. The limiting tuple is a square and its squared side bounds that positive limit from above. If the limit is zero there is nothing more to prove.

For fixed $k,n$ the integrand is polynomial in the points and conjugates. Expanding and using independence expresses the expectation as a finite sum of products of one-point moments $\int Z^p\bar Z^q\,d\mu$. No list of square locations is required. This identity holds for every choice of full-support clock and also for an individual fixed level. The intermediate moments depend on the chosen clock. There is no claim of a finite exact algorithm for arbitrary continuous input.

**The quantifiers matter.** For $L>0$ the condition $M\ge L$ is equivalent to the following. For every $0<b<L^2$ and every $k\ge1$, there is an $n\ge1$ with $\mathbb E[X^nY^{kn}]>b^n$. A single finite pair of exponents cannot replace these quantifiers. For a line segment, $U_3=\overline{U_1}$ after moving it to the real axis, so $Y\le1-X/(2B^2)$ and $\max XY^k\le2B^2/(k+1)$. That maximum is positive for every finite $k$ on a nontrivial segment even though the limit is zero. This tests the moment formula on a compact set outside the Jordan class.

**Reversing the limits fails on the unit circle.** Take uniform arclength and $B=2$. We have $X\le2$ and a quarter-turn tuple attains $X=2$, $Y=1$. Thus the inner limit in $n$ equals 2 for every fixed $k$. Conversely, $Y=1$ implies $U_2=0$, fixing at most one fourth point given the first three. This event has probability zero. For every fixed $n$, dominated convergence with bound $2^n$ gives $\mathbb E[X^nY^{kn}]\to0$ as $k\to\infty$. Taking the $n$th root first for each finite pair does not change that conclusion. Reversing the limits therefore gives zero. On a finite atomic square the event has positive probability, so that control alone misses the failure.

## 7. What remains

The contour calculation is finite in exact contour data for a fixed tuple and a compact clean band. The moment law on the original boundary accounts for all offsets by an infinite limit. Neither the separate chord and triangle means nor the signed parities yield an independent, strictly positive lower bound for that limit on every Jordan curve. A proof of such positivity for each fixed curve would prove Square Peg. These identities alone do not do that.

### Verification

From the lab directory run

~~~
python3 sizelaw.py
python3 -m unittest -v test_sizelaw
~~~

The [exact checks](../SIZELAW.md) evaluate the contour sums on polynomial examples using Newton sums of their roots, with no root finding. The tests include a nonquarter example and finite supports for the boundary formula. They require only the Python standard library.

### Mathematical references

The linked records provide the route-specific hypotheses. Classical ingredients include [Jensen's formula](https://mathworld.wolfram.com/JensensFormula.html), the [argument principle](https://www.math.berkeley.edu/~avizeff/complex_analysis_S26/lecture_23.html) and Newton's identities. For the use of contour power sums in locating zeros see Delves and Lyness, *A Numerical Method for Locating the Zeros of an Analytic Function*, Mathematics of Computation 21 (1967), 543–560.
