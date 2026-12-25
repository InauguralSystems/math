# L45 · Nested ellipses with moving centers and axes

Status: Proof draft

Depends on: L44

## Statement

Let $E_t=c_t+L_t\overline{\mathbb D}$ be nested closed ellipses increasing by inclusion on $0<t\le1$, with continuous centers and symmetric positive definite $L_t$. Assume $c_t\to c_0$, $L_t\to0$ as $t\downarrow0$, and that the ratio of semiaxes is at least a fixed $\lambda>1$. A Jordan arc $z$ starting at $c_0$ and following $z(t)\in\partial E_t$ either inscribes a square or is Liouville regular. A Jordan curve composed of finitely many such pieces and Liouville regular arcs therefore inscribes a square.

## Argument

Normalize by the initial ellipse on an interval of small relative area growth. Support inequalities in opposite directions bound both the displacement of the center and the variation of the normalized shape matrix. The polar decomposition changes a continuous phase by a bounded amount after removal of a constant rotation. The two windows of L44 now work in the original metric, even at arbitrarily high aspect ratios. Thus on a square-free arc the phase grows at most logarithmically in the reciprocal area.

Integrating by parts gives a continuous primitive using the bounded variation of the centers and shape matrices. On compact intervals away from zero a small perturbation of their interpolants gives strictly nested ellipses whose tracked arcs are piecewise regular. Their primitives converge uniformly. Truncation at zero gives the stated result.

## Scope

The centers need not be fixed and the phase may reverse. The argument still uses nesting and a fixed separation of the semiaxis ratio from one.

[Full argument, A22](../../experiments/square-peg/lab/notes/nested.md) · [Exact checks on sampled ellipses](../../experiments/square-peg/lab/NESTED.md)
