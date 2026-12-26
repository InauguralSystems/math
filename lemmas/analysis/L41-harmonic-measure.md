# L41 · Winding and harmonic measure on both sides of a curve

Status: Proof draft

Depends on: L38, L40

## Statement

Let $\Gamma$ be a Jordan curve. Give it the parametrization by cumulative harmonic measure from a fixed interior point, or by the average of this measure and exterior harmonic measure from infinity. Write $\omega(h)$ for the maximum displacement over shorter circular parameter distances at most $h$, with period one. If
$$
 \int_1^\infty \omega(e^{-t})^2\frac{dt}{\sqrt{t}}<\infty,
$$
then $\Gamma$ is Liouville regular and inscribes rectangles of every similarity class. In particular $\omega(h)=O((\log(1/h))^{-a})$ with $a>1/4$ suffices.

## Argument

Join two points in a common annulus by the conformal image of a random broken line in the disk. Close large excursions outside the annulus by circular arcs. This bounds the net angular change by an integral of inverse distance on an enlarged band. Averaging over the two endpoint sets and using Cauchy–Schwarz bounds the change by a constant times the square roots of the logarithms of the reciprocal harmonic measures, plus a constant. To use both sides, connect the interior and exterior paths at a remote boundary point.

The modulus controls how much parameter time lies near either angular extreme. The resulting angular bound is summable as in L38 under the displayed condition. The same two-set estimate can also be applied to the fixed-center sums of L40.

## Scope

If a square-free Jordan curve existed, then for infinitely many $k$, writing $r_k=2^{-k}\operatorname{diam}\Gamma$, there would be a single subarc of diameter at least $r_k/8$ with both harmonic measures at most
$$
 4\exp\left(3-\frac{1}{65536\,k^4r_k^4}\right).
$$
The proof does not exclude such subarcs. The modulus assumption concerns the specified parametrizations.

[L196](L196-quartermodulus.md) gives a curve attaining the logarithmic exponent $1/4$ without Liouville regularity for both clocks. The exact normalized limit 2 is for the interior clock. The curve still has squares.

[Full argument, A18](../../experiments/square-peg/lab/notes/modulus.md) · [Build the review volume](../../experiments/square-peg/lab/README.md#build-the-review-pdf)
