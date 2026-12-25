# L1 · Square completion and total collapse

Status: Elementary

Depends on: none

Two distinct points fix the square once we specify whether they are a directed side or a diagonal.

## Statement and proof

In the plane let $J(x,y)=(-y,x)$. For any four points set

$$
\Phi(A,B,C,D)=(A+C-B-D,\ J(B-A)-(D-A)).
$$

Put $v=B-A$. The second equation fixes $D=A+Jv$, and the first fixes $C=A+v+Jv$. Conversely those choices give zero. If $v\ne0$, the equal perpendicular sides give a counterclockwise square with all four vertices distinct. If any vertices coincide, $v=0$ and all four coincide. Equivalently, with opposite vertices $A,C$ and midpoint $M$, the other vertices are $B=M+J(A-C)/2$ and $D=M-J(A-C)/2$.

## Control and source

Four copies of one boundary point always give a zero. A solver must enforce positive spread before counting a square. The [diagonal solver](../../experiments/square-peg/observer/direct.py) uses linear constraints on polygon edges. Its [test protocol](../../experiments/square-peg/observer/protocol.md) concerns finite inputs and excludes unresolved singular families.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
