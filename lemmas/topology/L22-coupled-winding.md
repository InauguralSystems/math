# L22 · Coupled winding of the four corners

Status: Proof draft

Depends on: L16

Two windings read at the added corners and two read at the base endpoints obey one identity. A family approaching both ends satisfies a further restriction.

## Statement

Use the counterclockwise boundary, noncollapsed weak chords and interior readings $k_R,k_S$ of [L16](L16-contact-winding.md). Join $R$ to $S$ by a path $\alpha$ with open part in $\Omega$, and return along the straight segment $S\to R$. Write $j_P,j_Q$ for the winding of this loop about $P,Q$.

The four integers are well defined and locally constant, and

$$
F=k_S+j_P=k_R+j_Q.
$$

On any connected family of these chords with forward gap arbitrarily near both 0 and 1, $F\in\{k_R,k_S\}$. In particular $k_R=k_S$ then implies $j_P=j_Q=0$.

## Proof

A Jordan–Schönflies homeomorphism from the closed disk to the closed domain transports straight disk chords to a continuous choice of $\alpha$. Linear interpolation in disk coordinates homotopes any two choices with endpoints fixed and open parts interior. The closed return segment stays a side length from both base endpoints. Thus the loop avoids $P,Q$, and its windings are independent of the choice and locally constant.

First take $R,S$ interior. Write $\beta$ for the forward boundary arc, $\Delta_X$ for its argument change about $X$, and $A_Y$ for the argument change of $\alpha$ about $Y$. The difference $\beta(v)-\alpha(w)$ never vanishes on the parameter rectangle and has a continuous real argument there. Its increments along opposite edges give

$$
\Delta_S-\Delta_R=A_Q-A_P.
$$

The straight returns contribute $-\pi/4$ about either added corner and $+\pi/4$ about either base endpoint. Subtracting the corresponding closed-loop windings yields $k_S-k_R=j_Q-j_P$. At boundary contacts restrict $\alpha$ to $[\varepsilon,1-\varepsilon]$ and use the same rectangle identity. The arguments about $P,Q$ extend to both endpoints. The winding around the truncated interior endpoints stabilizes by L16 and the straight-base return angles tend to $-\pi/4$. Taking the limit proves the identity.

For the end restriction, take three distinct boundary support points, for example a diameter pair and a point farthest from their line. If all three were missed by both base endpoints, membership of each in the open forward arc would be locally constant. Near gap zero the arc contains at most one, and near gap one at least two. Connectedness forces an endpoint to attain a support point. At that chord the loop through $\alpha$ lies in a closed half-plane through this endpoint and misses the endpoint itself. Its winding there is zero. Local constancy on the connected family now gives $j_P=0$ or $j_Q=0$, proving the restriction.

## Scope and control

The [polygon and spiral tests, §5](../../experiments/square-peg/traversal/L12_joint.md) check the extra restriction and its limits. Even four matching zero indices can occur on disconnected families approaching different ends.
