# Four paths through a neck

Status: Proof draft

[A36](notes/neck.md) · [L59](../../../lemmas/geometry/L59-neck.md)

The checker tests the sharp cone reach and the independent-tip comparison from A36 on four polygonal paths. It uses exact rational arithmetic. Add `--witness` for an independent [square search](SEARCH.md) on those paths.

```sh
python3 -B neck.py examples/neck.json --witness
python3 -B neck.py - < examples/neck.json
python3 -B -m unittest -v test_neck
```

## Input

Each path has at least two vertices `[x,y]` in traversal order. Coordinates may be integers, decimals or quoted fractions. Work in an orthonormal frame with the starting line at $x=0$. The checker reads the common reach $R>0$ from the final abscissa of `A`.

| Path | Position | Allowed abscissas | Final abscissa |
| --- | --- | --- | --- |
| `A` | lower left | $[-R,0]$ | $-R$ |
| `B` | lower right | $[0,R]$ | $R$ |
| `C` | upper right | $[0,R]$ | $R$ |
| `D` | upper left | $[-R,0]$ | $-R$ |

The paths can reverse direction, return to the starting line and overlap themselves. The [example](examples/neck.json) has a horizontal reversal on every path. It meets the cone bound exactly with $h=2$, $k=1/2$ and $R=24/11$.

## Tests

**Cones.** The two lower initial heights must coincide, as must the upper pair. Their positive difference is $h$. The outward vertical departure is the increase from the initial height on the upper paths and the decrease on the lower ones. The checker requires nonnegative departures, zero at every visit to $x=0$. The smallest valid cone slope $k$ is the maximum departure divided by $|x|$ at vertices off that line. These bounds are affine on each half-strip, so vertex tests suffice on every segment.

The exact required reach is $h/2$ for $k=0$. For $0<k<1$ it is

$$
h\max\left\{1,\frac{2(1+k)}{3-k^2},\frac1{2(1-k)}\right\}.
$$

At $k\ge1$ no reach gives a universal guarantee from the cone data alone. These are worst-case thresholds. Shorter individual paths can contain squares.

**Independent tips.** On four independently chosen points compute the ranges of $a=(y_D-y_B)/2$, $b=(y_C-y_A)/2$ and $u=a+b$ by vertex extrema. This test requires $a,b>0$ throughout and $\max u\le R$. With $g=\min u$, each upper path at $g\le |x|\le R$ must be at least as high as the opposite upper tip. Each lower path there must be at most as high as the opposite lower tip. The four signed `margins` include interpolated slab cuts and all returns, with equality accepted.

For example these four paths start at four different heights. The comparison passes with $g=11/5$ and $\max u=7/2$.

```json
{
  "A": [[0,-1],[-4,-2]],
  "B": [[0,"-6/5"],[4,"-3/2"]],
  "C": [[0,1],[4,2]],
  "D": [[0,"6/5"],[-4,"3/2"]]
}
```

## Output and limits

Exit 0 means at least one test is `verified` and the overall `status` is `certified`. The result gives a side lower bound and exact rational values as strings. Exit 1 means `inconclusive`. Exit 2 indicates a file, input or horizontal placement error.

The optional search uses the labels $(X,Y,Z,W)=(A,C,D,B)$ from [search.py](search.py), since $D-B=i(C-A)$. It returns a sample with exact vertices, squared side and residual, or `null` for no labelled square. It can examine a product of four segment counts. Search output leaves the two sufficient tests and exit code unchanged.

The tests concern the supplied straight segments. They give no guarantee about an unsampled curve or its proximity to a limiting track. The sharpness controls in [test_neck.py](test_neck.py) search every assignment to the two example graphs, including three corners on a single graph.
