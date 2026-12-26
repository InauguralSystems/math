# A135 · Including both ends of the hull chord

Status: Proof draft

The fixed-vertex conclusion of [L157](pocket.md) extends to **both endpoints** of the gap. The main issue is collapse when the fixed and moving vertices tend to the same endpoint. We remove two small parts of the pocket using local cones that are empty uniformly along each cut.

## 1. Consequences for the bad diagonal count

Suppose a Jordan curve $\Gamma$ has no inscribed square and $D$ in [L104](route.md) is odd. Write $K$ for the closed Jordan disk and $H$ for its convex hull. After a possible reflection, traverse positively and take the pocket $E_G$ and nonzero pair $(h,j)$ of L157. Put
$$
       C=\operatorname{conv}\overline G,\qquad
       A=(0,0),\quad B=(L,0),\quad H\subset\{y\ge0\},
$$
where $G$ runs from $A$ to $B$ and $L>0$. These coordinates depend on the chosen gap. As in L157 use positive squares
$$
           R=V+w,\qquad S=V-iw,\qquad Q=V+(1-i)w .
$$
For **every** $V\in\Gamma\setminus G$, now including $A,B$, there are witnesses with
$$
        R\in E_G,\qquad S,Q\in\operatorname{int}K,\qquad
        (e_R(V,S),e_R(S,Q))=(h,j).                               \tag{1}
$$
All three positive distance proportions of L157 are still available. The side lengths can be bounded below by one positive constant for all these $V$ and all proportions. There are also witnesses with $S,Q$ on $\Gamma$ and $R$ in the pocket.

In particular the following are necessary.

* At **every support point** $V$, the strict linear conditions
$$
               R\in\operatorname{int}C,\qquad
               S,Q\in\operatorname{int}H                          \tag{2}
$$
are feasible. Thus no closed sector of aperture at most $90^\circ$ based at a curve point contains $\Gamma$.
* At $V=A$ the gap must project **strictly past $A$** along its hull chord, toward negative $x$. At $V=B$ the same witness in (1) satisfies
$$
      h\ne0\ \Longrightarrow\ S\in\operatorname{int}C,\qquad
      h+j\ne0\ \Longrightarrow\ Q\in\operatorname{int}C.           \tag{3}
$$
At least one of these conditions applies. In the first case $G$ projects strictly past $B$ too.
* At $V=B$ and $S,Q\in\Gamma$ as above, **every ray from $R$ meets the curve**. Every segment from $R$ to the open hull chord meets $G$ before reaching the chord.

Failure for both orientations of every gap gives $D=0$ under the square-free hypothesis. Then L104 still requires $S_{104}=1$ modulo two. The independent equality of the parities is open.

## 2. Two cuts with empty cones

Here is the local construction at $A$. A cut is a simple arc from $G$ to the open hull chord with its interior in $E_G$. There are cuts shrinking to $A$ such that at **every** point of each sufficiently small cut an open quadrant misses $K$ in a fixed neighborhood of $A$. We do not assume that $G$ starts by moving to the right.

**Case 1.** Points of $K$ with $x>0$ accumulate at $A$. Minimize height on $K$ subject to $\epsilon\le x\le L/2$ for small $\epsilon>0$. The minimum is positive and tends to zero. Every minimizing point tends to $A$ since the open hull chord misses $K$. From a minimizer drop the vertical segment to the chord. Except at the upper endpoint, the segment misses $K$. On the segment the open quadrant $dx>0,dy<0$ misses $K$ locally, using a fixed ball whose radius is less than $L/2$.

**Case 2.** Locally $K$ is in $x\le0$. If points of $K$ on $x=0,y>0$ accumulate at $A$, take these as starting points $Z$. Otherwise fix a small closed ball about $A$ with no such point and maximize $y$ on its intersection with $K$ subject to $x\ge-\epsilon$. The maximum is positive because $G$ approaches $A$ from above. All maximizers tend to $A$, hence eventually miss the sphere. **Take the rightmost height maximizer as $Z$.** It exists by compactness of the maximizing set. In either construction write $Z=(x_0,y_0)$.

Go horizontally from $Z$ to $(y_0,y_0)$ and vertically down to $(y_0,0)$. The bend is interior to $H$ for small $y_0$. Indeed $H$ contains the triangle spanned by $A,B$ and a fixed point of $G$ near $A$ with nonpositive abscissa. For small cuts the whole horizontal segment lies in the fixed neighborhood. If $x_0=0$, every later point on it has positive abscissa. Otherwise a later point in $K$ would still satisfy $x\ge-\epsilon$ and have the same maximal height, contradicting rightmost choice. This tie-break is necessary even on a horizontal plateau. The vertical part has positive abscissa. At every point of both parts the open quadrant $dx>0,dy>0$ misses $K$ in the fixed ball, by the maximum or by $x\le0$ there.

In each case the open path is in $\operatorname{int}H$ by convexity. From its chord end it lies in $E_G$ until its first hit of $K$. That hit therefore belongs to $\overline G$ and differs from $A,B$, so it is on $G$. Reflection of the construction gives cuts near $B$ as well. In the original coordinates take the **leftmost** height maximizer there.

## 3. Why no selected pole can cross a sufficiently small cut

Consider all noncollapsed squares with $V,S,Q\in K$, $R$ in the closed exterior and at least one angle defect at $R$ nonzero. **No** such pole lies on the cuts near $A$ once they are sufficiently small. This assertion also holds near $B$. It requires no square exclusion.

Otherwise take a sequence of such poles tending to $A$ and pass to a limit of the squares. In a noncollapsed limit the two angle defects persist by continuity through disk-chart paths. This contradicts the supporting half-plane at $A$. In a collapsed limit all targets approach $A$. Inside the fixed neighborhood of §2 take a small closed Jordan disk neighborhood of $A$ relative to $K$, using a cap in a closed disk chart. It contains the three targets eventually and remains connected after removing the pole, which is exterior or on the boundary. On this set the global lift differs by a constant from the branch confined to the complementary $270^\circ$ of the empty quadrant. A nonzero defect for either principal increment of $45^\circ$ requires lifted range at least $315^\circ$. This proves the assertion.

The same local lift observation occurs in [L118](onegap.md). Here the cuts include points in the open exterior. The cone itself need only be empty in the fixed neighborhood.

## 4. A common positive scale

Take the odd degree of L157 for a fixed pair and pocket and start at a support point $V_0$ outside $\overline G$. At this point the closed selected set is compact and its poles stay away from $A,B$ by the half-plane test. Take two disjoint cuts as in Sections 2–3 close enough to retain all of it in the middle chamber. Indeed the two parts removed lie in arbitrarily small balls about $A,B$. Each is bounded by the cut and short subarcs of the two sides of the pocket, by the Jordan disk crosscut theorem and continuity of the inverse boundary parametrization.

Retain only the middle closed chamber. Its intersection with $\Gamma$ is a compact subarc of $G$. Thus its distance from $\Gamma\setminus G$ is strictly positive. The selected signs and pair now give a compact isolated selection uniformly for $V\in\Gamma\setminus G$. The hull chord and the cuts are forbidden to the pole. Collapse is impossible by the distance bound. The only remaining obstruction to normalizing the three distances is an inscribed square, excluded by hypothesis. Since $\Gamma\setminus G$ is connected, the degree stays odd by homotopy. This proves (1) and the uniform lower bound $|w|=|R-V|$. The boundary prescriptions follow by the same vertex calculation as in L157.

## 5. What the endpoint witnesses require

The pocket is in $\operatorname{int}C$ since its boundary is in $C$. This proves (2) directly. At $V$ the rays toward $S$ and $R$ are perpendicular and both are strictly inside the hull. They cannot both point into the interior of a containing right angle with vertex $V$.

At $A$, write $w=(x,y)$. The height of $S$ is $-x>0$, so $R$ has negative abscissa. Since $R\in\operatorname{int}C$, some point of $G$ has negative abscissa.

At $B$ take (1) and let $Y$ be $S$ or $Q$ with $e_R(B,Y)\ne0$. These two defects are $h,h+j$ respectively. The pole $R$ and every open point of the hull chord are strictly to the left of the directed line $BY$. We claim $Y\in\operatorname{int}C$.

Join $B$ to $Y$ through $K$ and close by the segment $YB$. This loop winds nontrivially about $R$. At a point in the pocket sufficiently near the midpoint of the hull chord the winding is zero and the point is still on the left. Indeed the midpoint misses the loop and can escape outside $H$. Take a polygonal path in the pocket from $R$ to this point, transverse to the line. It can meet the loop only on the open return segment. If $Y$ were outside $\operatorname{int}C$, the intersection of the line with $\operatorname{int}C$ would either be empty or be contained in the open segment $BY$ whenever it meets that segment. This follows by convexity since both endpoints are outside the open convex set. The path must hit the segment to change winding. Thus **all** its line crossings would occur on that segment, with signed sum zero since both path ends are on the left. This contradicts the change of winding.

This proves (3). At $V=B$, $S$ has abscissa $L+y>L$ for $w=(x,y)$ since $R$ is strictly above the chord. This gives the second projection claim when $h\ne0$.

Finally take the $S,Q\in\Gamma$ prescription at $B$. A ray from $R$ missing $\Gamma$ would have to exit the pocket through the open hull chord. For each such chord point $T$,
$$
                      \det(B-R,T-R)<0.
$$
Thus the ray from $R$ through any such $T$ is outside the closed positive quadrant from $B-R$ to $Q-R$. The three-arc count of L157 gives at least two hits on the ray. In fact all hits are before $T$ since past $T$ the ray leaves $H$. The first hit lies on $G$.

## 6. A strict inequality check

For a polygon it suffices in (2) to test all extreme points. Witnesses for the remaining support points follow by convex combination along each face, since the three strict membership conditions are convex in $(V,w)$. At the final endpoint also test the two alternatives in (3). The [checker](../LID.md) treats the reflected orientation separately.

Take the polygon starting with the gap
$$
        (-2,0),\ (-4,4),\ (0,8),\ (4,4),\ (2,0)
$$
and continuing through $(5,4),(3,9),(-3,9),(-5,4)$. At $V=(-5,4)$ three necessary inequalities for $w=(x,y)$ are
$$
        -3x+4y>0,\qquad -4x+16>0,\qquad 4x-4y-4>0 .
$$
With weights $1,1/4,1$ they give $0>0$. Reflection gives the other obstruction. The closed test at this $V$ admits $w=(4,3)$. Replacing $(0,8)$ by $(-2,8),(2,8)$ makes the strict tests pass in both orientations. Passing this convex test does not construct the required contacts on the curve.
