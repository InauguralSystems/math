# L345 · The first logarithmic spiral families

Status: Proof draft

Depends on: L72, L330, L334, L338, L340, L341

## Statement

For $P(r)=r\exp(i\omega\log r)$ the first positive rate giving a square on $P,-P$ is in $(4.90775668,4.90775669)$. On one arm alone it is in $(9.97260961,9.97260962)$. Each first rate gives one normalized shape up to the arm symmetries. The square test has rank three and the common motion moves every corner. On $P,iP$ the first rate is $\pi/(2\log2)$ and one corner stays at zero.

In L340 with opposite arms approaching their first rate, a common leading phase drift as in A316 (3) on model and coils suffices for turn-calm restorations. For the quarter-turn pair the three-corner bound (4) suffices.

## Argument

Normalize the largest corner. Two scalar phase tests remain. The first has a unique fold and the second decreases along each branch by strict convexity of $x\log x$. Rational enclosures separate the two branches. The same weighted phase relation rules out noncollapsed mixed squares with the stated drift. At the quarter-turn pair a second-order bound replaces that relation. Collapsed squares are handled by L340.

## Scope

The limiting spiral may have squares at every scale. The phase hypotheses are additional restrictions on the approaching arms. The single-arm calculation excludes no configurations involving a second arm.

[Proof and examples, A316](../../experiments/square-peg/lab/notes/criticalspiral.md) · [Rational bounds](../../experiments/square-peg/lab/test_criticalspiral.py)
