# Prescribed sides up to area divided by diameter

Status: Proof draft

## 1. The range

For a Jordan curve $\Gamma$ write $A$ for the area of its bounded
open domain, $D$ for its diameter, and $r$ for its inradius. For
a traversal $\gamma$ of period one set
$$
                   b=\min_t|\gamma(t+1/2)-\gamma(t)|.
$$

* **All but at most one** length in $(0,A/D)$ occur as sides of
  genuine inscribed rectangles.
* Every $0<s<\min(A/D,b)$ occurs with opposite clock signs as
  in [L282](chordcylinder.md). Every $0<s<\min(A/D,2r)$ occurs
  as well.
* If a length in $(0,A/D)$ fails, its level set in the cylinder of
  ordered pairs of distinct points has a connected component invariant
  under exchange. In particular every boundary point is an endpoint
  of a chord of this length and every interior point lies on such
  a closed chord segment.

There is no regularity assumption. The possible exceptional length is
intrinsic. These conclusions leave both its existence as an exception
and the comparison to the companion length open.

## 2. Centering the translation Hamiltonian

First use a smooth Jordan curve of area $\pi$ and assume $sD<\pi$.
Keep the record $(\theta,h)$ of L282, so $h=z\cdot e+s/2$ for
the displacement $s e$, $e=e^{i\theta}$. We claim every smooth
embedded essential circle $C$ in the cylinder with
$\int_C h\,d\theta=0$ meets the record set. No height bound is needed.

Define $v_\theta(z)=\det(e,z)$ and take an analytic periodic function
$a(\theta)$ within $\epsilon$ of
$$
             \tfrac12\left(\max_{\Gamma}v_\theta+
                                \min_{\Gamma}v_\theta\right).
$$
This is possible by continuity and trigonometric approximation.
For analytic regular $C$, start L282 §2 with
$$
   p=-s(h+a'(\theta)),\qquad H=s(v_\theta(z)-a(\theta)).
$$
This auxiliary loop in $T^*S^1$ is embedded, essential and exact.
The auxiliary quantization and summand argument of
[L228 §2](annular.md) applies without a small momentum bound.
Indeed [Asano and Ike, (6.22) and the paragraph following it](https://arxiv.org/pdf/2201.02598v4)
use an arbitrary compact exact Lagrangian. The analytic loop still
has only finitely many primitive values at zero momentum, including
the case of the zero section. No conversion back to a planar polar
chart is required.

The physical motion remains translation through $s e$ in the first
factor. The momentum after the motion is
$$
                  p'=p+s(z\cdot e+s/2+a'(\theta)).
$$
Thus projection imposes exactly the original record equation. The
function $v_\theta$ is constant along each translating trajectory.
Hence $|H|\le s(D/2+\epsilon)$ on the entire swept compact set. Use
a smooth cutoff equal to one near this set supported where
$|H|<s(D/2+2\epsilon)$, taking values between zero and one.
The oscillation is bounded by $s(D+4\epsilon)<\pi$ for sufficiently
small $\epsilon$. The nonzero self-map argument of L282 §2 now
proves the claim. Approximate a smooth $C$ by analytic ones as
there.

For a general curve use inner smooth approximations as in L282 §4.
Their areas $A_j$ tend to $A$ by exhaustion, and their diameters
$D_j$ tend to $D$. After dilation by $\lambda_j=\sqrt{\pi/A_j}$,
the required inequality is $\lambda_j^2 sD_j<\pi$, eventually true.
Use the test circle with heights multiplied by $\lambda_j$ and
pass back by compactness at fixed $s$. Therefore under $sD<A$
the compact record set contains an invariant connected component by
the separation argument of L282 §§3, 5. This step uses no clock
labeling. In particular it works for traces of positive area.

## 3. Two cylinders and one possible exceptional value

Let $X$ be the open cylinder of ordered pairs of different clocks,
and let $X_s$ be the level set of chord length $s$ there. This is
compact for $s>0$. The record map $X_s\to S^1\times\mathbb R$ is
continuous and intertwines exchange of the clocks with reversal of
records. If no rectangle of side $s$ exists, it is injective, since
two distinct chords sharing a record give a rectangle. It is then
a homeomorphism onto its image. By §2, $X_s$ has an invariant
connected component.

For clarity the cylinder $X$ has coordinates
$$
   (a,b')\longmapsto
   \big(2\pi(a+u/2)\bmod 2\pi,\ \log(u/(1-u))\big),\qquad
                     u=b'-a\bmod 1\ \in(0,1).
$$
Exchange sends the angle to its antipode and negates the height.
By the cylinder separation proof of L282 §5, **two disjoint invariant
continua are impossible** in this cylinder. Different positive
length levels are disjoint. This proves the at-most-one assertion.

If $s<b$, the half-lap cutoff gives the opposite-sign conclusion
directly from the invariant component of records, as in L282.
For any invariant connected component in $X_s$, the two coordinate
projections coincide and fill the circle. Otherwise cut at a missed
clock and order the two clocks on the resulting interval. The strict
order cannot reverse on a connected set.

Finally suppose an interior point $w$ lies on no segment of length
$s$ with both ends on $\Gamma$. Use the positive orientation.
On a pair in $X_s$ take the winding number about $w$ of the forward
arc from the first point to the second closed by the straight
segment back. This integer is locally constant by uniform continuity
and avoidance of $w$. On exchange it becomes one minus itself by
addition of the two windings. It therefore cannot be constant on
an invariant connected component. This proves the covering assertion.
Taking an incenter as $w$ rules out such a component for $s<2r$,
since a segment through it has length at least $2r$.

## 4. A check on the obstruction

For a circle the level of the full diameter consists of all
antipodal pairs and is invariant and connected. Its chord records
are injective and there is no rectangle with the diameter as a
side. This length exceeds $A/D$, so it is not an example of an
exception in the asserted interval. It illustrates why the two
involutions alone cannot settle an invariant level.
