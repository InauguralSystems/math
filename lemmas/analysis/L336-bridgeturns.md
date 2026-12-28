# L336 · Counting turns on the opposite-arm bridges

Status: Proof draft

Depends on: L72, L247, L328, L330, L331, L334

## Statement

The square-free tips of L330 and L331 can be chosen so that **every** shortest bridge after independent preliminary cuts is turn-calm as both cuts shrink to the tip. For either input diagonal and whole-loop area bounded away from zero, every passing square on the capped patch has real alternating primitive sum $O(r^2)$, where $r$ is the larger final cut radius.

## Argument

At depth $t$ in a coil of scale $\mu$, the lifted direction gains $t$ up to bounded error and the primitive gains $\mu^2t/2$ up to the error from the size of the window. Both unwind on the return. A closest cut has bounded depth. Thus the single deep pivot of L330 cannot pass with large primitive. For all other triples, classify the limiting model triples and choose the spacing to prevent opposite signs in the alternating turn from occupying coils of unequal scale. At equal scale, cancellation of turns also cancels the leading primitives. The joint bound of L247 then gives the estimate.

## Scope

The spacing is an additional choice in the original constructions. For general smooth or piecewise regular crosscuts, the first hits of a radially monotone version of the L331 barrier also fail at large sum when both joins use short turns and all three old vertices survive. The shallow case in A302 §8 also allows endpoint cusps with regular germs. This last assertion concerns the selected hits only. Neither control rules out a different example with cancellation between coils of unequal scale.

[Proof, A307](../../experiments/square-peg/lab/notes/bridgeturns.md)
