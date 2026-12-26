# A87 · Contacts with a nonprincipal triangle angle

Status: Proof draft

[Proof note](notes/buried.md) · [L110](../../../lemmas/topology/L110-buried.md) · [Example](examples/buried.json)

For a polygon and a prescribed time gap, this checker finds triangle contacts for which the opposite arc $B\to V$ closed by its chord has nonzero winding about the first vertex $X$. It checks the length and projection bounds of A87 §7. A finite calculation does not establish the existence of a family at every scale.

From the lab directory run

```sh
python3 -B buried.py examples/buried.json
python3 -B buried.py - < examples/buried.json
python3 -B -m unittest -v test_buried
```

## Input

Supply a simple `polygon` or `xy`, optionally repeating its first vertex once, and a `gap` strictly between 0 and 1 measured in **laps**. Coordinates and the gap accept integers, decimal numbers and quoted fractions. The program uses the supplied traversal direction and reports its orientation. Reverse the polygon to test the opposite clock.

## The twelve tests

The three retained vertices occur in chronological order $X,B,V$. There are two time tests and six assignments of these vertices to the three positions of the unit model. In the `order` field the model letters use $A=0$, $B=1$, $D=i$, with $C=1+i$ the missing vertex $R$. Thus `BAD` assigns the right angle to the middle time. The field `right_vertex` reports which of $X,B,V$ has that angle.

* `XV` prescribes the duration from $X$ to $V$ through $B$.
* `BV` prescribes the duration from $B$ to $V$. Here the [A60 solver](ORDERS.md) uses the complementary arc $V,X,B$.

The signed `degree` counts contacts with $R$ strictly interior and nonzero winding of $B\to V$ closed by the chord back to $B$, about $X$. Its orientation is the A60 orientation of the moving starting time and the third boundary time. For each connected set of solutions the solver includes vertices and overlaps and computes the degree by a difference of winding numbers. It checks the missing corner throughout the set. A boundary square gives `degree: null` for that test and a witness in `boundary_squares`. Those witnesses use the A60 model letters and lap times. The contact list then shows only the remaining components certified to have $R$ interior.

## Contact readings

The `contacts` records use **edge units** for sample times and nonsupport arcs. The period is the number of edges. Each contact is one representative of a whole connected set. The two bad-vertex flags are the additional tests at $B,V$ of A81. The angle at $X$ already fails the principal test. The coefficient `h` gives
$$
             V-X=h(V-B).
$$
The checker validates strict interiority of $X$ in the terminal hull by all its oriented edges. The squared diameter and chord refer to the terminal subarc. For the full arc the certificate compares a dyadic lower bound on its polygonal length with a dyadic upper bound on $2|X-B|+|V-X|$. Strict inequality follows from the hull test, so successive dyadic refinements terminate.

The flag `every_projection` uses the finite set of directions perpendicular to an edge of the arc or to a tested displacement. Between consecutive such rays the difference of the two sides of the variation bound is linear in the projection vector. Checking the rays therefore suffices for all directions.

An optional `incidence` identifies one of the two local configurations in A87 §2 when the two maximal nonsupport arcs are adjacent in the indicated order. For `alpha` the checker verifies chord intersections on both sides of $X$ within its nonsupport arc. For `beta` it checks the intersection between $X$ and the shared support. This test uses the positions of the vertices. It does not require a second bad angle or a nonzero class degree.

In the example, test `XV` with order `BAD` has an `alpha` contact at times $0,3,8$. Its winding is one and its local degree is zero. At the same prescribed duration, the `BV` tests with orders `BAD` and `DBA` have degrees $-2$ and $1$. These are finite polygon readings. They can depend on the chosen gap.

The program exits with code 0 after a valid calculation, including tests with a boundary square, and 2 on invalid input or file errors.
