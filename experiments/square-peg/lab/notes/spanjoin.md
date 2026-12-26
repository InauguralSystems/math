# A146 · A square from the narrower arm at each corner

Status: Proof draft

Let $\Gamma$ be a positively traversed Jordan curve. Assume each gap off the convex hull boundary projects between the ends of its hull chord on that line. We give a sufficient condition for an inscribed square in **positive cyclic order**. The two arms of a corner may have overlapping limiting directions.

At each hull corner $O$ of exterior angle at least $\pi/4$, measure arguments about $O$ in a supporting half-plane. For the outgoing arm and the incoming arm read backwards, write their respective lower and upper limiting arguments as
$$
                   [a,b],\qquad [c,d].
$$
These are actual limits inferior and superior. We have $a\le c$ and $b\le d$ by §1. Set
$$
          W=d-a,\qquad m=\min(b-a,d-c).
$$
Here $0\le W\le3\pi/4$. Define
$$
 F(W)=
 \begin{cases}
   \arctan\!\dfrac{\sin^2 W}{1+\sin W\cos W}, &0\le W\le\pi/2,\\
   W-\pi/4, &\pi/2\le W\le3\pi/4 .
 \end{cases}                                                       \tag{1}
$$

**Claim.** If $m<F(W)$ at each such corner, the curve inscribes a square in positive cyclic order.

* One limiting ray on either arm suffices if the other arm has at least one different limiting direction. The other arm can also approach the first ray.
* For $W\ge\pi/2$, strict separation $b<c$ suffices. Indeed $2m\le b-a+d-c<W$ and $F(W)\ge W/2$.
* If both arms tend to the same ray then $m=W=0$ and the strict test fails.

The argument uses the loop criterion of [L159](archull.md) and the single-cell projection estimates of [L160](slabglue.md). It does not require the rectangle conclusions of L164 or L167–L168.

## 1. Order of the extreme directions

Put $O=0$. The hull lies in a sector of width at most $3\pi/4$, so we can place the nonzero directions strictly in the upper half-plane. Stop each arm at its first hit of a small common radius. The incoming endpoint has larger argument than the outgoing endpoint. Indeed the path from the incoming endpoint through $O$ to the outgoing endpoint closes by the upper circular subarc to form a Jordan loop. Near $O$ it has the same interior side as $\Gamma$, since points just below the support are exterior to both in a chart straightening their common arc. Hence the circular return is counterclockwise.

The downward radius joined to the incoming arm is a crosscut of the disk. Each outgoing point before the stop lies on the side facing the outgoing endpoint, while the negative real radius lies on the other side. Following the circle of that point toward argument $\pi$ must meet the incoming arm at a greater angle. Reflection and exchange of arms give the lower comparison. Consequently on each such pair of prefixes the joint angular supremum is the incoming supremum and the infimum is the outgoing infimum. Let the stop radius tend to zero. This gives the asserted order without any monotonicity in radius.

## 2. Crossing the corner

After a rotation let the limiting sector be $[0,W]$. First suppose the outgoing angular width is $m<F(W)$, so every limiting outgoing angle $\eta$ satisfies $0\le\eta\le m$. In particular $\eta<\pi/2$. Call the incoming and outgoing arms $X(x),Y(y)$ in increasing clocks from the corner. For $V=X(x), R=Y(y)$ define
$$
                  B=V-i(R-V),\qquad C=R-i(R-V).
$$
Call the pair blocked if **both** points belong to the open interior of the convex hull of the two prefixes. This is the forward arc hull for $V\to R$.

There is no sequence of blocked pairs approaching the clock origin with $\arg V\to W$. Otherwise divide positions by $|V|+|R|$ and take a subsequence with limits $V'=r e^{iW}$ and $R'=t e^{i\eta}$, where $r+t=1$, $r,t\ge0$. When $R=0$ use any allowed $\eta$ for that term. The two limiting targets belong to the closed sector. Indeed the whole prefixes lie in arbitrarily small angular enlargements eventually, and those cones are convex even if the scaled prefixes are very long.

Apply the upper bounding line to the limit of $B$ and the lower bounding line to the limits of $C$ and $B$, respectively. We obtain
$$
 \begin{aligned}
             r&\le t\cos(W-\eta),\\
             t(\cos\eta-\sin\eta)&\le r\cos W,\\
             t\cos\eta&\le r(\sin W+\cos W).
 \end{aligned}                                                       \tag{2}
$$
The first gives $t>0$. When $W\le\pi/2$ use it in the second to get
$$
       \sin^2 W\cos\eta\le(1+\sin W\cos W)\sin\eta .
$$
When $W\ge\pi/2$ use it in the third since $\sin W+\cos W\ge0$. Divide by $\sin W>0$ after expansion to get
$$
        (\sin W-\cos W)\cos\eta\le(\sin W+\cos W)\sin\eta .
$$
Each requires $\eta\ge F(W)$, including the endpoint $W=3\pi/4$. This is a contradiction.

Choose a sequence $x_j\downarrow0$ with $\arg X(x_j)\to W$. For some small fixed $y_*>0$ and all sufficiently large $j$ the first move in
$$
               (x_j,0)\longrightarrow(x_j,y_*)
                        \longrightarrow(0,y_*)                     \tag{3}
$$
is entirely unblocked. Otherwise choose successively larger $j$ and blocked pairs with $y\to0$, which we just ruled out. We may decrease $y_*$ so that all outgoing angles up to it stay below $\pi/2$ with a fixed margin. In particular $-iY(y_*)$ lies strictly below a sufficiently small enlargement of $[0,W]$ containing both prefixes for all large $j$. On the second move $B=(1+i)V-iY(y_*)$ stays outside that sector for large $j$, by uniform smallness of $V$. This proves the desired connection. If the narrower arm is incoming, reflect the curve and reverse traversal. This exchanges the two tests and reverses the connection.

## 3. A loop of winding one

Take the supported list of [L160 §2](slabglue.md) with all turns at least $\pi/4$ marked separately. For clarity, remove those finitely many atoms from the turning measure and use the net construction for the remainder. Its atoms are uniformly below $\pi/4$, so sufficiently short intervals have remaining mass below $\pi/4$. Include the removed marks and both ends of any long gap. As in L160, every open cell then has turn below $\pi/4$, and the union of two adjacent cells, minus their two outer ends, at any ordinary join has total turn below $\pi/4$. A full gap contributes no open turn. Here a small turn means an ordinary list point outside the removed set.

At such ordinary joins use the two moves of L160 §1. They are unblocked. At each large turn with neighbors $A,D$ start at $(A,O)$, shorten the incoming prefix on the axis to the first point of (3), use (3), then lengthen the outgoing prefix on the other axis to $(O,D)$. The axis moves are unblocked by the same single-cell estimate of L160 §1. Each uses the projection bound only in that one cell.

These paths remain in the respective two-clock rectangles away from the coincident pair. Their concatenation is a loop of distinct ordered pairs. The first clock advances by one lap in total, as seen from the successive end chords. The loop criterion of L159 gives the claimed positive cyclic square. The shortening steps need not retain the size bound for the original list.

## 4. An oscillating edge and the annulus comparison

Start with the rhombus of vertices $(\pm4,0),(0,\pm1)$. Keep three sides. Replace the side from $(4,0)$ to $(0,1)$ by
$$
 (4-4u,\,u h(u)),\qquad h(u)=(1-u)^2\sin(u^{-2})+u,
                        \qquad 0<u\le1,
$$
including $(4,0)$ at $u=0$. The arc is simple by its first coordinate and $-1<h(u)<1$ for $0<u<1$. Its projection on the chord stays between the ends since $0<16u+u h(u)<17$. The only large turns are at the horizontal tips. At the left tip both rays are distinct. At the right tip the incoming arm has one ray, and the outgoing directions accumulate on the **whole** wedge, including that ray. Thus §2 applies although the separated-interval hypothesis of L164 fails.

The curve has infinite length. At $u_n=(\pi/2+n\pi)^{-1/2}$ the heights alternate in sign for large $n$ with magnitude at least $u_n/2$. Their successive absolute changes have divergent sum. Nor is the right tip a local graph in any linear direction. A projection with nonzero vertical coefficient has derivative of both signs arbitrarily close to zero along the oscillating arm. The horizontal projection repeats values across the two arms.

[Matschke's Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2) gives a square for a generator in an annulus of ratio $1+\sqrt2$. Here a containing outer disk has radius at least 4. For nonzero winding the excluded open inner disk must lie in the interior of the curve, of vertical extent at most 2. Thus the ratio must be at least 4. This comparison concerns that annulus theorem only and makes no claim of priority.

The [exact checker](../SPANJOIN.md) compares (1) with supplied limiting rays using only determinants and dot products. Equality in the local test and the case of two unrestricted direction intervals remain outside this argument.
