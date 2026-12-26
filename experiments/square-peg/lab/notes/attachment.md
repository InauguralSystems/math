# A47 · A square-free Jordan arc with unbounded signed areas at its endpoint

Status: Proof draft

We construct a Jordan arc with no inscribed square whose signed areas on smooth subarcs of arbitrarily small diameter are unbounded. The construction works at the end of **any** compact square-free Jordan arc ending in a straight segment. It can be confined to an arbitrarily small neighborhood of that end. Its tail is not Liouville regular.

## 1. Keeping an attachment away from old squares

Let $K$ be a compact square-free Jordan arc ending at $p$ with a nontrivial terminal straight segment. Write $K_0$ for the portion up to and including the start of this segment. Set $d=\operatorname{dist}(p,K_0)>0$, let $J$ be the positive quarter turn, and consider the completion set
$$
 T=\{A+C-B:\ A,B,C\in K,\ C-B=J(B-A),\
      \{A,B,C\}\cap K_0\ne\varnothing\}.
$$
The conditions define a closed subset of a compact triple product, so $T$ is compact. It contains $K_0$ by the constant triples. It misses $p$ because any nonconstant triple with completion $p$ gives a square on $K$.

Choose
$$
 0<\eta<\min\{d/5,\operatorname{dist}(p,T)\} . \tag{1}
$$
Append a Jordan arc starting at $p$, contained in $B(p,\eta)$, meeting the old terminal segment only at $p$ and forming no square with that segment. Then the concatenated arc is simple and square-free. Indeed a new square must involve $K_0$. If at least two of its vertices are new its diameter is below $2\sqrt2\,\eta$, whereas reaching $K_0$ from a new point requires distance at least $d-\eta$. If exactly one is new, this point is the completion of the other three taken in the appropriate cyclic order. That contradicts (1).

The [finite checker](../ATTACHMENT.md) computes both distances for polygonal input. In particular it includes completions in the relative interiors of segments, which can be closer than the completed vertices of the parameter polytopes.

## 2. A step with an arbitrarily large area

Take the spiral of [A46](lacunary.md) with $M=10$, $k=1$. In complex notation let $e$ be the unit vector from $p$ back along the terminal segment. With $3\lambda<\eta$ append
$$
 w(t)=p+\lambda e\big(z(t)-z(0)\big),\qquad 0\le t\le2\pi N .
$$
The old terminal segment lies on the image of the exterior ray. The new piece lies strictly inside the prescribed ball and satisfies all of §1, for **every** positive integer $N$. The signed area of its closure by a straight chord is greater than $\pi N\lambda^2$ by A46. The scale can be fixed before the turn count.

Finish with a sufficiently short straight continuation tangent to the new spiral at its free end, staying in the same open ball. Here is why this can be done. On a terminal parameter window of the smooth spiral all forward tangent directions lie strictly in a cone of half-angle below $\pi/4$ about the final tangent. The same holds on the continued window, hence for all its forward chords by integration. This gives injectivity there and excludes squares, which need perpendicular chords. The compact earlier portion stays a positive distance from the tip of the spiral. If arbitrarily short extensions gave a square meeting that earlier portion, a convergent subsequence of its vertices would give a square before the extension. Indeed one point lies on the extension so the limiting diameter would be positive. This also excludes any nonlocal intersection for sufficiently short extensions.

## 3. A countable concatenation

Start, for example, with one nontrivial segment $K_1$. At stage $n$ let $p_n$ be the tip of $K_n$ and choose $\eta_n$ as in (1). Require $\eta_1$ below any prescribed tolerance and $\eta_{n+1}<\eta_n/4$. Use §2 with $\lambda_n<\eta_n/6$ and $N_n\lambda_n^2\ge n$, keeping the whole added piece, including its short terminal segment, inside $B(p_n,\eta_n/2)$. Call the result $K_{n+1}$.

Parametrize the successive additions on intervals of geometrically decreasing duration. The tips converge to a point $p_\infty$, and the entire continuation from $p_n$ onward, including the limit, stays in $B(p_n,\eta_n)$ by the geometric series. The extended map is continuous and injective. In fact every earlier point belongs to the portion before the final segment at all sufficiently late stages, so (1) separates it from the limit. The same argument for triples excludes any square through $p_\infty$. Its other three vertices would be on that earlier portion at a late finite stage, forcing $p_\infty\in T_n$ contrary to (1). Any other square would already be finite-stage.

## 4. Failure of regularity

For each added spiral the integral of $y\,dx$ differs from the integral on the forward chord by the negative of the signed area after straight closure. This follows from $\tfrac12(x\,dy-y\,dx)+y\,dx=d(xy)/2$. The forward chord contribution tends to zero since the whole arc is bounded and the spiral diameters tend to zero. The absolute values of the integrals on the spiral pieces therefore tend to infinity.

A Liouville primitive on any tail would agree in increments with the ordinary integral on each smooth open spiral piece by [Asano–Ike, Lemma 6.2](https://arxiv.org/abs/2609.11598v3), hence up to the two ends of each piece by continuity. This contradicts continuity at $p_\infty$. Taking the initial arc to be a segment gives an example of zero planar area, smooth except at a countable set of joins and the terminal limit.

This excludes a possible local approach to the square peg problem. Even unbounded signed areas on shrinking pieces of a **single square-free open arc** are possible. The construction gives no square-free closed curve.
