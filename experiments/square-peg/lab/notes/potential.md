# A98 · The angular labels of a required charge

Status: Proof draft

Assume a positive Jordan traversal $p$ has no square in any order. Use $\Gamma,\Omega,K$ for the curve, its bounded domain and closed Jordan disk, respectively. Take a labelled square with three distinct boundary vertices $B,V,X$ and its remaining vertex strictly inside. Write
$$
                 V=B+\lambda(X-B),\qquad \Im\lambda\ne0 .
$$
The possible multipliers are $\pm i,1\pm i,(1\pm i)/2$. The letters here are local to this argument. For the observer calculation replace the right side by $L(B,X)=B+\lambda(X-B)$, allowing any two distinct boundary arguments. Write lower-case letters for boundary times.

Use an isolated class $F$ of the three-boundary contacts as in [A81](route.md), with the $B$ time confined to a proper open arc $I=(a,c)$. We require the class to be relatively clopen among the contacts on every compact band of prescribed gaps and on the three-end truncations. As in [A95](onegap.md) it can specify a nonsupport gap of a bad vertex. Assume there is a support $Y$ outside $p(\overline I)$. Denote the three mod-two contact degrees by $m_{BV},m_{VX},m_{BX}$, named by the two vertices whose gap is prescribed.

Use the real direction lifts of [A74](bridge.md). Take $b<x<b+1$ and write $B^+$ for the next lap. The two defects on the contact class are
$$
 e_B=\frac{\beta_{BV}-\beta_{BX}-\operatorname{Arg}\lambda}{2\pi},
 \qquad e_X=\frac{\beta_{XV}-\beta_{XB^+}-\operatorname{Arg}(1-\lambda)}{2\pi}.
$$
Here $\operatorname{Arg}$ is principal. The direction to $V$ is taken on the forward lap from each start, or equivalently by its limit from inside the disk. Fix both defect values on $F$, writing their pair as $e$. For each component $A$ of $L^{-1}(\Omega)$ use $L$ in place of $V$ to define $e(A)$. Use the degree $d_A$ of $L$ over $\Omega$ with coordinates $(b,x)$. The angular sheet of [A79](charged.md) is
$$
                  k=\mathbf 1_{\Im\lambda<0}+e_X-e_B.
$$

**Claim.** Suppose $m_{BV}=m_{VX}=1$, so $m_{BX}=0$ by the three-end relation. There must be a charged component $A$ with **exactly the two defects $e$**, first projection contained in $I$, and a nontrivial separation property in §1. If $X$ too is confined to an open arc $J$ of length less than one, this same component has second projection contained in $J$.

There is a variant for $e_B\ne0$. If $I$ is a maximal nonsupport gap, **$m_{BV}=1$ alone suffices** for a charge with those defects, first projection in $I$ and separation from one side. No hypothesis on $m_{BX}$ or $m_{VX}$ is needed in that case. In particular this tests the formal model of [A80](formal.md) even if its zero totals hide cancellations in different gaps.

## 1. The potential of the third count

Work in the rectangle
$$
                 a\le b\le c,\qquad 0<x-b<1 .
$$
Let $Z$ be the locus of selected $BX$ hits. Thus $L(B,X)\in\Gamma$ is $V$, the fourth point is interior, and the contact lies in $F$. This is closed relative to the rectangle, with neither vertical side meeting it. Indeed on compact subrectangles a limit cannot collapse, and a fourth vertex hitting the boundary would give a square. The third boundary time is continuous on the hit locus by injectivity.

Off $Z$ define a mod-two potential $h$ by counting the selected hits along a path from the side $b=a$ to the point. This means the degree of $p(v)-L(B,X)$ in the path variable and the unknown boundary time $v$, restricted to $F$. All paths with these endpoints give the same value. The rectangle is contractible and on any compact homotopy the selected contacts are isolated, with the endpoint slices clear of them. Moving the initial point on its side does not matter. The potential is locally constant off $Z$, including at unselected hits.

Near any point of $Z$ one has
$$
                  h+\mathbf 1_{L\in\Omega}
                \quad\text{locally constant off } Z.              \tag{1}
$$
Indeed take a connected small box where every hit is selected. Between any two points off the hit set, parity of all hits is the change of the inside indicator, by Jordan winding or by taking the target path into a Jordan chart and perturbing to finite crossings.

To extend across $Z$ without any density assumption, take the relatively open subset $N$ of the rectangle obtained by removing all **unselected** hits of $L$ on $\Gamma$. It contains $Z$. The unselected hits are closed by the same isolation argument, including the square exclusion. Each component of $N$ meeting $Z$ also meets the non-hit locus. Otherwise the whole component is in $Z$, hence is closed in the rectangle by relative closedness of the component in $N$ and of $Z$ in the rectangle. It is also open, impossible since the sides miss $Z$. On any such component the expression in (1) at non-hits is constant by the path argument. Give it this value on its hits. This proves the needed extension, even for nonisolated hits.

On the side $b=c$ the potential is $m_{BX}$. To see this take a path of constant forward gap $x-b$ from $a$ to $c$. The complementary part of the corresponding gap circle has no selected hit. In the first claim the potential therefore vanishes on both sides and extends by zero to the rest of the cylinder, staying locally constant off $Z$. In particular it is constant on every component $A$ with $L\in\Omega$. If $h(A)=1$, its first projection lies in $I$. Every path in the rectangle from $A$ to either side must meet $Z$. This is the separation requirement, even though the total $BX$ count is zero.

If $X$ is confined to $J$, for any fixed $X$ outside $J$ the punctured circle of possible $B$ is connected and misses $Z$. It includes a point outside $I$, so $h=0$ there. Hence the second projection of such an $A$ is in $J$ as well.

## 2. A weighted degree at a support

In the first claim we have the identity, separately for every defect pair $e'$,
$$
       \sum_{A:\ e(A)=e'} d_A h(A)
          =\mathbf 1_{e'=e}\,m_{BV}\pmod 2 .                     \tag{2}
$$
Only finitely many charged components occur, by compactness over one interior observer and openness of the components.

Use the support $Y$ outside $p(\overline I)$. Take an outward ray from $Y$ with direction missing both a closed inward supporting semicircle and its rotation by $\operatorname{Arg}(1-\lambda)$. Such a direction exists since the rotation has absolute value strictly below $\pi$. Join a point $O_0$ just inside to $Y$ by a short arc in a Jordan chart with its open part interior, then continue along the ray to a point outside the image of $L$. Call the moving point $O$.

At roots $L=O$ in the rectangle neither of the cuts $X=B$ and $X=Y$ can occur. On the ray, including its initial endpoint, this follows from $Y\notin p(\overline I)$, support, and the equations
$$
             L=B\quad(X=B),\qquad
             L-Y=(1-\lambda)(B-Y)\quad(X=Y).
$$
Compactness then gives the exclusions on a sufficiently short initial arc too. The roots stay uniformly off both cuts. They form a compact set over the path when the two vertical sides of the rectangle are included.

We may track both angular defects **throughout** the motion, including exterior values of $O$. Continue $\beta_{BO}$ and $\beta_{XO}$ from their inside values as $O$ moves along the path. For the first start use $a\le b\le c$. For the second use real $x$ in the forward lap cut at the copies of the time of $Y$. In each of these parameter intervals times the path the vector to $O$ is nonzero, so the continuous lift exists and is fixed by the initial values. At $O=Y$ the result agrees with the given boundary lifts. If the real representative of $x$ changes by a lap, shift both lifts based there by the same full turn when comparing them. Use the usual $\beta_{BX},\beta_{XB^+}$ throughout. The defects stay integral on the root set by the affine equation. They give relatively clopen labels there.

On these roots take a weight $w$ as follows. At $O\ne Y$ start with $h$. On the initial interior arc add one modulo two for the roots near the selected hits at $O=Y$. This can be done with disjoint neighborhoods of the two compact parts of the hit set at $Y$, by making the initial arc sufficiently small. Choose the selected neighborhoods inside $N$ of §1 and away from the vertical sides. At $Y$ extend the weights by (1) on the selected part and by $h$ on the other part. Thus $w$ is locally constant on the compact moving root set. In particular this does not count any roots twice at $O=Y$.

For fixed $e'$ restrict the degree of $L-O$ to the roots of weight one and this defect pair. None meet the vertical sides since $h$ is zero there, and the cuts are avoided. The degree is constant during the motion and zero at the far end. On the initial slice the contribution of the unmodified weight $h$ is exactly the sum in (2). The added part equals the isolated degree at $L=Y$ for the selected hits of that defect pair, by homotopy over the short arc. This is zero for $e'\ne e$. For $e'=e$ it is $m_{BV}$. Indeed fix $V=Y$ on the three-mark loop with marks $a,c,y$ as in A95 §2, so only the leg moving $B$ through $I$ contributes. Solving the residual for $X$ or $V$ differs by an invertible complex factor, and coordinate order does not affect parity. This proves (2).

## 3. When the first defect is nonzero

For the variant the same calculation at $e'=e$ works even if $h$ is one on the final side, provided the observer path misses the image under $L$ of that entire side. Also in the initial sum count only components with first projection in $I$. Indeed $e_B\ne0$ forbids a support at the first vertex for an interior observer by A79. Hence any such component meeting this rectangle stays over the single maximal nonsupport gap $I$. On it $h$ is constant. The separation requirement is now with respect to the **initial** side where $h=0$. One may reverse the choice of initial and final sides in §1.

Here is a choice of path. First assume $\Im\lambda>0$. Put the supporting line through the two ends of the gap on the horizontal axis with $K$ above it in direct coordinates. Such a line exists by [A85 §1](faces.md). Take as final side the right endpoint, translated to $B=0$. Denote the other endpoint by $(-d,0)$, $d>0$. Choose the support $Y$ and ray as follows.

* If there is a point with positive horizontal coordinate, take a rightmost $Y$ and the horizontal ray to the right. If a rightmost point on the axis is available, choose it.
* If the rightmost coordinate is zero and some rightmost point lies above the axis, choose such a point and the same ray.
* If 0 is the unique rightmost point, take a highest point $Y$ and the vertical upward ray.

In every case $Y$ is a support outside the closed time gap. Both ray directions are the outward normal of the chosen support. They miss the two semicircles used in §2 since $|\operatorname{Arg}(1-\lambda)|$ is $\pi/4$ for $\lambda=i,(1+i)/2$. For $\lambda=1+i$ this angle has absolute value $\pi/2$, so the normal can be on the boundary of the rotated semicircle. We address this equality below.

At $B=0$ the putative root would have $X=O/\lambda$. For the horizontal ray write $O=(u,v)$, where $u\ge u_{\max}\ge0$ and $v\ge0$. For $\lambda=i$ the candidate $(v,-u)$ is outside by its height when $u>0$, and by its abscissa when $u=0$. For $\lambda=(1+i)/2$ the candidate $(u+v,v-u)$ is outside by its abscissa if $v>0$ and its height if $v=0$. For $\lambda=1+i$ it is half the latter vector, so it is outside by height if $v<u$ and by abscissa if $v>u$. If $v=u$ it is $(u,0)$, still outside since either $u>u_{\max}$ or a rightmost point on the axis would have been chosen in the first case.

On the vertical ray $u<0$ and $v\ge v_{\max}>0$. For $\lambda=i,(1+i)/2$ the candidate has positive abscissa or height above $v_{\max}$, respectively. For $\lambda=1+i$ it has positive abscissa if $v>-u$ and height greater than $v_{\max}$ if $v<-u$. In the tie it is $(0,v)$, excluded by uniqueness of the rightmost point.

Thus the compact ray segment misses $L$ of the final side, with positive clearance. In the $\lambda=1+i$ case tilt the ray slightly within the open outward semicircle to miss both closed semicircles of §2. The strict disjointness from the final side persists by compactness, taking the endpoint sufficiently far beyond the whole image before tilting. Now shorten the initial arc as in §2. The case $\Im\lambda<0$ uses the reflected geometry, conjugating the multiplier. Only the choice of the ray and the final side uses this reflection. The degree calculation and the defects are taken in the original coordinates.

## 4. Consequences for the A80 control

For the bad right vertex $B=P$, if the side $x$ is odd and $z$ even on the confined refinement, apply (2) with $V=U,X=Q,\lambda=i$. With the angular letters of [A80 (4)](formal.md), the required charge on $B_-$ has
$$
                   (k,e_B,e_X)=(g-a_0, a_0-c_0-g,-c_0),
$$
where $a_0,c_0$ are the two defects toward $P$ in A74. If instead $z$ is odd and $x$ even, the charge on $B_+$ has $(1-g-c_0,c_0+g-a_0,-a_0)$. This is stronger than asking just for one side component confined to the gap.

The $L$ row at twist $-1$ asks for $B_-$ with $(1,0,1)$ when its displayed counts hold on one such gap. This agrees with A80 (3). The $T$ row with $B=U$ bad through its direction to $R$, $V=Q,X=P$ and $\lambda=1+i$ would likewise give $(0,0,0)$, or $(1,0,0)$ after transposition to $B_+$. These readings do not by themselves contradict the control.

Consider the $M$ row. It has $c_0=-1$, so $Q$ is bad and has nonprincipal defect already in the boundary triangle. Its $z$ count is odd. Restrict to a maximal nonsupport gap of $Q$ with odd $z$, which exists by finite subdivision on a fixed band. Take
$$
             B=Q,\qquad V=P,\qquad X=U,\qquad
             \lambda=(1+i)/2 .
$$
Then $m_{BV}=z$, and the angular label on $T_-$ must be
$$
               (k,e_B,e_X)=(a_0-c_0,c_0,a_0)=(1,-1,0).
$$
The variant in §3 works without knowing the parity of $m_{BX}=y$ on this particular gap. Both $T_-$ survivors of A80 (3) instead have $(0,0,0)$. Thus the displayed reduced lists and the contact multiplicities of A80 cannot all describe one square-free curve. A repair of the lists could require extra charged components. The conclusion does not exclude arbitrary lists or prove the parity sought in A81.

## 5. Applying the test before splitting the gaps

For a class with $B$ bad and fixed defects, [A97 §7](seam.md) gives one useful simplification. All three aggregate parities are unchanged when restricted to the single contributing nonsupport gap of $B$, if any parity is nonzero. Indeed they are finite sums over gaps by compactness on a fixed slice, and A97 covers even the classes with only incident counts nonzero. There is a support outside the closed gap. Thus in the odd $BV,VX$ case §2 applies even when $e_B=0$. For an additional bad $X$, one can restrict to the same gap for $X$ by the same argument.

In particular in row $L$ at twist $-1$ both $P$ and $Q$ are bad. The required $B_-$ component has **both projections** inside the common gap. In row $T$ at that twist the bad $U$ gives the stated $B_+$ requirement, even though the two endpoint defects in that test are zero.

The [list checker](../POTENTIAL.md) varies which rows have distinct labels on their two signed events, keeping the word in A80 fixed. Of the 147 choices tested, 84 pass the initial list conditions and 36 also contain the required angular labels. Each of those 36 separates the two diagonal $M$ events and joins the two diagonal $K$ events. This is a test of labels only. It does not construct a component with the required projections or a curve realizing any assignment.

## 6. Two times for all six multipliers

Here is a further geometric constraint on these lists. Given **any** nonzero incident count on $BV$ with $B$ bad in a fixed gap, there are two times $l\le u$ in its closure, possibly equal, with the following property. For every charged component for **any** of the six multipliers, the closure of its first projection contains $l$ or $u$, and so does the closure of its second projection. The choices between the two times can differ. The times work simultaneously across the six lists.

This strengthens the side assertion of A97 §8. To use both prescribed vertices as pivots in the same family, use two different depths in the inward collar of [A96](threeinside.md). Prescribe the gap $q$ from $B$ to $V$ and take a compact band in $0<q<1$. Isolate the selected zeros in the unknown time $t$ of $B$ and the third clock $r$ of $X$. The fourth corner stays uniformly inside on the closed neighborhood. Write $\mu=(X-B)/(V-B)$ for the fixed ratio.

First replace $X$ by $p_\epsilon(r)$ for small positive $\epsilon$. The image of the entire displaced circle has strictly positive clearance from the boundary. Next replace $B,V$ by $p_\delta(t),p_\delta(t+q)$, taking $\delta>0$ so small that restoring either point to its original place while fixing the other moves the computed third and fourth corners by less than their respective clearances. This is possible since their formulas are fixed linear combinations of the prescribed pair. For the fourth corner use a uniform lower bound valid for all sufficiently small perturbations on the closed neighborhood.

Choose both depths small enough to preserve the nonzero degree on the band. The perturbed equation is
$$
 p_\epsilon(r)=(1-\mu)p_\delta(t)+\mu p_\delta(t+q).
$$
Take a compact connected crossing of its zeros. Restoring just $B$ and recomputing the other two corners gives a continuous image of this crossing with $B$ on the curve and all other corners inside. Restoring just $V$ gives the analogous image with $V$ as pivot.

Repeat on exhausting bands with both depths tending to zero and isolating neighborhoods shrinking to the selected sets. Take nested subcrossings and simultaneous Hausdorff limits as in A97 §8. On the resulting actual family take $u$ least among the limiting $t$ at $q\to0$ and $l$ greatest at $q\to1$. A97 §1 gives $l\le u$. The real $B$ clocks bracket every compact subinterval of $(l,u)$, and the real $V$ clocks $t+q$ bracket every compact subinterval of $(u,l+1)$. In each instance the bracketing persists on approximating crossings of some fixed band. Use the appropriate restored pivot and the open set argument of A96 §1 to obtain a path across that subinterval.

A96 §2 now excludes charged first projections with closure strictly inside either complementary interval for **all six** multipliers. Any connected closed projection missing both times would fit strictly inside one of them. Finally swapping the two inputs takes $\lambda$ to $1-\lambda$, permuting the six multipliers and preserving nonzero degree. This gives the assertion for second projections too.
