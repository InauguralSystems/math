## A single fixed curve defeats all three readings

This example uses a continuous rotation depending on radius. The closed curve never changes during the scale test. Its marked squares occur in the correct traversal order and all have isolated transverse contacts.

Start with the lower half-disk of radius 64. Replace its diameter by its image under

\[
 T(0)=0,\qquad T(z)=z\exp(i f(\log|z|)).
\]

The radius is unchanged, and negating f gives the inverse. At zero continuity in both directions follows from preservation of radius. The map is an orientation-preserving plane homeomorphism, by interpolation from zero phase. It is the identity outside radius 6. This proves simplicity without any numerical intersection search.

Take scale \(s=8^{-m}\) for \(m=0,1,\dots\). In each band from \(.75s\) to \(6s\), prescribe three independent choices
\(k\in\{0,1\}\), \(q\in\{-1,1\}\), \(x\in\{-1/4,0,1/4\}\).
Repeat all twelve combinations periodically. The code uses k as the low bit, q as the next sign and x as the slowest choice. Use the same A, B, C, D as in the two-square construction. Their radii obey

\[
 5>|B|=\sqrt{18+x^2/2}>|D|=\sqrt{8+x^2/2}>|C|=\sqrt{1+x^2}.
\]

Specify f and its derivative with respect to log radius at these knots. All arguments in the table use principal values.

| Radius divided by s | Phase | Derivative |
|---:|---|---:|
| .75 | 0 | 0 |
| \(|C|\) | \(\arg C+2\pi k\) | 0 |
| \(|D|\) | \(\arg(-D)+2\pi k\) | 0 |
| \(|B|\) | \(\arg B+2\pi k\) | q |
| 5 | 0 | 1 |
| 6 | 0 | 0 |

Use cubic Hermite interpolation in log radius. The bands meet exactly at their endpoints with zero phase and derivative. Only finitely many templates repeat, so the log derivative is uniformly bounded. Each arm has bounded speed in radial coordinates, \(\sqrt{1+(f')^2}\), and hence finite length. The contacts are smooth to first order even though the tangent at the accumulation point need not exist.

On the positive half of the original diameter we travel inward through \(sA,sB,sC\). On the negative half we travel outward through \(sD\). The side is \(s\sqrt{((5-x)^2+1)/2}\). The disk reading about the tip is \(5xs^2\).

**Winding.** During the first chord motion the moving starting radius is greater than the fixed terminal radius. During the second motion the moving terminal radius is at most \(s|D|<s|B|\). At all times the chord can thus be factored as minus its starting point times a complex number with positive real part. The total turn is

\[
 \arg B+2\pi k+\arg(1-D/B)-\arg(1-C/A).
\]

At \(x=0\) the three principal terms sum to \(\pi/4+\arctan(2/3)+\arctan(1/5)=\pi/2\). This identity persists by continuity over the x interval because the difference from a quarter turn is an integer multiple of \(2\pi\). The extra turns are exactly k.

**Isolation.** Use local log-radius coordinates increasing in the traversal direction. Divide the four velocity vectors by s. They are
\[
 -5(1+i),\quad -B(1+iq),\quad -C,\quad D.
\]
Writing the original real residuals in that order, the determinant divided by \(s^4\) is

\[
 \begin{cases}
 \tfrac52(x^3-9x^2-14x-24),&q=1,\\
 -\tfrac52(x^3-9x^2+86x-24),&q=-1 .
 \end{cases}
\]

The first is negative throughout \([-1/4,1/4]\) and the second positive. The largest possible positive linear contribution to the second polynomial inside parentheses is 21.5, still too small to offset the constant. Thus all designated squares are transverse. In particular the original disk reading can change sign continuously while the local sign remains fixed.

All twelve combinations occur at arbitrarily small scales on this one curve. For the two nonzero choices of x this includes all eight combinations of three binary readings. The exact formula proves recurrence. The program independently checks 48 marked contacts using the actual interpolated curve, including a numerical chord walk and finite differences. The largest relative square residual was below \(1.6\cdot10^{-15}\). They are designated contacts, not a complete enumeration of this infinite example.

## What any individual invariant can and cannot certify

**Claim.** Every marked Jordan-curve and square pair admits a continuous deformation through such pairs at positive scales to a collapsing marked square on a simple limiting curve. The local curve near each vertex can be carried by similarities. Thus any discrete reading constant under such deformations has its original value arbitrarily close to collapse. This applies to the entire marked history if that history is invariant under these deformations.

**Expose a segment.** Put the original Jordan curve strictly inside a large square. By Jordan–Schoenflies and the planar annulus theorem the closed region between them is an annulus. Choose an arc of the inner boundary missing the four vertices. Choose annulus coordinates so the corresponding outer arc is the central part of the bottom edge of the large square. Such boundary parametrizations can be arranged by interpolating increasing lifts on the circle. In annulus coordinates replace the inner arc by the other three sides of the strip over it up to height t for \(0\le t\le1\). This is a simple deformation. Allocate time to those sides in proportion to their lengths in strip coordinates. The original marked neighborhoods are unchanged. The resulting curve has an exposed horizontal foot, with all other points strictly above its supporting line except the two endpoints.

**Shrink the marked part.** Normalize the foot to \([-1,1]\times\{0\}\) and call the retained upper arc \(U:[-1,1]\to\mathbb R^2\), with endpoints \((\pm1,0)\) in the corresponding order. Grow the three lower sides of a rectangle in place of the foot until the lower boundary reaches height \(-1\). Now define its upper boundary by

\[
 T_\lambda(t)=
 \begin{cases}
 \lambda U(t/\lambda),& |t|\le\lambda,\\
 (t,0),&|t|\ge\lambda .
 \end{cases}
\]

One may reverse the parameter to follow the desired orientation. For every positive \(\lambda\le1\) this is simple and retains the square scaled by \(\lambda\). At zero take the straight top. The uniform error from that top is at most
\(\lambda\sup_{|u|\le1}|U(u)-(u,0)|\). All four marked times converge to the same point. The limit is the ordinary rectangle. If the original root is isolated, its isolating neighborhoods scale with it and retain their local degree at every positive stage.

**Scope.** The statement concerns individual markings and readings invariant along their deformations. An additional fixed distance requirement, a label allowed to change at an explicitly tracked boundary, a statistic of many solutions, or a guarantee that *some other* square survives has a different hypothesis. Nothing here rules these out. The general square peg problem is unresolved by these tests.

## References and provenance

* [Hugelmeyer, Inscribed Squares and Relation Avoiding Paths, section 2](https://arxiv.org/pdf/2301.01340). The smooth order-type parity argument.
* [Matschke, On the Square Peg Problem and Its Relatives, section 2](https://arxiv.org/pdf/1001.0186). Bordism and isolating a region away from collapse.
* [Cairns, An Elementary Proof of the Jordan–Schoenflies Theorem](https://www.math.stonybrook.edu/~mlyubich/Archive/Topology/Jordan.pdf). The planar homeomorphism used in the deformation.
* [Ananthakrishna et al., Topological Manifolds, Theorem 12.1](https://www.maths.gla.ac.uk/~mpowell/topological-manifolds-lecture-notes.pdf#page=66). Annulus theorem. The collar assumption in dimension two follows here from Jordan–Schoenflies.
* [Jandhyala, Inscribed rectangles at the quadratic variation threshold and on distorted spirals](https://hexagonmath.org/2612.02851v1). Background for the previous spiral's phase construction. Its submission record says the work was primarily AI-generated and had no human verification. The tests here use explicit formulas and do not rely on its theorems.

These arguments are proof drafts and reproducible checks. No priority claim or peer review is implied.
