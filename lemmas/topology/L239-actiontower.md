# L239 · A connected rectangle graph with prescribed action down to zero

Status: Proof draft

Depends on: L33, L230

## Statement

For every $0<a\le A/2$ there is a null-trace Jordan curve enclosing area $A$ and a fixed acute angle $\beta_0=2\arctan(1/4)$ with rectangles at every sufficiently small squared half-diagonal $r$. Their alternating primitive is $B=-a$, giving the positive action $C(r)=a-r\beta_0$ with $-C'=\beta_0$. The same graph persists exactly on compact positive scale intervals of one polygonal approximation sequence.

## Argument

Place successively smaller copies of a polygonal arc in disjoint strips. Their designated scale intervals meet end to end. A radial twist changes the primitive at one corner without moving any of the four corners. Its contribution cancels on exiting the twist disk. The twisting strength compensates for the scale factor in the area.

## Scope

This satisfies the scalar identities and angle conclusion of L238. There is no claim that this graph is selected by the class of L234. Every piece has a square and the radial twist itself forces another. The example identifies where square exclusion must enter an argument about the whole graph.

[Construction and controls, A210](../../experiments/square-peg/lab/notes/actiontower.md) · [Rational checker](../../experiments/square-peg/lab/actiontower.py)
