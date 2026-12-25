# Four-point words from one complete diagonal

Status: Proof draft

[A56](notes/fiber.md) · [L79](../../../lemmas/topology/L79-fiber.md)

[fiber.py](fiber.py) classifies the diagonal crossings of a polygonal arc by words in the plane with three punctures. The complete diagonal determines which class gets the empty word. The checker then compares three outward directions separately for every word.

~~~sh
python3 -B fiber.py examples/fiber.json
python3 -B fiber.py - < examples/fiber.json
python3 -B -m unittest -v test_fiber
~~~

## Example

The [sample polygon](examples/fiber.json) has 14 edges and gap $15/28$. Its first contact has degree $+1$ and physical corners $A=(0,0)$, $B=(10,0)$, $C=(10,10)$, $D=(0,10)$. The suffix from $B$ to $D$ winds twice about $C$ when closed by its chord. The two outward crossings lift to different classes.

| Word | Whole diagonal | Inward | Outward A | Outward B | Outward D | All triples marked |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Empty | 1 | 0 | 1 | 1 | 1 | Yes |
| `d` | 0 | −1 | 1 | 1 | 1 | No |

The reversed inward crossing cancels the outward one for `d` on the whole diagonal. Here `odd_outward` is `["", "d"]` and `odd_marked_outward` is `[""]`. Across the polygon 14 of 16 contact components have marked base triples. The signed sums weighted by their local degrees are 2 for the identity and 1 for `d`. The canonical sum therefore has even parity, while the ordinary mixed degree is odd.

## Contacts and probes

Input follows [A54](SUFFIX.md) and [A55](MARKED.md). Supply `polygon` as a simple counterclockwise list of coordinate pairs and `gap` strictly between zero and one. An optional `status` must be `Proof draft`. Numbers can be integers, decimals or quoted fractions. A repeated first vertex at the end is optional. Each edge takes the same fraction of a lap. Times are lifted to preserve order across the parameter origin.

The checker uses [marked.py](marked.py) to find the connected components of right-triangle contacts $B=A-i(D-A)$ with prescribed forward gap from $A$ to $D$. A component with a nonempty `ABD_word` appears under `unmarked_contacts` and is excluded from the word calculation. The `index` is the zero-based component number in the A55 report. At the first knot of each marked component, normalize the four positions by subtracting $A$ and dividing by $D-A$. Then

$$
 A=0,\qquad B=-i,\qquad D=1,\qquad C=1-i.
$$

The variable point $X$ follows the suffix from $B$ to $D$. For each `probe` $P$ the hit equation is

$$
 X=C+t(C-P).
$$

For $P=A$ use the **whole diagonal** $-1<t<\infty$. This includes inward hits $t<0$ and outward hits $t>0$. For $P=B,D$ use only $t>0$. The three outward directions in the normalized plane point southeast, east and south respectively.

The field `time_interval` records a connected hit in laps, and `t_endpoints` records the corresponding probe parameters in traversal order. A point gives two equal entries. For an overlap the probe parameter is monotone by simplicity. The determinant $\det(C-P,X-C)$ gives sign $+1$ on passing from negative to positive, $-1$ in reverse and zero for a touch. Entry and exit signs across a collinear run give its single contribution.

## Choosing the empty word

Cut from each of $A,B,D$ in the direction from $C$ through that puncture. In normalized coordinates the cuts point northwest, left and up. They are disjoint and miss all probes. A crossing of a cut from right to left appends `a`, `b` or `d` respectively. Uppercase is inverse. Adjacent inverses cancel. Cuts use the same exact determinant and collinear-run rules as probes.

Read the cut words from the earliest hit along the suffix to every hit. For two such prefixes $u,v$, the loop from $C$ along a probe to the first hit, along the suffix in the required direction to the second, then back to $C$ reads $u^{-1}v$. This works because the probe portions miss all cuts. Group the **whole-diagonal** hits by equal prefix. The checker verifies that exactly one group has nonzero signed sum, equal to $+1$. If its prefix is $u_*$, the reported `word` for a hit with prefix $v$ is the reduced $u_*^{-1}v$. In particular, the earliest hit need not supply the empty word.

For each reported word the checker also tests three projections against the independently computed [triple words](MARKED.md).

| Remove both cases of | Surviving triple |
| --- | --- |
| `a` | $BXD$ |
| `b` | $AXD$ |
| `d` | $ABX$ |

After each deletion, reduce again. An empty result must correspond exactly to an empty triple word. The checker also verifies that two hits give equal results after a deletion precisely when their corresponding triple words agree. The bases differ, so the literal strings need not coincide. The field `marked` means that all four triples pass A55. A nonempty word can pass the three deletion tests algebraically.

## Reading the result

Each class lists signed sums on the complete diagonal, its inward part and the three outward probes. The checker verifies the bound of one in absolute value and equality of the outward sums across probes, including classes seen on only one probe. It checks the ordinary winding and A55 parity independently.

* `odd_inward` and `odd_outward` list the words with nonzero sums on those parts. `odd_marked_outward` retains only marked classes.
* `canonical_outward` is $k_1$, the empty word's outward sum. It is zero or one because the two diagonal parts sum to one in that class.
* `outward_by_word` sums each nonzero outward contribution times the contact's signed degree across marked components. `canonical_outward_mod2` is the parity of the empty-word sum. `marked_outward_mod2` includes every marked class from A55, and `unmarked_D_mod2` is A54's unrestricted result.

[A56](notes/fiber.md) explains why signed sums are constant along a contact component avoiding $C$. The individual hits shown are at the sample only. [A54](SUFFIX.md) checks the entire component for a square at this gap. If it finds one on a marked component, the checker computes `boundary_word` on the full diagonal at that particular witness, even if it lies between sample knots. An empty `boundary_word` identifies a distinguished square. One witness need not describe every square on the component.

The program conservatively omits split counts on any affected component and global sums at any gap with a boundary square. This includes a square on a different lift, even when the canonical splitting in A56 would still make sense. The full diagonal remains available on marked contacts. These are finite computations and do not settle the existence of a distinguished square on a general Jordan curve.

* Exit 0 means `computed`.
* Exit 1 means `square_at_gap`.
* Exit 2 means invalid input or a file error. Rational results are strings.

The [tests](test_fiber.py) include a noninitial reference class, an outward sum of $-1$, cancellations on just one probe, collinear runs, a square with a nonempty word and a gap square inside a contact family.
