# A connected set of records with a topological or area obstruction

Status: Proof draft

## 1. Result

Let $\Gamma$ be a Jordan curve of trace area zero and diameter $D$.
For a fixed $0<s<D$ put
$$
 M_s=\{(\theta,h):V,R\in\Gamma,\ R-V=s e^{i\theta},
                         \ h=\tfrac12(V+R)\cdot e^{i\theta}\}.
$$
Area in this cylinder is measured by $d\theta\,dh$. Compactify the
cylinder to a sphere by adding the two poles. The reversal is
$J(\theta,h)=(\theta+\pi,-h)$.

**At least one connected component of $M_s$ has one of the
following three properties.**

* It has positive area.
* Its complement in the sphere has at least three domains.
* It is invariant under $J$.

Thus outside an at most countable set of lengths, the following
test suffices for an inscribed rectangle with one side $s$.
$$
            \boxed{\quad\text{Each component of }M_s
                              \text{ has area zero.}\quad}         \tag{1}
$$
In particular one can use nullity of $M_s$ itself. This conclusion
does not require the summability of the box counts in
[L295](chordboxes.md). Even the union of uncountably many null
components need not be null.

More precisely the exceptional lengths in this statement lie in
$T\cup\{w\}$, with $T$ from [L293 §2](chordmesh.md) and $w$ from
[L287 §2](chordmedian.md). Indeed if the side is missing, the
record map on the clock level $X_s$ is an equivariant homeomorphism
onto $M_s$. Two distinct equal records would give the rectangle.
An invariant component therefore requires $s=w$. The second
alternative requires $s\in T$ by Alexander duality, since the
number of complementary domains is detected by the first Čech
cohomology of the component. The first alternative violates (1).
This proves the deduction from the three properties.

## 2. Selecting the component

Normalize the area enclosed by the curve to $\pi$. This does not
change nullity or the complementary-domain counts. Use the ordinary
positive sheaves $W_j$ of [L298](chordtime.md) on the angular
circle with real translation variable. We need three facts proved
there.

1. Each $W_j$ has compact support in space and time. All its nonzero
   covectors have positive time entry.
2. These objects are Cauchy in interleaving distance, and for some
   $b>0$ all late translation lifetimes are at least $b$. Here a
   lifetime is the infimum of the positive shifts at which the
   natural translation map vanishes.
3. Their reduced microsupports eventually lie in every neighborhood
   of $M=\{(\theta,-s h):(\theta,h)\in M_s\}$. This follows from the
   smooth record inclusion by compactness of the two clocks, with
   no escape to infinite momentum.

By the [splitting argument](recordsplit.md), there exist direct
summands $P_k$ on a subsequence with lifetimes at least $b$ whose
reduced microsupports eventually lie in every neighborhood of a
**single connected component** $C$ of $M$. The argument separates
disjoint compact groups of records by varying their time coordinates
independently. On a finite rectangle of these two coordinates the
two lower edges give a direct sum because the lower left stalk is
zero. The isomorphism holds for sheaves, hence the lifetime of the
sum is the maximum of the lifetimes. Refine finite clopen partitions
of $M$ to select the component. No claim that the components are
open is needed.

## 3. Testing its area and topology

If $C$ has area zero and at most two complementary domains, the
[annular return argument](recordreturn.md) shows it separates
the poles, and its lower domain $U_-$ has signed area zero. In the
momentum coordinate $p=-sh$ this means
$$
              |U_-\cap\{|p|\le R\}|-2\pi R=0                    \tag{2}
$$
for a band containing $C$ in its interior. Here are the main steps.

With one domain the component has disk neighborhoods of arbitrarily
small area. Displacing the disk after straightening it bounds the
summand lifetime by a quantity tending to zero. With two domains
there are annular neighborhoods of arbitrarily small area. If the
poles are on the same side, straighten to a round annulus in a
cotangent chart on the line and use the harmonic oscillator. If
they are separated, straighten to a horizontal band and translate
once around the angular circle. After these motions the object
returns up to a cohomological shift. The restricted Hamiltonian
oscillation estimate compares the summand with a translate of
itself at cost tending to zero. The translation tends to the
signed area, or in the round case to the area of the bounded disk
side up to sign.

The latter area is positive. Any nonzero limiting translation
leads to a contradiction. Iterate a fixed number of times large
enough to leave the time support of **one fixed approximation**.
The Cauchy comparisons allow the prescribed translation of the
summand to factor through that approximation and its distant
translate, whose supports are disjoint. This would kill the
translation map below the lower bound $b$. In particular there
is no requirement of uniformly bounded time supports of $W_j$.
This proves (2).

Finally reversal in the rescaled coordinates is
$(\theta,p)\mapsto(\theta+\pi,-p)$. It takes $C$ to a component
of $M$ with the same properties, since the two sides of $C$ have
opposite signed areas by nullity. Two distinct such components are
impossible. Their lower domains would be strictly nested with
positive area difference, as in [L295 §4](chordboxes.md).
Consequently $C$ is invariant. Passing back to $(\theta,h)$
proves the assertion of §1.

## 4. Bounds using Hausdorff measure of the product

Put $P=\Gamma\times\Gamma\subset\mathbb R^4$ with its spatial
Euclidean metric, and write $d=\dim_{\rm H}P$. Then the missing
side lengths have Hausdorff dimension at most
$$
                        \min(1,d-2).                             \tag{3}
$$
In particular $d$ may be bounded by twice the **lower** box
dimension of $\Gamma$. At the critical exponent,
$\mathcal H^3(P)=0$ suffices for almost every side. If $P$ has
$\sigma$-finite $\mathcal H^2$, there are at most countably many
missing sides. The same countability conclusion holds when the
trace is covered by countably many Lipschitz images of bounded
intervals, since the products of two such images have finite
$\mathcal H^2$. These product conditions also imply trace nullity
whenever they imply $d<4$, by the product formula for Lebesgue
measure.

Here are details. Write $P_s=\{(V,R)\in P: |R-V|=s\}$.
For $s$ bounded away from zero the spatial record map is Lipschitz
on $P_s$, uniformly on that range. Thus outside the countable
exceptions every missing length has $\mathcal H^2(P_s)>0$.
Disjointness of these compact levels proves the $\sigma$-finite
claim. Also $d\ge2$ since projection onto a diameter line in
each factor covers a square. To bound $d$ from above using
a lower box dimension, square a sequence of mesh covers realizing
the lower limit.

For (3) it suffices to consider $d<3$. The sets of lengths
$$
                B_{a,k}=\{s\in[a,D]:|M_s|\ge1/k\},
                \qquad a>0,\ k=1,2,\ldots
$$
are compact. Indeed record sets eventually lie in every open
neighborhood of the record set at the limiting length. If one such
set has dimension greater than $t>d-2$, take a probability measure
$\mu$ on it with $\mu(I)\le C|I|^t$ for intervals by Frostman's
lemma. Cover $P$ by balls of diameters $\delta_i$ with
$\sum_i\delta_i^{2+t}$ arbitrarily small. Each ball contributes
a record set of area at most $C_a\delta_i^2$ at a fixed length,
and only for lengths in an interval $I_i$ of size at most
$\sqrt2\,\delta_i$. Integrating the cover bound gives
$$
             1/k\le C_a\sum_i\delta_i^2\mu(I_i)
                         \le C'_a\sum_i\delta_i^{2+t},
$$
a contradiction. Take a countable sequence $a\downarrow0$.
For $\mathcal H^3(P)=0$ take ordinary length in the same estimate
with $t=1$. No Frostman measure is then needed.

These estimates concern one freely oriented side. They do not
prescribe its companion. The proof leaves open the positive-area
component case and the exceptional lengths in §1.
