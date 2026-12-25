# A connected family need not be unique

**Counterexample draft for a stronger statement.** [The L13 continuation argument](Review.md) only needs at least one component spanning the two depth-ratio endpoints when no square covers the observer. Here there are at least three distinct spanning components. The polygon itself contains several inscribed squares.

## Construction

Use $O=(0,0)$ and join the following vertices in order, then close the polygon. The decimals below are exact.

$$
(-20,-3.1),(20,-2.9),(20,0.8),(-15,1.15),
(-15,1.85),(20,2.2),(20,2.9),(-20,3.1).
$$

For $-15<x<20$ the two strips of the closed domain are between $b,n$ and between $N,t$, with

$$
b(x)=-3+x/200,\quad n(x)=1-x/100,\quad
N(x)=2+x/100,\quad t(x)=3-x/200.
$$

The strips join at the left. The observer is interior to the lower strip.

## No square covers the observer

The horizontal and vertical spans of a square are equal by quarter-turn symmetry. A square containing zero with vertices in the closed domain has both spans at most $6.2$, so every vertex has $|x|\le6.2$. Thus any boundary contacts must be on the four displayed lines.

For an inscription, the lowest vertex must lie on $b$. Its height is at most $-2.9$. The second-lowest height cannot exceed the center height, which is at most $(-2.9+3.1)/2=0.1$. That vertex also lies on $b$. These two vertices are adjacent because $b$ is a supporting line. The top two lie on a parallel line, with height difference at most $6.2/200=0.031$. The three upper height bands are separated by more than that. The top vertices must therefore be on a single upper line, but none is parallel to $b$. This excludes coverage. Exact enumeration in [the check](review_checks.py) finds eleven geometric squares, all missing zero.

## Three spanning families

Allow the two added corners to be on the boundary or inside. For each upper line $L\in\{n,N,t\}$, put $x=my$ and use

$$
P=(mp,p),\quad Q=(mq,q),\quad
p=\frac{-3}{1-m/200},\qquad q=\frac{L(0)}{1-mL'}.
$$

Set $\Delta=q-p>0$. The other two corners are obtained by adding $(-\Delta,m\Delta)$. In particular

$$
y_R-b(x_R)=(m+1/200)\Delta,\qquad
y_S-L(x_S)=(m+L')\Delta.
$$

Start each arc at $m=-1/200$. Then $R$ lies on $b$ and $S$ is interior. For $-1/200\le m\le1/4$, all abscissas are between $-7$ and $1$, and $y_R\le -2.99+6.02/4<0$. Thus after the start $R$ stays strictly in the lower strip.

- For $L=n$, stop at $m=1/100$. Until then $S$ lies just below $n$, within $0.015(6.02)$ of it, and ends on $n$.
- For $L=t$, stop at $m=1/200$. Until then $S$ lies just below $t$, within $0.01(6.02)$ of it, and ends on $t$.
- For $L=N$, $S$ starts strictly above $N$ and below $t$, and stays above $N$. At $m=1/4$ its height exceeds $3.25$. Stop at the first contact with $t$.

Each arc therefore joins the two opposite types of third-corner contact. The depth fraction runs from zero to one by continuity. A member of the full weakly eligible chord set also gives a closed square containing zero with all vertices in the closed domain. The same span bound confines its $Q$ to the four disjoint line segments in $|x|\le6.2$. No connected set can change which line contains $Q$. These three arcs therefore belong to distinct components.

Some of these chords pass outside the domain. The [definition](../../../definitions/README.md) requires boundary endpoints, with no restriction on intermediate points of a chord.
