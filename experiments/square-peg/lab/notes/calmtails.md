# Calm tails at one exceptional point

Status: Proof draft

## 1. What the tail has to control

Let $\gamma$ be a Jordan traversal of period one, with $p=\gamma(0)$
and locally finite length off $0$. This includes a loop smooth off one
point. Use a fixed closed interval $I=[-a,a]$ of length less than half
a lap about $0$. We call its image the patch. The same definitions
work for a simple compact arc with a marked interior point.

At stage $j$ keep the patch up to $u_j<0$ and from $v_j>0$ onward,
where $u_j,v_j\to0$. Join the ends with a simple rectifiable arc
$T_j\subset\overline B(p,r_j)$, $r_j\to0$, meeting the kept part only
at its ends. The cut points can be inside the disk. No first-visit
condition is imposed. Neither the discarded subarc nor the length
of $T_j$ is prescribed. The rest of a closed loop misses this disk
eventually. Parametrize the resulting simple arc $\eta_j$ on $I$,
keeping the original parameters outside $(u_j,v_j)$. Then
$\eta_j\to\gamma|_I$ uniformly by continuity at $0$.

On $\eta_j$ integrate $\lambda=(x\,dy-y\,dx)/2$ from the left end,
with real primitive $f_j$. For a square $P,Q,R,S$ in geometric cyclic
order, in **any** order on the arc, put
$$
  \Phi_j=f_j(Q)-f_j(P)+f_j(S)-f_j(R),\qquad
  M_j=\sup_{\text{new squares}}|\Phi_j|.
$$
A new square has positive side and uses at least one interior point
of the replacement. Take an empty supremum to be zero. The additive
constant cancels. Translating the origin adds the differential of a
linear function, which cancels because $P+R=Q+S$. Starting at the
next vertex changes only the sign. No period is used.

A sequence of tails is **calm** if $M_j\to0$. Equivalently every
choice of new squares along any subsequence on which they exist has
$\Phi_j\to0$. On a square-free patch all squares on $\eta_j$ are
new and their parameters tend uniformly to $0$. Indeed any sequence
of squares has a subsequential limit with one vertex at $p$. A
positive side in the limit would give a square on the patch.
Otherwise all four points tend to $p$, and parameter convergence
follows by injectivity and compactness. Thus on a square-free loop
the same test works on any smaller fixed patch. A primitive taken
around the long way on the closed loop could introduce an unwanted
period.

## 2. The implication from L212

**Claim.** If such a loop has a calm sequence, it contains a square.
More precisely, under square exclusion put $h=\sigma A/128$ as in
[L212 §1](localdefect.md), with $A$ the enclosed area and $\sigma$
from [L209](squarephase.md). For **every** sequence as above,
$$
                   \liminf_{j\to\infty} M_j\ \ge\ 16h .
$$
Thus for each $c<16h$ all sufficiently small cuts and tails have
$M_j>c$. Otherwise one could choose a violating sequence.

Suppose to the contrary that the loop is square-free and, after
passing to a subsequence, $M_j\le16h-\epsilon$ for some $\epsilon>0$.
On any compact rectifiable subarc the absolute signed area of a
subinterval closed by its chord is at most half its diameter times
its length, by centering at the initial point. Thus the marked set
of L212 is contained in $\{0\}$. Use the permitted enlargement to
$\{0\}$ in [L212 §5](localdefect.md#5-an-exclusion-using-finite-length-arcs).

For each **fixed** $j$, approximate $\eta_j$ by simple polygonal arcs
with both positions and real primitives converging uniformly on $I$,
as in that section. This uses a length bound only for the polygonal
approximations of that one arc. On all sufficiently fine such polygons
every square has $|\Phi|<16h-\epsilon/2$. Otherwise take a convergent
subsequence of its four parameters. A positive limiting square on
$\eta_j$ contradicts the bound on $M_j$. At zero side the four
limiting parameters coincide by injectivity of $\eta_j$ and the
primitive differences tend to zero.

Pick one such polygon per stage with both uniform errors below $1/j$.
At each parameter outside $\{0\}$ the replacements eventually agree
locally with the original traversal. Primitive differences on
shrinking intervals of the polygons thus tend to zero there, as
do their closing chord contributions. The sequence is admissible
in L212. Applying that result on $I$ with any fixed allowed parameter
span forces the zero error with $|\Phi|\ge16h$ on every late polygon.
A zero error is either a square or a collapsed tuple of sum zero.
Both alternatives contradict the choice of polygons.

The same proof gives a fixed neighborhood of errors on the
rectifiable replacements at each threshold $0<16h-\epsilon<16h$.
If a subsequence missed errors $e_j\to0$ at this threshold and fixed
span $\delta$, keep the same error and span at polygonal stage $j$.
Compactness of the closed span constraint and continuity of the error
and primitive preserve the omission at threshold $16h-\epsilon/2$
on all sufficiently fine polygons. The fixed neighborhood in L212
gives the contradiction. This version counts **all** tuples, allowing
coincidences. Only the zero error reduces to the new-square test.

The closest-pair case of the zero-error argument is in the supplied
draft *An L70 spiral with a return arm and two different approximation
sequences*, §4. Its two sequences show why finding one sequence
with very large sums does not refute calmness.
