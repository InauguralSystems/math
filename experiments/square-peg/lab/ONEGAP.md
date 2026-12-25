# Locating a possible contribution to the bad diagonal count

Status: Proof draft

[Proof A95](notes/onegap.md) · [L118](../../../lemmas/topology/L118-onegap.md) · [The remaining parity question](notes/route.md)

~~~sh
python3 onegap.py examples/onegap.json
python3 -m unittest test_onegap
~~~

Use a simple counterclockwise polygon with coordinates given by integers or quoted fractions. A single hyphen reads JSON from standard input. Vertex indices start at zero. The checker asks which gaps pass two necessary conditions from the proof draft. It does not compute the bad diagonal degree or assume the polygon lacks squares.

## What is a gap?

A support point is on the boundary of the convex hull. Mark every support point, including entire supporting edges. Also mark every vertex where an open $45^\circ$ cone misses the closed polygon, excluding the apex. The remaining open arcs are the gaps. The proof permits additional marks inside edges with such cones. This finite test only adds **vertices** to the supports.

For vertex $i$, `cone_start_vertices[i]` gives an index $j$ such that the empty cone begins at the direction from $i$ to $j$ and extends counterclockwise, or `null` if none exists. Directions meeting a closed polygon away from the base also meet its boundary at the last point of the ray inside. Each segment projects to an angular interval bounded by directions to its endpoints, or one ray. An empty cone can slide clockwise until its first bounding ray hits a vertex direction. For a candidate direction $(x,y)$ use $(x-y,x+y)$ as the other ray. Testing both strict determinant inequalities along an entire edge also detects a crossing between its endpoints.

## The two necessary conditions

For a gap labelled $(a,b)$, follow the positive traversal from $a$ to $b$, wrapping around zero if needed.

* `large` tests whether its diameter exceeds $(\sqrt2-1)$ times the diameter of the polygon. The supremum on an open gap is the diameter of its closure, attained at two vertices. Write $d_2,D_2$ for the squared diameters of the gap and polygon. The exact comparison is $(3D_2-d_2)^2<8D_2^2$.
* `confined` lists charged side components whose first coordinate stays entirely in the **open** gap. These are components on which the interior point obtained by a quarter-turn has nonzero degree. The [component checker](LOCALIZE.md) distinguishes vertices from open edges, so touching an endpoint in the closure is allowed. The list `signs` gives the rotation signs among these components.

`nonsupport` lists the gaps before the extra cuts. `gaps` lists them afterward. Supporting edges appear separately in `hull_edges` because they cannot contain a bad right vertex. The list `candidates` retains only gaps passing both tests. More than one gap can pass the tests. Under the no-square hypothesis A95 allows at most one to contribute a nonzero diagonal count.

## Example

The example has squared diameter $113$. Its original nonsupport arc runs from vertex 2 to vertex 4. Vertex 3 admits an empty cone starting in the direction toward vertex 2.

| Open arc | Squared diameter | Large enough | Confined side components |
|---|---:|:--:|---:|
| $(2,4)$ before the cut | 65 | Yes | 2 |
| $(2,3)$ | 25 | Yes | 0 |
| $(3,4)$ | 34 | Yes | 0 |

The extra mark rules out both smaller gaps by the second test. The tests include a narrower opening where a candidate survives, a reflection reversing the sign, and perturbations of $10^{-30}$ on each side of the exact cone threshold.
