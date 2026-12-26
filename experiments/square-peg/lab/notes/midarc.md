# The two far vertices give the same arc integer

Status: Proof draft

## 1. What can cross a cut?

Assume there is no inscribed square with all four corners good. Take the positive period-one Jordan traversal $\gamma$ of [L178](contactlift.md) with trace $\Gamma$, interior $\Omega$, signed distance $\delta$ positive inside and interior clearance $\rho$. Use
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad a=1+t,\quad
 S=V+ia(V-R),\quad Q=R+ia(V-R)
$$
with $0<g<1$ and $t>0$. Keep all four corners good on the zeros of $(\delta(S),\delta(Q))$. Their order is $V,S,Q,R$ on the positive clock.

A contact $X$ is a point of $\Gamma$ on the boundary of some open disk contained in $\Omega$. At sufficiently small fixed gap take minus the degree of the two outputs in $(p,t)$. For a positive arc $I=[A,B]$ between distinct contacts use the restrictions
$$
\begin{array}{c|l}
 \mu_S(I)& S\in I^\circ\\
 \mu_Q(I)& Q\in I^\circ\\
 J(I)& S,Q\in I^\circ\\
 E(X)& X\text{ strictly on the forward arc }S\text{ to }Q .
\end{array}
$$
Each integer is independent of the sufficiently small gap. Indeed [L179 §1](arcflux.md) excludes both middle clocks at the specified contacts and the usual gap homotopy is compact on closed bands. The first quantity is $\mu(I)$ in L178. Taking the gap smaller than both complementary spans of $A,B$ gives
$$
             \mu_S(I)=J(I)+E(B),\qquad \mu_Q(I)=J(I)+E(A).          \tag{1}
$$
The arc $S$ to $Q$ cannot cross both endpoints at this gap. A departure from $I$ crosses $B$ and an arrival crosses $A$.

**Claim.** For every contact $X$ we have $E(X)=0$. Consequently all three arc readings agree as signed integers. This leaves the common total $Y$ odd on a whole lap. The comparison is between two assignments of the rectangle count, distinct from the L104 comparison.

## 2. Reading a restriction on the entire gap interval

Let $F(O)$ be the real change of argument along the positive arc $R$ to $V$ about an interior point $O$. Fix $c=3\pi/4$. At a hit $F(O)=c$, translate $O$ to zero and write $v=|V|$, $b=|R|$, $L=|V-R|$. Then
$$
 L^2=v^2+b^2+\sqrt2 vb,\qquad
 |S|^2=v^2+a^2L^2-\sqrt2 avb>2v^2+b^2 .                          \tag{2}
$$
Indeed the expression increases for $a\ge1$. By symmetry $|Q|^2>2b^2+v^2$. Thus both far vertices are strictly farther than $\sqrt3\rho(O)$ from the observer.

For any contact $X$ used in a restriction, suppose one can move from the center of a tangent disk at $X$ to $O$ through interior points $U$ satisfying
$$
                         |U-X|\le\sqrt3\rho(U).                    \tag{3}
$$
Each contact may use its own path. When $S=X$, the initial value $F(X)=\arctan(1/a)<\pi/4$ is defined since the complementary arc misses $S$, and follows from goodness there. First move along the disk radius and then along the given path. The radius has clearance equal to distance from $X$, so (2) excludes equality with $c$ throughout. Hence $F(O)<c$ when $S=X$. The same argument works for $Q=X$.

Under these hypotheses the integer in §1 equals the signed degree of
$$
                \big(\delta(S),\delta(Q),F(O)-c\big)
           \quad\text{in }(p,t,g),\qquad 0<g<1,\quad t>0           \tag{4}
$$
with the indicated restriction. On selected zeros of the first two outputs, homotope the last one to $h-g$ with $h>0$ sufficiently small. At the lower and upper gap ends the signs agree by L178 §1. At any forbidden endpoint equality of a middle clock $F(O)-c$ is strictly negative as just proved. $h-g$ is also strictly negative since L179 excludes those endpoint hits for $g\le h$. On the intervening compact gap band truncate $t$ by size. The square face is excluded by hypothesis. This gives compact homotopy on each restriction. Eliminating the decreasing coordinate yields exactly the minus sign in §1.

It is essential to use (1) on a short gap. At full gap the arc $S$ to $Q$ may pass through both endpoints. We compare degrees using (4) separately for each restriction.

## 3. Why this angle prevents collapse inside one fixed disk

At every selected hit in (4) the four rays from $O$ have maximum circular gap at most $3\pi/4$. To see this take $O=0$ and the positive horizontal direction along $R-V$. Then
$$
                  V=(-x,d),\quad R=(y,d),\quad x,y,d>0.
$$
The angle specifies $xy-d^2=Ld$, so $d\le L(\sqrt2-1)/2$ by $xy\le L^2/4$. The directions of $R,V$ lie in $(0,\pi/4)$ and $(3\pi/4,\pi)$ respectively. The other two points have height $d-aL<-L/2$, hence their mutual angle is less than $\pi/2$ by the dot product. The remaining gaps are each less than $3\pi/4$ by the quadrants. In particular $O$ is strictly inside the rectangle.

Now fix an open interior disk $B(C,D)$ tangent at a point $X$. Suppose observers $O_j$ in this **one fixed disk** tend to $X$. At any hit one vertex $T$ has direction from $O_j$ within $3\pi/8$ of $C-O_j$. Since $T$ avoids the open disk,
$$
                 |T-O_j|>2|C-O_j|\sin(\pi/8).
$$
Indeed expand $|T-C|^2\ge D^2>|C-O_j|^2$. The diameter of the rectangle is at least $|T-O_j|$ by convexity, hence bounded below for large $j$.

**Neither $S$ nor $Q$ can approach $X$ along such hits.** Otherwise pass to a convergent subsequence of the vertices and clocks. If $L\to0$, then $V,R$ coalesce at a point different from $X$, while $S,Q$ both approach $X$. The arc $V$ to $R$ contains these two clocks, so $g$ must tend to one. The complementary arc shrinks away from $X$, giving $F(O_j)\to0$, impossible. If the limiting $L$ is positive, all four vertices remain distinct and good. The limiting arc $R$ to $V$ misses $X$, so its increment about $X$ is $3\pi/4$ by continuity. But $X$ is a far vertex with principal increment at most $\pi/4$. This too is impossible.

## 4. Finding two contacts and killing the endpoint term

Fix any contact $X$. For $r_j\downarrow0$ sufficiently small let
$$
        N_j=\{n: |n|=1,\ B(X+r_j n,r_j)\subset\Omega\}.
$$
These are nonempty by shrinking a tangent disk. They are closed by testing individual points of the open disk, and proper since there are other trace points arbitrarily close to $X$. Choose a boundary direction $n_j$ of $N_j$ on the unit circle and put $O_j=X+r_j n_j$. Pass to a subsequence with $n_j\to n$. Choose one fixed $m=n_k$ on that subsequence so close to $n$ that $m\cdot n>1/2$. The disk of center $C=X+r_k m$ and radius $D=r_k$ contains all sufficiently late $O_j$, because $r_j<2D(m\cdot n_j)$. This is the fixed disk of §3.

Perturb $n_j$ to a direction outside $N_j$, obtaining a center $U_j$ at distance less than $r_j/10$ from $O_j$. It lies inside $\Omega$, but its clearance is strictly less than $r_j$ since its open disk of radius $r_j$ is not interior. A nearest boundary point $Y_j$ is therefore distinct from $X$ and tends to $X$. It is itself a disk contact. On the segment from $U_j$ to $O_j$, each point $U$ satisfies
$$
       |Y_j-U|\le 1.1r_j,\qquad \rho(U)\ge0.9r_j.
$$
Thus (3) holds for $Y_j$, and holds trivially at $X$ with center $O_j$.

Let $I_j$ be the shorter clock arc joining $X,Y_j$, taken in positive order. It shrinks to $X$. For all sufficiently large $j$ there is **no** hit in (4) with $S$ or $Q$ on this arc by §3. By §2,
$$
                    \mu_S(I_j)=\mu_Q(I_j)=J(I_j)=0 .
$$
Equation (1) now gives $E(X)=0$, regardless of which endpoint $X$ is. This proves the claim. The small gap used for (1) and (4) may depend on $j$. Only the fixed disk estimate had to be uniform.

By [L180](rhombfan.md) the same equality of the three local readings holds along every path of its trapezoid family. Indeed both middle clocks avoid each specified contact at small gap by L180 §3, so one can use all three restrictions throughout that homotopy. In particular the odd charge in L179 can be required with **both** middle clocks on the chosen odd arc.

## 5. A check where the square correction matters

On a positive polygon allow squares, fix an interior $O$ with a nearest contact $X$, and take $c$ equal to $3\pi/4,\pi$ or $5\pi/4$. Assume no selected square at that angular cut. The degree in (4) with $X$ strictly between $S,Q$ equals the signed degree of all-good square labelings with that same restriction and $F(O)>c$. Indeed use the positive third axis as in L178 §6. No selected ray preimage escapes at the middle clock boundaries by the strict $3\pi/4$ bound in §2, which also applies to $a=1$ since $\sqrt3>1$. No small span contributes on a polygon by the local graph argument. At the upper gap face $F$ is small. Only the positively oriented square face remains.

The [checker](../MIDARC.md) counts actual rectangle incidences at the three lifted cuts independently of the square enumeration. The entries give signed degrees, with unsigned hit counts in parentheses.
$$
 \begin{array}{c|ccc}
 O&3\pi/4&\pi&5\pi/4\\\hline
 (390,469)&1\ (1)&0\ (0)&0\ (0)\\
 (401,469)&0\ (2)&0\ (0)&0\ (0)\\
 (412,499)&0\ (2)&1\ (1)&0\ (0)\\
 (412,514)&0\ (2)&0\ (2)&0\ (0)\\
 (434,544)&0\ (2)&0\ (2)&0\ (2)\\
 (467,529)&0\ (2)&0\ (2)&1\ (1)
 \end{array}
$$
The six-edge polygon has seven all-good square orbits. Nonzero entries show why the square face cannot be omitted. Neither this calibration nor $E(X)=0$ under exclusion forces the common arc degree to vanish.
