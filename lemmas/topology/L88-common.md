# L88 · A common winding index for two completed corners

Status: Proof draft

Depends on: L16, L22, L27, L77, L83, L84

## Statement

Suppose a positive Jordan traversal has no inscribed square in any order. Complete each directed chord $AB$ by $D=A+i(B-A)$ and $C=B+i(B-A)$. Then a connected family of chords with both targets strictly inside spans all forward gaps, with **equal winding** of the arc $AB$ closed by its chord about $D,C$. A connected family with one fixed target on a fixed boundary arc and the other interior spans the gaps with the same index, using interior readings on the boundary. On each family the connector word of L27 is trivial.

## Argument

Use a disk chart to keep track of four lifted angles and the direction between the two inverse images. A cut in that last direction has a contact degree determined by two square orders. A support restriction eliminates intermediate terms of the rotation identity on two lines of integer tuples. The remaining total is odd. Separating selected and unselected contacts gives a spanning family in the strict region.

## Scope

If all nonsupport arcs fail both adjacent tests of L84, the common index can be taken to be zero. The formal parity identities alone permit an arbitrary common index.

[Full argument, A65](../../experiments/square-peg/lab/notes/common.md) · [Finite parity checker](../../experiments/square-peg/lab/COMMON.md)
