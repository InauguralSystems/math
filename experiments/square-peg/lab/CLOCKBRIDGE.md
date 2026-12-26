# Comparing two readings on a Cassini oval

Status: Proof draft

[A130 / L153](notes/clockbridge.md) holds the first physical point fixed while changing the other three marks from an exterior to an interior reading. This tool certifies the boundary windings and hence the degree of each scalar equation during any such change. It needs only the Python standard library.

```sh
python3 clockbridge.py examples/clockbridge.json
python3 clockbridge.py examples/clockbridge.json --details
python3 -m unittest -v test_clockbridge
```

Use the input format of [A129](CHORDRISE.md) with a nonempty list `rows`. Each row gives complex coefficients $r,s$ as pairs of rational components. For instance `[[1,0],[0,1]]` means $P+iH$. The same offsets are used in both clocks. A dash reads JSON from standard input.

* `exterior` and `interior` count signed turns of $rP+sH$ as the first vertex moves positively along the boundary.
* `degree` is interior minus exterior. For the example the rows $P,H,P+H,P-H$ give $4,4,8,2$. A nonzero degree forces a hit on every connecting cylinder. It need not count distinct zeros without a transversality check.
* `certified=false` gives an unresolved interval and the first failing clock and row, with indices starting at zero. No partial degree is returned. Use `--depth` to change the bisection limit from 22, up to 40. At an actual end hit the winding is undefined.

## Why the clocks have different signs

The squared directions $d_j$ have common modulus $D_0$. Use $Z_j=\sqrt{d_j+q}$ with the sheet and the positively traversed $q$ circle of [A129](CHORDRISE.md). Up to common complex similarities the exterior vertices are $Z_j$ and the interior vertices are $1/\bar Z_j$. Indeed the exterior formula uses $q=D_0 c e^{-2it}$, and the interior one uses $q=-D_0 c e^{-2it}$ by substitution in A130 §4. The half-turn shift in $q$ has no effect on a winding. These parametrizations compute the two end windings separately. They need not agree on the physical first vertex at the same parameter.

Put $(A,B,C,D)=(Z_0,Z_1,Z_2,Z_3)$ and use $U=B-A,V=C-B,W=D-C,X=D-A$. For the exterior multiply the pair by $X^2$ to get
$$
                 ((U+W)X,\ UW-VX).
$$
For the interior multiply by $\overline{X^2BC}$ to get the conjugate of
$$
                 ((UCD+WAB)X,\ (UW-VX)AD).
$$
Both multipliers have zero winding since the roots and their pairwise differences never vanish on this closed disk. Apply each row **after** conjugating the interior pair. The traversal in $t$ goes around $q$ twice clockwise, giving the common factor $-2$ on the computed turns. The radius-zero case gives constant loops.

## One error bound for each whole arc

Use the rational circle subdivision and square root bound of A129. At the left endpoint put $q=q_0+\delta u$, $|u|\le1$ on this arc. Write $z$ for the approximate root there. The identity
$$
       2z(Z-z)=\delta u + (d_j+q_0-z^2)-(Z-z)^2
$$
gives a linear term common to the same variable $u$ for every root. Bound the last term by the square of the A129 error bound. Centers and slopes use Gaussian integers after multiplication by $2^{80}$. Round both slope coordinates to the nearest integer and add one unit to the remainder. For a product keep the constant and linear terms. Bound the remainder by each constant magnitude times the other remainder plus the product of both total errors, using the sum of absolute components as a modulus bound.

Accept an interval when each residual disk misses zero and each approximate right endpoint has positive dot product with its left endpoint. Linear interpolation then replaces each true arc by its chord within an open half-plane. The detailed output lists the centers and radii in alternating exterior and interior order for each row, with the common denominator of that row cleared. The counts use exact signed ray crossings. The checker makes no claim of a simultaneous zero.
