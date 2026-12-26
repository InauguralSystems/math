# A82 · Three fixed right angles and a diameter

Status: Proof draft

Pick three distinct marks on a Jordan curve. For a mark $P$ call the open arc between the other two marks avoiding $P$ its **opposite arc**. A split contact at $P$ consists of two points $U,Q$ of the curve with
$$
       U=P+i(Q-P),\qquad R=U+Q-P\in\Omega ,
$$
such that exactly one of $U,Q$ lies in the opposite arc and the other lies in its open complement. Here $\Omega$ is the bounded domain. Thus the square $U,P,Q,R$ has its right angle fixed at a mark. Only the two moving times have to be found.

Call a chord **excluded** if for each of the two ways of completing the chord as a side of a square, at least one of the added corners is strictly outside the closed Jordan disk.

**Claim.** On a square-free Jordan curve, whenever all three chords between the marks are excluded, the sum of the three split-contact degrees is odd. In particular at least one mark has a split contact. Moreover **such a triple of marks always exists under that hypothesis**, with two marks a diameter pair. The third need not be a support point.

This gives a variant of [A81](route.md) requiring neither angular labels nor a diagonal count. To settle the conjecture by this test one would still have to produce an excluded triple with even sum on any hypothetical square-free curve.

## 1. Choosing the marks

Normalize a diameter pair to $0,1$. The entire closed disk lies in the two closed unit disks about these points. In particular the extreme vertical lines $x=0,1$ meet it only at the two marks. The diameter chord is excluded. If there is any third curve point on the diameter line, use it. On either subchord one further corner is vertically displaced at the corresponding diameter endpoint, hence strictly outside.

Otherwise let $A,B$ be the greatest heights on either side of the line, measured positively and including zero. We have $A+B\le1$. We can arrange $\min(A,B)<1/2$. Indeed in the tied case $A=B=1/2$ the top and bottom points must have the same abscissa $s$ by the diameter bound. They form a second diameter. If $s=1/2$ the four extrema already form a square. Otherwise use the second diameter, whose two transverse heights are $s$ and $1-s$, and repeat the test for a third point on its line.

Turn the frame by a half-turn if necessary so the lower height is strictly below $1/2$ and the upper one is positive. One of the open arcs from 0 to 1 lies above the line, hence contains a point $(1/2,h)$ with $h>0$. Choose it as third mark. On the chord from 0 to this mark, the two completions give a corner $(-h,1/2)$ or $(h,-1/2)$, respectively. On the chord from 1 they give $(1+h,1/2)$ or $(1-h,-1/2)$. All four points are strictly outside. This proves the choice assertion.

## 2. The count at a fixed pivot

At $P$ write $I$ for the opposite arc in time, $J$ for the complementary open arc containing the pivot time. The degree $d_P$ is the mod-two degree of
$$
        p(u)-P-i(p(q)-P)
$$
on $(I\times J)\cup(J\times I)$ restricted to $R\in\Omega$, with $U=p(u),Q=p(q)$. The traversal $p$ is positive. A collision would put both moving times at the pivot, which is outside $\overline I$. At an end of $I$ or $J$ we would have a side between two marks with both remaining corners in the closed disk. Exclusion prevents this. At the remaining possible boundary of the restriction there would be a square. Thus the selected zeros are compact in the open set. The definition allows whole continua of contacts.


## 3. Cancelling triangles on the same arc

Use the six segments in A81 §1, now with any three marks satisfying the exclusion test. Each pivot $P$ occurs twice, once with a moving first endpoint on $I$, once with a moving second endpoint there. On the whole loop count hits of the added corner at the **second** endpoint with the other corner strictly inside. This is $x$ in A81. Its parity is odd by [L83](orders.md) or [Hugelmeyer, Lemma 1](https://arxiv.org/pdf/2301.01340#page=3).

When the first endpoint is fixed at $P$, replace this test by hits at the **first** endpoint with the other added corner inside. This does not change the parity on that segment. Indeed the minimum of the two signed distances starts and ends negative by exclusion. The sum of its two types of crossings is zero modulo two. The degree interpretation for general contacts is the one in A81 §2. In detail the two targets never meet the curve simultaneously. Small perturbations in a Jordan chart to paths with finitely many transverse crossings preserve the endpoint signs of the minimum and each isolated degree. Each transverse hit giving a change of sign contributes one.

Now both tests at $P$ use the equation in §2. When $P$ is first the moving second endpoint is $Q$ and we test $U$. When $P$ is second the moving first endpoint is $U$ and we test $Q$. Solving the equation for $Q$ multiplies the residual by a nonzero complex constant. Thus the two degrees are computed with $q\in I$ and $u\in I$, respectively, and the remaining time unrestricted. We can use $R=U+Q-P$ throughout since this agrees with the position of the other corner at a zero. The contribution with **both** times in $I$ occurs twice and cancels. No endpoint terms remain, by exclusion. Adding over pivots gives
$$
                             \sum_P d_P=1\pmod 2 .
$$


The same formula works for $2k+1$ cyclic marks, $k\ge1$. Set $I_j$ equal to the open arc from mark $j+k$ to mark $j+k+1$ and require exclusion only between $j$ and these two marks for every $j$. Run from the pair $(j,j+k)$ to $(j,j+k+1)$ and then to $(j+1,j+k+1)$, increasing each moving clock. Concatenate over a full lap in $j$. The second step moves along the opposite arc for the pivot $j+k+1$, so the proof applies unchanged.

## 4. Computing a degree

On $I\times J$ move $U$ along $I$ and form
$$
               Q_*=P-i(U-P),\qquad R_*=U+Q_*-P.
$$
Cut the moving interval into portions with $R_*$ inside. Over each such interval take the winding of $p(q)-Q_*$ around zero along the boundary of the rectangle in the two times. On $J\times I$ instead move $Q$ along $I$, using $U_*=P+i(Q-P)$. Signs of coordinate permutations are immaterial here.

For polygons the cuts are finite unions of intervals and points. Continuous overlap of $R_*$ with the boundary gives a portion to discard after checking for squares there. The [exact checker](../SPLIT.md) computes the windings with rational arithmetic, even at tangencies of the tested point with the complementary arc. On a curve with squares elsewhere the three counts can add to either parity. An even sum on an excluded triple, or a square detected directly, suffices for existence.
