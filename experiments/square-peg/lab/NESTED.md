# A22 · Checking nested ellipses

Status: Proof draft

The [A22 argument](notes/nested.md) and [L45](../../../lemmas/analysis/L45-nested.md) use a nested family with moving centers and principal directions. This checker tests exact inclusion, aspect ratios and the normalized motion bounds of §1 at rational snapshots. It uses Python 3.10 or newer with the standard library. Run it in the lab directory.

~~~sh
python3 -B nested.py examples/nested.json
python3 -B -m unittest -v test_nested
~~~

## Input and results

Pass a JSON file or `-` for standard input. Supply `lambda` greater than one, `delta` strictly between zero and one, and at least two `snapshots` in chronological order. Each has a two-coordinate `center` and a symmetric positive definite two-by-two matrix `L`. The closed ellipse consists of $c+Lu$ for $|u|\le 1$. The matrix acts directly on the unit disk, so its eigenvalues are the semiaxes. Integers, decimals and quoted rational numbers are accepted.

The [example](examples/nested.json) changes both center and principal direction. Each containment is strict. The area ratio is $1799/1250$, below $1+\delta=3/2$. The normalized total variation is bounded above by $957/1000$, below the §1 allowance of $8\delta=4$.

For a negative control try two snapshots whose matrices have the same determinant and eigenvalues but different directions.

~~~sh
python3 -B nested.py - <<'JSON'
{
  "lambda": 2, "delta": "1/2",
  "snapshots": [
    {"center": [0, 0], "L": [[3, 1], [1, 3]]},
    {"center": [0, 0], "L": [[3, -1], [-1, 3]]}
  ]
}
JSON
~~~

The ellipses cross four times. The inclusion test fails even though both aspect ratios are exactly 2 and the area ratio is 1. The exit code is 0 when all requested checks pass, 1 when a valid input fails a check, and 2 for invalid input or file errors. Rational outputs are strings.

## Exact containment

For each consecutive pair, use subscripts $i,o$ for the proposed inner and outer ellipses. Put
$$
 v(t)=(c_i-c_o)(1+t^2)+L_i(1-t^2,2t)^T.
$$
The five `coefficients` in ascending order of degree describe
$$
 P(t)=(\det L_o)^2(1+t^2)^2-
 \left|\operatorname{adj}(L_o)v(t)\right|^2.
$$
Dividing the circle vector by $1+t^2$ gives the tangent half-angle parametrization. A boundary point of the inner ellipse belongs to the outer disk after inverse transformation exactly when $P(t)\ge0$. The omitted direction $(-1,0)$ gives the coefficient of $t^4$, reported as `at_infinity`. Convexity of the outer ellipse extends boundary containment to the whole inner disk.

The zero polynomial gives coincidence and null root counts. Otherwise nonnegativity requires and suffices that the actual degree be even, the leading coefficient positive and the polynomial have no real roots of odd multiplicity. This includes tangency. Strict inclusion additionally requires a positive value at infinity and no finite real roots.

The code counts distinct finite real roots by Sturm sign changes at the two infinities. The final nonzero remainder in the chain is a gcd with the derivative, up to scaling. Repeating on that gcd reduces each multiplicity by one. Alternating the successive distinct-root counts counts exactly the real roots of odd multiplicity. All of this uses rational arithmetic, with no angular sampling.

## Ratios and variation

The `q` list contains determinants. Multiplying each by $\pi$ gives area. The semiaxis ratio is at least $\lambda$ exactly when
$$
 \lambda(\operatorname{tr}L)^2\ge (1+\lambda)^2\det L.
$$
This follows by dividing by the determinant and using that $k+1/k$ increases for $k\ge1$.

When nesting and the area-growth bound hold, `bounds` uses $C=L_0^{-1}(c-c_0)$ and $M=(L_0^{-1}L)(L_0^{-1}L)^T$, with index zero denoting the first snapshot. These coordinates differ from the axes of §1 by a fixed rotation. The checker verifies positive semidefinite increments of $M$, the upper spectral bound $(1+\delta)^2 I$, and variation at most $\delta$ in each coordinate of $C$. Summing the traces of the matrix increments bounds their total operator-norm variation by $6\delta$. Adding the two coordinate variations gives the reported upper bound. If nesting or area growth fails, `bounds` is null.

These checks concern the listed snapshots. They cannot verify the behavior between samples, the phase oscillation, a continuous Jordan arc, or the sufficiently small theorem constant for a chosen aspect ratio. A successful report alone does not establish the existence of a square.
