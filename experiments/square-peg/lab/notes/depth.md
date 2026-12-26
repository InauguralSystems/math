# A28 · Signed areas and nested excursions on the original curve

Status: Proof draft

The key is to choose the approximants on the boundary of a union of equal disks. Every point of each approximant has a short straight connection back to the original curve. Any two such connections have disjoint interiors. Thus the error in comparing **any** short subarc action to a signed winding integral on the original trace is bounded by the area of one collar plus two small triangle areas. There is no sum over tiny polygonal excursions.

## 1. Definitions and conclusions

For an oriented Jordan subarc $C$ from $a$ to $b$ let $n_C$ be the winding of the arc followed by the straight return $b\to a$, set to zero on that trace. When $n_C\in L^1(\mathbb R^2)$ write
$$
 A(C)=\int n_C(z)\,dA(z).
$$
A point has action zero. Thus on a piecewise smooth arc the integral of $y\,dx$ differs from its straight chord integral by $-A(C)$. No integral on a rough path is assumed. For a simple excursion off a line, meaning that the two ends lie on the line while the open arc misses it, $A$ is just the ordinary area of its Jordan domain, with the orientation sign.

**Claim 1.** Fix a single direction of parallel lines. Let $\Gamma$ be a Jordan curve whose trace has planar Lebesgue measure zero. Its enclosed area is positive. Suppose
$$
 \lim_{h\downarrow0}
 \sup\left\{|A(C)|: C\subset\Gamma,\ \operatorname{diam}C\le h,\
 \text{both ends on one line of this direction},\quad n_C\in L^1\right\}=0. \tag{1}
$$
Then $\Gamma$ is Liouville regular and inscribes a rectangle of each prescribed shape. In particular a test using only original arcs with absolutely integrable winding suffices, even if no control is imposed on arcs with nonintegrable winding.

**Claim 2.** A square-free Jordan curve would admit a constant $\epsilon>0$ and arbitrarily small subarcs $C$ returning to a common line, with
$$
 n_C\in L^1,\qquad |A(C)|>\epsilon.
$$
There is one point $p_*$ on the curve such that **every** neighborhood of $p_*$ contains such returns in every prescribed direction, with the **same** $\epsilon$ for all directions. The offset can depend on the subarc. Write $d=\operatorname{diam} C$. In a single open half-plane of that line, the genuine excursions of $C$ include a finite family with pairwise disjoint time interiors all having the same orientation sign, with total actual area at least $\epsilon/8$, each lying at depth at least $\lfloor\epsilon/(4d^2)\rfloor$ in a chain of nested excursion domains of that sign. There is also a single chain of nested domains whose **signed count**, including any intervening opposite signs, has magnitude greater than this depth threshold. Thus total selected area divided by $d^2$ diverges. This does not assert divergence of the net areas of individual returns, nor a common fixed offset across scales.

The lower bound on total area is independent of the scale. Failure of continuity alone need not give unbounded net areas.

## 2. An approximation with disjoint short connections

We use [Asano–Ike](https://arxiv.org/abs/2609.11598v3), including Definition 1.2, the cyclic version after Lemma 2.1, Lemma 2.3, Proposition 2.7 and the rectangle theorem recalled as Theorem 1.1. Parameter periods can be changed by linear rescaling.

Write $\Omega$ for the bounded Jordan domain. Choose a homeomorphism $g:\overline{\mathbb D}\to\overline\Omega$ carrying zero to $o\in\Omega$, and parameterize $\Gamma$ by $g(e^{2\pi it})$ with the positive orientation. For a parameter $\rho\downarrow0$, take a finite $\rho/2$-net of distinct points on $\Gamma$. Around all of them draw closed disks of one common radius $R\in(\rho,2\rho)$, avoiding the finitely many values giving a tangency or triple circle intersection. Their interiors cover $\Gamma$, and the union $K$ is connected since every disk meets that curve. Let $\Omega_R$ be the component of $\mathbb R^2\setminus K$ containing $o$ for small $\rho$. It lies inside $\Omega$ since $\Gamma\subset K$.

The boundary of $K$ is a finite disjoint union of piecewise circular Jordan curves. Indeed, on a single circle the exposed portions are finitely many arcs. At an exposed transverse double point exactly two exposed arcs meet in a corner. Points interior to any other disk are not exposed. Each bounded complementary component of this connected union has just one boundary curve: any additional inner boundary would surround a separate component of $K$. More explicitly a boundary component separates its two local sides by the Jordan theorem. The connected open union of the disk interiors lies on just one side of that curve. For an inner boundary of a bounded complementary annulus it would lie inside that boundary, incompatible with also meeting the outer one. Write $P_R=\partial\Omega_R$ oriented positively.

Every compact subset of $\Omega$ is eventually in $\Omega_R$. In particular each $g(\{|w|\le1-\delta\})$ is connected, contains $o$ and has positive distance from $\Gamma$. Thus $|\Omega\setminus\Omega_R|\to0$ by exhaustion and $g^{-1}(P_R)$ lies uniformly close to the unit circle.

For each $p\in P_R$ choose any exposed disk centered at $c$ with $|p-c|=R$. Follow the segment from $p$ to $c$ to its first contact $q(p)$ with $\Gamma$. This is possible because $c$ itself lies on $\Gamma$. This segment $B_p$ has length at most $R$ and its open part is in $\Omega\setminus\overline{\Omega_R}$. For distinct centers the open radii lie in disjoint open Voronoi cells: at $p$ the squared distance difference to any other center is nonnegative and at $c$ it is positive, so affine interpolation is strict after leaving $p$. For the same center distinct radii meet only at the center itself. Consequently any two bridges have disjoint interiors and can meet only at a common terminal point on $\Gamma$. No continuous choice of nearest center is used.

### Parametrization

We spell out why the approximants converge as parametrized curves. By uniform continuity of $g^{-1}$, the arguments in turns of the preimages of all points on $B_p$ differ from that at $p$ by at most $\eta_R\to0$ using short lifts. Parameterize $P_R$ continuously once around, and lift its preimage argument to $u(t)$ with $u(t+1)=u(t)+1$. This increment is one by the positive orientation around $o$.

There can be no decrease exceeding $4\eta_R$ in $u$ on any ordered pair of times. If there were, choose a decreasing passage of exactly $4\eta_R$ trimmed to stay between the endpoint levels, taking its last upper hit before the first lower hit. Take $\eta_R>0$ small. The passage has duration less than one by periodicity with increment one. On the complementary portion there is a third point of argument opposite the short angular interval, since the curve goes once around. These three points occur in the positive cyclic order on $P_R$ but their bridge endpoints on $\Gamma$ occur in the opposite order, since the first and second arguments are separated by $4\eta_R$ and reversed, and the third is far away. This contradicts preservation of cyclic order by three disjoint bridges across an annulus. The latter follows by cutting along the third bridge and using the noncrossing order of two crosscuts in a disk. All three endpoints are distinct by the angular margins.

Thus $m(t)=\max_{v\le t} u(v)$ is continuous, nondecreasing, $m(t+1)=m(t)+1$ and $0\le m-u\le4\eta_R$. The lift $(1-\eta_R)m(t)+\eta_R(t+u(0))$ is strictly increasing and differs from $u(t)$ uniformly by $O(\eta_R)$, since on $[0,1]$ the running maximum increases by one. Reparametrize by its inverse. Then $P_R(t)$ converges uniformly to $\Gamma(t)$ and every associated $q(P_R(t))$ has a lifted parameter $t+O(\eta_R)$. These piecewise smooth images, even with a changed time parametrization, are Liouville regular with their usual line integral primitives by Asano–Ike Lemma 2.3 and Proposition 2.7 or by rounding the finitely many corners. Their line integrals on subarcs are independent of the chosen orientation-preserving timing.

## 3. Exact comparison at a pair of points

Take two times $s<t<s+1/2$ on $P_R$, with endpoints $p_1,p_2$. Use their bridges with terminal points $q_1,q_2$. Take the original subarc $C$ from $q_1$ to $q_2$ using the lifts nearest $s,t$ given above, allowing reversed orientation, or a point if they coincide. For small $\rho$ that parameter span is less than $3/4$. The loop formed by the approximating subarc $P=P_R|_{[s,t]}$, the bridge $B_{p_2}$, the reverse original subarc, and the reverse $B_{p_1}$ is simple, even for a common bridge endpoint. Its winding about $o$ is zero. Indeed in $g^{-1}$ coordinates all its arguments have lifts within one interval of length strictly less than one by the parametrization and the bridge bounds. Thus its bounded complementary component lies in $\overline\Omega\setminus\Omega_R$: it misses the connected set $\Omega_R$ containing $o$ and the connected exterior of $\overline\Omega$. Since $\Gamma$ has zero area, that component has area at most $|\Omega\setminus\Omega_R|$.

As winding functions off the traces, the difference $n_P-n_C$ equals the winding of this simple loop plus or minus the winding of the quadrilateral of the two bridges and the two straight chords. This follows just by canceling oppositely oriented paths. The quadrilateral splits into two triangles of bases at most $R$ and respective heights at most $D=\operatorname{diam}\Gamma$, since $\overline\Omega$ is contained in the convex hull of $\Gamma$. The total absolute winding integral of the two triangle loops is at most $RD$. All traces here have area zero. Choose the diagonal in the quadrilateral so each triangle has one bridge as a side. We obtain the uniform comparison
$$
 \|n_P-n_C\|_{L^1}\le |\Omega\setminus\Omega_R|+RD. \tag{2}
$$
In particular the original winding function here is **absolutely integrable**: the approximating arc is a finite concatenation of circular arcs, so its chord closure has bounded index, for example by decomposing into circular segments and a finite polygon. The bound in (2) is independent of the number of small oscillations on either arc.

Suppose the primitives on the approximants are equicontinuous on a period and start at zero. Then they are uniformly bounded there, and a subsequence converges uniformly to a continuous function by Arzelà–Ascoli. Periodic increments extend this convergence to compact intervals of real parameters. By Asano–Ike Lemma 2.1 for curves, or diagonal smooth rounding, this proves Liouville regularity. Consequently if the curve is not Liouville regular, there are subarcs of these approximants with parameter lengths tending to zero and primitive changes bounded away from zero. Finitely many fixed approximants cannot obstruct equicontinuity, so take $R\to0$ along them. The chord term tends uniformly to zero by uniform convergence of the paths and smallness of the parameter intervals. Equation (2) yields original subarcs $C$ of diameter tending to zero with $n_C\in L^1$ and $|A(C)|$ bounded below by a positive constant.

## 4. Localization to any prescribed direction

Use coordinates making that direction vertical. For a subarc $C$ from §3 of diameter $d$, if the endpoint abscissas agree we already have a genuine return. Otherwise reverse it if necessary to run from the lower to the higher abscissa. Split $C$ into an initial return $C_1$, a full crossing $C_*$, and a final return $C_2$ by the first hit of the final abscissa and the last preceding hit of the initial abscissa. Some returns may be points. The complete crossing closes to a Jordan curve by descending vertically at the right end, returning along a horizontal line below the minimum height, and ascending at the left. The closing polygon and the direct chord differ by a polygon of bounded index. In particular $n_{C_*}$ is absolutely integrable and $|A(C_*)|\le 2d^2$ by taking the horizontal line down to the minimum height in the limit. In fact the absolute winding integral is bounded by the area of their common bounding box, since both the Jordan domain and the closing trapezoid give indicators of the same orientation.

The difference $n_C-n_{C_1}-n_{C_*}-n_{C_2}$ is the winding of the polygon through the four splitting points followed by the direct chord. It is integrable with absolute integral at most $d^2$ by triangulation. Hence $n_{C_1}+n_{C_2}$ is absolutely integrable. Each separate summand is too. Indeed their arc images are disjoint compact sets, and a winding function of a chord closure is bounded uniformly away from the arc image, even near the chord, by splitting the continuous arc into finitely many pieces of diameter smaller than half the specified separation and bounding the chord angle by a half-turn. Thus on a small neighborhood of either image the other summand is bounded, and away from both images both are bounded with compact support. It follows that
$$
 \max\{|A(C_1)|,|A(C_2)|\}\ge (|A(C)|-3d^2)/2. \tag{3}
$$
This proves Claim 1 by contraposition. A square-free curve has zero trace area. Indeed if a compact set $E$ has positive area, the intersection of $E,E-h,E-ih,E-(1+i)h$ has area tending to $|E|$ as $h\to0$ by continuity of translations in $L^1$. Each point of that intersection gives a square when $h\ne0$. A square-free Jordan curve cannot be Liouville regular by the Asano–Ike rectangle theorem. Let $C_n$ be the shrinking subarcs of §3 with $|A(C_n)|\ge c>0$. Pass to a subsequence whose initial points converge to a point $p_*$ of the curve. Every neighborhood of $p_*$ contains all sufficiently late $C_n$. For each large $n$ and every choice of direction, the return extracted from $C_n$ has area magnitude at least $(c-3(\operatorname{diam} C_n)^2)/2$, or at least $c$ if the endpoints already match. Thus $\epsilon=c/4$ works simultaneously, with even the original parameter intervals shrinking to the same point by continuity of the inverse parametrization.

## 5. Actual nested excursions

Let $C$ be a returned subarc of diameter $d$ with $|A(C)|>\epsilon$ from Claim 2. On some side of its line the integral of $n_C$ has magnitude greater than $\epsilon/2$. Orient signs there so this integral is positive. For any observer $z$ strictly in that half-plane off the trace, $n_C(z)$ is the signed sum of the indicators of the Jordan domains of the individual excursions into that half-plane. For a rigorous finite computation retain only excursions reaching at least half the distance from $z$ to the line. These are finite by uniform continuity. Replace each intervening gap by its straight return on the line: the omitted paths lie in a half-plane missing $z$, so the winding does not change. This proves the pointwise formula.

The open excursion domains on the chosen side are laminar: they are disjoint or one contains the other. Their chord intervals on the line cannot interlace by the crossing theorem for arcs in a half-plane. The open curved boundaries are disjoint. Nested chord intervals force nested domains, disjoint interiors of intervals force disjoint domains, by separation, including when one endpoint is shared. Every domain has finitely many ancestors, since an interior point is a positive distance from the line and each ancestor's arc reaches at least that distance.

For each domain define its signed depth as the sum of the orientation signs over itself and all its ancestors. At any $z$ as above there is a finite chain of containing domains, and the signed count equals the normalized $n_C(z)$ on this side. Put $m=\lfloor\epsilon/(4d^2)\rfloor$. At a point with signed count $k>m$, at least $k-m$ of its containing domains have positive sign and signed depth strictly greater than $m$, by the successive upward steps of that integer-valued walk. Therefore the **actual areas** of these positive-sign domains obey
$$
 \sum_{\substack{D:\ \mathrm{sign}(D)=+1\\ \mathrm{depth}(D)>m}} |D|
 \ge\int_{\text{chosen side}}(n_C-m)_+\,dA
 >\epsilon/2-md^2\ge\epsilon/4, \tag{4}
$$
where $n_C$ here includes the sign normalization and its support lies in a box of area at most $d^2$. Use Tonelli only on nonnegative indicators. No exchange of a conditionally convergent signed series is needed. The excursions are countable, so a finite subfamily already has total area above $\epsilon/8$. Every one of them lies below at least $m$ positively oriented ancestors. At least one chain reaches that signed depth. This proves Claim 2.

A useful direct variant is to truncate by distance $\tau>0$ from the line. Only finitely many excursion domains reach the truncated half-plane. The sum of their signed areas **in that half-plane** tends to the corresponding signed integral as $\tau\downarrow0$, by absolute integrability of $n_C$. The deep-family conclusion above concerns the untruncated Jordan areas.

## 6. Remaining difficulty

The depth threshold in (4) grows for every prescribed direction, and the domains are genuinely nested on the high-count portions. The domains may be extremely thin and clustered. The argument does not force pointwise separation or graph windows on these passages, and gives no square theorem for the resulting configurations alone.

[Exact excursion depths in polygonal examples](../DEPTH.md)
