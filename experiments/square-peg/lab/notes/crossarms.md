# A89 · Exchanging two endpoints along complementary arcs

Status: Proof draft

Let $p$ be a positive Jordan traversal with trace $\Gamma$, open interior $\Omega$ and signed distance $\delta$ positive inside. For the directed side $P,Q$ write
$$
 D=P+i(Q-P),\qquad C=Q+i(Q-P),\qquad
 f(P,Q)=(\delta(D),\delta(C)).
$$
Call a pair $A,B$ **excluded** if both $f(A,B)$ and $f(B,A)$ have a strictly negative coordinate, as in [A82](split.md). Any diameter pair works, since the diagonals would be longer than the diameter.

Cut the traversal at $A,B$. Let $I$ run from $A$ to $B$ and $J$ from $B$ to $A$. Parametrize each on $[0,1]$. In the rectangle of time pairs take
$$
 X=[0,1]^2\setminus\{(0,1),(1,0)\},\qquad P=I(s),\quad Q=J(t).
$$
The deleted corners give $P=Q=A$ and $P=Q=B$. A schedule is any continuous path in $X$ from $x=(0,0)$ to $y=(1,1)$. It exchanges the two points without letting them meet. Either point may stop or go backwards.

**Claim.** Suppose there is no inscribed square in any order. Fix one excluded pair. There is a choice of side order $PQ$ or $QP$ and one connected component $H$ in $X$ where both added corners in that order are interior, with the following property on **every schedule**.

* A closed time interval has its open part in $H$. At its two ends the added corners hit the boundary in turn, the other being strictly inside. One can fix the order of these two hits as well.
* In this same $H$ every prescribed continuous ratio of the two positive boundary distances gives a set separating $x$ from $y$. It contains, on adjoining possible collapsed pairs, a connected compact set reaching both the $A$ and $B$ sides of the rectangle.

There is also a simultaneous choice. One component of the strict directed sides on the **whole curve** works for all excluded pairs, with the order and the restricted component $H$ allowed to depend on the pair.

## 1. Two integers for an exchange

Read a schedule using $f(P,Q)$ and then separately using $f(Q,P)$. Provided the paths avoid zero, close each in the open set where at least one coordinate is negative. This set is contractible, so the winding numbers $k_+,k_-$ are independent of the closures.

In the absence of squares $X$ is a convex subset of the rectangle on which both maps avoid zero. Hence $k_+,k_-$ are independent of schedule. Concatenate the path of directed sides with its transpose. The first clock traverses $I$ and $J$ once in total degree, as does the second. The two closures can be taken opposite to each other, so
$$
                        k_++k_-=W,                              \tag{1}
$$
where $W$ is the odd winding of [L83](orders.md) or [Hugelmeyer, Lemma 1](https://arxiv.org/pdf/2301.01340#page=3). Exactly one order has odd exchange count. The count for that order alone suffices for the first two assertions. Starting at $B$ instead interchanges the integers, using the transposed schedule. They vary locally constantly with the ordered excluded pair by taking the simultaneous schedule $s=t$ in the two rescaled arc clocks.

## 2. Keeping one component through every schedule

On strict sides put
$$
                    \rho=\frac{\delta(C)}{\delta(D)+\delta(C)} .
$$
Use the chosen directed side in naming $C,D$. Replace $f/|f|$ by $\exp(2\pi i\rho)$ in the open first quadrant and by $1$ elsewhere. This is postcomposition with a continuous degree-one map of the circle, since $\rho$ increases from 0 to 1 across the quadrant. The closure now stays at $1$.

For each relatively open connected component $H$ of the strict set in $X$ use this circle map only on $H$, giving it value $1$ everywhere else. This is still continuous. A boundary point of $H$ in $X$ has exactly one zero distance and the other positive, since strict points have connected open neighborhoods in the strict set and simultaneous zeros are excluded. Write $d_H$ for the winding on a schedule. It is independent of schedule. In fact
$$
                       d_H\in\{-1,0,1\}.                         \tag{2}
$$
Lift the map on $X$ to real turns. On $H$ the lift differs from $\rho$ by one fixed integer because $H$ is connected. It takes only integer values off $H$. By connectedness its entire range lies in the corresponding closed interval of length one.

For clarity, the full schedule winding is the sum of these counts, even with infinitely many strict intervals. Lift the full circle path. On each open interval of strict sides it is $\rho$ plus an integer. Its endpoint difference is $+1$ for a hit of $C$ followed by $D$, $-1$ for the reverse, and zero for a return to the same axis. Uniform continuity of the lift leaves only finitely many intervals of nonzero difference. Between those intervals its integer value on the complement of the strict set cannot change. Indeed a change between integers would contain a passage between consecutive integers with no intervening integer value. The same reasoning on any one component keeps exactly its own intervals. This proves additivity and finiteness of the nonzero terms.

Choose $H$ with $d_H\ne0$. On each schedule there is a whole interval of the indicated sign in $H$, proving the first assertion. This choice concerns the actual open set and needs no assumptions about transverse hits or isolated contacts.

For the simultaneous assertion use the same circle maps for components $U$ on the full ordered chord cylinder. Evaluate their windings $w_U$ on one generator based at an excluded pair. Then $\sum_U w_U=W$ by the interval calculation. Fix one $U$ with $w_U$ odd. On **any** excluded pair the concatenation in §1 is again a generator. On each of its halves count only intervals in $U$. These lie in components $H$ of the strict set in $X$ for the corresponding order. Each of those components maps entirely into $U$ by connectedness. Thus the sum of $d_H$ for these components over the two orders is $w_U$. Choose a nonzero term in the half with odd subtotal. This argument need not select the half with odd *unrestricted* total.

## 3. A continuum between the two ends

Take an arbitrary continuous $b:X\to(0,1)$. On each interval from §2, $\rho$ tends to 0 and 1 at opposite ends. Thus
$$
                         F=\{(s,t)\in H:\rho=b(s,t)\}
$$
meets every schedule. It is relatively closed in $X$, since at a noncollapsed boundary point of $H$ the limiting value is 0 or 1. The same separation and closedness hold separately for each of the two kinds of end contact in the relative boundary of $H$.

Adjoin the two deleted corners to any of these three closed sets. The result contains a continuum meeting both
$$
                 \{s=0\}\cup\{t=1\},\qquad
                 \{s=1\}\cup\{t=0\}.                            \tag{3}
$$
At those sides one of the two points is respectively $A$ and $B$. The continuum may include a collapse at either mark. It cannot consist only of collapses, since the two sides in (3) meet only at $x,y$, which are excluded from the set, and the two collapsed points are distinct.

Here are details of separation. In the full square let $K$ denote the compact set after adjoining the corners. Cut off small closed triangles at $x,y$ disjoint from $K$. On the remaining polygon take distance to $K$, negative in the complementary component incident to the $x$ cut and positive on all other components. The $y$ cut has positive sign since any connecting path missing $K$ could be extended to a schedule missing it. This signed distance is continuous. Approximate it uniformly by functions affine on the triangles of finer triangulations, with no zero values at vertices. The signs on the two cuts persist. On each remaining boundary chain in (3) the number of zeros is odd by the endpoint signs. The polygonal zero set consists of disjoint circles and paths, so at least one path joins the two chains. A subsequence of these compact connected paths converges in Hausdorff distance to the desired continuum in $K$.

For example, suppose $A,B$ are leftmost and rightmost with horizontal separation $w$ and the whole curve has vertical range $h<w/2$. Their pair is excluded since either completion translates the two points vertically by $w$ in absolute value. On a strict side $|P_x-Q_x|<h$ by the same calculation. Hence both projections of the continuum for $b$ pass through **every** vertical line more than $h$ from the two ends. This holds also on the two contact continua by the weak inequality.

## 4. Comparing schedules on a curve with squares

Even without the global hypothesis, suppose in one order the maps on two schedules are nonzero and the exchange counts differ. The winding on one schedule followed by the reverse of the other is nonzero. The closed convex hull of the two schedules is a compact subset of $X$. There must be a square with the prescribed directed side in that hull, since otherwise the normalized map there would admit a real lift. Its side is at least the positive minimum of $|P-Q|$ on the hull.

For two monotone polygonal schedules there is a finer test. Use $u=s+t$ on each path, deleting constant segments. Each path is a graph of $s$ against $u$. On every open interval of disagreement, take the first path forward and the second backward. This gives a Jordan boundary, since the two values of $s$ agree at both ends and nowhere between. Any nonzero winding of the distance pair on this boundary forces a square with its prescribed side **strictly in that region**, by disk degree. Distinct regions give distinct time pairs. Their squares may coincide.

The [exact checker](../CROSSARMS.md) includes a case with equal exchange counts for both schedules. The reversed order gives windings $-1,+1$ on the two separate regions. The two squares have different sizes. Thus agreement of the totals can conceal a failure on each region. The argument still leaves open how to force such a failure on a general curve.
