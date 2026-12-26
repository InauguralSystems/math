# Which arc contributes to the contact degree?

Status: Proof draft

[A62](notes/insertions.md) · [L85](../../../lemmas/topology/L85-insertions.md) · [Input](examples/insertions.json)

~~~sh
python3 -B insertions.py examples/insertions.json
python3 -B insertions.py - < examples/insertions.json
python3 -B -m unittest -v test_insertions
~~~

Supply a simple counterclockwise `polygon` and a `gap` strictly between zero and one. Use integers, decimal numbers or quoted fractions. As in [orders.py](ORDERS.md) edges have equal times and reverse gaps use the complementary threshold. All three chords are always tested.

For each of the six gaps, `contacts` lists one sample per connected contact component, its signed local degree and the three arc windings around the missing corner. Each winding uses a straight closing segment and is constant on the component. For each arc, `mixed` adds the corresponding windings multiplied by the contact degrees. Their sum is the interior degree of A60. An exterior contact can contribute to the individual entries.

Independently, `labelings` sorts the [square search](SEARCH.md) by the arc containing the missing vertex. It retains just the labelings above threshold. Each square index begins at zero, and `first` is the vertex assigned to $A$. The local orientation uses the times of the three vertices in complementary arc order, followed by the time of $C$, as in A60. The program requires the resulting `square_sums` to coincide entry by entry with `mixed`. These are ordinary projected windings. Separating universal cover classes in A62 is a further mathematical argument.

At the sample's gap $1/10$, the $y$ comparison has the following cancellation.

| Insertion arc | Labelings | Signed sum |
| --- | ---: | ---: |
| $AB$ | 3 | −1 |
| $BD$ | 20 | 0 |
| $DA$ | 3 | 1 |

A square exactly at threshold supplies a witness and leaves that row undefined. A continuous square family makes the independent comparison inconclusive while preserving any defined mixed counts. The exit code is 0 when all eighteen comparisons pass, 1 for any inconclusive comparison and 2 for input errors. The [tests](test_insertions.py) include bends, vertices, signed multiplicities, exact thresholds and both traversals of the diagonal.
