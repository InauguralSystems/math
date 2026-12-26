# A31 · Horizontal steps on two polygonal paths

Status: Proof draft

[A31](notes/chains.md) · [L54](../../../lemmas/analysis/L54-chains.md)

A high or low middle band can force a square with two adjacent vertices on each path. See also the [local test](LOCALCHAINS.md). This checker implements the global $g,G,e$ tests. The paths can reverse direction, revisit a vertical line or cross themselves. Their horizontal extents need not agree.

~~~sh
python3 chains.py examples/chains.json
python3 chains.py - < examples/chains.json
python3 -B -m unittest -v test_chains
~~~

## Input and output

Provide `lower` and `upper` as lists of at least two vertices each, in either traversal direction. Give `band` as the closed horizontal interval $[a,b]$ with $L<a<b<R$, where $L,R$ are the smallest and largest abscissas on the upper path. Use integers, decimals or quoted fractions. Computations are rational and rational outputs are printed as strings.

~~~json
{
  "lower": [[-1,0],[31,0]],
  "upper": [[0,4],[10,2],[20,2],[30,4]],
  "band": [10,20]
}
~~~

This low middle gives `case` equal to `L`. A high middle gives `H`. The predicted side length is at least $g$, with center abscissa in $[L,R]$.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft |
| 1 | `inconclusive` with the failed checks in `reasons` |
| 2 | Invalid input or file error |

An inconclusive result leaves square existence undecided. Use the [segment search](SEARCH.md) for actual polygonal witnesses.

## Three comparisons

Write $P,Q$ for the lower and upper paths. The tool computes
$$
 e=\max_P Y-\min_P Y,\qquad
 g=\min_Q Y-\max_P Y,\qquad G=\max_Q Y-\min_P Y .
$$
It requires $g>0$, $b-a\ge G$ and lower endpoints strictly beyond both ends of $[L-e,R+e]$. The two maximum step counts are $n_-=\lceil(a-L)/g\rceil$, $n_+=\lceil(R-b)/g\rceil$.

The three reported `regions` use $I=\{L\},[a,b],\{R\}$ respectively. Upper heights use all visits in $I$. Lower heights use all visits within horizontal distance $e$ of $I$. The checker includes vertices and interpolates edges at both slab boundaries. Each `d` is the minimum upper height minus the maximum lower height, and `D` is the maximum upper height minus the minimum lower height.

The `method` is the first passing comparison. The tool reports all six margins. Each strict comparison must hold at both ends, so its margin is the smaller of the two differences in the required direction.

- `height` checks whether the minimum upper height in the middle exceeds the minimum upper height at each end by more than $n_i e$. For the low case, the maximum upper height in the middle must fall below the maximum at each end by more than $n_i e$.
- `adjusted_height` uses the same comparisons with $e+M_i$ instead of $n_i e$.
- `gap` checks $d_0>\max_i(D_i+M_i)$ for a high middle, or $D_0<\min_i(d_i-M_i)$ for a low middle.

## Bounding the mismatch sum

The field `M` is a rigorous upper bound on the sum of at most $n_i-1$ values of
$$
 m(x)=\max_{P,\ |X-x|\le e}Y-\min_{P,\ |X-x|\le e}Y
$$
at points separated by at least $g$ in $(L,a)$ or $(b,R)$. This measures how far consecutive lower contacts can differ in height at a shared upper point.

Cut the interval at both ends and at every interior level $X_j-e$ or $X_j+e$ from a lower vertex. On an open cell the possible extreme heights come from fixed vertices and from edge cuts affine in $x$. Hence $m$ is convex there as the maximum of affine pairwise differences. At each cell endpoint the actual closed slab includes all limiting contacts. Thus the larger of the two endpoint values of $m$ bounds the whole cell.

Assign a shared cut to the cell on its right. A half-open cell of length $w$ contains at most $\lceil w/g\rceil$ separated points. The checker takes the largest $n_i-1$ cell bounds with these multiplicities, charging a whole group at once. This relaxes spacing across adjacent cells, so the result can overestimate the true sum. It never exceeds $(n_i-1)e$. The calculation needs only quadratically many rational operations in the number of input vertices, even for very large step counts.

## Worked example

Both paths in [examples/chains.json](examples/chains.json) double back. The global values are $e=1$, $g=2$, $G=4$, with six possible steps on each side. The checker gives $M_-=37/60$, $M_+=0$. The two height comparisons fail. The high gap margin is
$$
 15/4-(3+37/60)=2/15 .
$$
The [tests](test_chains.py) independently find a square of side $316/81$ centered at horizontal coordinate $1232/81$. They also check the low case above and verify a square of side 2 centered at horizontal coordinate 11.
