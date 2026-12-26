# A136 · A cyclic square from the hulls of forward arcs

Status: Proof draft

Take a positive Jordan traversal $p$. For two distinct points $a,d$ in this order let $H(a,d)$ be the convex hull of the **forward arc** from $a$ to $d$. Complete the chord on the right by
$$
             b=a-i(d-a),\qquad c=d-i(d-a).
$$
Then $a,b,c,d$ are in positive geometric order. Consider the test
$$
        b\notin\operatorname{int}H(a,d)
           \quad\text{or}\quad c\notin\operatorname{int}H(a,d).      \tag{1}
$$
**Either point may be on the hull boundary.** Which alternative holds can change along the loop. No regularity of the arc or of its directions is assumed.

**Loop criterion.** If (1) holds on a continuous loop of distinct ordered pairs with odd winding in the first clock, then the curve inscribes a square in positive cyclic order. That means the vertices occur on the curve in the order of a counterclockwise tour around the square.

**Finite criterion.** Choose $n\ge3$ marks in cyclic order. Use a clock of period $n$ taking the integer values at the marks. For each integer $j$ use these two moves in clock coordinates.
$$
        (j-1,j)\ \longrightarrow\ (j-1,j+1)\
             \longrightarrow\ (j,j+1).                             \tag{2}
$$
Move along the actual curve. If (1) holds throughout, there is a positive cyclic square whose four times are **not all in any one open interval** $(j-1,j+1)$. In particular its side is at least
$$
       \frac{1}{\sqrt2}\min_{\operatorname{dist}_n(s,t)\ge1}
                        |p(s)-p(t)|>0,                              \tag{3}
$$
where the clock distance uses the shorter way around the period. The shape of the clock within each piece is arbitrary.

The good side test of [L144](graphends.md) motivated (1). Here the parity input is the ordered count of [L77](suffix.md), independent of the bad diagonal contribution. In particular we need not prove that either parity of L104 vanishes on the given loop.

## 1. Removing possible contacts on supporting lines

For a chord with initial time $s$ and gap $h$ write
$$
     \alpha(u)=\frac{p(s+uh)-a}{d-a},\qquad 0\le u\le1 .
$$
In these coordinates the two targets are $-i$ and $1-i$. On a compact chord loop the gap stays away from zero and a full lap, so the normalized arcs vary continuously and are uniformly bounded.

Use the mixed degree of L77, with the chord varying along the loop. For the two complex equations take
$$
            \alpha(u)=-i,\qquad
            \alpha(v)=1-i-i\lambda,\qquad
            0<u<v<1,\quad 0<\lambda<M,                             \tag{4}
$$
where $M$ is sufficiently large. The variables are the loop parameter, $u,v,\lambda$. If a square occurs at $\lambda=0$ the loop already has an ordered square. Otherwise all boundary faces are free of zeros. For $u=0$, $u=v$, $v=1$ and $\lambda=M$ this follows directly from the equations.

Suppose (1) holds and there is no square on that face. We show the mixed degree is **zero**. Let $m=\int_0^1\alpha(t)\,dt$. Move both normalized targets $z=-i,1-i$ to
$$
                         z'=z+\epsilon(z-m)
$$
where we label the moved points $b',c'$ in that order, with the second ray still in direction $-i$. Take $\epsilon>0$ uniformly small, using compactness to keep every face free of zeros throughout. The mean belongs to the relative interior of the normalized hull. Indeed equality at a supporting functional implies that the entire continuous arc attains the same extreme. In dimension two every point on or outside the hull therefore moves strictly outside. In dimension one the arc lies on the real axis and both targets are already off that line.

At any first contact $\alpha(u)=b'$ for the moved target, the second target $c'$ is now outside the closed hull by (1). The suffix from $u$ to 1 closed by its straight return has winding zero about $c'$. The fiber degree in $v,\lambda$ is this winding modulo two. As in L77 §3, the return along the three other edges of the parameter rectangle can be replaced by the straight return. The translated ends $b'-c'$ and $1-c'$ stay close to $-1,i$ and their translates by $iM$ stay in the same open half-plane $y-x>0$.

For arbitrary continuous data the first contact set is compact. The fiber boundary exclusions and the zero fiber degree persist on a neighborhood of it, using $v=u+(1-u)t$. Perturbing just the first residual there to finitely many regular zeros and using the product rule gives degree zero for (4). This argument allows tangencies and contacts that persist through intervals. It explains the strict interiors in (1).

## 2. The loop and the size conclusion

If there were no positive cyclic square anywhere, L77 Sections 2–5 give odd degree in (4) on a loop of odd winding. Indeed deform the loop to its winding number of copies of a fixed-gap loop. An ordered square is the only possible obstruction at $\lambda=0$. This contradicts §1, proving the first criterion.

For the finite criterion, suppose instead that **each** positive cyclic square fits in some open interval $(j-1,j+1)$, which may depend on the square. We compute the same odd degree on the loop (2) under this weaker hypothesis.

In the cylinder of ordered clock pairs $(s,t)$ with $s<t<s+n$, let $U$ be the region between the diagonal and the staircase (2). For $j-1<s<j$ its upper edge is at $t=j+1$. At $s=j$ the interior extends only to $t<j+1$, with the vertical part of the staircase starting there. All gaps below 1 belong to $U$.

For any four distinct times lifted in increasing order
$$
              j-1<t_1<t_2<t_3<t_4<j+1,
$$
exactly one cyclic labeling has its first and last times in $U$, and none is on the staircase. Indeed $(t_1,t_4)$ is below it, including when $t_1\ge j$. For every other start the last lifted time is at least $t_1+n>j+2$, whereas the staircase reaches at most $j+2$ over these starts. This uses $n\ge3$. Thus the square face of the loop is empty.

Pass to sufficiently close smooth positive embedded approximations as in L77 §2. The mixed degree on the staircase is unchanged by uniform closeness and the boundary exclusions. Every positive cyclic square on these approximations still fits in some such open interval. Otherwise a subsequence of counterexamples limits either to a positive cyclic square of the original curve or to four coincident times, by injectivity. Both alternatives lie in the open cover condition.

On one such smooth approximation, truncate $U$ below at a small positive gap $\eta<1$. Use (4) with $(s,t)$ varying in this truncated region, $h=t-s$, taking $M$ large for the whole compact region. At sufficiently small gaps the first equality is impossible by uniform convergence of the normalized smooth arcs to $u$. Thus no square is lost below the cut and the lower face contributes zero. The mod-two boundary degree identity of L77 leaves the staircase degree equal to the square-face degree at $\lambda=0$.

At that face the four clocks are
$$
                  s,\quad s+uh,\quad s+vh,\quad t .
$$
As in L77 these are coordinates for cyclically labeled points and normalization is an invertible change of the residuals. The labeling observation gives exactly one representative of every positive cyclic square orbit. By compactness it also gives a single representative on neighborhoods of the zeros in the cyclic quotient. Hence the face degree is the full smooth positive cyclic square degree, which is odd by L77 §2. The calculation is on a compact domain with piecewise linear boundary in clock coordinates. It requires no transversality of the original curve.

This contradicts §1. Finally, if all pairwise clock distances of the resulting square were less than 1, lift three times within distance 1 of the fourth. The spread is less than 2. A spread of at least 1 would give the two extreme times circular distance at least 1 since $n\ge3$. Thus the spread is less than 1, and the four fit in an open interval of radius 1 centered at an integer. This proves (3) since the diameter of a square is $\sqrt2$ times its side.

## 3. Example outside the annulus bound

The [exact example](../ARCHULL.md) uses the eight extreme points of a long octagon as marks. On the bottom face replace the segment from $(-9,-2)$ to $(9,-2)$ by the polygonal path through
$$
                   (-8,1),\quad (0,-1),\quad (6,1).
$$
The other six marks are $(10,\pm1),(\pm9,2),(-10,\pm1)$. All 22 moving edges in (2) pass (1). An independent direct search gives, among others, the square
$$
       (-3/2,-5/8),\quad (9/8,-5/8),\quad (9/8,2),\quad(-3/2,2)
$$
of side $21/8$. Its times are on nonadjacent marked pieces.

[Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2) gives a square in an annulus of radius ratio $1+\sqrt2$ for a generating loop. In this example any such center lies in the interior, so the inner radius is at most 2 by vertical width. The outer radius is at least 10 by horizontal width. The ratio is at least 5 for every center of winding one. The annulus result does not supply this test. The example is polygonal and is covered by other known square theorems.

A failure of (1) on a chosen loop is inconclusive. We have no construction of a passing loop for a general Jordan curve.
