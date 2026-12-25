## Two ways to extract a bit from a square

Throughout let \(\gamma\) be any counterclockwise Jordan traversal. Identify the plane with the complex numbers. Use the original square equations

\[
 \Phi=(A+C-B-D,\ i(B-A)-(D-A)).
\]

Real coordinates are taken in the order real, imaginary for the first equation, then real, imaginary for the second. Coordinates of a labeled square are its four forward traversal times, in geometric order. The label matters when defining a sign.

### A. Local degree distinguishes the two spiral branches

At an isolated solution take the sign of \(\det D\Phi\) when the curve is differentiable there and the determinant is nonzero. More generally the local Brouwer degree of the four real equations is an integer on an isolating neighborhood. The sign of a nonzero degree gives a binary choice even for a merely continuous traversal. Degree zero supplies no sign. With several roots, a group's degree need not be a sum of independently defined signs unless the roots are isolated.

For the cyclic shift \(R(A,B,C,D)=(B,C,D,A)\) the target changes by

\[
 (u,v)\longmapsto(-u,iu-iv).
\]

This complex linear transformation preserves real orientation. The four-cycle on the input times reverses orientation. Hence the degree flips sign once per label shift. Opposite choices A and C give the same sign. A nonzero degree at an isolated square therefore **selects a diagonal** intrinsically. Calling one sign positive on the unmarked square would still require a convention naming one diagonal first. On the circle a continuous diagonal choice on the whole family is impossible. Rotating the square by a quarter turn returns the geometric square with the two diagonals exchanged.

**Replaying the original test.** We recomputed both branches of \(z(t)=t^{-1/2}e^{2\pi it}\) in the same specified cells, with A earliest, C latest on the arm. These are out of traversal order. The four batches overlap and their counts must not be added as distinct geometric squares.

| Scale | Pairs checked | Signs for negative / positive branch | Pairs with equal labeled chord reading |
|---:|---:|---|---:|
| 50 | 27 | − / + | 27 |
| 100 | 216 | − / + | 216 |
| 500 | 27,000 | − / + | 27,000 |
| 1,000 | 216,000 | − / + | 216,000 |

There is a reason for the sign match. Here is the orientation calculation, conditional only on the indicated simple-root and contraction bounds for the original cells. Normalize by A, so the corners are \(1,B,C,D\), and put \(s_j\) equal to their squared radii. Multiplication of both complex residuals by A has positive real determinant at the root. Write

\[
 G=1+s_3-s_2-s_4,\quad y=(s_2-s_4)/2,\quad
 x=\pm\sqrt{s_3-y^2}.
\]

Predict \(C'=x+iy\), \(B',D'=(1+C'\pm i(1-C'))/2\), with upper sign for B. Use residual coordinates \((-G,\theta_B-p_B,\theta_C-p_C,\theta_D-p_D)\), where the p's are predicted angles in turns, with continuous lifts near a solution.

To compare normal orientations, hold the actual C fixed and vary B and D. The original residual has positive real determinant on these variations because it is invertible complex linear. The change from the four Cartesian coordinates to \((-G,y,\theta_B,\theta_D)\) is positive. Indeed ordinary squared polar coordinates are positive, collecting the two radii makes one swap, and replacing them by their sum and half-difference has negative determinant. The predicted phase of C has derivative \(1/(2\pi x)\) in y at fixed \(s_3\). In the listed residual order the new normal determinant therefore has sign x. Both systems vanish on the same regular square manifold locally, so this compares their orientations for any transverse traversal.

In the original variables let \(t_1=Nu\), \(t_j=t_1+k_j+e_j\) for \(j=2,3,4\), with integer k and fractions e. Set \((a,b,c)=(k+e)/N\). Then

\[
 -G=\frac{(b-a-c)u^2-2acu-abc}{(u+a)(u+b)(u+c)} .
\]

This has positive u derivative at its positive zero in the tested cells. The substitution from times to \((u,e)\) has positive determinant. Eliminating u leaves the phase residual \(e-p(e)\), with constant integer lifts understood. The bound \(\|Dp\|_\infty<13/N<1\) from the earlier spiral calculation gives \(\det(I-Dp)>0\) by interpolation from the identity. Therefore the sign of the original determinant equals the sign of x. The archive includes the original bounds and computation for inspection. The new numerical sign check directly uses the original equations.

### B. A chord history defined without differentiation

For an ordered square follow the chord from AC to BD in two moves. Slide A to B along the curve while keeping C fixed. Then slide C to D while keeping B fixed. The chord vector never vanishes. Record its continuous angular change. Because the final chord is a positive quarter turn of the initial chord, the extra turns

\[
 k=\frac{\Delta\arg-\pi/2}{2\pi}
\]

form an integer. This works with arbitrarily rough curves. It is independent of speed. It is unchanged through a continuous labeled family of noncollapsed ordered squares.

For cyclic invariance take a continuous real argument \(\alpha(a,b)\) of \(\gamma(b)-\gamma(a)\) on the simply connected strip \(a<b<a+1\). Simultaneously adding one to both times increases the argument by \(2\pi\). For a circle this follows directly. Deforming through embeddings preserves the degree on the chord cylinder. One construction uses images of concentric circles under a Riemann map with the Jordan boundary extension, normalizing at zero. An increasing reparametrization is isotopic to the identity. Reversing a chord twice has this same increment, so

\[
 \alpha(b,a+1)=\alpha(a,b)+\pi .
\]

With \(a<b<c<d<a+1\), the chord change is \(\alpha(b,d)-\alpha(a,c)\). Starting one vertex later makes the new change \(\pi\) minus the old one. Thus \(k\mapsto-k\). **Both \(|k|\) and its parity are well defined for unmarked ordered squares.** The bit requires no observer point and survives singular solutions so long as the marked square remains distinct. On the space of solutions for a fixed continuous deformation it is locally constant. This follows by uniform continuity on the compact chord paths, each bounded away from zero.

**Why it missed the original pair.** For the earlier out-of-order squares we use the fixed A labeling and the same strip lift, taking both endpoints of each chord in forward order by adding one lap when necessary. We do not assert cyclic invariance of this convention outside the ordered case. For inward spiral times \(t_i<t_j\) the chord direction lifts to

\[
 2\pi t_i+\pi+\arg(1-z(t_j)/z(t_i)).
\]

The last argument is principal because the ratio has modulus less than one. Reverse a chord by adding π. With the tested phase ranges this gives \(k=k_2\) if B precedes D and \(k=k_4+1\) otherwise. Indeed for B first, its fraction lies in \((0,.35)\), and the two argument corrections differ by less than half a turn. For D first, its fraction lies in \((.65,1)\) and the reversal adds a half turn. In each case only one integer is possible. The sign of x does not enter.

### What parity can still do

Along a smooth isotopy of smooth regular embeddings, sufficiently small ordered squares are excluded uniformly. Otherwise four converging parameters would cluster, and all local chords there would be nearly parallel to a single tangent line, contradicting the right angle. This is the compactness behind the usual parity argument. Because the history reading is locally constant on the compact set of exact solutions in the isotopy, the argument applies separately to each \(|k|\) class. A noncircular ellipse has its unique square with \(k=0\). Thus a generic smooth curve has odd ordered count in \(|k|=0\) and even count in every other class. This is a refinement of the standard order-type argument, using the same compactness condition. In a limit with no uniform tangent control that condition is precisely what can fail.

There is also a signed result on an embedded smooth line which is straight outside a compact set, during an isotopy from the straight line supported in a common compact set. Count only squares ordered along the line, with A earliest. The heights are bounded, hence so are the sides, and any square must meet the altered part. The ordered time tuples stay in a compact region and away from collisions by the same tangent argument. Apply ordinary signed degree, with one fixed time order, separately to each integer k. The straight line has no square. Each signed sum must therefore be zero. The polygon experiments verify the corresponding cancellations directly without requiring a smooth isotopy of those polygons.
