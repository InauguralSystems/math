# A107 · Matching opposite arms at one tip

Status: Proof draft

Take a positive Jordan traversal with two marked tips $P,Q$. Start with the hypothesis of [A106 §5](shortside.md). Each tip $T$ sees the entire curve in a closed sector of aperture $\alpha_T\le\pi/2$. Section 4 gives a version for wider openings.

Seek a positive square with its four vertices in positive clock order, two successive vertices on the closed arm from $P$ to $Q$ and the next two on the closed arm back. If neither tip sees an equal-radius perpendicular pair, all four vertices of any such square belong to the open arms.

**Claim.** In the absence of such a square, at **one fixed tip** all the matching requirements below must hold. In particular every interior point on either arm must have a partner on the other arm. Thus to prove existence of the square it suffices to rule out all partners of one chosen point at each tip. The choices can be independent.

## 1. The pair of clocks

At the chosen tip $T$ read both arms away from $T$ toward the other tip. Use any increasing clocks normalized to $[0,1]$. Let $X$ be the outgoing arm and $W$ the incoming arm read backwards. A match at clocks $(b,y)$ consists of
$$
 \begin{aligned}
 & B=X(b),\quad Y=W(y),\quad f=Y-B\ne0,\quad s>1,\\
 & A=X(a)=B+sif,\quad Z=W(z)=Y+sif,\quad
                  0\le a<b\le1,\quad 0\le z<y\le1.
 \end{aligned} \tag{1}
$$
Here $i$ rotates counterclockwise by $90^\circ$. The two earlier hits must use the same scale. The polygon $A,B,Y,Z$ is a positive rectangle with $BY$ a short side. A corner may be at a tip.

There is a connected set of matches whose projection to the $(b,y)$ square approaches both $(0,0)$ and $(1,1)$. Indeed take the spanning family in A106 `2 and 5 and the tip of a collapsing subsequence as the starting tip. If it is $Q$, replace $(A,B,Y,Z)$ by $(Y,Z,A,B)$, exchanging the two arms. Now $B,Y$ both approach the chosen tip along the subsequence. They approach the other tip as the sum of the two gaps across the tips goes to zero. The first assertion follows. Projection to either coordinate attains every interior value by connectedness.

More generally **every continuous path from the left edge to the bottom edge avoiding both diagonal corners** meets the projection. Extend it along those edges from $(0,1)$ to $(1,0)$. The added segments have no matches since one clock is zero. If the extended path missed the projection, the complement of its compact image in the clock square would have a connected component containing the projection. That component contains both diagonal corners by relative closedness in the complement. It is path connected by local path connectedness. This contradicts the planar crossing lemma for paths joining alternating corners of a disk, a consequence of the Jordan curve theorem. This argument does not assume the rectangle family itself is path connected.

For example stop each arm at any positive clock strictly before the far tip. There must be a match with both clocks at or before their stops and at least one at its stop. Use the top and right sides of this smaller clock box. A quick rejection test for an individual pair is to require
$$
 B+if\in\operatorname{conv} X([0,b]),\qquad
 Y+if\in\operatorname{conv} W([0,y]).
$$
These unit translates lie on the segments from $B$ to $A$ and $Y$ to $Z$.

## 2. Disks for possible partners

Use $T=0$ and put $d=\det(B,Y)$. The translation gives
$$
 \begin{aligned}
 |A|^2-|B|^2&=|Z|^2-|Y|^2=s^2|f|^2-2sd,\\
 \det(A,Z)&=d-s|f|^2.
 \end{aligned} \tag{2}
$$
If $B$ is as far from $T$ as every earlier point on its own arm, the first line gives $d>|f|^2/2$. In particular
$$
                     |Y-(B+iB)|<|B|.                            \tag{3}
$$
The same determinant bound holds for a radial record on the other arm. In that case use $|B-(Y-iY)|<|Y|$. These tests concern **one point**, even when its radius occurs many times on both arms.

There is a stronger conclusion if $\det(A,Z)\ge0$. This holds for every match if, in direct coordinates from $T$ toward the opposite tip, the outgoing arm lies in $y\le0$ and the incoming arm in $y\ge0$. Indeed both arms project nonnegatively along the axis by the sector condition. Now no record assumption is needed. By (2),
$$
                d>|f|^2,\qquad |Y-(B+iB/2)|<|B|/2.              \tag{4}
$$
Since the center has norm $\sqrt5|B|/2$, we have $1/\varphi<|Y|/|B|<\varphi$ for $\varphi=(1+\sqrt5)/2$.

In either case $|A|\le|B|$, $|Z|\le|Y|$. Thus $BY$ is a far side in the sense of A106 §3. For $\theta=\angle BTY$ we obtain
$$
  \theta<\delta_T=\operatorname{arccot}(1+\cot\alpha_T),\qquad
             1/\sqrt5\le |Y|/|B|\le\sqrt5.                      \tag{5}
$$
Indeed the short-to-long ratio is $1/s<1$. If $T$ coincides with $A$ or $Z$, the aperture is right and $\theta=\arctan(1/s)$, giving the same inequalities. One may use a smaller sector containing just the four corners. In particular, for a radial record of radius $r$, (3) first puts the partner within $(1+\sqrt2)r$ and (5) improves this to $\sqrt5 r$ under the sector assumption.

For a square criterion at each tip it suffices, for instance, to find a radial record with no partner in the disk (3). On separated arms any interior point with no partner in the disk (4) suffices. One can combine these exclusions with (5) or use the full equation (1).

## 3. A fold missed by every global angle test on a circle

Join the following vertices in order and close the polygon,
$$
 \begin{gathered}
 P=(0,0),\quad (2/5,-1/100),\quad (1/5,-1/10),\quad (4/5,-1/10),\\
 (3/5,-1/100),\quad Q=(1,0),\quad (1/2,1/20).
 \end{gathered}
$$
At either tip the tight aperture is $\arctan(1/2)+\arctan(1/10)$, so $\tan\delta_T=12/31$. The arms are separated. At $P$ take the mark $(1/5,-1/10)$ on the lower arm. At $Q$ take its reflection $(4/5,-1/10)$. Neither mark is a radial record. The angle with any partner on the other arm is at least $\arctan(1/2)>\delta_T$. This rules out (5) at both tips. The resulting square can be checked directly. Its horizontal sides have endpoints at abscissas $3/7,4/7$ and heights $-1/10,3/70$.

For comparison, at every $0<R<1$ both arms meet the circle of radius $R$ about $P$. For $R\le2/5$ take the first lower segment, of slope $-1/40$. For $R\ge2/5$ any lower point on the circle has abscissa at least $\sqrt{3/20}>3/8$, so its absolute slope from $P$ is at most $4/15$. With an upper point on the same circle the tangent of the angle is thus at most
$$
      \tan(\arctan(4/15)+\arctan(1/10))=55/146<12/31.
$$
Reflection handles the other tip. This defeats (1) of A106 at **every** radius using the tight global sectors. The comparison is only with that test. It makes no claim about the refinements of A106 §4.

## 4. Wider openings

There is a second sufficient hypothesis for §1. Normalize $P=0,Q=1$. Require a finite $M$ such that
$$
             0\le x\le1,\qquad |y|\le M\min(x,1-x).               \tag{6}
$$
At each tip independently assume either the original closed sector bound or the absence of a positive rectangle in the assigned closed order, with a corner at that tip and cross-arm sides strictly shorter. In particular one can exclude all such rectangles at a tip by checking that for any nonzero perpendicular vectors $u,w$ from it to opposite arms,
$$
                  |u|^2+|w|^2>\max_{V\text{ on curve}}|V-T|^2.    \tag{7}
$$
Indeed the opposite vertex would be $T+u+w$.

To prove §1 under these hypotheses, shrink ordinates by a factor $1-\epsilon$ as in A106 §5. At tips with a sector this gives strict dot products. Near the two separated tips the small-gap calculation of A106 §2 works uniformly under (6). In fact the nonzero rays from $P$ and the negatives of those from $Q$ have horizontal component at least $1/\sqrt{1+M^2}$ times their length. The vector $e$ is uniformly close to $(1,0)$ as the gap sum $v$ goes to zero. Thus the face signs for its entire linear homotopy are strict. At the length homotopy only the horizontal direction is needed. The secant degree uses the strict projection between the tips, also given by (6).

Suppose the required square is absent. On any compact band $0<v_0\le v\le v_1<1$ the approximations have no such squares for sufficiently small $\epsilon$. At a tip relying on rectangle exclusion, they also have no selected rectangle incident to that tip on the band. Otherwise pass to a limit of the clocks. A vanishing short side would give $v=0$ or $1$ as in A106 §5. The limit would therefore be a forbidden rectangle or square. Take $v_0$ small enough for the uniform starting calculation. The degree and compact crossings now apply through $v_1$, and Hausdorff limits and nested subcrossings give the required family on the original curve. This proves §1. The algebraic disk tests use no aperture, and (5) holds whenever the four corners fit in the stated sector at the observing tip.

For example take the polygon with integer coordinates
$$
 (0,0),\ (780,-39),\ (790,-120),\ (1000,0),\ (100,660),\ (99,99).
$$
Use the first and fourth vertices as tips. The right tip has an acute sector. At the left tip the third and fifth vectors have negative dot product. But perpendicularity between nonzero lower and upper rays would require lower abscissa at least $780$ and upper slope at least $790/120$. Thus the upper abscissa is at least $99$ and its height exceeds $650$. Since $780^2+650^2>1000^2$ and the entire curve lies in the disk of radius $1000$, (7) holds.

At either tip fix an outgoing point at fraction $1/100$ of the first outgoing edge. This is a radial record of radius $r$. By (3) and (2) all four vertices of any match lie within $(1+\sqrt2)r$ of that tip, where the two arms are straight rays. Their angle equals the local acute aperture, contradicting (5). This example also works with arbitrary simple changes away from these small neighborhoods that preserve (6), the right sector bound and (7) at the left.

The matching conditions leave the case of unrestricted Jordan curves open. [Exact path tests and square search](../ARMMATCH.md)
