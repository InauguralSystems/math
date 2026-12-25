# A41 · Lifts of labelled square families

Status: Proof draft

This checks the polygonal lift condition in [A41](notes/lifts.md) for [L64](../../../lemmas/topology/L64-lifts.md). Take every positive square with its four corners labelled in counterclockwise order in the plane. Can these squares move continuously around a closed loop, ending with the same labels in the same positions, while the first corner winds around the polygon a nonzero number of times?

* **Certified** means every such loop has winding zero. This verifies the lift condition for the robust open path argument of A41.
* **Inconclusive** means at least one component has a loop with nonzero winding. The checker gives an explicit loop for each such component. This outcome does not exclude a robust square by another argument.

Run from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B lifts.py examples/lifts.json
python3 -B lifts.py examples/lifts.json --details
echo '{"polygon":[[0,0],[1,0],[1,1],[0,1]]}' | python3 -B lifts.py -
python3 -B -m unittest -v test_lifts
~~~

## Input and results

Give a JSON file or `-` for standard input. The `polygon` or `xy` array lists the vertices of one simple polygon in either orientation. An explicit closing vertex is optional. Integers, decimals and quoted fractions are accepted. All geometric calculations use exact rational arithmetic. Use `--max-cases N` to reject a product larger than $N$ before enumeration. An $n$-edge polygon has $n^4$ ordered edge choices before interval pruning.

The label order is geometric. The four corners may occur in any order on the polygon, including multiple corners on one edge. All cyclic relabellings are retained. A time $i+t$ means fraction $t$ along edge $i$, with edges indexed from zero and time taken modulo $n$. Positive winding means travel in the direction of the input enumeration.

The `counts` object reports the number of retained `polytopes`, how many contain a family, how many distinct parameter vertices remain after gluing, and the numbers of components and winding components. Each component's `winding_gcd` is the nonnegative generator of all its possible windings. Zero means a real lift exists. A witness lists `lifted_times` for all four labels. Interpolate consecutive rows linearly before reducing times modulo $n$ to trace the loop.

With `--details`, each polytope lists its four edge indices and references to the zero-based `vertices` array. Each vertex gives the four times modulo $n$, the component index and the integer `tree_shift` assigned along a spanning tree. In a certified component, adding $n$ times this shift to the first time gives a consistent real lift.

## Exact construction

This tool reuses the polygon validation and cell enumeration in [components.py](COMPONENTS.md). It adds explicit lift values or a closed walk for each component.

For a fixed ordered edge choice the four corner positions are affine in four parameters in the closed unit cube. The [square search routines](search.py) write four linear equations with $X,Y$ opposite and $Z,W$ the completions. The counterclockwise order is $X,W,Y,Z$. Integer elimination and active box constraints enumerate **all** vertices of each feasible polytope, including singular systems and points on the boundary. Each answer is checked by a positive quarter turn of the first side.

A feasible polytope containing a collapsed square uses only edges containing that same point. On a simple polygon those edges lie on one segment or two rays from their common vertex. They cannot contain a positive square. In fact two nonparallel lines covering four square vertices must be the diagonal lines, and each would have to contain vertices on opposite sides of their intersection. Thus removing the collapsed polytopes leaves the entire positive locus.

Two edge boxes intersect modulo $n$ along a common face when they meet. On that face the positions and square equations agree. The two solution polytopes therefore share a face with the same vertices modulo $n$. This includes the identification of times $0$ and $n$. The checker identifies equal four-tuples, then joins one vertex of each polytope to all the others by straight segments. These graph components agree with the components of the square locus.

For vertices $u,v$ joined inside one box, let $t_u,t_v$ be their first times **in that box**. A consistent shift assignment must satisfy
$$
 k_v-k_u=\lfloor t_v/n\rfloor-\lfloor t_u/n\rfloor.
$$
The checker propagates shifts along a tree. Each discrepancy on another edge is the winding of the tree path to its start, the edge, and the reverse tree path from its end. When every discrepancy vanishes, the shifted first times extend on each convex polytope by its local first coordinate plus one constant. These extensions agree on the vertices of shared faces, hence on the faces themselves. This gives a real lift on the entire component. For a nonzero gcd $m$, the same extension works modulo $mn$. Every loop then has winding divisible by $m$, and the explicit tree loops generate all multiples of $m$. In fact A41 §5 shows that a nonzero gcd must be one, even if a particular tree loop makes several laps.

## Example and controls

The [nonconvex example](examples/lifts.json) has four labelled components and 32 distinct parameter vertices. In the cell with edges $(0,2,4,6)$ the opposite corners are $(x,0)$ and $(0,y)$. The other two corners are
$$
 ((x+y)/2,(x+y)/2),\qquad ((x-y)/2,-(x-y)/2).
$$
The constraints $10\le x\le18$, $2\le y\le10$, $14\le x+y\le26$ and $2\le x-y\le14$ give an octagon. The checker retains all eight vertices. All four components have winding zero.

The square input above gives a single winding component and exits with code 1. The [tests](test_lifts.py) also include a nonconvex cross with one winding component and 32 isolated labelled points, a family crossing the parameter seam without winding, a rectangle with two corners per edge, and an exhaustive comparison without interval pruning.

Exit code 0 means certified, 1 means inconclusive and 2 means invalid input or a budget error. The checker does not calculate a perturbation radius or test a general continuous curve.
