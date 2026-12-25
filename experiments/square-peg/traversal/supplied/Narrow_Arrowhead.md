# A narrow arrowhead: every observer gets every depth ratio

**Status: proof draft.** Written and checked by AI. No human referee has seen it.

Let $\Gamma$ be the quadrilateral with vertices $(-1,0)$, $(0,6)$, $(1,0)$, $(0,12)$. Its interior is $6(1-|x|)<y<12(1-|x|)$.

> The supplied draft referenced an omitted figure, `narrow_arrowhead.png`. Its caption describes the arrowhead turned on its side and three observers at 135° with ratios 0, 1/2 and 1.

## Statement

Fix an angle $\varphi$ from $90^\circ$ to $180^\circ$. A **placement** at a point $O$ is a counterclockwise square $A,B,C,D$ with $A$ and $D$ on $\Gamma$, where $O$ lies on the far side of the line $DA$ from the square and sees the side $DA$ at angle $\varphi$. At $180^\circ$ this means that $O$ lies strictly between $A$ and $D$.

Suppose $B$ and $C$ are inside or on $\Gamma$, but not both on it. The **ratio** of the placement is $d_C/(d_B+d_C)$, where $d$ is the distance to $\Gamma$.

> **Theorem.** For every point $O$ inside $\Gamma$, every angle $\varphi$ from $90^\circ$ to $180^\circ$ and every ratio from $0$ to $1$, there is a placement at $O$ with that angle and that ratio.

At $180^\circ$ these are the chords through $O$ in the L13 review, whose points $P,Q,R,S$ are $D,A,C,B$ here. So these statements are false:

1. Every Jordan curve has a missed interior observer.
2. Every Jordan curve has an interior observer for which some depth ratio is missing.
3. The same with $180^\circ$ replaced by $135^\circ$, or by any other fixed angle in this range.
4. Every Jordan curve has an interior observer with no L10 contact. A placement of ratio $0$ at $135^\circ$ is an L10 contact, because $C$ is on $\Gamma$ and $B$ is strictly inside.
5. Every Jordan curve has an interior observer without the connected family of chords described in section 5 of the L13 review. At $180^\circ$ the squares in the proof below form such a family at every observer.

## Proof

**The idea.** Take a corner $V$ of $\Gamma$ whose two edges form a thin wedge around $O$. Turn a chord of this wedge, and the square on it, until one new corner touches one edge, then until the other new corner touches the other edge.

**One chord for each direction.** Let $n$ be a direction in the wedge, from the direction of one edge to the direction of the other, both included. Start with the chord of the wedge that is perpendicular to $n$ and passes through $O$. From $O$ it is seen at $180^\circ$. Move it away from $V$. The directions from $O$ to its two ends turn steadily toward the directions of the two edges. So the angle at $O$ falls strictly and continuously from $180^\circ$ to the angle of the wedge, which is below $10^\circ$. Hence exactly one chord is seen at angle $\varphi$, and it varies continuously with $n$.

Let $s$ be its length. Its distance from $O$ is at most $s/2$, because $O$ sees it at $90^\circ$ or more and so lies in the disk that has the chord as diameter.

**The square.** Build the square on the side of the chord away from $V$. Its new corners are the ends of the chord moved by $s$ in the direction $n$. Both lie in the wedge. A new corner lies on an edge of the wedge only if $n$ is parallel to that edge and the corner belongs to the end on that edge.

**What is left to show.** Suppose that for every $n$ the ends of the chord are on the two edges of $\Gamma$ at $V$, and the new corners are inside $\Gamma$ or on those edges. When $n$ is parallel to one edge, one new corner is on that edge and the other is strictly inside. When $n$ is parallel to the other edge, the roles are exchanged. For every other $n$ both are strictly inside, so $d_B+d_C$ is never zero. The point $A$ is always the end on the clockwise side of $n$, so it stays on the same edge as $n$ turns. Hence the ratio is a continuous function of $n$, equal to $0$ at one extreme and to $1$ at the other, and it takes every value between. It remains to bound the squares.

### Case 1: $O$ has height at least 5

Take $V=(0,12)$ and let $d=12-y$ be the depth below $V$. The edges are $x=\pm d/12$. In the coordinates $(x,d)$ let $n$ be parallel to $(t,1)$ with $|t|\le1/12$. Let $w$ be the horizontal width of the chord. Then

- the ends are $x=-\frac w2\left(1+\frac t{12}\right),\ d=6w\left(1+\frac t{12}\right)$ and $x=\frac w2\left(1-\frac t{12}\right),\ d=6w\left(1-\frac t{12}\right)$;
- the new corners are these ends moved by $(wt,w)$.

*New corners.* The left one has $x=-\frac w2\left(1-\frac{23t}{12}\right)<0$ and $d=7w+\frac{wt}2$. It is above the inner edges of $\Gamma$ when $d-6|x|<6$, and

$$
d-6|x|=w\left(4+\tfrac{25}4t\right)\le\tfrac{217}{48}\,w .
$$

By symmetry the same bound holds on the right. So $w<\frac{288}{217}$ is enough.

*Bound on $w$.* The chord lies on the line $tx+d=6w\left(1-\frac{t^2}{144}\right)$. Its distance from $O=(x_O,d_O)$ is at most half its length, which is $\frac w2\sqrt{1+t^2}$. Also $|x_O|\le d_O/12$. Therefore

$$
6w\left(1-\tfrac{t^2}{144}\right)-\tfrac w2(1+t^2)\ \le\ tx_O+d_O\ \le\ \left(1+\tfrac1{144}\right)d_O .
$$

The left side is smallest at $t^2=\frac1{144}$, where it equals $\left(1+\frac1{144}\right)\frac{131}{24}\,w$. Since $d_O\le7$,

$$
w\le\tfrac{24\cdot7}{131}=\tfrac{168}{131}<\tfrac{288}{217}.
$$

So the new corners are in the wedge and above the inner edges, which means inside $\Gamma$ or on its outer edges. The ends of the chord have $d\le6w\left(1+\frac1{144}\right)<8$, so they are on the outer edges of $\Gamma$.

### Case 2: $O$ has height below 5

Then $6(1-|x|)<5$, so $x\ne0$. By symmetry let $x>0$. Take $V=(1,0)$ and let $u=1-x$. The edges are $y=6u$ and $y=12u$, and $O$ is strictly between them. In the coordinates $(u,y)$ let $n$ be parallel to $(1,\eta)$ with $6\le\eta\le12$. Then for some $g>0$

- the ends are $u=\frac g6(1+12\eta),\ y=6u$ on the inner edge and $u=\frac g6(1+6\eta),\ y=12u$ on the outer edge;
- the new corners are these ends moved by $(g,g\eta)$.

*New corners.* Both are in the wedge, and their $u$ is at most $\frac g6(7+12\eta)$. If this is below $1$, they lie in the right half of the closed region bounded by $\Gamma$, and so do the ends of the chord.

*Bound on $g$.* The chord lies on the line $u+\eta y=\frac g6(1+6\eta)(1+12\eta)$ and has length $g\sqrt{1+\eta^2}$. Since $u_O<y_O/6$, the distance bound gives

$$
\tfrac g6(1+6\eta)(1+12\eta)-\tfrac g2(1+\eta^2)\ \le\ u_O+\eta y_O\ <\ \tfrac{y_O}6(1+6\eta).
$$

Here $(1+6\eta)(1+12\eta)-73(1+\eta^2)=(\eta-6)(12-\eta)\ge0$. So the left side is at least $g\left(\frac16-\frac1{146}\right)(1+6\eta)(1+12\eta)=\frac{35}{219}\,g(1+6\eta)(1+12\eta)$, and therefore $g(1+12\eta)<\frac{73}{70}\,y_O$. With $1+12\eta\ge73$ and $y_O<5$,

$$
\tfrac g6(7+12\eta)=\tfrac g6(1+12\eta)\left(1+\tfrac6{1+12\eta}\right)<\tfrac16\cdot\tfrac{73}{70}\cdot\tfrac{79}{73}\,y_O=\tfrac{79}{420}\,y_O<\tfrac{395}{420}<1. \qquad\blacksquare
$$

## Check

`narrow_arrowhead.py` recomputes the two bounds in exact arithmetic, as heights of $O$. Case 1 works above $\frac{1032}{217}\approx4.76$ and Case 2 below $\frac{420}{79}\approx5.32$. The script then follows the proof for 6,000 random choices of observer, angle and ratio. For each one it tests directly that $A,B,C,D$ is a counterclockwise square with $A$ and $D$ on the polygon and $B$ and $C$ strictly inside, that $O$ is beyond the side $DA$ and sees it at the given angle, and that the depths have the given ratio. It does the same for 2,000 choices between $64^\circ$ and $90^\circ$, for the remark under Scope. The control uses the wider arrowhead $(0,3)$, $(0,9)$, where the same wedges are not enough, and must fail. The script has no dependencies and takes a few seconds.

## On convex curves the opposite holds

If $\Gamma$ is convex, the center $O$ of any inscribed square is a missed observer at $180^\circ$.

Let $\rho$ be the circumradius of the square. The curve does not enter the open square, so $|OA|$ and $|OD|$ are at least $\rho/\sqrt2$ and $|AD|\ge\sqrt2\,\rho$. Some vertex $U$ of the inscribed square lies, seen from $O$, within $45^\circ$ of the direction from $A$ to $B$. Its height above $AD$ is at most $\rho<|AD|$ and its offset along $AD$ is at most $\rho/\sqrt2$. So $U$ lies in the square $A,B,C,D$, off the side $DA$. If $B$ and $C$ were both strictly inside $\Gamma$, convexity would put $U$ strictly inside too. But $U$ is on $\Gamma$.

Every triangle has an inscribed square, for example one with a side on its longest side. So a triangle always has a missed observer at $180^\circ$, and a polygon with the property in the theorem needs at least four vertices.

## Scope

- The curve has seven inscribed squares, so this says nothing against the conjecture. L10, L13, the collar proof and L12 are not affected either. What fails is the plan to finish the conjecture by finding, on every curve, an observer that misses something at a fixed angle.
- The other observer option in the project README is to exclude a single path of eligible chords between the two ends in L12. It is not affected, and this curve has no such path. Along one, the counterclockwise arc from $P$ to $Q$ would grow from $0$ to the whole perimeter. But no chord for which this arc is $0.56$ of the perimeter is eligible (numerical check in the script).
- The same proof works for smaller angles with two changes. Let $k=\cot\frac\varphi2$. The distance from $O$ to the chord is then at most $\frac k2s$ instead of $\frac s2$, and the height that divides the two cases moves. Case 1 works above $12-\frac{12}{217}(143-12k)$ and Case 2 below $\frac6{79}(73-3k)$. Dividing at height $\frac{31}6$ covers every angle from $64^\circ$ to $180^\circ$.
- On the arrowhead $(-1,0),(0,h),(1,0),(0,2h)$ the same estimates give the heights $2h-\frac{2h(4h^2-2kh-1)}{4h^2+12h+1}$ and $\frac{h(4h^2-kh+2)}{4h^2+2h+2}$. Divided by $h$ they tend to $0$ and $1$ as $h$ grows, and both wedges become arbitrarily thin. So the proof covers any given positive angle once $h$ is large enough, and no fixed angle up to $180^\circ$ works for every curve.
- An angle that may depend on the curve is not settled. For example, on the curve above the observer $(0,8)$ misses every ratio at $15^\circ$ (numerical check in the script).
