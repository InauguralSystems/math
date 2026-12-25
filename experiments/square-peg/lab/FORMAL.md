# A80 · Checking the signed diagonal control

Status: Proof draft

[Proof note](notes/formal.md) · [L103](../../../lemmas/topology/L103-formal.md) · [Example](examples/formal.json)

The checker uses exact integers to rebuild one family of signed contact tables. It tests how much the equations alone can exclude. A pass gives a formal assignment. It does not certify a Jordan curve realizing the assignment or a counterexample to the square peg conjecture.

From this directory run

```sh
python3 formal.py examples/formal.json
echo '{"twist": -1}' | python3 formal.py -
python3 -m unittest -v test_formal
```

## Input

Give a JSON object with integer `twist`. It records the number of full turns of the pair $C,D$ in A80 §1. Optional `word` is any permutation of the twelve strings in the example and defaults to their displayed order. Optional metadata `status`, `test` and `lemma` must agree with that example. Other keys are rejected.

The letters name a row and a gap in A80 (1). An `x` hit tests corner $C$ of the moving side and a `z` hit tests $D$. A leading minus sign places the other corner outside and negates the row's signed entry. The sign of an actual crossing is reported as `entry`.

## Readings

* `rows` starts from the chronological lists and the six lifted directions in units of $\pi/4$. It computes the five turn defects and order bit in `labels`, the deletion slot and insertion arc for each root, and the signed gap counts. The zero row `J` keeps the cancellation from omitting $B$. The positive row `K` sums the four rotations.
* `A60` gives the two signed triples in the respective orders $x,y,z$ and $x',y',z'$. The same conventions index each matrix in `A62`, by gap first and by insertion arc second.
* `sides` and `y_G` give signed totals before parity reduction. Each `cut_jumps` value contributes to every integer cut at or below its `maximum` for the specified tuple. The two surviving jumps give total $-1$ at cut zero on the zero tuple and zero elsewhere.
* `letters` records the membership signs and ordinary windings before and after each event in order $D,C$. Each `broken_links` pair disagrees in at least one coordinate. The cyclic seam is included.
* `projections` shows the four assigned observer lists with their cyclic reductions. Each `sheets` triple gives the winding sheet and endpoint defects of A79. The reduced charged pair must have opposite signs and one common sheet in $\{0,1\}$.
* `matching_order_count` enumerates permutations with matching states before the observer test, fixing `Kx` first to remove cyclic shifts.

At twist $-1$ there are eight orders with matching states. The example has $W=-1$, $y[G]=-1$ and no surviving common-index side degree. Twist zero gives two orders with matching states but the surviving tuple then has equal winding indices. For every other integer twist the state graph is disconnected as proved in A80 §5.

Exit **0** means the supplied order passes all formal tests, including vanishing common-index degrees. Exit **1** reports a failed control with its exact readings. Exit **2** indicates malformed input. The tests cover the cyclic seam, both signs, large twists, all matching orders of the two exceptional twists and invalid inputs. Geometric continuation, projected arcs of observer components and full four-point lifts are outside the computation.
