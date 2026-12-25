# Testing the A80 observer lists

Status: Proof draft · A98 / L121

[Angular charge argument](notes/potential.md) · [Lemma L121](../../../lemmas/topology/L121-potential.md) · [A80 signed control](notes/formal.md)

Run from the lab directory with the Python standard library.

```sh
python3 potential.py examples/potential.json
echo '{"twist":-1,"split":{"diagonal":"M","side-":"L","side+":"T"}}' | python3 potential.py -
python3 -m unittest test_potential
```

The first command starts with the observer labels of A80. The second uses a different split of the same signed events. Both search the same finite set of alternatives.

## What fails in the example

The input uses twist $-1$. A80's signed identities and cyclic state checks pass. Its row $M$ has $Q$ bad already on the boundary triangle. Use $(B,V,X)=(Q,P,U)$. The signed degrees on $BV,VX,BX$ are $(1,-1,0)$. Since the first endpoint defect is $-1$, the nonprincipal case of A98 requires a charged component on $T_-$ with angular triple $(1,-1,0)$ even if contributions on different gaps cancel in the third degree. Both displayed $T_-$ survivors of A80 have triple $(0,0,0)$. See `initial.missing`.

Of the 147 choices tested for this word, 84 pass the list checks before A98 and 36 retain the required angular labels. Every one of these 36 splits the diagonal pair $M$ alone. The nearest choice joins $K$ to its barred event on each diagonal list, separates $M$ from its barred event there, and leaves the two side lists unchanged. Splitting both $K$ and $M$ would leave a repeated $T$ edge in the negative diagonal cycle.

Passing this test says only that the required labels occur. The tool has no curve or actual contact set. It does not compute the potential, locate a gap, verify a signed weighted identity on geometric components, or establish realizability. The example shows why the missing label excludes one proposed assignment without excluding all assignments.

## Exact inputs and outputs

Supply an integer `twist`. Optional `word` must permute the twelve signed events of [the example](examples/potential.json). The default is A80's word. Optional `split` gives three strings of distinct row names in alphabetical order.

| Key | Allowed letters | Lists affected |
| --- | --- | --- |
| `diagonal` | K, M | Both $T_+,T_-$ |
| `side-` | K, L, M | $B_-$ |
| `side+` | K, M, T | $B_+$ |

For each list a named row and its barred event receive separate component labels. The other rows keep a common label for their two events. Each string must be nonempty. The default strings are `K`, `L`, `T` respectively. The finite search uses the same word throughout, allows multiple splits, and never merges distinct rows or inserts more events. The diagonal list can split only pairs present in both projections because diagonal transposition pairs the charges.

* `requirements` reads signed rows from [formal.py](formal.py) and tests their parities in all six orders of $B,V,X$. Each entry gives the three signed `degrees` in order $BV,VX,BX$ and the two `defects` in order $B,X$. The list's `required` triple is the angular sheet followed by the two endpoint defects in that list's own order. A transposed reading changes $(h,a,c)$ to $(1-h,c,a)$.
* A nonzero first defect uses the variant of A98 with odd $BV$ alone. If this defect vanishes, a bad vertex can still arise through the interior corner. In this case `uses_localization` flags the use of [A97](notes/seam.md) to obtain the displayed odd $BV,VX$ and even $BX$ parities on a single confined refinement. See A98 §5.
* `initial` checks the chosen split. After adjacent inverse cancellations, including across the cyclic seam, each split label must occur once, with alternating signs around the cycle and sheet zero or one. Each pair has the same sheet and opposite signed totals. Diagonal charges must have opposite signs and transposed triples on the two lists. The A80 word must match the successive quadrant and winding states, and its common-index totals must vanish.
* `search` counts alternatives for each diagonal split. `nearest` minimizes the number of changes of split membership across the three strings, counting the shared diagonal string once. Ties use the first combination by increasing string length and then alphabetically per key. `A80_original_passes` always refers to A80's original split for the supplied twist and word.

An exit code of 0 means at least one searched split passes the label checks, even if the initial choice fails. Code 1 means none pass. Code 2 indicates invalid input.
