# A145 · Exact centering from separation across scales

Status: Proof draft

Keep the hypotheses of [L167](tiltcut.md). Assume both square exclusion and the condition that each gap off the convex hull boundary projects between the endpoints of its chord. At the corner $O=0$ with odd local side reading, use the fixed odd cyclic order of L167. Write $X,Y$ for the incoming arm read backwards and the outgoing arm read forwards, both from $O$. Work in the open upper half-plane away from $O$.

Stop both arms at their first hits of a common small radius $r_*$. Define
$$
 D(t)=\min\{|V-R|: V\in X,\ R\in Y,\ \max(|V|,|R|)\ge t\}
                    \qquad (0<t\le r_*).
$$
This local separation function is unrelated to the diagonal parity. It is positive by compactness and injectivity, and nondecreasing. Shortening the stops leaves it unchanged for sufficiently small $t$. Indeed $D(t)\le t$ by taking one point at $O$, while pairs using the deleted compact tails have distance bounded below.

**Claim.** If
$$
                   \int_{0^+}\frac{D(t)}{t^2}\,dt=\infty,                  \tag{1}
$$
then the fixed order has arbitrarily small admissible inscribed rectangles whose two equal short sides have a common perpendicular bisector through $O$. The long sides strictly exceed the short ones. In particular the two endpoint radii on each short side agree **exactly**. The center of the rectangle itself need not be $O$.

Equivalently, $\sum_n 2^nD(2^{-n})$ diverges, by bounding the integral on dyadic intervals using monotonicity. For example, at $r=\max(|V|,|R|)$ a lower bound $|V-R|\ge c\,r/\log(1/r)$ for all sufficiently small positive $r$ and some $c>0$ suffices. The comparison function increases near zero, and pairs using larger radii have uniformly positive separation. The condition allows the normalized separation to vanish and both arms to have the same limiting direction.

## 1. What failure of exact centering implies

Write $U,L$ for the joint upper and lower limiting arguments of the two arms at $O$. We show that if the claimed rectangles are absent at all sufficiently small scales, after reflection and exchange of arms if needed, all sufficiently early nonzero angles are strictly below $U$. For every incoming $V$ sufficiently close in angle to $U$, let $\eta=U-\arg V$ and $r=|V|$. Then
$$
 \begin{aligned}
 D_\eta(t)&=\min\{|P-Q|:P\in X,\ Q\in Y,\ |P|\ge t,\ \arg P\ge U-\eta\},\\
          &\hspace{16mm}\int_0^{r}\frac{D_\eta(t)}{t^2}\,dt<2\eta .
 \end{aligned}                                                        \tag{2}
$$
The minimum exists for $0<t\le r$ since $V$ is eligible. It dominates $D(t)$. On the reflected branch the deficit in the original frame is measured from $L$ on the outgoing arm. Thus (2) implies the claim.

Use rectangles only, with
$$
       S=V-i\sigma(R-V),\quad Q=R-i\sigma(R-V),\qquad \sigma>1 .
$$
In L167 this is the ratio $u=1/2$. The prefix hull places all four points arbitrarily close to $O$ as the two clocks shrink. Since $|V|^2-|R|^2=|S|^2-|Q|^2$, failure of the conclusion excludes $|V|=|R|$ on a sufficiently small punctured clock square in this order. Split the selected plane degree of L167 §2 by the two strict radius inequalities. Each part remains constant on all the paths between the axes by compactness along each homotopy. At least one part is odd. Reflect and reverse traversal if necessary to take it to be
$$
                              |V|>|R| .                              \tag{3}
$$
The point prescription of L167 §3 still applies with this inequality and the chosen order. In particular every sufficiently early nonzero incoming $V$ has a partner $R$ as in (3), with all four points tending uniformly to $O$ as the clock of $V$ tends to zero.

## 2. Comparing the arms at the same radius

For every outgoing point $Z$ strictly between $O$ and the stop there is an incoming point of the same radius and strictly greater argument. Join the downward radius to the incoming arm at $O$. This is a crosscut of the outer disk. The outgoing open arm lies on the side facing its own endpoint. That endpoint has smaller argument than the incoming endpoint by [L167 §4](tiltcut.md). The negative real radius lies on the opposite side, as seen at the outer circle. Hence the circular arc from $Z$ toward argument $\pi$ at radius $|Z|$ meets the incoming arm. This also covers infinitely many folds.

For every pair in (3), putting $d=|V-R|$ gives
$$
       \det(V,S)=\sigma(|V|^2-V\cdot R)
         =\frac{\sigma}{2}(|V|^2-|R|^2+d^2)>0 .
$$
Thus $S\ne O$ and $\arg S>\arg V$, since both arguments are in $(0,\pi)$.

At any sufficiently small common radial stop the joint angular supremum cannot be attained. If attained, it is attained on the incoming arm by the crosscut comparison and the order at the outer circle. Fix such a maximizing $V$ and use the cut of L167 §3 with this incoming stop and the outgoing first hit of the common radius. On the second leg the variable incoming radius is at most the fixed outgoing radius, excluding (3). On the first leg the increase in angle of $S$ contradicts the prefix hull bound, since the sector up to the maximum is convex. This would give zero degree on the strict part, a contradiction. Compactness away from $O$ now implies that the unattained supremum is precisely $U$.

## 3. Summing the angular increases

Fix such small stops. For all incoming $V$ with argument sufficiently close to $U$, the partners $R,S,Q$ in §1 can be taken on the two fixed prefixes and strictly inside the outer circle. Indeed near-maximal angles force the clock of $V$ to be small by nonattainment. Then use the uniform size bound and continuity of the inverse Jordan parametrization.

With $r=|V|$ and $s=|S|$, take $V'=S$ if $S$ belongs to the incoming arm. Otherwise use §2 to take an incoming $V'$ of radius $s$ with larger angle than $S$. In either case
$$
 \arg V'-\arg V\ \ge\ \sin(\arg S-\arg V)
        \ >\ \frac{\sigma d^2}{2rs}
        \ \ge\ \frac d2\left|\frac1s-\frac1r\right|.                 \tag{4}
$$
The last inequality uses $|r-s|\le|V-S|=\sigma d$.

Start at $V_0=V$ as in (2) and iterate. The step remains available since the argument increases and stays below $U$. The radii $r_i=|V_i|$ tend to zero. Otherwise infinitely many exceed a fixed $t>0$, forcing angle increases greater than $D(t)^2/(2r_*^2)$ at each such step by (4).

On a decreasing step the pair used there has $D_\eta(t)\le d_i$ throughout $[r_{i+1},r_i]$, with the **initial** deficit $\eta$. Therefore
$$
         \int_{r_{i+1}}^{r_i}\frac{D_\eta(t)}{t^2}\,dt
            <2(\arg V_{i+1}-\arg V_i).
$$
The signed inequality holds on nondecreasing steps as well. The integrals telescope even when the radii backtrack. Pass to the limit, retaining the strict excess at the first step. This proves (2).

## 4. A common limiting direction

As a local example take the two arcs given for $0<x\le e^{-2}$ by
$$
         x\exp\left(i\left(\frac{\pi}{2}\pm
                           \frac1{\log(1/x)}\right)\right)
$$
and include $O$. They have the same limiting direction. If the larger radius of a pair is $r$, the horizontal coordinates have opposite signs or one is zero. Thus the distance is at least $r\sin(1/\log(1/r))\ge r/(2\log(1/r))$. At equal radii the distance divided by the radius tends to zero. So (1) holds without uniform relative separation. This illustrates the integral test alone, without presuming a nonzero side reading for these particular arms.

## 5. What can be checked at finite scales

The [checker](../ARMGAP.md) bounds the integral of $D(t)/t^2$ from below over a finite range for polygonal arms. At a lower band edge $a$, a point of radius at least $a$ lies outside the open coordinate square of half-width $7a/10$. Minimizing over the larger allowed set gives a lower bound on $D(a)$. Multiply by $1/a-1/b$ on a band $[a,b]$. In the folded example the sum over $[5/16,15]$ exceeds $0.8136$.

This calculation checks a finite sum. It cannot certify (1) from a sampled curve. A convergent integral can leave the strict branch open. Even exact centering produces rectangles with $\sigma>1$ and gives no square by itself.
