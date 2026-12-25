# L12 · One family must sweep every interior observer

Status: Proof draft

Depends on: L1

A single interior point missed by all eligible chords would force an inscribed square.

## Hypotheses and argument

Let $\gamma$ be a counterclockwise Jordan traversal. For distinct boundary points $P,Q$ call their directed chord eligible if the two remaining corners $R=P+J(Q-P)$ and $S=Q+J(Q-P)$ from [L1](../geometry/L01-square-completion.md) are strictly inside. Here $J$ rotates by $+\pi/2$ and the cyclic order is $P,Q,S,R$.

The input from [Hugelmeyer, proof of Theorem 1, p. 6](https://arxiv.org/pdf/2301.01340#page=6) is an end-to-end path of eligible chords under the hypothesis of a square-free Jordan curve. This is the stage before moving the first two vertices outside. The observer consequence below is the deduction being recorded.

Write $P=\gamma(t)$ and $Q=\gamma(t+u)$ with $0<u<1$. Fix any interior $O$ and lift the argument of $\gamma(t)-O$ to $\phi(t)$ on the real line. Its winding is one, so $\phi(t)-2\pi t$ is continuous and periodic. Along that path $\phi(t+u)-\phi(t)$ tends to $0$ and $2\pi$ at opposite ends, uniformly in the choice of $t$. At $\pi$ the observer lies on the open segment $PQ$. The path was chosen before the observer, so the same path sweeps every interior point.

## Control and sources

The [seven-edge calculation](../../experiments/square-peg/envelope/Envelope_Notes.md) excludes eligible chords meeting $[0.85,1.95]\times[0.05,1.15]$ under the stated enclosure and coordinate-error hypotheses at $0.0005$. The bounds become inconclusive at $0.001$. The [clipping calculation](../../experiments/square-peg/envelope/Envelope_Check.py) and [second check](../../experiments/square-peg/envelope/verify_envelope.py) concern 196 cases per tolerance. This argument gives no quantitative size and no universal construction of a missed point. [L13](L13-filled-square-parity.md) proposes a separate size bound.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
