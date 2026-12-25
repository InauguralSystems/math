# Angular labels for sides and diagonals

**Proof draft** · [A74](notes/bridge.md) · [L97](../../../lemmas/topology/L97-bridge.md) · [Example](examples/bridge.json)

[bridge.py](bridge.py) reads the [three contact counts of A72](PRISM.md) with six more angular labels. It computes winding numbers directly along polygonal arcs, checks their agreement with the lifted angles, then tests the parity identities that absence of squares would require.

~~~sh
python3 -B bridge.py examples/bridge.json
python3 -B bridge.py - < examples/bridge.json
python3 -B -m unittest -v test_bridge
~~~

## Worked example

The [pentagon](examples/bridge.json) has gap $13/17$. There are seven retained contacts and the side winding is $-1$. The sole $x$ hit has diagonal readings $(X,Y)=(0,1)$ and side indices $(k_D,k_C)=(0,1)$. It fails the angular condition $G$. The five $z$ hits all have $X=Y$, so the cut excludes them in this reading. Four of the five have side indices $(1,1)$ and their signed counts cancel.

The sole $y$ hit passes $G$. Thus the zero-defect side parity is zero and the special diagonal parity is one, consistent with A74 (10). But the angular three-gap balance and common-index cuts both fail. An independent [segment search](SEARCH.md) finds nine squares. At gap $2/17$ the same polygon instead fails the parity in (10).

## Input and limitations

Use the same JSON as [prism.py](prism.py). Supply a simple counterclockwise `polygon` or `xy` with equal edge times and a rational `gap` in laps, defaulting to $1/2$. A repeated closing vertex is allowed. Use integer, decimal or quoted rational coordinates. Times in the report are in **edge units**, in the order $U,P,Q$.

Each calculation needs isolated transverse hits in open edges and no square at a tested contact. The report gives `regular=false` and a reason if the underlying prism check encounters a degeneracy. Exit 0 means a report was generated, including irregular reports. Exit 2 indicates invalid input or a file error. On a regular report a nonempty `violations` list contradicts the square-free hypothesis. An empty list leaves existence open for these tests.

## Reading a hit

The four geometric vertices have positive order $U,P,Q,R$. At the retained contact $U,P,Q$ lie on the boundary and $R$ is interior. Its `component` is the incident strict diagonal component of A72. The `entry` sign is positive on entering the domain. The prescribed forward gap determines the test.

| Key | Forward gap | Entering point | Side reading |
| --- | --- | --- | --- |
| `x` | $UP$ | $Q$ | $A=U,B=P,C=Q,D=R$ |
| `z` | $PQ$ | $U$ | $A=P,B=Q,C=R,D=U$ |
| `y` | $UQ$ | $P$ | Diagonal only |

The field `labels` gives $(a,b,c,d,n,g)$ of A74. The first four defects measure the directions $UP,UR,QP,QR$ relative to $UQ$. The defect $n$ uses $PR$, and $g=1$ when $P$ belongs to the return arc $QU$. The angular condition `G` is $n=a=c+g$. It is necessary for $P$ to be supported. The field `diagonal_level` is $g-2n$, the lifted strip direction's floor in half-turns. The windings $X,Y$ about $R,P$ use the forward arc $UQ$ closed by its straight return, reading $P$ from the interior.

The checker gives both possible side tuples $(r,u,p,v)$ under `x_defects` and `z_defects`. At a prescribed side the corresponding `side_defects` determine `indices` in the order $k_D,k_C$. The `common` test requires $r=u$ and $p=v$. This also imposes vanishing of the individual connector windings. The cut $L\le -1-2q$ at `cut_at` $q=r+p$ gives `selected`. Equality of $X,Y$ selects $x$ and excludes $z$.

## Independent exact checks

For a defect comparing rays from a boundary pivot, join their endpoints in the closed polygonal domain avoiding the pivot. Close the path by the straight return and take the ordinary winding around the pivot. The return removes the principal angle between the rays, leaving the angle excess in turns. The result is independent of the chosen joining path since the closed disk minus a boundary point is contractible. For boundary endpoints choose their arc missing the pivot. For the interior endpoint $R$, travel from it toward the starting point until first meeting the polygon, then use the appropriate boundary arc. To compute $n$ add $a$ to the excess of the turn from $PU$ to $PR$.

The program reconstructs both side tuples by A74 (5) and checks them directly by these paths. It also evaluates $X,Y$ independently on the diagonal arc. For $Y$ move the observer inward along the left normal at $P$ by successive halvings until the displacement misses every other edge and the closing chord. The resulting reading must give $X=d-b$, $Y=1+c-a$. Strict-component labels must agree under transposition, which reverses the four defects.

The `unbalanced` list shows signed failures of $x+y+z=0$ within a refined class. The `unsupported` list shows a nonzero count with neither angular support alternative. The `parities` block reduces the two side counts at tuple zero, both common-index totals, the special diagonal count and the two cut totals modulo two. These last totals each have to be odd by [A65](COMMON.md) and A74. The [tests](test_bridge.py) include complementary cut conventions, the two chronological orders, multiple gaps, a balanced control and paths across a notch.
