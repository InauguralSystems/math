# L17 · Displacement at a 45° return

Status: Elementary

Depends on: L1

Returning one added corner to exactly the same place fixes the ratio and relative direction of the endpoint displacements.

## Statement and proof

Identify the plane with $\mathbb C$, where multiplication by $i$ is a positive quarter turn. For two ordered bases use $\Delta P=P_2-P_1$ and similarly for the other vertices. Subtract the [L1](L01-square-completion.md) equations to obtain

$$
\Delta R=(1-i)\Delta P+i\Delta Q,\qquad
\Delta S=-i\Delta P+(1+i)\Delta Q.
$$

Setting each difference to zero in turn and substituting into the other gives

| Fixed corner | Equivalent condition | Remaining displacement |
|---|---|---|
| $R_2=R_1$ | $\Delta Q=(1+i)\Delta P$ | $\Delta S=i\Delta P$ |
| $S_2=S_1$ | $\Delta P=(1-i)\Delta Q$ | $\Delta R=-i\Delta Q$ |

For distinct ordered bases satisfying either equality, both endpoint displacements are nonzero. The factors $1\pm i$ scale by $\sqrt2$ and rotate through $\pm45^\circ$.

## Scope and control

These are pointwise identities. A repeated corner can be interior. For example the bases $(0,1)$ and $(1,2+i)$ both give $R=i$. Deciding whether that point lies on a given curve is a separate test. The [local obstruction, §2](../../experiments/square-peg/traversal/L12_boundary.md) uses pairs arbitrarily close to a contact, with no eligibility requirement on those nearby pairs. The [return examples, §§4–6](../../experiments/square-peg/traversal/L12_returns.md) distinguish repeated contacts from a double contact and from an area contribution.
