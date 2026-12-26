# L194 · Moving the observer on a power spiral

Status: Proof draft

Depends on: L191, L193

## Statement

For the map of [L193](L193-powerclock.md), let the clock be $z=(a+w)/(1+\bar a w)$ with $|w|=r$. A sweep is exhausting if the source circles have centers $c\to0$ and radii $R\to1$. Write $m$ for the smallest gap in turns in the $w$ clock. On every exhausting sweep the two transported families satisfy
$$
 \lim\frac{m_{\rm tip}}{1-r}\in(23311.45,23311.47),\qquad
 \lim\frac{m_{\rm far}}{1-r}=+\infty.
$$
The finite limit is the same on every sweep. The supremum over exhausting sweeps of the limiting upper bound on the largest side equals the centered limsup, using a common physical scale.

A nested path starting at the central observer eventually puts the observer inside the surviving square with edge clearance greater than $0.11$ and $m_{\rm far}>0.10$. On the matching centered levels the smallest gap lies between $0.005336$ and $0.005337$.

## Argument

With $q=R/|1-c|$ and $z=c+(1-c)u$, the image differs from the centered image at radius $q$ by the similarity factor $(1-c)^{(4+17i)/100}$. Hyperbolic invariance and the gap identity of [L191 §2](../../experiments/square-peg/lab/notes/sizelaw.md) convert the limiting source differences of L193 into the displayed gap rates. The path is explicit. A speed comparison proves nesting, and interval calculations bound the clearance and gaps.

## Scope

The similarity argument is specific to this map. Section 4 of the proof gives the sharp cross-ratio bound under free changes of clock on a fixed disk. Section 5 gives a separate Jordan example in which hyperbolic separation diverges along a sequence of shrinking squares chosen from different families.

[Full proof](../../experiments/square-peg/conformal/power/movingclock.md) · [Reproduction](../../experiments/square-peg/conformal/power/README.md)
