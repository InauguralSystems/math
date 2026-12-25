# Independent controls and reproducible enclosures

The script `check.py` uses the Python 3 standard library. Run `python3 check.py` with assertions enabled. No web service, sampling grid or numerical root finder is required. The analytic arguments, including the statements about all offsets, are in the proof notes.

## A. An isolated square where neither conformal test works

Use the pointed example of section 6 of `conformal-barrier.md`. Rescale it by \(2^{-11/6}\) about its tip, so the segment on its axis runs from −1 to 0. The upper boundary is \((-X(t),Y(t))\) with

\[
 R(t)=(\cos 6t)^{11/6},\quad X(t)=R(t)\cos t,\quad Y(t)=R(t)\sin t,\quad 0\le t\le\pi/12.
\]

The lower boundary is the reflection across the real axis. The angle t is measured from the negative real ray. In the upper arc's interior, −X is strictly increasing. Its slope is

\[
 m(t)=\frac{\cos t-11\tan(6t)\sin t}{11\tan(6t)\cos t+\sin t}.
\]

We want two upper points with equal height and horizontal separation twice the height. The following inputs are terminating decimals treated as exact rationals, in radians.

| Left angle a | Lower b | Upper b | Sign of X(a) − X(b) − 2Y(a) at equal height |
|---|---|---|---|
| 0.1002836956218100 | 0.1253121076895106 | 0.1253121076895107 | Positive |
| 0.1002836956218200 | 0.1253121076895005 | 0.1253121076895006 | Negative |

On the whole left interval the slope lies between 0.03 and 0.04. On the union's enclosing right interval it lies between −0.03 and −0.02. The script checks both statements and the two endpoint height brackets. The monotone inverse on the right gives a unique continuous decreasing b(a) at the left point's height, throughout the left interval. The width residual decreases strictly as a increases. Its opposite endpoint signs give a unique square within this bracket.

The script bounds its upper vertices' abscissas in \((-0.698296235861,-0.698296235860)\) and \((-0.557769380966,-0.557769380965)\). The common side satisfies

\[
 0.140526854895<\ell<0.140526854896.
\]

**Checking all nearby squares, including tilted ones.** Let ξ, η, u, ω be infinitesimal changes to the center's two coordinates, half-side h and angle respectively. With s = −1 for the left pair and +1 for the right pair, the upper and lower slopes are ±mₛ. Linearizing membership of the two vertices and adding and subtracting gives

\[
 u=m_s(\xi+s u),\qquad \eta=-(s+m_s)h\omega.
\]

The slopes have opposite signs with \(m_L>0>m_R\), so the first pair of equations has determinant \(2m_Lm_R+m_R-m_L<0\) in ξ and u. Since \(m_L-m_R<2\), the second pair forces η and ω to vanish. Thus the full four-dimensional intersection is transverse, including angular motion. It contributes one local orbit modulo two and persists under sufficiently small uniform changes of the traversal. Uniqueness outside the bracket is not claimed.

**Arithmetic.** Intervals have integer endpoints in units of \(10^{-48}\), with multiplication and division rounded outward. Trigonometric arguments in this calculation have magnitude below one. Sine and cosine are evaluated by Taylor polynomials of degrees 45 and 44. Both errors are less than \(1/45!<10^{-48}\). The fractional power uses eleven products and an enclosing integer sixth root with its defining integer inequalities checked. The starting brackets can be found by ordinary numerical exploration. Verification relies only on the displayed inputs and the bounds.

## B. One fixed triangle with three different readings

Use the equilateral triangle with vertices \((0,2),(\sqrt3,-1),(-\sqrt3,-1)\). The observer O moves vertically inside the triangle. Select squares whose **open circumdisk** contains O, the selection studied in `radial-criterion.md`.

There are exactly three inscribed squares. By pigeonhole, some side of the triangle contains two vertices of a square. A supporting line through two square vertices must carry a side. The remaining two vertices lie on the other two edges, on a parallel cross-section. A corner of the triangle cannot be a square vertex because its interior angle is 60 degrees. Thus each of the three choices of supporting edge gives exactly one solution. With base length \(2\sqrt3\) and altitude 3, the square side solves \(s=2\sqrt3(1-s/3)\), so \(s=12-6\sqrt3\). Each orbit is transverse. The two supporting-edge conditions fix tilt and normal position for a given side. The two upper incidences fix horizontal position and side by the cross-section midpoint and the width equation with nonzero derivative.

Write \(c=1-s/2\) and \(R^2=s^2/2\). At \(O=(0,y)\) the squared distances to the three centers are \((y+c)^2\) and \(y^2-yc+c^2\) twice. The strict comparisons against \(R^2\) give

| y | Selected squares | Local parity |
|---|---|---|
| 0 | 3 | Odd |
| 1 | 2 | Even |
| 3/2 | 0 | Even |

The observer changes the selected group. The three squares remain fixed. The exact boundary events for positive y occur at \(R-c\) and \((c+\sqrt{4R^2-3c^2})/2\). The latter is a simultaneous exit of two squares, so crossing it preserves parity. At an event this particular separating boundary is not clear. The interactive graphic flags the event itself, using a small tolerance in display coordinates.
