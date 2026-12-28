# L130 · Matching opposite arms at one tip

Status: Proof draft

Depends on: L129

## Statement

Two marked tips split a positive Jordan traversal into two arms. Suppose the entire curve lies in a closed right sector at each tip. Seek a positive square in positive cyclic order with two successive vertices on each closed arm. In its absence **one fixed tip** must satisfy the following condition.

Parametrize both arms on $[0,1]$ away from that tip, the outgoing arm $X$ forward and the incoming arm $W$ backwards. For every interior mark on either one there must be a pair $B=X(b),Y=W(y)$ using the mark and a common $s>1$ such that
$$
         B+si(Y-B)=X(a),\qquad Y+si(Y-B)=W(z),
         \qquad 0\le a<b,\quad 0\le z<y.
$$
The parameter pairs $(b,y)$ admitting such a match contain a connected subset whose closure in $[0,1]^2$ contains both $(0,0)$ and $(1,1)$.

## Argument

Use the connected rectangle family of L129, starting at a tip of collapse. At the opposite end of the family the outer two clocks both approach the other tip. Their joint projection gives the assertion. A determinant calculation confines the partner to an explicit disk for a radial record, and to a smaller disk for any mark when the arms are separated.

## Scope

The marks may be on folds. The full argument includes a version for wider openings subject to a restriction on rectangles through the tips. These tests are sufficient conditions for the square when a match is excluded at both tips.

[Full proof, A107](../../experiments/square-peg/lab/notes/armmatch.md) · [Exact path tests](../../experiments/square-peg/lab/ARMMATCH.md)
