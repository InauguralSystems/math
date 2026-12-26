# Check a spiral profile

Status: Proof draft

Run from the lab directory with Python 3 and its standard library.

```sh
python3 spiral.py spiral-example.json
python3 spiral.py - < spiral-example.json
python3 -m unittest -v test_spiral
```

The [example](spiral-example.json) passes. It has an angular reversal and a small radial perturbation. The [finite spiral proof draft](notes/spiral.md) gives **at least 64 distinct squares, each with side greater than 18/5** on this arc. The program checks the hypotheses and the strict signs used in that draft. The deduction from those signs uses a continuous existence theorem. No individual square coordinates are computed. The draft still needs mathematical review.

## JSON input

The top-level object has exactly three fields.

| Field | Meaning |
| --- | --- |
| `k` | Positive integer multiple of eight. |
| `b` | Start time of the nearly flat stretch. It can lie between knots. |
| `knots` | At least two objects in strictly increasing time order. The first and last times are `a` and `v`. |

Each knot has required fields `t` and `F`, and optional fields `R` and `psi`. All values are exact rationals. Use JSON numbers such as `8.1` or quoted numbers such as `"81/10"`. Decimals are parsed directly as fractions. An approximate decimal records that exact decimal value. Duplicate keys, unknown fields and nonpositive squared radii are invalid.

- `t` measures time in nominal turns.
- `F` is the reference squared radius.
- `R` is the actual squared radius. It defaults to this knot’s `F`.
- `psi` is the angular correction in turns. It defaults to zero at the knot. Supply a continuous lift, including whole turns.

The checker interpolates **F, R and psi separately and linearly** between knots. This defines the entire arc
$Z(t)=\sqrt{R(t)}\exp(2\pi i(t+\psi(t)))$.
The test makes no claims about other interpolations through the same samples.

## Conditions and output

Write $N=(v-a)/k$. The checker requires nonincreasing $F$ and all of the following.

- $a+300k\le b$, $b+9000k<v$.
- $F(a+300k)\le 0.9 F(a)$, $F(b+9000k)\ge 0.9999 F(b)$, $F(v)=0.9F(b)$.
- $|R/F-1|\le 1/(1000N)$ everywhere.
- $|\psi(t)-\psi(u)|\le k/8$ whenever $|t-u|\le605k$.

Exit **0** prints JSON with `status` set to `pass`. The measured errors, limits and attaining times are in `measurements`. Times in that object use the original clock. In `scaled_witnesses`, the values `x`, `p` and `q` use the proof’s clock $s=t/k$. Multiply each by $k$ to recover the input time. The two positive margins are the excesses over the respective strict thresholds in equation (1). Exact fractions are printed as strings.

The proof gives `side_squared_strictly_above` equal to $36F(b)/25$. Its positive square root is printed as a fraction or symbolic radical in `side_strictly_above`. The count `distinct_squares_at_least` is $(k/2)^3$ if the program establishes injectivity. For a self-intersecting parametrization the existence argument gives the weaker bound of one.

Exit **1** prints `inconclusive` and a `failed` list. A missed hypothesis gives no evidence of a square-free arc. Exit **2** reports invalid input or a file error on standard error.

## How the continuous checks work

The relative error inequalities become linear after multiplying by positive $F$, so checking knots suffices. Over each rectangle of knot intervals in the $(t,u)$ plane, the phase difference is affine. Intersecting with the allowed diagonal strip leaves extrema at knot pairs or at a knot paired with a point exactly $605k$ away. Sliding minima and maxima cover the first case, and direct interpolation covers the second.

For $x$, scan backward over all breakpoints of $f(s+300)-0.9f(s)$ with $f(s)=F(ks)$, then solve the last zero by linear interpolation. For $p$ and $q$, maximize and minimize the two affine combinations over their shifted breakpoints and interval endpoints. Strict signs are checked exactly.

Strictly decreasing actual squared radius gives immediate injectivity. Otherwise each pair of segments is tested in $(R,t+\psi)$ coordinates. Equal radii cut the parameter square in a convex set. The affine phase difference ranges over an interval whose endpoints occur at vertices. An integer in that interval gives a collision, excluding the common time of adjacent segments. A single segment of constant radius must have nonzero angular change of magnitude less than one turn. The pair check can take quadratic time in the knot count.
