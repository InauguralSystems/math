# Thin rectangles accumulate at every failure of local Liouville regularity

Status: Proof draft

## 1. A local statement

Let $\Gamma$ be a Jordan curve of trace area zero and let $x$ be a point having **no Liouville regular arc neighborhood** on $\Gamma$. For every open subarc $U$ containing $x$, either $U$ inscribes a positive square or the following holds.

For all $d,\tau>0$, a set of **positive measure of diameters** in $(0,d)$ admit a rectangle with all four vertices on $U$ and acute angle between the diagonals in $(0,\tau)$. The two short sides can be required to lie one on each of two fixed disjoint closed subarcs inside $U$, chosen after $U,d,\tau$.

A hypothetical square-free Jordan curve is null and has at least one such point $x$. Otherwise take a finite partition into Liouville regular pieces by compactness, then apply the concatenation and square results cited in [L51 §2](depth.md). Thus a sufficient test for a square is to rule out this local abundance near each possible singular point. The result does not require two rectangles at the same diameter.

## 2. Where to look for a minimum

Suppose $U$ inscribes no square. Shrink about $x$ so that the entire arc has diameter below $d$. If on each of the two outgoing arms distance to $x$ is nondecreasing near the start, [L37](fibres.md) applies there. Squared radius has bounded variation and every level is a clock interval or a single point. An injective circular piece spans less than one turn, so the equal-radius spread is bounded by one. Normalize each arm separately. Both are Liouville regular, hence so is their concatenation, a contradiction.

On one arm, parameterized from zero at $x$, distance $r$ to $x$ therefore has descents arbitrarily near zero. There exist pairwise disjoint compact clock windows tending to zero on which the minimum is strictly below both endpoint radii. Indeed inside any initial segment choose a descent $r(a)>r(b)$ with $a<b$ so early that $r(b)$ is below the positive radius at the end of the segment. Take the window from $a$ to that end and repeat strictly before $a$.

Choose a connected component of the minimizing set on each window. Its trace is a point or an arc of a circle centered at $x$. There are two cases.

## 3. A component shorter than a semicircle

If any chosen component spans less than $\pi$ radians, take a compact subwindow $Z$ around it with endpoint radii strictly larger than the minimum and with all directions from $x$ in one open semicircle. Such endpoints exist arbitrarily close to the ends of the component by its maximality. Other minimizers inside the subwindow do no harm.

On a small open arc about $x$ disjoint from $Z$ put
$$
                         g(y)=\min_{z\in Z}|y-z|.
$$
All endpoint inequalities persist there. The coordinates $(g,y_2)$ are bi-Lipschitz on a plane box about $x$, as in [L260 §4](densepair.md). Orient the first axis to have strictly positive projection along every direction from $Z$ to this box, shrinking by compactness.

If $g$ has a minimum strictly below both ends on some compact subarc $A$ of this small arc, then $A\times Z$ has a minimum of distance strictly below its whole boundary. [L261](peakbands.md) supplies the required positive measure of diameters with the angle as small as required. By taking the angle below $\pi/2$ the short sides join the corresponding ends of the two diagonals.

Otherwise $g$ is monotone on either side of a maximum on a compact neighborhood of $x$. The chart and the join argument of L261 §5 give a controlled neighborhood in the sense of L260 §3. This implies local Liouville regularity. Indeed restrict the contour approximations of L51 §§2–3 to a smaller closed interval containing $x$ in its interior. Their primitive increments on shrinking clock intervals tend uniformly to zero by the winding comparison there, control on the original patch and the vanishing chord term. Normalize at one end and extract a uniform limit by Arzelà–Ascoli, giving a Liouville regular arc by the approximation criterion used in L51. This contradicts the choice of $x$.

## 4. Three broad minima

If all the chosen components span at least $\pi$ radians, take three. Two overlap on an open interval of directions since the sum of their angular lengths exceeds $2\pi$. Their radii must differ by injectivity. Center coordinates at $x$ with the positive horizontal ray inside this overlap, and call the two radii $0<r<R$.

For small $h>0$ take the four points
$$
              (\sqrt{r^2-h^2},\ \pm h),\qquad
              (\sqrt{R^2-h^2},\ \pm h).
$$
Their horizontal separation $l(h)=\sqrt{R^2-h^2}-\sqrt{r^2-h^2}$ is positive and strictly increasing for $0<h<r$. Thus the diagonal length $\sqrt{l(h)^2+4h^2}$ increases strictly while the acute opening $2\arctan(2h/l(h))$ tends to zero as $h\downarrow0$. For all sufficiently small $h$ the two vertical sides are the short ones and the four points lie on the two components. This case gives a whole open interval of diameters.
