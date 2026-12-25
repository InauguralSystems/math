# One proof of L10, L13 and the depth-ratio test

**Status: proof draft.** Written and checked by AI. No human referee has seen it, and no priority is claimed.

To decide whether a point is inside a curve, follow a ray from it to infinity and count the crossings. This note applies the same rule to squares with three corners on the curve. One count gives L10, L13, every angle between them, and the ratio condition of the L13 review. For a polygon in general position nothing is deformed. Every other curve is reached by approximation, and no reference ellipse is needed.

## 1. Statement

Let $\Gamma$ be a Jordan curve, $f$ its signed distance, negative inside, and $J(x,y)=(-y,x)$. Fix an angle $\varphi$ with $90^\circ\le\varphi\le180^\circ$.

**Placement at $O$.** A counterclockwise square $A,B,C,D$ with $A$ and $D$ on $\Gamma$, where $O$ lies on the far side of the line $DA$ from the square and sees the side $DA$ at angle $\varphi$. At $180^\circ$ the point $O$ lies strictly between $A$ and $D$. With $e_\theta=(\cos\theta,\sin\theta)$ and $a,u>0$,

$$
A=O+ae_\theta,\quad D=O+ue_{\theta+\varphi},\quad B=A+J(A-D),\quad C=D+J(A-D).
$$

**Contact at $O$.** A placement with $C$ on $\Gamma$ and $B$ strictly inside.

**Region of a square.** The closed square, together with all points beyond a side that see that side at angle $\varphi$ or more. At $180^\circ$ it is the closed square. At $135^\circ$ it is the closed circumdisk.

Modulo two, let $W_\varphi(O)$ be the number of contacts at $O$ and $P_\varphi(O)$ the number of inscribed squares whose region holds $O$. Let $b(O)$ be $1$ inside $\Gamma$ and $0$ outside. For a polygon in general position and almost every $O$ these are plain counts. In general $W_\varphi$ and $P_\varphi$ are mod-two degrees, defined in section 4.

> **Theorem.** If $O$ is off $\Gamma$ and not on the boundary of the region of an inscribed square, then $P_\varphi(O)+W_\varphi(O)\equiv b(O)\pmod 2$.

At $135^\circ$ this is L10. At $180^\circ$ it is L13, whose points $P,Q,R,S$ are $D,A,C,B$ here.

**Size.** If the region of a square of side $s$ holds $O$, then some corner is within $s/\sqrt2$ of $O$. Inside the square this is clear. Beyond the side $DA$ the angle is at least $90^\circ$, so $|OA|^2+|OD|^2\le s^2$. Hence an inscribed square whose region holds $O$ has side at least $\sqrt2\operatorname{dist}(O,\Gamma)$.

## 2. Proof for polygons

Let $\Gamma$ be a simple polygon, traversed counterclockwise, in general position:

1. no two edges are parallel, perpendicular or at $45^\circ$;
2. every inscribed square has its corners in the interiors of edges, and the four linear equations that put the corners on those edge lines are independent;
3. no square with corners $A,C,D$ on $\Gamma$ has two of these three at vertices of $\Gamma$.

An arbitrarily small move of the vertices achieves all three, as shown at the end of this section. By (2) there are finitely many inscribed squares.

### Three corners on the curve

Let $M$ be the set of counterclockwise squares $A,B,C,D$ with $A,C,D$ on $\Gamma$. Fix the edges that hold $A$, $C$ and $D$. The positions of $A$ and $D$ on their edges are two numbers, and the condition on $C$ is one linear equation between them. By (1), and because an edge is neither perpendicular nor at $45^\circ$ to itself, each of $A,C,D$ determines the other two. So these squares form a segment on which all three points move at nonzero speed. When one of them reaches a vertex of $\Gamma$, the segment continues on the next edge, and by (3) this happens to one point at a time. So $M$ is a one-dimensional manifold made of finitely many segments.

$M$ has open ends only where the square shrinks to a point. That point lies on all three edges. They are not all the same edge, because three corners of a square are never on one line. So the point is a vertex of $\Gamma$.

Let $M_0$ be the part of $M$ where $B$ is inside or on $\Gamma$. By (2), $B$ crosses $\Gamma$ at nonzero speed at every inscribed square, so $M_0$ has an end there. Each inscribed square appears in $M$ four times, once for each choice of the side $DA$.

### The ray

For a square in $M$ let its **arc** be the set of points on the far side of $DA$ that see $DA$ at angle exactly $\varphi$, together with $A$ and $D$. At $180^\circ$ it is the side itself. Since $\varphi\ge90^\circ$, the arc stays in the disk with diameter $DA$. So the four arcs of an inscribed square meet only at its corners, and they form a simple closed curve, the boundary of its region.

Follow a ray of fixed direction from $O$ to infinity. Let $Z$ be the set of pairs of a square in $M_0$ and a point of the ray on its arc. A pair is described by three numbers: the position in $M_0$, the position on the arc, and the distance along the ray. The condition that the two points agree is two equations, and $O$ enters them only as an added constant.

These equations are smooth except at the finitely many squares with $A$, $C$ or $D$ at a vertex of $\Gamma$, where the motion of the square changes abruptly. Cut $M_0$ at those squares. By Sard's theorem, for almost every $O$ the equations are regular in the interior of each piece of the parameter domain, on its faces, the cuts included, and on its edges. So there are no solutions on edges, where only one parameter is left, and on each piece the solutions form a one-dimensional manifold whose ends are the solutions on the faces. A solution on a cut is an end for exactly the two pieces that meet there, so the pieces join up. Hence $Z$ is a one-dimensional manifold whose ends are the solutions on the remaining faces.

$Z$ is compact. The ray misses the vertices of $\Gamma$ for almost every $O$, and near an open end of $M$ the arcs shrink to a vertex. So $Z$ has an even number of ends. There are three kinds:

- **The point is $O$.** These are the contacts at $O$, counted by $W_\varphi(O)$.
- **$B$ is on $\Gamma$.** The ray crosses an arc of an inscribed square. For each inscribed square, the number of such crossings is odd exactly when its region holds $O$. The total has the parity of $P_\varphi(O)$.
- **The point is $A$ or $D$.** Here the ray crosses $\Gamma$. For a crossing point $X$ let $N(X)$ be the number of squares in $M_0$ with $A=X$ or $D=X$.

Hence $W_\varphi(O)+P_\varphi(O)+\sum_X N(X)$ is even, where $X$ runs over the points where the ray crosses $\Gamma$.

### $N(X)$ is odd

For almost every $O$ the ray misses any given finite set of points of $\Gamma$. So it is enough to prove this for all but finitely many $X$.

Name the corners of a square counted by $N(X)$ counterclockwise from $X$ as $X,V_2,V_3,V_4$. If $X=A$, then $V_2=B$ and $V_3=C$. If $X=D$, then $V_2=A$ and $V_3=B$. Either way $V_4$ is on $\Gamma$, one of $V_2,V_3$ is on $\Gamma$, and the other is strictly inside. Conversely every such square is counted once.

Let $Y=V_4$ run once around $\Gamma$ counterclockwise from $X$ back to $X$. The points

$$
V_2=X-J(Y-X),\qquad V_3=V_2+(Y-X)
$$

move continuously. Just after the start the small square lies to the right of the edge through $X$, so $V_2$ and $V_3$ are both outside $\Gamma$. Just before the end it lies to the left, so both are inside. The point $(f(V_2),f(V_3))$ therefore travels from the open first quadrant to the open third quadrant. It never meets the origin, because that would be an inscribed square with a corner at $X$, and only finitely many $X$ have one.

While $Y$ runs along an edge, $V_2$ moves at $90^\circ$ to that edge and $V_3$ at $45^\circ$. So by (1) both cross the edges of $\Gamma$ at nonzero speed, including the edge that holds $Y$. Again by (1), only finitely many $X$ allow $V_2$ or $V_3$ to be at a vertex of $\Gamma$, or to be on $\Gamma$ while $Y$ is at a vertex. For every other $X$, each visit to the boundary of the third quadrant is a crossing, so the number of visits is odd. The visits are exactly the squares counted by $N(X)$.

### Conclusion

Modulo two, $W_\varphi(O)+P_\varphi(O)$ is the number of points where the ray crosses $\Gamma$, which is $b(O)$. This proves the theorem for polygons in general position and almost every $O$. Section 4 gives the rest. $\blacksquare$

### General position

For each choice of edges and vertices, a condition fails only on an algebraic subset of the space of polygons. So it is enough that none of these subsets is the whole space. For (1) this is clear. Assume (1).

**Independence in (2).** By (1) the corners of an inscribed square lie on four different edges, or two of them share an edge and the others lie on two further edges. If the four equations are dependent, then some square has each corner on the line through the origin parallel to its edge. Up to scaling, squares form a three-parameter family. Those with two corners on one line through the origin form a two-parameter family. A corner at the origin leaves one direction free but costs two parameters. So the directions of the four edges, or of the three, would lie in a family with fewer parameters than directions. But these directions can be varied independently, because the lengths of the edges can be adjusted to close the polygon.

**No corner at a vertex in (2).** Suppose an inscribed square has a corner at a vertex $V$. Seen from $V$, the other three corners lie in directions $45^\circ$ apart. So by (1) at most one of them lies on an edge that ends at $V$.

- If one does, the direction of the square is fixed and only its size is free. The line through the last two corners is parallel or perpendicular to that edge, so by (1) they lie on two different edges, and neither ends at $V$. Sliding one of these edges parallel to itself removes the coincidence.
- If none does, the other three corners lie on edges that do not end at $V$. The squares with three corners on given edge lines form a linear family with one parameter, as shown above for $A,C,D$. So the fourth corner stays on one line, and moving $V$ off that line removes the coincidence.

**Condition (3).** Two corners at vertices $V$ and $V'$ fix the third, which is not on the line $VV'$. If its edge ends at neither, slide that edge. If its edge ends at one of them, turn the edge about that end.

## 3. Any one ratio is enough

Take a placement with $B$ and $C$ inside or on $\Gamma$, but not both on it. Its **ratio** is $d_C/(d_B+d_C)$, where $d$ is the distance to $\Gamma$. For $0\le\lambda\le1$ let $W_{\varphi,\lambda}(O)$ be the mod-two degree that counts the placements with ratio $\lambda$, defined in section 4. It need not be a plain count, even in general position. For example, if $A$ and $D$ lie on one edge and that edge is the nearest one to $B$ and $C$, then $d_B=d_C$, so a whole interval of placements can have ratio $\frac12$. Ratio $0$ is a contact, so $W_{\varphi,0}=W_\varphi$.

As $\lambda$ varies, the degree can change only if a placement reaches $f(B)=f(C)=0$. That is an inscribed square with $O$ on its arc, which the theorem excludes. So $W_{\varphi,\lambda}(O)=W_\varphi(O)$ for every $\lambda$.

> **Corollary.** Let $O$ be inside $\Gamma$. Suppose that for one angle $\varphi$ in $[90^\circ,180^\circ]$ and one ratio $\lambda$ in $[0,1]$ there is no placement at $O$. Then $O$ lies in the region of an inscribed square, whose side is at least $\sqrt2\operatorname{dist}(O,\Gamma)$.

Indeed, if $O$ is on the boundary of a region there is nothing to prove. Otherwise $W_\varphi(O)=W_{\varphi,\lambda}(O)=0$, so $P_\varphi(O)=1$. At $180^\circ$ and $0<\lambda<1$ this is the condition in the L13 review. At $135^\circ$ and $\lambda=0$ it says that $O$ has no L10 contact, so that $W_{135}(O)=0$ in the identity of L10.

## 4. Degrees, and all Jordan curves

Let $O$ satisfy the hypothesis of the theorem.

**Definitions.** $W_{\varphi,\lambda}(O)$ is the mod-two degree at zero of

$$
(a,u,\theta)\longmapsto\bigl(f(A),\ f(D),\ (1-\lambda)f(C)-\lambda f(B)\bigr)\quad\text{on the open set } f(B)+f(C)<0 .
$$

Its zeros are the placements of ratio $\lambda$. $P_\varphi(O)$ is the mod-two degree of the four corner values on the space of squares whose region holds $O$ in its interior, each square counted once, as in L10 and L13.

**They are well defined.** A zero of the first map with $f(B)+f(C)=0$ has $f(B)=f(C)=0$, so it is an inscribed square with $O$ on its arc, which is excluded. At every zero, $a$ and $u$ lie between $\operatorname{dist}(O,\Gamma)$ and the distance from $O$ to the farthest point of $\Gamma$. So the zeros form a compact set in the open domain. For $P_\varphi$ the side lies between $\sqrt2\operatorname{dist}(O,\Gamma)$ and the diameter of $\Gamma$, and $O$ is on no boundary of a region.

**They are stable.** On the compact range of $(a,u,\theta,\lambda)$ just described, slightly enlarged, the four numbers

$$
f(A),\quad f(D),\quad (1-\lambda)f(C)-\lambda f(B),\quad f(B)+f(C)
$$

never vanish together. So the largest of their absolute values has a positive minimum. If $f$ changes uniformly by a small fraction of that minimum, no zero reaches the boundary of the domain along the way, and the degree stays the same. The same argument applies to $P_\varphi$. So both degrees survive small uniform changes of $f$ and small moves of $O$, and $W_{\varphi,\lambda}$ does not depend on $\lambda$.

**Polygons.** In general position the inscribed squares are transverse zeros by (2), so $P_\varphi(O)$ is the count of section 2.

For almost every $O$ the same is true of the contacts. A contact is a solution of the equations of section 2 at distance zero along the ray. There are no solutions on edges of the parameter domain, so $A,C,D$ are not at vertices and $f$ is linear near them. Regularity says that the five equations $f(A)=f(C)=f(D)=0$ and "the point on the arc is $O$" are independent. The coordinates $a,u,\theta$ solve the last two exactly, so $f(A),f(C),f(D)$ are independent in these coordinates. Hence $W_\varphi(O)$ is the count of section 2.

For the other ratios only the degree is used. By stability the theorem holds for every $O$ that it allows.

**All Jordan curves.** Let $\gamma$ parametrize $\Gamma$. By [Tverberg, Lemma 2](https://webhomes.maths.ed.ac.uk/~v1ranick/jordan/tverberg.pdf), followed by a small move of the vertices, there are simple closed polygons $\gamma_n$ in general position with $\varepsilon_n=\sup|\gamma_n-\gamma|\to0$. Their signed distances satisfy $|f_n-f|\le\varepsilon_n$:

- Where the signs agree, or where the point is on one of the curves, $|f_n-f|$ is the difference of the two distances, which is at most $\varepsilon_n$.
- Where one sign is positive and the other negative, the winding numbers differ, so the straight-line homotopy from $\gamma$ to $\gamma_n$ passes through the point. The point then lies on a segment from $\gamma(t)$ to $\gamma_n(t)$, and its distances to the two curves add up to at most $\varepsilon_n$.

So for large $n$ both degrees and $b(O)$ are the same for $\gamma_n$ and $\Gamma$, and the theorem passes to $\Gamma$. $\blacksquare$

## 5. Checks

`ray_casting.py` tests both counting claims in exact rational arithmetic on random simple polygons with 3 to 7 vertices. It has no dependencies. Four runs, with seeds 1 to 4 and 400 polygons each, gave

- $N(X)$ odd at all 16,000 random points $X$;
- $P_\varphi(O)+W_\varphi(O)\equiv b(O)$ in all 19,200 trials, each with one observer and one angle. There were 4,800 each at $180^\circ$, at $135^\circ$, at $90^\circ$ and at random angles between $90^\circ$ and $180^\circ$.

Another 167 polygons were dropped because two of their edges are parallel, perpendicular or at $45^\circ$. Both controls failed, as they must.

The runs test the statement. They do not prove it, and they leave two things open. The ratios of section 3 are not tested. And the number of all contacts, wherever $B$ lies, is even by the same argument, so the runs would also pass with $B$ strictly outside instead of inside.

## 6. What this does not do

It does not show that some observer misses a ratio. On the [narrow arrowhead](Narrow_Arrowhead.md) no interior observer misses any ratio at any angle from $90^\circ$ to $180^\circ$, so the corollary cannot settle the conjecture on its own.

[Matschke, section 2.4](https://arxiv.org/pdf/1001.0186) uses the same kind of parity count, with special trapezoids in place of contacts.
