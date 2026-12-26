# Exact side polynomials

[A168 · Four corners with size](notes/sizelaw.md) · [L191](../../../lemmas/analysis/L191-sizelaw.md) · Proof draft

Run from the lab with Python 3.10+ and assertions enabled. Only the standard library is needed.

```sh
python3 sizelaw.py
python3 -m unittest -v test_sizelaw
```

## Two counts and their common roots

All polynomial controls use quarter-turn offsets, $1/10<|z|<3/4$ and
$$
 f(z)=z+z^2\phi(z)/20,\qquad F(z)=z^4-1/16,\qquad T(X)=X^4+1/4.
$$
The two residuals are nonzero multiples of $z^2\phi(z)$ and $z^2\phi(iz)$. The center is excluded. The derivative bound and the two cut inequalities in `control` check injectivity and locate the quartic roots for the shared and split cases. The other examples use the displayed factorizations. For the boundary control all four roots have modulus one.

| Case | $\phi(z)$ | Each triangle count | Joint marks with multiplicity | Monic side polynomial |
|---|---|---:|---:|---|
| shared | $F(z)$ | 4 | 4 | $T(X)$ |
| split | $F(z)+z/100$ | 4 | 0 | $1$ |
| mixed | $(z-1/4)F(z)$ | 5 | 4 | $T(X)$ |
| repeated | $F(z)^2$ | 8 | 8 | $T(X)^2$ |
| boundary | $z^4-1$ | 0 | 0 | $1$ |

The script prints coefficients in ascending order. The four marks in the shared case describe one square with side $1/\sqrt2$. Its threshold sum at $1/2$ is $2\log 2$. The split case has exactly the same two triangle counts and separate geometric means on the two cuts, yet its threshold sum is zero.

## Method and scope

`recover` assumes a monic real polynomial containing exactly the first residual's roots in the band, with multiplicities. It evaluates the mixed contour moments of A168 §4 by Newton sums, then uses Newton's identities again to build the polynomial in the error and side vector. It selects the first nonzero coefficient in the auxiliary variable after substitution. All arithmetic uses rational real and imaginary parts. The routine does not isolate roots for a general annulus or test a floating-point coefficient for exact vanishing.

The nonquarter example has one simple common root at $1/2$ and squared side $128/225$. The finite-support tests enumerate all 256 ordered tuples for each of two supports. The four unit roots give limiting squared side 2. Four collinear points give zero, although every finite penalty tested gives a positive maximum. These controls check the identities on explicit inputs. They do not establish positivity on arbitrary Jordan curves.

## Independent replay

From the lab run `python3 ../conformal/check_square_size.py` with SymPy. The [checker](../conformal/check_square_size.py) evaluates the contour sums with multiplication matrices. It compares the joint degree with a polynomial gcd for the equal-multiplicity examples and takes residues directly in the nonquarter case.

For independent uniform points on the unit circle, the constant Laurent coefficients of $X$, $XY$, $XY^2$ are $1/2,29/64,211/512$. Four equally spaced nodes per variable integrate these particular moments exactly since all exponents have magnitude below four. This agreement fails to justify an interchange of limits. A168 §6 shows that reversing the order changes the result from 2 to 0 on this continuous measure. See the [clock study](../conformal/README.md) for the two independent calculations.
