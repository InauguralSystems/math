# L18 · Noncollapsed contact accumulation

Status: Elementary

Depends on: L1, L17

When the two kinds of contact approach the same ordered base of positive length, the limit is an inscribed square.

## Statement and proof

For a Jordan curve $\Gamma$ with interior $\Omega$, take ordered boundary points $P,Q$ and their [L1](L01-square-completion.md) added corners $R,S$ in $\overline\Omega$. An $R$ contact has $R\in\Gamma$ and an $S$ contact has $S\in\Gamma$. If the two contact sets have a common limit in the space of ordered bases with $P\ne Q$, continuity and closedness put both corners on $\Gamma$. L1 gives four distinct vertices.

More quantitatively, on a nonempty compact set $A$ of such noncollapsed configurations with no double contact let

$$
m=\min_A\big(\operatorname{dist}(R,\Gamma)+\operatorname{dist}(S,\Gamma)\big)>0.
$$

For an $R$ contact and an $S$ contact in $A$, the $R$ position moves from the boundary to distance at least $m$ from it. The $S$ position makes the reverse change. Each displacement therefore has magnitude at least $m$. The [L17](L17-displacement.md) equations bound each above by $(1+\sqrt2)\max(|\Delta P|,|\Delta Q|)$. Thus the two contact sets are separated in the maximum endpoint metric by at least $m/(1+\sqrt2)$.

## Scope and control

Infinitely many alternating contacts along a continuous traversal with times converging to the same interior time give a double contact there. A common limit only at $P=Q$ gives no square. The [finite alternations and two separate infinite tails, §§4–5](../../experiments/square-peg/traversal/L12_returns.md) illustrate why the common noncollapsed limit matters.
