# L148 · Prescribing the base and the longer leg

Status: Proof draft

Depends on: L142, L145, L146

## Statement

Suppose a Jordan curve has no inscribed square in any order. For every sufficiently small $s>0$ some $0<d_s<s$ has the following property. For **every** pair
$$
                   s-d_s\le b<M\le\sqrt2 s
$$
there are three points $X,Y,Z$ in order on a short arc with $|XZ|=b$ and $\max(|XY|,|YZ|)=M$. In a fixed positive period-one parametrization, the intervals from the parameter of $X$ through that of $Y$ to that of $Z$ have lengths tending to zero uniformly over the allowed pairs $(b,M)$ as $s\to0$.

## Argument

At side $s$ count positive squares with $A,B,C$ on the curve and $D$ strictly exterior. The exterior defect at $C$ from $D$ to $A$ is odd on a set of odd degree. Clip $DA$ to its first boundary hit $U$. The short arc between $A$ and $U$ contains $C$ or meets the continuation of the diagonal beyond $C$. Thus $|AU|<s$ while the arc reaches distance at least $\sqrt2s$ from $A$. Slide two points along this arc.

## Scope

This strengthens the band conclusion of L147 and does not use it. The margin $d_s$ is positive uniformly on compact subintervals of the small scales. Repeated returns of this form on a general Jordan curve remain possible in this argument.

[Proof and length test, A125](../../experiments/square-peg/lab/notes/exactleg.md) · [Checker](../../experiments/square-peg/lab/EXACTLEG.md)
