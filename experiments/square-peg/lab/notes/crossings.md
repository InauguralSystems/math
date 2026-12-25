# A12 · Counting passages below a narrow burst

Status: Proof draft

A large angular change on a small radial interval forces a square if the path makes few full passages across a specified inner band. We count passages in **time**. The angle need not be monotone and the path may leave the band between visits.

## 1. The finite comparison

Use [A11 §§1–3](returns.md). For this comparison it suffices that the path starts at zero and stays off zero thereafter. Write $r=|z|^2$ and let $\phi$ be the continuous angle in turns. Divide squared radii by $u>0$ with $4u<\max r$. In the new units let $T(q)$ denote the first hit of $q$ and let $\Omega([a,b])$ be the oscillation of $\phi$ between $T(a)$ and $T(b)$. Let $C$ be any upper bound for
$$
 |\phi(t)-\phi(s)|\quad\text{when }0<s\le t,\quad r(s)\ge 1/2,\quad r(t)\le r(s).
$$

Fix $0.62<\alpha<\beta<0.894$. Let $Q$ be the maximum number of time intervals with pairwise disjoint interiors on which $r$ passes from one boundary of $[\alpha,\beta]$ to the other, in either direction. Each can be trimmed to stay inside the band. Uniform continuity gives a positive lower bound on the duration of a passage, so $Q$ is finite.

For $0<d\le 1/100$ set
$$
 H=\Omega([1,1+d]),\quad K=\Omega([1+d,2+2d]),\quad P=K+2(C+4),
$$
$$
 L=\lceil C+2\rceil,\qquad N=2Q+3 .
$$

**Claim.** If the path contains no square and $d(P+1)\le 1/1000$, then
$$
 H\le 4C+P+2(C+1)+2(P+2NL+2). \tag{1}
$$
In particular the cost of the outer oscillation is linear in $K$, with coefficient independent of $C$. The remaining cost is $O((1+C)(1+Q))$.

## 2. What the ordered equations provide

Suppose (1) fails. Apply the construction of A11 §3 up to the proof of the ordering of the angular indices. We give details of how the change of $N$ enters. The initial loss of $4C$ gives an actual crossing of $[1,1+d]$. Removing the part within $C+1$ turns of the enlarged outer range leaves a passage with angular range greater than $P+2NL+2$. This supplies $2N$ integer targets with spacing $L$. The two ordered simplices and the connected fixed set use just this number of targets. The final comparison of the first and last indices in A11 is the only step there that needs its specific large value of $N$. We omit that comparison.

In particular we have a compact connected set $E$ of states $p$ with common outer time $s(p)$, and ordered inner times
$$
 0<w_1(p)<\dots<w_N(p).
$$
These times are continuous on $E$. Put $y=r(s)$ and $x_i=r(w_i)$. The following properties will be used.

- The range of $y$ includes $[1+d,1.5]$. Indeed the projected interval of outer times runs from $s_0$ on the middle crossing to $T(1.5)$. The range of $\phi(s)$ has length at most $P$.
- The $x_i$ are strictly increasing in $i$ at each state and $2\le x_i+y\le2+2d$.
- For constants $m_i$ one has
$$
 m_i-d\le F_i:=\phi(w_i)-\phi(s)\le m_i+1/2+d,
 \qquad m_{i+1}\ge m_i+1/2 .
$$

The last inequality uses the alternating integer and half-integer indices in A11. Its proof compares consecutive indices by matching inner times from different states. A decrease of at least half a turn would allow a total loss of less than $C+4$ in the outer angle from its initial high value to the outer band, which is impossible. The argument works for each pair independently of $N$.

## 3. Two starting radii

Let $\ell_i=\min_E w_i$. These numbers strictly increase, by evaluating $w_i<w_j$ where $w_j$ is minimal for each $j>i$. Fix an odd $i\le 2Q+1$ and put $j=i+2$. Thus $m_j-m_i\ge1$.

From any state $p$ with $w_i(p)\ge\ell_j$, choose a new state $p'$ with $w_j(p')=w_i(p)$. This is possible because $w_j(E)$ is an interval containing $\ell_j$ and $w_j(p)>w_i(p)$. Equality of the two inner times gives
$$
 \phi(s(p'))-\phi(s(p))=F_i(p)-F_j(p')\le -1/2+2d\le-0.48 .
$$
There can be at most $3P$ steps before we reach a state with $w_i\in[\ell_i,\ell_j)$. Meanwhile each step satisfies
$$
 0<x_i(p)-x_i(p')=x_j(p')-x_i(p')\le2d.
$$
The total decrease in $x_i$ is at most $6dP\le0.006$.

Start once at $y=1.10$ and again at $y=1.40$. In the first run the terminal $x_i$ is at least $0.90-0.006=0.894$. In the second it is at most $0.60+2d\le0.62$. Both terminal times belong to $[\ell_i,\ell_{i+2})$. By continuity this time interval contains a passage across $[\alpha,\beta]$, irrespective of the order in which the terminal times occur. The $Q+1$ choices of odd $i$ give disjoint intervals, contradicting the definition of $Q$. This proves (1).

## 4. Scope

[The exact test](../RADIAL.md#counting-inner-passages) uses $[0.65,0.85]$. The flexibility in the band allows a small shift of the scale while keeping the original band fixed. For instance if $1\le p\le1.01$, then $[0.65/p,0.85/p]$ still lies strictly inside $(0.62,0.894)$.

A wide burst need not meet the width hypothesis. Also a large $Q$ can make (1) weaker than A11. Neither test decides whether a square exists when its sufficient condition fails.
