# L320 · Two companion bounds at each radius above the largest square

Status: Proof draft

Depends on: L302, L305, L306, L307, L308, L309, L311, L313, L314, L315, L316, L319

## Statement

Write $S$ for the largest square side, zero if absent. For $t>S$ let $h_-$ be the greatest shorter companion (zero if absent) and $h_+$ the least longer companion (infinity if absent). For $S\le s\le D$ set $C_\pm(s)=S^2/2+\int_S^s h_\pm(t)\,dt$. Then $\min\{B(s),C_+(s)\}\le\lambda(1)\le B(s)+C_-(s)$. For a trace of positive area use the specified exterior limits.

## Argument

Keep the quadratic shear through the largest square side. Above it, changing its derivative within the gap between the two companion sets leaves the level unchanged. Approach the two ends separately with smooth slopes. Under square exclusion this recovers L316 at zero and quantifies the strict gap at every upper minimizer.

## Scope

The extremal companions can belong to different families. The bounds alone give no universal contradiction.

[Proof, A291](../../experiments/square-peg/lab/notes/sideorders.md)
