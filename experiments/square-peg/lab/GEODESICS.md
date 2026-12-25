# A35 · Exact radial and sector integrals

Status: Proof draft

The checker tests the sector formula in [A35](notes/geodesics.md) for [L58](../../../lemmas/analysis/L58-geodesics.md). It uses the centered area form $\omega_o$ with $o=F(0)$, so the positively oriented boundary integral equals the area.

~~~sh
python3 -B geodesics.py examples/geodesics.json
python3 -B -m unittest -v test_geodesics
~~~

Use a JSON file or a hyphen for standard input. The field **coefficients** lists the real and imaginary parts of $a_0,\ldots,a_N$ in increasing order for $F(z)=\sum a_jz^j$. The optional **radius** $r$ defaults to one. Give rational numbers as integers, decimals or quoted fractions. The checker restricts the input to
$$
 \sum_{n=2}^N n(|\Re a_n|+|\Im a_n|)<|a_1|.
$$
On the closed unit disk this bounds every nonlinear difference quotient by less than the linear coefficient in magnitude, giving injectivity and a nonvanishing derivative. This convenient check excludes some univalent polynomials.

## Three computations

Every row uses an angle $t=q\pi/2$ for $q=1,2,3,4$. With $G=F-F(0)$, integrate $\operatorname{Im}(\bar G\,dG)/2$ on the two outward rays and the intervening circular arc. For $m,n\ge1$ use $z_{mn}=\bar a_m a_n r^{m+n}$. Each outward integral at angle $\theta$ uses the terms
$$
 \frac{n}{2(m+n)}\operatorname{Im}(z_{mn}e^{i(n-m)\theta}).
$$
For the arc, integrate $\operatorname{Re}(z_{mn}e^{i(n-m)\theta})$ from zero to $t$ with weight $n/2$. For the area, integrate $|F'|^2$ in polar coordinates instead. This gives the same angular integral with weight $mn/(m+n)$. The arc and area fields encode $u+\pi v$ as a pair $[u,v]$ of exact rationals. The checker verifies **start + arc − end = area** separately in both coefficients.

For the [quadratic example](examples/geodesics.json) the first ray has centered coordinates $(s,s^2/4)$, so the integral from zero to $4/5$ is $8/375$. The first quarter sector has area $-64/375+108\pi/625$.

Exit code 0 means all identities passed, 1 indicates a discrepancy and 2 indicates rejected input or a file error. The checker tests finite identities. It cannot determine convergence for an arbitrary boundary map.
