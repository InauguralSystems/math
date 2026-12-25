# A37 · Exact coefficients for the boundary distance test

Status: Proof draft

The checker implements [A37](notes/conjugate.md) for [L60](../../../lemmas/analysis/L60-conjugate.md). It uses the same coefficient lists and injectivity check as the [sector tool](GEODESICS.md). Run from the lab directory with Python 3.10 or later.

~~~sh
python3 -B conjugate.py examples/conjugate.json
python3 -B -m unittest -v test_conjugate
~~~

Pass a JSON file or a hyphen for standard input. Give **coefficients** from the constant term upward as pairs of rational real and imaginary parts. The optional **radius** in $[0,1]$ and integer truncation **degree** from 1 to the supplied polynomial degree default to 1 and the whole polynomial respectively. Use integers, decimals or quoted fractions.

## Reading the output

Each complex pair $c_k$ at frequency $k$ contributes $\operatorname{Im}(c_ke^{ik\theta})$ to the corresponding real function.

* **V** is the conjugate Poisson extension of $|F-F(0)|^2$ on the boundary.
* **T** is the centered signed integral on a radial segment.
* **kernel** is the correction with weight $2r^{n-m}(1-r^{2m})$ in A37 §2.
* **correction** is the remaining term with weight $4mr^{m+n}/(m+n)$.

The code compares **V** with four times **T** plus both corrections, frequency by frequency. It then checks the radial integral on all four coordinate rays against the ordered polynomial products in [geodesics.py](geodesics.py).

For the truncation at $N$, the checker compares keeping frequencies through $N$ with keeping just the Taylor terms through $N$ before computing the boundary conjugate. It sums the absolute real and imaginary parts of their coefficient differences. This costs at most $\sqrt2$ times the corresponding sum of moduli. The pairwise estimate in A37 (4) therefore bounds the result by $7\sqrt{E E_{>N}}$, checked after squaring.

The [sample](examples/conjugate.json) has energy $55/48$ and tail energy $1/48$ after degree two. The coefficient bound is $5/24$. The first radial integral is $968/46875$.

Exit code 0 means the comparisons passed, 1 indicates a discrepancy and 2 indicates rejected input or a file error. These are finite checks. They cannot certify a uniform limit from finitely many coefficients.
