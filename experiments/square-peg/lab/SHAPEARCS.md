# A103 · Exact shape tests on a parallelogram slice

Status: Proof draft

[Mathematical note](notes/shapearcs.md) · [L126](../../../lemmas/topology/L126-shapearcs.md) · [A102 slice computation](HALFTURN.md)

Run from the lab directory with Python 3 and the standard library.

```sh
python3 shapearcs.py examples/shapearcs.json
python3 shapearcs.py - < examples/shapearcs.json
python3 -m unittest -v test_shapearcs
```

The checker searches each connected component of the ordered parallelograms of a simple polygon for positive shapes on six open arcs, the square itself and optional exact ratios and angles. It does not impose the preferred lift or compute a topological degree. In particular a shape witness does not certify its sheet in the covering disk.

## Input and example

Give a simple polygon under `polygon` or `xy`, optionally repeating the first vertex at the end. The optional fraction `u` defaults to `"1/2"` and must lie strictly between zero and one. The optional arrays `ratios` and `cotangents` accept rational numbers. Ratios must be strictly positive. Integers, finite JSON decimals and strings such as `"19/20"` are read exactly. Clockwise input is reversed with the starting point fixed.

One edge takes one unit of time. For an $n$-edge polygon the times satisfy
$$
 t_A<t_B<t_Y<t_Z<t_A+n,\qquad
 (t_B-t_A+t_Z-t_Y)/n=u,\qquad A+Y=B+Z .
$$
Use $e=B-A$, $f=Z-A$ and the complex shape $w=f/e$. The pentagon in [the example](examples/shapearcs.json) gives one cyclically invariant component with 20 vertices. At half a lap it has all six open-arc hits. Each requested ratio has both acute and obtuse hits, and each requested cotangent has hits with either side longer. Changing only `u` to `"1/3"` leaves just the longer-$f$ rectangle and the two longer-$f$ cotangent hits. The polygons are controls for the computation. No square exclusion is assumed.

## Reading the output

Each component has a `witnesses` object with at most one example per key. All hits have $\Im w>0$.

| Key | Requested shape |
|---|---|
| `square` | $w=i$ |
| `i_to_0`, `i_to_infinity` | Positive imaginary ray below or above $i$, respectively |
| `i_to_1`, `i_to_minus_1` | Open straight segments from $i$ to $1$ or $-1$ |
| `acute_unit_arc`, `obtuse_unit_arc` | Upper unit semicircle with positive or negative real part |
| `ratio_r_acute`, `ratio_r_obtuse`, `ratio_r_right` | $|w|=r$ with the indicated included angle at $A$ |
| `cot_k_shorter`, `cot_k_longer`, `cot_k_equal` | $\cot(\arg w)=k$ with $|f|$ shorter than, longer than or equal to $|e|$ |

Keys use the reduced rational values of $r,k$. An explicit request for ratio one or cotangent zero can return a square as well as nonsquare shapes.

As in A102 each pair $[x,y]$ represents $x+y\sqrt{r_0}$ for the witness's shared `radicand` $r_0$. At time $t$ on a lifted edge $j$ interpolate with fraction $t-j$ between vertices $j$ and $j+1$, reducing the vertex indices modulo $n$. The quantities `dot`, `area`, `first_squared` and `squared_length_difference` give
$$
 D=e\cdot f,\quad H=\det(e,f),\quad E=|e|^2,\quad L=E-|f|^2 .
$$
Thus $w=(D+iH)/E$. These fields are in the original coordinate scale.

## Method and limits

The checker uses [halfturn.py](halfturn.py) to enumerate rational cells and joins their clock vertices modulo one lap as in A102. At $u=1/2$ the `cyclic_invariant` flag tests preservation by a shift of one vertex. Otherwise this flag is null. Connectivity includes collinear and negatively oriented configurations.

On each point or segment cell, $D,H,E,L$ are quadratic in an affine parameter. The six arc tests use $D=0$, $H\pm D=E$ or $L=0$, with signs selecting the indicated branch. Optional ratio and cotangent tests use $L+(r^2-1)E=0$ and $D-kH=0$. All roots and signs use rational arithmetic and square roots. When a test vanishes identically, the checker considers each endpoint and each root of the nonconstant sign controls. It also samples every sign combination on the intervening open intervals. The signs immediately to the right of a root follow from the first nonzero Taylor coefficients there. Halving a positive rational step until those signs occur always terminates by continuity on that side.

Cells with more than two vertices participate in connectivity but their shape tests are skipped. The report counts `unsupported_cells` both globally and by component. Where `witness_search_complete` is false, missing keys are inconclusive. Completeness concerns the presence of each requested kind, without counting or enumerating all solutions. The order-$n^4$ edge search is intended for small polygons.
