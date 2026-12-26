# A137 · Joining projected gaps at hull corners

Status: Proof draft

Let $p$ traverse a Jordan curve $\Gamma$ positively and put $K=\operatorname{conv}\Gamma$. Call points on $\partial K$ **supported** and call each component of the remaining curve a gap. For every gap with ends $L,M$ in traversal order suppose
$$
          0\le (Z-L)\cdot(M-L)\le |M-L|^2\qquad(Z\text{ in the gap}).       \tag{1}
$$
Thus the projection onto the line of the chord stays between its ends. It can reverse direction any number of times.

**Claim.** If every exterior angle of $\partial K$ is less than $45^\circ$, then $\Gamma$ has an inscribed square in positive cyclic order. Equality is permitted at a corner with straight hull segments of positive length immediately on both sides. Section 3 gives a further test allowing larger angles. In each case finitely many supported marks give the localization and positive lower bound of [L159](archull.md).

There is no restriction on the number of gaps or the regularity of the arcs in them. Condition (1) controls their longitudinal extent, with no bound on their depths relative to their lengths.

## 1. Moving one endpoint at a time

By [L108 §1](faces.md), replacing every gap by its chord gives a homeomorphic traversal of the hull boundary. It has positive orientation. To see the sign, first make finitely many replacements, one at a time. Each discarded arc closed by its chord bounds a disk disjoint in its interior from the remaining curve. Indeed the remainder off the endpoints is connected and contains an extreme point off that chord, which cannot be inside the disk. The old interior avoids this disk as well. It is connected, misses its boundary (the open chord is supported and disjoint from the old curve), and approaches that extreme point. Thus the discarded loop contributes zero winding about every old interior point. Each replacement preserves positive winding there. The finite replacements converge uniformly to the full replacement since diameters of omitted gaps tend uniformly to zero. This proves the sign assertion.

Consider three consecutive supported marks $A,O,D$ in a finite cyclic list. For the two moves
$$
                 (A,O)\longrightarrow(A,D)\longrightarrow(O,D)             \tag{2}
$$
the endpoints $a,d$ move on the actual curve. Put
$$
                      B=a-i(d-a),\qquad C=d-i(d-a).
$$
By L159 it suffices that $B,C$ never both belong to the open interior of the convex hull of the **forward arc** $[a,d]$, at every join of the list.

Suppose $a$ is supported, and $d$ belongs to a gap starting at $L$ with positively oriented unit chord direction $v$. Put $n=iv$. Then
$$
 n\cdot(B-L)=n\cdot(a-L)-v\cdot(d-a)
                \le n\cdot(a-L)-v\cdot(L-a).
$$
The inequality uses only the lower projection bound (1) at $L$. If the direction $L-a$ differs from $v$ by at most $45^\circ$, or $L=a$, this is nonpositive, so $B$ cannot be interior. The same calculation works for supported $d$ by taking $L=d$ and a supporting tangent direction there.

Conversely let $d$ be supported and $a$ on a gap ending at $M$ with unit direction $u$. Put $n=iu$. Then
$$
       n\cdot(C-M)=n\cdot(d-M)-u\cdot(d-a)
                \le n\cdot(d-M)-u\cdot(d-M).
$$
It suffices that $d-M$ differ from $u$ by at most $45^\circ$, or $d=M$. For supported $a$ take $M=a$.

For our three marks assume the total tangent turn on the **open** hull interval $(A,D)$ is at most $45^\circ$. Then both moves in (2) pass the test. In the first move apply the first test and in the second move the second test. All hull tangents within the open interval lie in a closed angular interval of that width, from the outgoing tangent at $A$ to the incoming tangent at $D$. At an endpoint choose the respective one-sided tangent. Every nonzero secant in forward order within this hull interval lies in the same cone, by integrating the tangent in convex-boundary arclength or polygonal approximation. This verifies each comparison, even for arbitrarily deep intervening gaps.

## 2. A finite cyclic list

Write $\mu$ for the finite turning measure of the convex boundary transferred to the original clock by §1. The mass at a point is its exterior angle. There exists $\eta>0$ such that every clock interval of length below $\eta$ carries mass at most $45^\circ$. Otherwise a sequence of violating intervals shrinking to one point forces that point to have mass at least $45^\circ$ by continuity from above on closed neighborhoods. At equality, the mass in a sufficiently small punctured neighborhood is zero by the flatness hypothesis, which is also a contradiction.

Take a finite $\eta/10$-net in the closed set of support times. Add both ends of all nonsupport intervals of length at least $\eta/10$, and include at least three marks. Here $\eta$ is taken less than a quarter lap. Each consecutive cell is either a single gap with endpoints adjoined or has length less than $3\eta/10$. Indeed if a cell is longer, its open central portion more than $\eta/10$ from either endpoint contains no support time by the net property. It lies in one gap of length at least $\eta/10$ and that gap has both endpoints marked.

The mass on two consecutive cells with the two outer endpoints removed is at most $45^\circ$. If both are short, this follows from the choice of $\eta$. If one is a full gap of any length, it contributes no mass on its interior. The remaining mass is on the other short cell, including the middle mark, or only on the middle mark in the case of two full gaps. Thus §1 gives the loop required by L159. All intervals have positive gap strictly below a lap.

## 3. A sharper test between two straight hull segments

For a given finite list one can also use the following test at a join $A,O,D$ where the two hull intervals are straight segments. This includes a polygonal hull with all its vertices marked. The intervening curve arcs may have further supports. They satisfy (1) with respect to each whole segment by splitting at their support points.

When both curve arcs are themselves straight, the forward arc hull is a triangle or segment. In a triangle with base $[a,d]$, any parallel slice at positive distance from the base has length less than $|d-a|$. Thus $B,C$ cannot both fit there. This direct check works at any angle.

In §2 one may exempt from the angle restriction any corners **flanked by two whole gaps** passing this test. Include the three marks of each exempt corner and delete those corner atoms from the measure in §2. Only corners of turn greater than $\pi/4$ need exemption, so this list is finite. Each deleted atom in an open two-cell interval must be its middle mark, with the two gaps as cells.

Write
$$
   A=O-\ell u,\quad D=O+rv,\quad v=e^{i\theta}u,\qquad 0<\theta<\pi
$$
with $u,v$ unit and $\ell,r>0$. Use the coordinates
$$
      x_Z=-u\cdot(Z-O),\qquad y_Z=v\cdot(Z-O).
$$
On $[A,O]$ we have $0\le x\le\ell$, and on $[O,D]$ we have $0\le y\le r$. For $X$ on the incoming arc put $M_X=\max_{Z\in[X,O]}x_Z$. Set $a=X,d=D$ as in the second move of (2).

**Test.** Exclude simultaneous strict satisfaction of
$$
      y_X>r,\qquad (iu)\cdot(C-O)>0,\qquad x_B<M_X .                  \tag{3}
$$
Repeat with the reflected, reversed traversal, interchanging the two arcs. This covers the first move since reflection and reversal together interchange the two added corners.

The first inequality is positivity of $(iv)\cdot(C-O)=y_X-r$. The second is positivity above the other support. We prove the third by showing that when $y_X>r$, every $Z$ on the outgoing arc satisfies $x_Z\le M_X$. This bounds the whole forward arc $[X,D]$, so its strict hull interior requires $x_B<M_X$. In particular the first inequalities of the two tests cannot both occur, even at different points.

### The crossing argument

Otherwise take $r<r'<y_X$ and $M_X<\ell'<x_Z$. From $O$ follow the incoming arc backwards to its first hit of $y=r'$ and the outgoing arc forwards to its first hit of $x=\ell'$. On the first keep only the portion from the last hit of $y=0$ onward. On the second keep the portion from the last hit of $x=0$ onward. By (1) both truncated arcs lie in the closed rectangle $[0,\ell']\times[0,r']$. Their top and right ends are strictly short of its far corner. If their starting points differ, the ends alternate and the arcs must intersect. Further boundary contacts are harmless by the contraction argument of L108 §1.

In the remaining case both starts are $O$. Close the path from the top to $O$ to the right by the two sides through the far corner. This is a simple loop, positive as seen on the top edge. The transformed Jordan traversal is negative since the coordinates have determinant $-\sin\theta$. The loops coincide with the same direction near $O$, so their interiors locally occupy opposite sides there, by straightening the common arc in a Jordan chart. Yet points with both coordinates negative arbitrarily close to $O$ are exterior to both loops. Indeed the two hull supports impose
$$
          y+x\cos\theta\ge0,\qquad x+y\cos\theta\ge0
$$
and their sum excludes those points. This contradiction proves the bound.

### A backtracking estimate

Take $O=0$, $u=1$, $v=c+is$ where $c=\cos\theta$, $s=\sin\theta$. Then $X=-x_X+i(y_X+c x_X)/s$ and $D=r(c+is)$. Direct substitution gives
$$
      (iu)\cdot C=r(s-c)-x_X,\qquad
      x_B=x_X+\frac{y_X-r+c(x_X+rc)}s .
$$
Thus for $\theta\le90^\circ$ it suffices that $M_X-x_X\le rc^2/s$ wherever $y_X>r$, with the corresponding reflected rule on the other arc. At $90^\circ$ zero backtracking there suffices. The three original inequalities (3) apply for all $0<\theta<\pi$.

## 4. Two checks and a limit of the method

The [exact example](../SLABGLUE.md) has hull $[-120,0]\times[0,20]$ and a right-angle join at $O=(0,0)$, $D=(0,5)$. At $X=(-4,54/7)$ both height tests in (3) are positive. But $M_X=x_X=4$ and $x_B=4+19/7$. In fact wherever the two heights are positive the remaining incoming arc projects monotonically toward $O$. The checker certifies all five joins. Any generating annulus here has inner radius at most 10 and outer radius at least 60 by the two widths, beyond the ratio $1+\sqrt2$ of [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2).

For comparison use the polygon
$$
\begin{gathered}
 (-120,0),\ (-80,60),\ (-2,60),\ (-5,40),\ (-60,38),\ (-60,5),\\
 (0,0),\ (-1,10),\ (0,20),\ (0,120),\ (-120,120).
\end{gathered}
$$
Both gaps satisfy (1). On the second move with $X=(-5,40), D=(0,20)$ the points $B=(-25,35),C=(-20,15)$ lie strictly inside the forward arc hull, as can be checked on the convex quadrilateral with vertices $X,(-60,38),(-60,5),O$. This time the marked loop itself fails. Both examples are polygons, for which square existence is known independently.

**Even changing the loop need not suffice.** Take the two graphs in [L96 `2–3](stagger.md). Their two tips are supported. Each gap is on one graph, and the Lipschitz bound $.073<1$ gives (1) by taking dot products of forward secants. For the positive traversal let $a$ be the lower graph point $Y$ and $d$ the upper graph point $X$ on any path of L96 §3, measured from the right tip. Our $B,C$ are respectively its $Y+i(Y-X),X+i(Y-X)$. They lie strictly in the separate prefix hulls there, both contained in the hull of our forward arc through the tip.

As the two points run from the right tip to the left tip, the forward clock gap runs from zero to a full lap. The path meets every essential loop in the ordered chord cylinder. For example, since both arm parameters are strictly increasing, this path is the graph of a continuous first clock as a function of the gap. Subtract that clock from the first clock of the loop. The difference has the original nonzero winding and takes the value zero modulo a lap. Thus (1) alone cannot force a loop passing L159. These graphs have squares by L96. This obstruction applies to the hull test, leaving open what can be deduced from actual ordered contacts.
