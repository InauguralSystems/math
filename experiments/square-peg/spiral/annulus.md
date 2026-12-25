## What follows from separation alone

Here squares are directed by a counterclockwise geometric side. On a counterclockwise Jordan traversal consider a compact connected component E of directed square solutions that separates the ends of the open cylinder of directed chords. No labeling invariance is assumed in the argument below.

**Order lemma.** Every square in E is encountered in counterclockwise geometric order by the traversal.

The first time coordinate on E has no real lift. One elementary justification is to approximate E from outside by arbitrarily small polygonal neighborhoods. Each contains an essential closed polygonal walk, since it separates the ends. For instance separate its two boundary circles by a finite polygonal union containing E in its interior, then use the boundary of the lower complementary domain. At least one cycle has nonzero winding. A real lift on E would extend to a neighborhood by extending its real values and correcting the small angular error continuously. This would rule out all such walks.

All the other vertex times on E also have no lift, since the forward gap from the first time to any of the others is a continuous real function with values in \((0,1)\). Thus every labeled vertex visits every curve point. All vertex times are continuous by the inverse of the Jordan parametrization. The order of any three distinct times is fixed on E.

For \(a<b<a+1\) lift the argument of \(\gamma(b)-\gamma(a)\) to a real angle \(\alpha(a,b)\) on this simply connected strip. Its increment under \((a,b)\mapsto(a+1,b+1)\) is \(2\pi\), since chord direction has degree one. This degree follows by deforming a circle through embeddings to the curve, for instance using concentric circles under a normalized Riemann map with the Jordan boundary extension. Any orientation-preserving reparametrization is isotopic to the identity. Chord reversal changes the angle by a constant odd multiple of π. Reversing twice gives the increment just computed, so \(\alpha(b,a+1)=\alpha(a,b)+\pi\).

Take three of the four labels in their traversal order \(a<b<c<a+1\). Form the angles

\[
 \beta_A=\alpha(a,c)-\alpha(a,b),\quad
 \beta_B=\alpha(b,a+1)-\alpha(b,c),\quad
 \beta_C=\alpha(c,b+1)-\alpha(c,a+1).
\]

They descend to continuous real functions on E, since changing all lifts by one leaves the differences unchanged. They sum to π. Each vertex in turn can be placed on a support line of the entire curve. At that position all outgoing chords from that vertex lie in one closed half-plane, and their arguments stay in a single interval of width π on the connected chord fan. Thus the corresponding β lies strictly between \(-\pi\) and π since the triple is noncollinear. It remains in that interval throughout E, as hitting an endpoint would imply collinearity. The sines of the three angles have the same sign, the orientation of the triangle. Their sum as angles is π, so all three angles must be positive. This proves the orientation claim for each triple, hence the order lemma.

**What this leaves open.** Advancing to the next geometric label defines a homeomorphism R on the solutions. In directed diagonal coordinates \(R^2\) swaps the two endpoints, interchanging the ends of the cylinder. This only concerns a map on the solution set in side coordinates. A component need not be shown invariant just by proving that its relabeled component also separates. The previous uniqueness argument was conditional on half-turn invariance. This note establishes the traversal order without that extra condition. It gives no proof that \(R^2E=E\) in general.

## Sources and scope

* [Asano and Ike, The Rectifiable Rectangular Peg Problem, v5, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/2412.21057). Smooth Jordan approximations and locally uniformly convergent running primitives suffice. Normalizing the area to π is a step in the proof.
* [Asano and Ike, Liouville regular Jordan curves, Lemma 6.2 and Theorem 6.3](https://arxiv.org/abs/2609.11598). The power-law spiral lies at the logarithmically divergent threshold. Passing from turns to radians changes only a constant scale here.
* [Jandhyala, Inscribed rectangles at the quadratic variation threshold and on distorted spirals](https://hexagonmath.org/pdf/2612.02851v1#page=4), especially the exact example on page 4, Lemma 2.3 and the phase boxes of section 9. The [submission record](https://hexagonmath.org/2612.02851v1) identifies this as primarily AI-generated without human verification. The explicit count, bounds and contraction argument here are supplied in full so that they can be checked separately.
* [Li and Pan, Rectangular Pegs on Jordan Curves of Finite p-Variation](https://arxiv.org/abs/2609.04918). This alternative applies only after establishing the Jordan hypothesis.
* [Greene and Lobb, Jordan curves inscribe a positive measure of rectangles, Corollary 2.2](https://arxiv.org/pdf/2604.17116). A positive measure of admissible angles need not contain a prescribed single angle.
* [Hugelmeyer, Inscribed Squares and Relation Avoiding Paths](https://arxiv.org/pdf/2301.01340). Background on the directed-side formulation and parity by order type.
* [Carathéodory boundary extension, Theorem 22.2](https://www.mat.univie.ac.at/~armin/lect/advanced_complex_analysis.pdf#page=62). Used in the chord-degree justification.

The analytic arguments here are proof drafts. The validations concern the formulas, inequalities and indicated numerical cells. They do not formally verify the mathematical deductions or resolve the general square peg problem.

