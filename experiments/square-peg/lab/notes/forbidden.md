# A104 · Unavailable angles at marked points

Status: Proof draft

Take a positive Jordan traversal $p$ of period one with trace $\Gamma$. In the tests below use only **nonsquare** rhombi with four distinct vertices in positive geometric order and in that cyclic order on $\Gamma$. Put
$$
 \begin{aligned}
 X&=\{P\in\Gamma:P\text{ is never an acute vertex of such a rhombus}\},\\
 Y&=\{P\in\Gamma:P\text{ is never an obtuse vertex of such a rhombus}\}.
 \end{aligned}
$$
No openness or closedness of these sets is assumed.

**Claim.** If there is no positive cyclic square, one of the two angle types has all the following properties. Write $U$ for its unavailable set and $V$ for the other one, so $(U,V)$ is either $(X,Y)$ or $(Y,X)$.

1. The set $U$ has at most two points.
2. Each point of $U$ is the limit of arbitrarily small rhombi of the indicated kind whose two corners of this type approach the point on **opposite local branches**.
3. If $U$ consists of two points, $V$ is contained in one of the two closed arcs they delimit. On one connected family of rhombi the corners of type $U$ run over the two complementary open arcs, each corner over its entire arc. Both corners of the other type visit every point of the open arc complementary to the one whose closure contains $V$.

Here “type $U$” refers to the angle **unavailable** at $U$, and likewise for $V$. The choice of type is common to all three conclusions.

In particular each of the following is sufficient for a positive cyclic square.

* Four distinct marks in cyclic order belong respectively to $X,Y,X,Y$.
* Each of $X,Y$ contains at least three points.
* For each type there are either three unavailable marks, or one unavailable mark in a neighborhood that is a graph in some frame. The alternatives and frames can differ between the types. The same point can serve both types if it belongs to both sets.

In each test only membership of the specified marks is needed. They may be certified by excluding a larger set of configurations, with no order or lift restrictions. The [radial checker](../FORBIDDEN.md) implements the pair tests of §3, and §4 allows arbitrary small modifications at two sharp tips.

## 1. Clock intervals and the two ends

Assume there is no positive cyclic square. Use the connected family of [A102 §5](halfturn.md). There is a fixed label $E$ such that for each other label $T$ the forward gap $q_{ET}$ from $E$ to $T$ spans $(0,1)$. Every vertex has fixed angle type. Write $F$ for the opposite of $E$, hence of the same type. Take $U$ to be the unavailable set for that type.

First take any single point $P\in U$, with a real clock $s$. Both $E,F$ avoid $P$, so lift their clocks into $(s,s+1)$ as $e,f$. They are distinct and continuous, hence have fixed order. If $e<f$, take a sequence with $q_{EF}=f-e\to1$. Then $e\to s$ and $f\to s+1$. If $f<e$, use $q_{EF}=1+f-e\to0$ instead, obtaining the reversed limits.

The full rhombi collapse on this sequence. To see this carefully, use the two **particular** sequences of A102 §5, one with the gap immediately after $E$ tending to one and the other with the gap immediately before $E$ tending to one. They give respectively the required limits one and zero of $q_{EF}$. A gap tending to one clusters all four clocks by cyclic order. This use of the long gaps matters when $EF$ is the shorter diagonal, since shortness of that diagonal alone would not force all four corners to coalesce. This proves item 2.

Now suppose $P_1,P_2\in U$ are distinct. By connectedness $E$ stays on one of the two open arcs. Lift its clock to the corresponding interval $(a,b)$ of length less than one. For every other corner $T$ use the lift
$$
                         t=e+q_{ET}.
$$
Its range is an interval with infimum at most $b$ and supremum at least $a+1$. Consequently **each** of the other three labels attains every point of $(b,a+1)$. In particular no $U$ or $V$ mark lies there, using $F$ for the first assertion and either neighbor for the second.

Since $F$ also avoids both marks, it stays in the complementary interval $(b,a+1)$ and attains that entire interval. By reversing the two roles, $q_{FE}=1-q_{EF}$ spans as well and $E$ attains the entire interval $(a,b)$. Hence neither interval contains a third $U$ mark. This proves items 1 and 3. The two long-gap sequences collapse at the two different marks, since $q_{EF}\to0$ forces $e,f\to b$ and $q_{EF}\to1$ forces $e\to a,f\to a+1$.

If both marks also belong to $V$, both neighbors are confined to the same complementary arc as $F$. In that case each end has one vertex on one branch and three on the other.

## 2. The graph and a one-sided variant

At a point satisfying item 2 the four short-arc times must straddle the point, since $E,F$ approach it on opposite branches. No graph neighborhood is possible. On a graph there is a linear coordinate strictly monotone along the arc. Among the three successive edges in the short arc of any parallelogram two are opposite, and their projections cannot both progress strictly in that coordinate.

This applies also to graphs over an arbitrary direction with no slope bound. In particular an unavailable mark in the interior of a straight segment rules out its angle type for $E$. A corner with two distinct outward one-sided tangent rays and regular $C^1$ parametrizations up to the corner is another example, since a linear coordinate separating the two rays gives such a graph locally.

There is a weaker one-sided test in the last case of §1, where two marks both belong to $X\cap Y$. At either mark, suppose a linear coordinate is strictly increasing on one short branch read outwards, and strictly smaller than its value at the mark on the other short branch. If the three vertices lie on the increasing branch, the remaining vertex cannot lie on the other one. Indeed write those three vertices in outward order as $Q,F,R$ and take the coordinate of the mark to be zero. The fourth vertex $E=Q+R-F$ has coordinate strictly greater than that of $Q$, hence positive. Thus if each of the two open arcs has this increasing-branch property at **some** end, neither can be the arc carrying the three vertices and a square follows.

## 3. Checking a mark

At a mark $P$ write
$$
       M_P=\max_{W\in\Gamma}|W-P|.
$$
For membership in $X$ it suffices to exclude distinct $Q,R\in\Gamma$ with
$$
 0<|Q-P|=|R-P|<M_P/\sqrt2,\qquad (Q-P)\cdot(R-P)>0.            \tag{1}
$$
For membership in $Y$ it suffices to exclude equal positive radii with negative dot product, at all radii. A supporting sector of aperture at most $90^\circ$ gives this latter condition.

Indeed the two neighbors of $P$ in an inscribed rhombus have equal radius $r$. The opposite vertex $W=Q+R-P$ satisfies
$$
        |W-P|^2=2r^2+2(Q-P)\cdot(R-P).
$$
This proves the strict radial cutoff in (1). In either test one may discard pairs unless $W\in\operatorname{conv}\Gamma$, or even require actual membership in $\Gamma$. For the exact test orient $Q,R$ so $\det(Q-P,R-P)>0$, discarding collinear pairs. Require the cyclic order $P,Q,W,R$. With these additional conditions existence of a pair is equivalent to the specified angle being available.

For the two-point conclusion in §1 one can make further restrictions. If $E$ is assigned to $(a,b)$, then for every $P$ in that interval there must be an actual rhombus of the indicated angle at $P$ with $W$ in $(b,a+1)$, and conversely for each $P$ on that complementary interval. In addition, both neighbors must be in the component of $\Gamma\setminus V$ containing the entire open arc $(b,a+1)$. Connectedness and §1 give this last restriction without any regularity of $V$. One can use just a finite list of certified $V$ marks in place of all of $V$.

## 4. Two tips with unrestricted small arcs

Start with the positive quadrilateral
$$
 O_-=(-3/2,0),\qquad D=(1/10,-1),\qquad O_+=(3/2,0),\qquad C=(0,1).
$$
Inside the closed disk of radius $1/20$ at either $O_\pm$, one may replace the two incident pieces by **any** simple joining arc through the tip remaining in the disk and the horizontal inward sector $|y|\le |x-x_{O_\pm}|$. Require it to meet the disk boundary only at the original cut ends. Both replacements can be made independently. The whole curve stays in the two supporting sectors, so $O_-,O_+\in Y$.

For $P=C,D$ the maximum distance is $|C-D|=\sqrt{401}/10$. Indeed the two tip disks give distances between $\sqrt{2.96}-1/20$ and $\sqrt{3.56}+1/20$, and the remaining straight pieces obey the upper bound by convexity. The distance from either mark to either original nonincident line is at least $2.9/\sqrt{3.56}$ by the determinant formula. Both lower bounds exceed $\sqrt{401/200}$. At all radii tested in (1) the points therefore lie on the original two incident rays at $P$. Those rays have negative dot product at both marks. Thus $C,D\in X$, giving the four alternating marks.

Here is one rational example, listed in positive order. It bends both branches above the line of the tips at one abscissa just inside each tip. For each tip write $t=|x-x_{O_\pm}|$ and give $(t,y)$ on the way from the tip to the upper or lower mark. Use $m=5/7$ at the right tip and $m=5/8$ at the left tip.
$$
\begin{array}{c|rrrr}
 & \text{tip} & \text{bend} & \text{join} & \text{continue to} \\
\text{upper}&(0,0)&(1/100,1/125)&(3/100,1/50)&C\\
\text{lower}&(0,0)&(1/100,1/250)&(3/100,-3m/100)&D .
\end{array}
$$
Join each row linearly. The columns of the table use the local coordinates except for the final mark. The join points are on the original rays and inside the disks. In global coordinates the list starting at $O_-$ is
$$
\begin{gathered}
 (-3/2,0),\ (-149/100,1/250),\ (-147/100,-3/160),\ (1/10,-1),\\
 (147/100,-3/140),\ (149/100,1/250),\ (3/2,0),\\
 (149/100,1/125),\ (147/100,1/50),\ (0,1),\\
 (-147/100,1/50),\ (-149/100,1/125).
\end{gathered}
$$
The marks are at zero-based indices $0,3,6,9$. In particular requiring the open arms to lie on opposite sides of the line through the tips would exclude this example.

Arbitrarily many or infinitely many sign changes at the tips are also allowed. For instance on $0<t\le1/100$ replace the two bend segments by the graphs
$$
 y_\pm(t)=t\left(\tfrac35\cos(1/t-100)\pm\tfrac15\right).
$$
They stay ordered, lie in the sectors, extend continuously to zero, and agree with the two bend ordinates at $1/100$. Arbitrary small simple folds compatible with the disks and sectors are also permitted. The criterion makes no demand on length or limiting directions there.

For a direct check, the rational polygon has a positive square with consecutive vertices
$$
 \tfrac1{746}\big((426,-495),\ (516,402),\ (-381,492),\ (-471,-405)\big).
$$
They lie respectively on the edges of indices $3,8,9,2$ in the rational list. These points are on the portions left fixed in the entire example. Its purpose is to demonstrate the mark tests and their insensitivity to the tip behavior.

The argument gives a sufficient condition. It does not exclude rhombus families on curves with both angle types available throughout.
