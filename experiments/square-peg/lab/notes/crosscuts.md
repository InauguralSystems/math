# A30 · Reading primitive increments from interior crosscuts

Status: Proof draft

For a Jordan curve of trace area zero, the small-area obstruction in [A28](depth.md) becomes an equivalence on a dense set of endpoints. The test can be stated using just simple polygonal paths through the interior. The paths can even be restricted to a countable family.

## 1. Three tests for regularity

Let $\Gamma$ be a positively oriented Jordan curve with planar Lebesgue measure zero, bounding the open domain $\Omega$. Write $E$ for the boundary points $q$ admitting a straight segment $[q,x]$ with $(q,x]\subset\Omega$. An **interior crosscut** here means an injective polygonal path $\beta$ with distinct endpoints on $\Gamma$ and open part in $\Omega$. Put
$$
 I(\beta)=\int_\beta y\,dx,\qquad
 H(a,b)=\tfrac12(y_a+y_b)(x_b-x_a).
$$
For a proper directed boundary arc $C$ from $a$ to $b$ use the winding $n_C$ of its straight closure and $A(C)=\int n_C$ as in A28. For $a,b\in E$ this winding is always absolutely integrable, as shown below. Put
$$
 J(C)=H(a,b)-A(C).
$$
For a constant arc use zero. Either direction of traversal is allowed.

**Theorem.** Each condition below is equivalent to Liouville regularity.

1. $A(C)\to0$ uniformly on boundary arcs of diameter tending to zero with both endpoints in $E$.
2. $I(\beta)\to0$ uniformly on interior crosscuts of diameter tending to zero.
3. The test in 2 holds just on the countable family specified next.

For each $x\in\mathbb Q^2\cap\Omega$ choose **one** closest point $q_x\in\Gamma$, with ties settled arbitrarily once and for all. For each ordered pair $x,x'$ with $q_x\ne q_{x'}$ and each integer $k\ge1$, use one crosscut from $q_x$ to $q_{x'}$ of diameter below $1/k$ if any exists. Any such choice works, with no optimization of its area. The family need not be effectively enumerable from an abstract parametrization.

In the regular case **every** limiting primitive $f$ of the parametrized curve satisfies
$$
 f(v)-f(u)=J(C) \tag{1}
$$
when $C$ runs from time $u$ to time $v$ less than one period apart with both ends in $E$. This determines the normalized primitive uniquely. The uniqueness conclusion is known, see [Asano–Ike, Remark 6.4](https://arxiv.org/abs/2609.11598v3) and the reference there. Here it follows from the explicit formula. We use their Definition 1.2 and the concatenation and closing arguments of Propositions 2.6–2.7. By their Theorem 1.1 any of the tests suffices for rectangles of every prescribed similarity class.

## 2. Crosscut identities

For any $a,b\in E$, $a\ne b$, there is an interior crosscut between them. Moreover one can choose these crosscuts of uniformly vanishing diameter as $|a-b|\to0$. To see this, take interior points very close to $a,b$ along the access segments. A homeomorphism of the closed disk onto $\overline\Omega$ and its inverse are uniformly continuous. Join the two preimages by a segment in the open disk and map it back. The resulting compact path in $\Omega$ can be approximated as closely as desired by a polygonal path with the same ends, by subdivision inside open balls. Append the short access segments. In the finite planar graph of the resulting segments, subdividing also at overlap endpoints, take a simple path between $a,b$. This does not increase the diameter. In particular the construction works with any prescribed upper bound on diameter once the endpoints are close enough.

Let $B$ be the loop $C$ followed by the reverse of $\beta$, and let $S(B)$ be the area of its bounded complementary component with counterclockwise sign positive. Its winding is a signed indicator almost everywhere, by the Jordan theorem. The winding of $C$ closed by a chord equals this winding plus the winding of $\beta$ closed by the same chord, by path cancellation off the traces. The latter is bounded and compactly supported by finite triangulation. The traces have area zero. This proves absolute integrability and gives
$$
 J(C)=I(\beta)-S(B). \tag{2}
$$
Indeed the signed winding integral of the polygonal closure is $H(a,b)-I(\beta)$. If $C$ and $\beta$ both have diameter at most $d$, then $|S(B)|\le4d^2$ by a box about $a$.

For a regular $\Gamma$, the restricted primitive on $C$ comes from restricting the approximating embeddings to its parameter interval. Close $C$ with the reversed polygonal crosscut. The closing argument of Asano–Ike, Propositions 2.6–2.7, produces approximating embedded loops whose total integrals converge to $f(v)-f(u)-I(\beta)$. More explicitly the two pieces can be trimmed in shrinking disjoint disks about the two joins and connected by chords. The trimmed parameters tend to the corresponding endpoints by injectivity, so the discarded primitive increments tend to zero by uniform convergence. The chords have vanishing lengths. Orientation reversal changes the sign of the integral. The resulting loops converge uniformly to $B$ after retiming, and rounding is optional for their total integrals.

By Green's theorem the integral on each approximating loop is the negative of its signed area. Off the trace of $B$ the winding numbers converge pointwise by uniform convergence and homotopy. They have absolute value at most one and common bounded support. Dominated convergence now gives $f(v)-f(u)-I(\beta)=-S(B)$, proving (1). This step uses zero area of the limiting trace.

The set $E$ is dense, since $|q_x-a|\le2|x-a|$ for $a\in\Gamma$ and $x$ can approach $a$ from inside. Thus (1), continuity and normalization imply uniqueness. By uniform continuity of the inverse parametrization, arcs of diameter tending to zero have parameter lengths tending to zero. Equation (1) and $|H(a,b)|\le\sup_\Gamma |y|\,|a-b|$ give test 1.

## 3. From the tests to regularity

In A28 §§2–3 the failure of regularity yields shrinking boundary arcs with $|A(C)|$ bounded below. Both endpoints there are **first contacts** on straight segments from the interior. Thus they belong to $E$. This is before the split into returns of any prescribed direction. It proves sufficiency of test 1.

Test 1 implies test 2 by (2). For a shrinking crosscut take the shorter parameter arc between its endpoints on $\Gamma$. Its diameter tends to zero by uniform continuity of the boundary parametrization and its inverse. Both the signed area in (2) and $J(C)$ therefore tend to zero. Test 2 implies test 3 by restriction.

**Why the countable family suffices.** Test 3 first gives $J(C)\to0$ for shrinking arcs between the selected points $q_x$. Indeed, as the endpoints approach one another, the small crosscut construction in §2 makes arbitrarily large $k$ available. Take the largest available $k$, finite for distinct endpoints, and use the selected crosscut for this $k$ in (2).

We need more than density to pass to all of $E$. Given $a\in E$, take $w$ on its straight access segment, arbitrarily close to $a$. Take a rational interior point $x$ so close to $w$ that $[w,x]\subset\Omega$ and $|w-x|<|a-w|$. Join $a,w,x,q_x$ in order. The last open segment is inside $\Omega$ by minimality of distance. The entire path has length at most $4|a-w|$. If $q_x\ne a$, erase loops as in §2 to get a crosscut of at most this length. By (2), on the shorter parameter arc from $a$ to $q_x$ the absolute value of $J$ tends to zero, since the crosscut integral is bounded by its length times $\sup_{\overline\Omega}|y|$ and the loop diameter tends to zero. If $q_x=a$ use the constant arc.

On any proper parameter interval $J$ is additive at intermediate points of $E$, and changes sign on reversal. Indeed, splitting the arc at $b$ between $a,c$ gives the two closed windings plus the winding of the triangle $a,b,c,a$. Its signed area is $H(a,c)-H(a,b)-H(b,c)$, exactly the term needed for additivity. All windings in this calculation are integrable.

For a sequence of shrinking arcs with endpoints $a_j,b_j$ in $E$, approximate both ends by selected points so that both short connecting arcs have diameters and absolute $J$ values below $1/j$. Choose these approximations close enough to keep distinct endpoints distinct. For large $j$ all four endpoints lie in a single short parameter interval, by uniform continuity of the inverse. Additivity and reversal compare the original increment with the increment between the selected points to within $2/j$, regardless of their order. The latter tends to zero by the first step. This proves test 1 by the bound on $H$.

## 4. Consequence for a counterexample

A square-free Jordan curve would have zero trace area and fail all three tests. In particular there would be a point $p_*$ and a constant $\delta>0$ with arbitrarily small pairs $q_x,q_{x'}$ near $p_*$ for which **every** sufficiently small interior crosscut between the pair has $|I(\beta)|>\delta$, with the same sign for a fixed ordering. More precisely, choose a sequence witnessing failure of test 3, with diameters tending to zero and absolute integrals exceeding $3\delta$. Take a subsequence converging to one point and with fixed sign. For the associated short boundary arcs, (2) gives $|J|>2\delta$ eventually. Any crosscut with these endpoints of diameter below a fixed $d$ with $4d^2<\delta$ then has the asserted bound once the short arcs have diameter below $d$. Such crosscuts of vanishing diameter exist by construction.

If $r$ is the diameter of one of these small crosscuts, subtract its starting height in the integrand. This changes the integral by at most $r\sup_\Gamma |y|$. The centered form has absolute integral bounded by $r$ times the length. Thus for all sufficiently small $r$ the length exceeds $\delta/(2r)$. The lower bound holds even for paths chosen to minimize length subject to staying in a small neighborhood, since it applies to every qualifying polygonal crosscut. No existence of a minimizer is required.

These are restrictions on the geometry of the open domain. The argument does not rule out such long paths or extract a square from them. It does not require (1) at endpoints lacking straight interior access.

[Exact comparison on polygonal crosscuts](../CROSSCUTS.md)
