# L300 · The enclosed area bounds an integral of rectangle sides

Status: Proof draft

Depends on: L296, L298

## Statement

On every Jordan curve of diameter $D$, let $Y(s)$ be the largest companion side of an inscribed rectangle with one side $s$, or zero when no such rectangle exists. Then $\int_0^D Y(s)\,ds\ge A$, where $A$ is the area of the closed Jordan domain, including the trace. The circle attains equality. The largest shorter side $m$ satisfies $A\le D^2\arcsin(m/D)+m\sqrt{D^2-m^2}-m^2$. Equality in this last bound forces a square of side $m$.

## Argument

On a smooth curve the L298 lifetime runs from the area down to zero in endpoint values. An elementary Sard argument gives a companion of length equal to the absolute derivative almost everywhere. Integrate and pass to exterior conformal approximations by compactness and reverse Fatou. The upper bound from $m$ follows by integrating the diagonal constraint with a cap between $m$ and $\sqrt{D^2-m^2}$.

## Scope

The largest companion can jump. The inequality does not imply equality of sides in general.

[Proof, A271](../../experiments/square-peg/lab/notes/sideintegral.md)
