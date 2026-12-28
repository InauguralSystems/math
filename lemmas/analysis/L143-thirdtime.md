# L143 · The order of the third corner

Status: Proof draft

Depends on: L142

## Statement

Fix an interior or exterior conformal boundary parametrization $\gamma(t)=f(e^{2\pi i t})$. The interior Riemann map may have any interior point as $f(0)$, and the exterior map fixes infinity. Fix a forward side gap $0<q<1$ with $q\ne1/4$. For side endpoints at parameters $t,t+q$, let the third vertex have parameter $t+s$ with $s$ in one chosen interval $(0,q)$ or $(q,1)$. Count signed entries of one completed corner while the other is strictly inside, assuming no square at that gap.

For the exterior parametrization a positive count forces an inside contact at a strictly smaller $s$ than an outside contact. For the interior parametrization it forces the reverse order. Negative counts reverse the conclusions. The two contacts can be joined by a continuous family of exact triangles with strictly increasing $s$. The family meets a square on a finite intermediate contour. A separate signed identity counts such squares between two cuts in $s$ using positive multiplicities of holomorphic roots.

## Argument

Normalize the proposed third vertex relative to the first two. At fixed times its shape is holomorphic in the conformal disk coordinate, including at the round end where the required shape is absent. Regular perturbations give arcs directed by increasing third time with opposite boundary signs at their two ends. The limiting arcs are graphs because every fixed-time fiber is totally disconnected. On a time strip, counting the boundary degrees with the fourth corner inside gives the correction by level squares.

## Scope

The local order theorem uses no oddness assumption. Under global exclusion L142 gives odd total. Thus on either face at least one chronological interval forces opposite witness orders in the two clocks at all nonquarter gaps. The ordering refers to different parametrizations and need not separate the two sets of contacts.

[L197](L197-trianglespeed.md) gives a speed estimate along differentiable branches of the interior shape equation and a counterexample to its radial interpretation.

[Full proof, A120](../../experiments/square-peg/lab/notes/thirdtime.md) · [Exact conformal examples](../../experiments/square-peg/lab/THIRDTIME.md)
