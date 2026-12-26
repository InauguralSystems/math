# L135 · An area bound from angles away from the square

Status: Proof draft

Depends on: none

## Statement

Let $m(t)$ be the largest squared circumradius of an inscribed rectangle with diagonal angle $\pi t$, or zero if absent. Write $a$ for the area of the closed Jordan disk divided by $\pi$. Given a bounded nonnegative measurable $b$, let $C_b$ be the largest nondecreasing subadditive function starting at zero with increments bounded by the corresponding integrals of $b$.

Then $a\le C_m(1)$. If $b_h$ is obtained by setting $m$ to zero on $[1/2-h,1/2+h]$, then
$$
          m(1/2)\ge\limsup_{h\downarrow0}\frac{(a-C_{b_h}(1))_+}{2h}.
$$

## Argument

For generic smooth curves use [Greene and Lobb, §2 and Theorem 5.1](https://arxiv.org/pdf/2604.17116). Pass to a uniform limit of normalized angle selectors along smooth outer approximations. Compactness of the rectangles bounds every increment by the integral of $m$. Subtract the maximum squared radius in the deleted interval times the cumulative length of that interval. Taking a running maximum yields an admissible profile for $b_h$. The full proof gives a recursion using shorter intervals and the exact finite version.

## Scope

This route uses no square exclusion or parity records. The estimate is exact for circles. For every noncircular ellipse the right side is zero. The area and subadditivity constraints alone do not force a square.

[Full argument, A112](../../experiments/square-peg/lab/notes/areaprofile.md) · [Exact recursion](../../experiments/square-peg/lab/AREAPROFILE.md)
