# An integer on arcs between disk contacts

Status: Proof draft

## 1. An actual angle at an interior point

Let $\gamma$ be a positive period-one Jordan traversal with trace $\Gamma$, interior $\Omega$ and signed distance $\delta$ positive inside. Assume **no inscribed square has all four corners good**. Use [L175 §1](fourgood.md) for the four lifted angle tests. For $0<g<1$, $t>0$ put
$$
 V=\gamma(p),\quad R=\gamma(p+g),\quad a=1+t,\qquad
 S=V+ia(V-R),\quad Q=R+ia(V-R).
$$
On the zeros of $\delta(S),\delta(Q)$ keep the all-good rectangles. Their positive clock order is $V,S,Q,R$ by [L174 §6](sidefan.md). Write $\sigma$ for the clock of $S$ modulo one.

For $O\in\Omega$ let $F(O)$ be the real increment of argument about $O$ along $\gamma$ from $p+g$ to $p+1$, the arc $R$ to $V$. This is continuous in all its variables. Uniformly over compact sets of interior observers,
$$
         \lim_{g\to0}F(O)=2\pi,\qquad \lim_{g\to1}F(O)=0 .           \tag{1}
$$
Indeed the angle change on an arc shrinking in clock tends uniformly to zero by clearance and uniform continuity. The two increments sum to $2\pi$.

For any $0<c<2\pi$ the signed local degree at zero of
$$
                  (\delta(S),\delta(Q),F(O)-c)
                  \quad\text{in }(p,t,g)                          \tag{2}
$$
is $Y$, the odd integer $Y_A$ of L175, independent of the admissible area. In fact restrict to a compact gap band by (1) and bound $t$ by the diameter divided by the minimum base length there. The square face is clear. Good tests isolate the selection. Deform the last output to $1/2-g$, keeping both end signs. The degree in $(p,t)$ at fixed gap is $-Y$ by L175 §§3–5 and L174 §4 on this class. These arguments only need absence of all-good squares on the square face. Elimination of the decreasing last output gives $Y$. For $c+2\pi k$ with $k\ne0$ the same reasoning gives zero, by deformation to a constant of the common end sign.

## 2. The obstruction for moving observers

From now on take $c=5\pi/4$. Define $\mathcal B\subset\mathbb R\times\Omega$ by including $(s,O)$ exactly when a selected rectangle satisfies
$$
                       \sigma=s\bmod1,\qquad F(O)=c.              \tag{3}
$$
The set is closed relative to this product and periodic in $s$ by the compactness in §1. Off this set there is a locally constant integer $N$, defined up to an additive constant, with
$$
                         N(s+1,O)=N(s,O)+Y.                       \tag{4}
$$

To construct it, join two points of the complement by **any** path $(s(z),O(z))$ in the whole product, $0\le z\le1$. Take the degree of (2) with observer $O(z)$, appending the circle output $s(z)-\sigma\bmod1$ and the last variable $z$. Use increasing clock orientation at zero. This last output is needed only near the compact selected zeros of the first three, where one can retract $S$ to the boundary by a Jordan collar. Equivalently extend its circle coordinates to a neighborhood and normalize there. The count is independent of the extension by local interpolation near the zeros.

Any two such paths are homotopic with fixed ends since the product is simply connected. Observers throughout a homotopy have a common compact interior range, giving uniform cutoffs as in §1. There are no hits on the path ends. Thus the count depends only on its endpoints. It adds under concatenation at points of the complement and vanishes on paths in the complement. Fixing the initial point defines $N$ as claimed.

Along the path from $(s,O)$ to $(s+1,O)$ at fixed $O$, each zero of (2) has exactly one interior value of $z$ solving the last equation with positive derivative. Locally the equation simply eliminates $z$. This holds also at nonisolated zeros since the chosen clock cut misses all the selected values $\sigma$ at this observer. This proves (4).

In particular any closed path of pairs in $(\mathbb R/\mathbb Z)\times\Omega$ with **nonzero** first winding meets (3). The clock may run backwards or pause. At a point of incidence translate $O$ to zero and set $v=|V|$, $b=|R|$, $L=|V-R|$. The angle gives
$$
       L^2=v^2+b^2+\sqrt2 vb,\qquad
       V\cdot i(V-R)=R\cdot i(V-R)=vb/\sqrt2 .
$$
Hence
$$
 |S|^2=v^2+a^2 L^2+\sqrt2 avb>(\sqrt2 v+b)^2,\qquad
 |Q|>\sqrt2 b+v.                                                 \tag{5}
$$
In particular $L<aL<|S-O|$ in original coordinates, and $|S-O|>(1+\sqrt2)\rho(O)$, where $\rho$ is boundary clearance. The rectangle area is strictly less than $|S-O|^2$. Thus any nonzero winding path satisfying
$$
                 |\gamma(s)-O|\le(1+\sqrt2)\rho(O)                 \tag{6}
$$
already forces an all-good square. A path with degree one projecting as a homeomorphism is the moving-center case of [L177](movingdisk.md). Its constant-center size conclusion is Matschke's Theorem 1.3 in the Jordan setting. Here the parameter on the path need not be a boundary coordinate.

## 3. Separating the two ends

Closeness of $V,R$ alone permits $g$ near either zero or one. To localize to the **short forward span**, repeat the construction on $0<g<1/2$ in a neighborhood of the boundary diagonal. At $g=1/2$ the arc $R$ to $V$ misses $S$, and
$$
                      F(S)=\arctan(1/a)<\pi/4
$$
by the good test at $S$. This increment is defined even at that boundary observer. By compactness of this selected slice and continuity of angular increments on arcs missing their poles, $F(O)<\pi/2$ there if $|O-S|$ is uniformly small. The same holds on every fixed compact band of gaps, with its own tolerance.

Take a homeomorphism $\phi$ of the closed Jordan disk to the closed unit disk carrying $\gamma(s)$ to $e^{2\pi i s}$. Use
$$
          W=\{(s,O):O\in\Omega,\quad
                      |\phi(O)-e^{2\pi i s}|<\epsilon\}
$$
with $\epsilon$ small enough for that tolerance at $g=1/2$. This set is simply connected, since rotating by $-2\pi s$ gives product coordinates with convex fibers. The path construction of §2 on $W$ counting only $g<1/2$ now defines $N_0$ off the corresponding restricted incidence set. There are no new boundary hits, since the clock equation forces $S=\gamma(s)$.

Its lap increment is still $Y$. To compute it take an inward map $h$ with graph in $W$, obtained by contracting slightly in the disk chart. Arrange its value at one contact on a short inward disk radius, by a continuous convex interpolation in chart coordinates supported near the chosen clock. Such a contact exists by nearest-point projection. The graph path over one lap starting there avoids hits at its two ends by (5). Eliminate the last clock equation. It gives the degree of (2) with observer $h(S)$ and $0<g<1/2$. Indeed the last variable is increasing along the graph. Near the selected zeros it is uniquely prescribed by $\sigma$, so the observer can be frozen at that prescribed value before eliminating the variable. Extend $h$ near boundary targets by a collar as in §2.

At $g=1/2$ the third output is negative and near zero it is positive by (1), since $h$ has compact interior image. Homotoping that output on the first two selected zeros to $1/4-g$ gives $Y$ by the same product rule as in §1. Thus $N_0(s+1,O)-N_0(s,O)=Y$ wherever defined, by translation invariance of path counts and concatenation. This normalization is necessary. The full count (4) alone would allow long-span contributions on a subarc.

## 4. An integer at every contact of an interior disk

Call $X=\gamma(s)$ a contact if $B(X+rn,r)\subset\Omega$ for some unit $n$ and $r>0$, using open disks. Contacts are dense by taking nearest points to interior observers approaching the boundary. Along $X+\lambda n$, $0<\lambda\le r$, the clearance is exactly $\lambda$, so (6) holds. Define
$$
                         M(s)=N_0(s,X+\lambda n).
$$
Use $\lambda$ sufficiently small to stay in $W$. The result is independent of this small $\lambda$ and also of the chosen disk.

Here is the point about different rays. For two distinct inward rays join two points on them by a simple polygonal arc in $\Omega$. Retain an intervening subarc meeting the two initial radial segments only at its endpoints, by taking a first hit of the second segment and a last preceding hit of the first. The two subsegments back to $X$ complete a Jordan loop contained in $\Omega$ except at $X$. The bounded region lies in $\Omega$. Indeed the open exterior of the original Jordan disk is connected, misses the loop and is unbounded. Its closure therefore misses the open bounded region too.

A sufficiently small circle about $X$ thus has an arc between the two rays in $\Omega$, sweeping the sector inside this loop near $X$. At radius $\epsilon$ every point $O$ of this arc, including its ends, has clearance at least $(1-o(1))\epsilon$. To see this, a boundary point $Z$ within $2\epsilon$ of $X$, other than $X$, has direction outside the open sector. At either endpoint direction $n_j$ with disk radius $r_j$,
$$
          (Z-X)\cdot n_j\le |Z-X|^2/(2r_j).
$$
Over the closed sector the dot product with $Z-X$ is maximal at an endpoint, since the direction of $Z-X$ is outside. Expanding $|O-Z|^2$ gives the stated bound uniformly. More distant boundary points are at least $\epsilon$ away. Thus this joining arc obeys (6) for small $\epsilon$. The two rays have the same $N_0$ value, proving the independence even for opposite rays.

For a positive arc $I$ between contacts with lifted endpoints $s_0<s_1\le s_0+1$ put
$$
                         \mu(I)=M(s_1)-M(s_0).
$$
The lap increment in §3 makes this independent of the chosen lift. It adds under finite subdivision at contacts and totals $Y$ on a lap. No countable additivity or bounded variation is asserted.

## 5. One point for all sufficiently close inward maps

Take nested finite contact partitions with mesh tending to zero. Start with an odd arc, then repeatedly choose a closed subarc of odd value. Their intersection is one point $X_*$. Every neighborhood of $X_*$ contains a closed contact arc $I$ of odd value, chosen before the observer map.

Fix such an arc and $0<\eta<1$. For **every** continuous inward map $h:\Gamma\to\Omega$ sufficiently uniformly close to the identity and taking the two endpoints along their respective inward disk radii, a selected hit occurs with
$$
             S\in I^\circ,\qquad O=h(S),\qquad 0<g<\eta,
             \qquad F(O)=5\pi/4 .                                 \tag{7}
$$
Indeed the graph path over $I$ now has degree $\mu(I)$ by §§3–4 with the restriction $g<1/2$. For $\eta<1/2$ the compact band $[\eta,1/2]$ has no such hits for sufficiently close maps by §3. This proves (7). The endpoint requirements can always be imposed with arbitrarily small displacements, using disjoint chart interpolations as in §3. Restricting $W$ further makes no difference to the arc values since the same close graph path computes them. For the same reason they are independent of the chosen disk chart.

Taking $\eta$ small confines all four vertices to the original neighborhood by their clock order. This works in every neighborhood of the same $X_*$. It bounds the area from above by the squared inward displacement and does not prevent collapse there.

## 6. An independent polygon test

For this check allow squares on a positive Jordan polygon. For any fixed $O$, $0<c<2\pi$ and integer $k$ put $b=c+2\pi k$. Exclude all-good square labelings with $F(O)=b$. The signed degree of (2) with cut $b$ is
$$
              B\big(\mathbf1_{\{F(O)>b\}}-\mathbf1_{\{0>b\}}\big), \tag{8}
$$
where $B$ is the signed labeled square count in [L176 §2](observerbase.md). At $c=\pi$ these levels separate the incidences through $O$ by the actual turn of the complementary arc.

To see (8), truncate as in §1 including $t=0$ and use the preimage of the positive third axis. Near $g=0$ positive cyclic rectangles are excluded by projection on a local graph, as in L175 §3. The top $t$ face is empty. The square face has orientation $(p,g)$ and gives the first term. On the upper gap face the third output has the sign of $-b$ by (1). The two-output degree there in $(p,t)$ is $-B(1)$ by the boundary sum for the first two equations. This gives the subtracted term. These oriented counts can be regularized near the compact selected ray preimages. The same proof works for locally graph-like traversals.

The [checker](../CONTACTLIFT.md) compares (8) to an independent quartic calculation on the six-edge polygon of L176. At $O=(413,535)$ the signed degree is two at $\pi$ and zero at $5\pi/4$, with six and four hits respectively. Take $c=2\pi-\arctan(1/9)$. At $(346,88)$ and $(355,132)$ there are no hits at $c$ and three each at $c-2\pi$, giving signed degrees $+1$ and $-1$ there. Identifying angles modulo a turn would assign these contributions to the wrong cut.

These tests check signs and lift choices in the presence of squares. They provide no example of the hypothetical odd total in §4. The missing step is a geometric reason why the short-span contribution cannot persist on nested arcs.
