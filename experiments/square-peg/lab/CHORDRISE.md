# Certifying three windings on a Cassini oval

Status: Proof draft

[A129 / L152](notes/chordrise.md) translates four conformal times together on a Jordan curve. This checker handles the exterior maps $F(w)=w\sqrt{1+c/w^2}$ for $0\le c<1$. It uses rational bounds on entire arcs and the Python standard library.

```sh
python3 chordrise.py examples/chordrise.json
python3 chordrise.py examples/chordrise.json --details
python3 -m unittest -v test_chordrise
```

Supply a JSON file or `-` for standard input. The entry `coefficient_squared` is $c^2$. Each of the four entries of `squared_directions` is a rational pair representing a complex number $d_j$. Use a common nonzero modulus $D$, and principal arguments strictly increasing in $(-\pi,\pi)$. The preimage positions are the **principal square roots** of $d_j/D$. Integers and rational strings are accepted.

## Reading the answer

The winding numbers are in the order $V-iU,W-iV,W+U$ for the three successive chords $U,V,W$ after removing their common physical rotation. Equivalently divide each by its first participating chord, whose normalized form has winding zero by nonvanishing on the disk. Each answer for the physical residual before division is one higher.

For the example, the three normalized windings are $(-2,-2,-2)$. The note proves that in this example each zero also has the intended real angle lift, so the three shifted logarithms have the same windings. For other inputs the program counts physical angle congruences. It does not choose a lift or infer that two residuals have a common zero from their separate winding numbers. The mean turn of their normalized pair in (4) is a separate real-valued integral.

On a failed enclosure the program bisects until it proves the sign or reaches `--depth` (default 22, maximum 40). The output `certified=false` with an unresolved interval is inconclusive. At $c^2=9/10$ the example actually meets zero. A precision error in selecting a square root sheet also precludes certification.

## The certificate

Write $q=Dc e^{-2it}$ for the boundary translation $t$ in radians. Apart from a positive scale, removing rotation gives vertices $Z_j(q)=\sqrt{d_j+q}$ continued from their principal values at zero. Their squares remain in the open half-plane about $d_j$ since $|q|<D$. To select the right root of a nearby square $z^2$, first check $\Re(z^2\bar d_j)>0$. The desired sheet has $\Re z+\Im z>0$ in the upper half of the $d_j$ plane, including the positive real ray, and $\Re z-\Im z>0$ in the lower half. Indeed the possible arguments are within $\pi/4$ of half the principal argument of $d_j$.

The program traverses the $q$ circle once counterclockwise, using $(1+iu)/(1-iu)$ on each rotated quadrant for $0\le u\le1$. At the left end of an interval $[u,v]$ use a rational point $q_0$ obtained by rounding the radius down to $r$ within $2^{-80}$. Every point of the arc satisfies
$$
              |q-q_0|\le 2^{-80}+2r(v-u)/(1+uv)=:\delta.
$$
For the approximate root $z$ on the selected sheet, the angle to $Z_j(q)$ is less than $\pi/2$. Factoring the difference of squares gives
$$
 |Z_j(q)-z|\le
 \frac{|z^2-d_j-q_0|+\delta}{\max(|\Re z|,|\Im z|)}.
$$
Use the sum of absolute components for the numerator norm. Add the bounds with the absolute residual coefficients, using $3/2$ for $\sqrt2$. Require each bound to be strictly less than the modulus of the approximate left residual. Also require the approximate right residual to have positive dot product with the left one. Both the true arc and its polygonal replacement then lie in the same open half-plane. Linear interpolation gives a homotopy missing zero, compatible at all endpoints.

With `--details` the four quadrants list each accepted interval, the starting residuals and the three bounds. The count `zeros_in_q` comes from signed positive-ray crossings of the polygon and the argument principle. Translation traverses this circle twice clockwise, explaining the factor $-2$. For $c=0$ the path is constant and each count is zero.
