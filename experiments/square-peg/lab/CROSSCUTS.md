# A30 · Boundary increments from interior crosscuts

Status: Proof draft

The [A30 note](notes/crosscuts.md) for [L53](../../../lemmas/analysis/L53-crosscuts.md) uses an interior crosscut to assign an increment to a boundary arc. This tool checks the formula on a simple polygon. Run it from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B crosscuts.py examples/crosscuts.json
python3 -B -m unittest -v test_crosscuts
echo '{"polygon":[[0,0],[4,0],[4,4],[0,4]],"interval":[0,2],"crosscuts":[[[0,0],[4,4]],[[0,0],[1,3],[4,4]]]}' | python3 -B crosscuts.py -
~~~

## Input and validation

Give a JSON file or `-` for standard input. Integers, decimals and quoted fractions are accepted. The checker uses rational arithmetic and reports rational quantities as strings.

* `polygon` lists the vertices in traversal order. The first vertex may be repeated once at the end. The polygon must be simple.
* `interval` selects an oriented subarc $C$ from $q_1$ to $q_2$. For $n$ edges, give $[s,t]$ with $0\le s<n$ and $s<t<s+n$. Time $i+u$ means fraction $u$ along edge $i$ counting from zero. The last edge leads back to the first vertex. Use $t>n$ to continue past that vertex.
* `crosscuts` lists one or more simple polygonal paths $\beta$, each beginning at $q_1$ and ending at $q_2$. Include both endpoints. The alternatives are checked separately and may cross each other.

The checker tests simplicity of $\beta$ and of both loops obtained by joining it to the two boundary arcs. This excludes any interior contact with the boundary, including tangencies and overlaps. The open crosscut is connected, so a nonzero polygon winding at the midpoint of its first edge then establishes that it lies inside.

## Independent calculations

Write $I(\gamma)=\int_\gamma y\,dx$ and let $A$ be the signed area of $C$ followed by the reverse of $\beta$, counterclockwise positive. The formula is
$$
I(C)=I(\beta)-A.
$$

The checker integrates each path by the exact trapezoid rule on its edges. To compute $A$, it splits the projection at all vertex abscissas of the loop and sorts the crossing heights at each cell midpoint. Consecutive pairs delimit the interior bands of this simple loop. Their thickness is affine on the cell and their winding is constant. Multiplying the midpoint thickness by the cell width and the [ray-crossing count](endpoint.py) gives the exact signed area of each band. This uses the [A26 slice routines](slices.py).

Each reported `increment` must agree with the `direct_increment` along the boundary. The checker also computes the complementary loop area, compares both areas with the shoelace formula, verifies their signs and sum against the full polygon area, and checks the complementary increment using the reverse crosscut.

## Concave example

The [example](examples/crosscuts.json) selects the arc from $(4,4)$ to $(2,4)$ around the base of a notch. Three paths through the interior give different crosscut integrals but the same boundary increment.

| Crosscut | $I(\beta)$ | $A$ | $I(\beta)-A$ |
| --- | ---: | ---: | ---: |
| 0 | 4 | 8 | $-4$ |
| 1 | $1/4$ | $17/4$ | $-4$ |
| 2 | $-3/4$ | $13/4$ | $-4$ |

The straight segment between these endpoints lies outside the polygon except at its ends. It passes the boundary contact test, and the algebraic area identity alone would still hold. The winding test rejects it. The [tests](test_crosscuts.py) also cover both orientations, a wrapped interval, endpoints within one edge, boundary contacts, crossing alternatives and a deliberately corrupted area calculation.

Exit code 0 means all checks passed, 1 means a comparison failed and 2 means invalid input or a file error. This finite computation does not establish existence or continuity of increments for rough curves or locate an inscribed square.
