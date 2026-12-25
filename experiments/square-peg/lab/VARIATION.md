# A20 · Checking the critical variation estimate

Status: Proof draft

[The A20 note](notes/variation.md) gives the area estimate used in L43. This checker evaluates its polygonal inequality at $p=q=2$. It compares exact signed areas against a line integral, then checks the bound using the two maximal squared coordinate variations. Run it from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B variation.py examples/variation.json
python3 -B -m unittest -v test_variation
~~~

## Input

Supply a JSON file or `-` for standard input. Give an open simple polygonal `arc` as an ordered list of at least two vertices. Each coordinate may be an integer, decimal or quoted rational number. The optional `interval` restricts the calculation to a subarc. Parameter $i+t$ means fraction $t$ along edge $i$, counting from zero. The interval defaults to the entire arc. If included, `p` and `q` must both equal 2.

~~~sh
echo '{"arc":[[0,0],[2,3],[4,-1],[6,2]],"interval":["1/2","8/3"]}' | python3 -B variation.py -
~~~

This subarc starts and ends inside edges. Its integral minus the chord integral is $-7/6$. The checker validates the entire input arc using the geometry helpers from [endpoint.py](endpoint.py). It rejects zero-length edges, adjacent overlap, self-intersection and invalid intervals. The straight return may cross or overlap the arc.

## How the calculation works

The checker splits the path at each contact with the **full line** through its endpoints. A tangent vertex separates two excursions. Segments lying on the line contribute no excursion. For each excursion, the checker closes it with its own chord, computes the shoelace area with counterclockwise positive, and records the coordinate oscillations and bounding rectangle area.

Write $E$ for `path_integral` minus `chord_integral`, both computed in the forward direction using the exact trapezoid rule for $Y\,dX$. Because this form gives a negative integral on counterclockwise boundaries, $E$ is the **negative** of the sum of the signed areas $A_i$. The checker verifies that identity and the inequalities
$$
 |E|\le\sum_i |A_i|\le\sum_i d_{x,i}d_{y,i}
 \le\sqrt{\sum_i d_{x,i}^2\sum_i d_{y,i}^2}
 \le V_2(X)V_2(Y),
$$
where $d_{x,i},d_{y,i}$ are the oscillations. All comparisons involving square roots use squares of nonnegative quantities. The field `proof_bound_squared` gives $V_2(X)^2 V_2(Y)^2$. The report encodes rational quantities as strings.

For the coordinate values $u_0,\ldots,u_n$ at the restricted arc vertices, including its two endpoints, dynamic programming computes
$$
 D_0=0,\qquad D_j=\max_{0\le i<j}\big(D_i+(u_j-u_i)^2\big).
$$
An interior partition point on an affine edge can be moved to a neighboring partition point or an edge endpoint without decreasing the sum, by convexity. Thus the final maximum is the full squared 2-variation. The checker reconstructs one maximizing partition for each coordinate. The two partitions may differ. Taking every vertex can underestimate variation, as the control sequence $0,4,3,8$ shows. Its four-vertex sum is 42 while its two-endpoint sum is 64.

## Example and checks

The [example](examples/variation.json) includes a crossing inside an edge, a segment on the line and a tangent vertex. Its four signed areas are $-7/3,5/6,-1,-3$. The absolute integral error is $11/2$, the sum of absolute areas is $43/6$, and the box areas sum to $43/3$. The two squared variations are 81 and 38, giving a squared bound of 3078.

[Tests](test_variation.py) compare the dynamic program against all partitions of 243 short scalar sequences. They also cover reversal, translation, overlapping enclosed regions, vertical and oblique chords, crossings beyond the return segment, malformed inputs and a deliberately corrupted integral.

The exit code is 0 for agreement, 1 for a failed check and 2 for invalid input or file errors. Simplicity checking and the dynamic programs use quadratic time and linear storage apart from rational arithmetic costs. The report checks one finite polygonal estimate. It cannot certify convergence for an infinite curve, establish the general theorem or locate an inscribed square.
