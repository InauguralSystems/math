# When the two side derivatives must agree

Status: Proof draft

## 1. A test on one sequence

Keep the assumptions, box and action $A(s,k)$ of
[L273](sidemoments.md). In particular the Jordan trace is null and
the enclosed area is $\pi$. Use any sequence of smooth positive
Jordan curves enclosing area $\pi$ converging as traversals. For each
genuine rectangle take $x=|X-Y|$, $y=|X-W|$ in the clockwise convention
there and
$$
        B=f(W)+f(Y)-f(X)-f(Z)\pmod\pi,\qquad
        df=(x_1\,dx_2-x_2\,dx_1)/2 .
$$
Let $\mathcal P$ be all limits of triples $(x,y,B)$ along subsequences
with $x,y>0$ in the limit. It is relatively closed. Use ordinary area
on the side plane and length on the circle $\mathbb R/\pi\mathbb Z$.

**If on one such sequence $\mathcal P$ has three-dimensional measure
zero, then**
$$
                    A_k+\tfrac12 A_s^2=0                        \tag{1}
$$
**almost everywhere in the box.** Equivalently the volume hypothesis
asks for null sets of limiting phases at almost every fixed pair of
side lengths. Those lengths are prescribed in the limit only.

A sufficient geometric hypothesis is that $\Gamma$ be locally regular
$C^1$ outside a compact subset $K$ of zero one-dimensional Hausdorff
measure whose distance set
$$
                  \{|a-b|:a,b\in K\}
$$
has length zero. This includes countable closed exceptions and compact
exceptions of upper box dimension below $1/2$. No bounds on derivatives
as one approaches $K$ are required.

## 2. Strict inequality would force volume on every sequence

Use $p=-A_s$, $q=-A_k$, $V=2q-p^2$ as in L273. At each point of
differentiability with $V>0$, every $y$ in the open interval (1) of
L273 gives
$$
         (s+ky,\ y,\ -A(s,k)-sy/2\bmod\pi)\in\mathcal P .        \tag{2}
$$
Indeed for each such $y$ the directional reading of L273 §§3–4
has only that root in the allowed range. Use the phase conclusion
there on the given sequence. Although that argument takes smooth
angular laws, the physical matches are genuine rectangles of the
approximating curves, since both limiting sides are positive and the
only motion on the working ball is a relative rotation.

If $V>0$ on a set of positive planar measure, the domain in $(s,k,y)$
just described has positive volume by Fubini. All conditions are
measurable, with derivatives taken on the differentiability set.
The map in (2) is Lipschitz on the bounded working box and side range.
Its absolute Jacobian at these points is
$$
 \left|\det\begin{pmatrix}
    1&y&k\\
    0&0&1\\
    p-y/2&q&-s/2
 \end{pmatrix}\right|
       =q-yp+y^2/2=\tfrac12(V+(y-p)^2)>0 .
$$
The area formula therefore gives positive volume of the image. One
can first keep the phase real and then reduce modulo $\pi$ on
successive half-open strips. In particular, on **every** sequence
there would be a positive measure set of ordered side pairs with a
positive length of limiting phases. This proves the test.

## 3. Rectangles using exceptional points

Assume the geometric hypothesis in §1. The set of side pairs of
rectangles on $\Gamma$ using at least one point of $K$ has area zero.
For two or more such vertices, at least one of $x,y,\sqrt{x^2+y^2}$
lies in the null distance set, which suffices by Fubini and polar
coordinates.

For exactly one such vertex put it at $P$, and write $Q,R,S$ in
geometric order around the rectangle. The side pair may be exchanged,
which preserves nullity. Work in regular scalar coordinates in
small patches about $Q,R,S$. Among the right-angle equations for
triples containing $P$ and two regular vertices, one has a nonzero
partial derivative in a regular coordinate. Indeed take the tangent
at $Q$. The gradients with respect to $Q$ of
$$
           (Q-P)\cdot(S-P),\qquad (P-Q)\cdot(R-Q)
$$
are $S-P$ and $2Q-P-R$, which are independent at the rectangle,
since the second is $(Q-P)-(S-P)$. The nonzero tangent cannot
annihilate both.

For the corresponding triple the implicit function theorem solves
for the clock of $Q$ locally using the planar point $P$ and one
other scalar clock. Both lengths are Lipschitz functions of these
variables on smaller compact patches, since the triple determines
them. The parameter subset with $P\in K$ has zero two-dimensional
Hausdorff measure. Indeed over a bounded clock interval, a ball of
radius $r$ covering part of $K$ costs $O(1/r)$ balls of radius
$O(r)$ in the product. Sum over covers with arbitrarily small sum of
radii. Countably many such patches suffice. This proves the assertion
also for a single exceptional vertex.

## 4. Four regular vertices

Use a smooth approximation converging also in local graph $C^1$
coordinates on compact subarcs of the regular part as in
[L227 §2](tipdiameter.md). The construction there needs only local
regularity for this step. Exhaust by finite families of compact regular
patches and smooth the graphs on slightly larger patches before
approximating the remaining arcs. Normalize areas by dilations tending
to one. On countably many smaller graph charts covering the regular
part choose one anchor per chart and pass to a subsequence so the
primitive at each anchor converges modulo $\pi$. Local integration
then gives uniform convergence in each compact chart to a locally
Lipschitz circle-valued primitive in graph coordinates. In particular,
any sequence of vertices limiting to a regular point in the chart
has the prescribed limiting primitive there. The traversal convergence
and injectivity ensure that the vertices eventually belong to the
corresponding patch.

Consider limits with four regular vertices and fix one small chart for
each. The first three clocks in geometric order form a null subset
of three-dimensional clock space. To see this, the middle point must
lie on the circle with the first and third points as diameter ends.
Only countably many circles can meet the middle chart in positive
clock measure, since two distinct circles meet in at most two points,
and the chart has finite clock measure. For a fixed first point each
of these circles gives at most one third point antipodal to it.
Thus for each first clock almost every third clock allows only a
null set of middle clocks. Use Fubini on the right-angle equation.

On this subset the fourth point is determined by the parallelogram
identity. Its coordinate in the fourth graph chart is a Lipschitz
function of the first three. Both side lengths and the limiting
phase are consequently Lipschitz functions of the three clocks on
smaller compact charts. Their joint image has three-dimensional
measure zero. Take the countable union over charts. Every triple
in $\mathcal P$ has a limiting rectangle on $\Gamma$ after extracting
the vertices by compactness. Those with exceptional vertices
contribute zero volume by §3 even allowing the entire phase circle.
This proves (1) under the geometric hypothesis.

## 5. Limitation of the differential equation

Where (1) holds almost everywhere, $p=-A_s$ satisfies
$p_k=\partial_s(p^2/2)$ in distributions. Even classical solutions
on the positive side can approach zero speed. For instance, on
$s>0,\ 0<k<c$ take
$$
                 A(s,k)=C-\frac{s^2}{2(c-k)} .
$$
Then $p=s/(c-k)$, $x=s+kp=cp$, and (1) holds. All these formal
rectangles have ratio $c$, with both lengths tending to zero at
fixed $k$ as $s\downarrow0$. This is a scalar example only. It
does not construct a trace or verify the spatial or phase tests.
