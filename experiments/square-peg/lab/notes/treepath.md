# A57 · The crossing words form a path in a tree

Status: Proof draft

Consider a marked right triangle $A=0,B=-i,D=1$ as in [A56](fiber.md), on a positive Jordan traversal. Write $C=1-i$. Assume that the open suffix $\sigma$ from $B$ to $D$ misses $C$. Its winding about $C$ after chord closure can be much larger than one. The separate contributions to that winding obey an order restriction.

## 1. Statement

Use the three cuts of A56. Denote positive meridians at $A,B,D$ by lowercase $a,b,d$ and multiply words in path order. Set
$$
 G=\langle a,b,d\rangle,\qquad H=\langle a,bd\rangle,\qquad
 I=H,\qquad J=dH=b^{-1}H.
$$
Here $G$ is free and we use left cosets. For each $g\in G$ draw an edge
$$
 E_g:\quad g^{-1}J\longrightarrow g^{-1}I.                       \tag{1}
$$

**Claim.** The graph on $G/H$ is a tree. Keep just the edges with nonzero outward intersection number $k_g$ in A56. Reverse each kept edge of negative sign. The result is precisely one finite simple directed path starting at $J$, possibly of length zero. In particular the presence of $E_1$ forces it to be the first edge, traversed positively.

This applies without any global square hypothesis. The direction used in the drawing is from the far end of the probe toward $C$, while the sign $k_g$ is computed with the outward probe as in A56.

## 2. The complementary regions

Work in the universal cover of $F=\mathbb C\setminus\{A,B,D\}$ with the basepoint above $C$. Use the model of homotopy classes of paths from $C$, so that a deck transformation acts by prepending a loop. The inverse image of $\sigma$ consists of disjoint proper lines. This collection is locally finite. The suffix is closed in $F$ and, near any of its points, is a single topological arc straightened by a chart for the whole Jordan curve. Lift that chart. At points off the lines use charts missing them.

Form a graph with a vertex for each complementary region and an edge across each line. Each side of one line faces a single region, since this holds locally and the line is connected. Its two sides face distinct regions by separation in the plane. The graph is connected by joining points with paths and using finitely many small charts, each containing at most one straightened line. Removing the edge of any one line disconnects the graph since all other lines lie entirely on one side or the other. Thus the graph is a tree. Deck transformations act transitively on regions since $F\setminus\sigma$ is connected. Indeed the plane minus the closed simple arc from $B$ to $D$ is connected, and removing the single further point $A$ preserves path connectedness of this open set.

Choose two points on the base lift $L_1$ of the whole diagonal, one close to $A$ and one far out, and name their regions the inner and outer regions respectively. They are adjacent across the normalized lift $\widetilde\sigma$ from A56. It is the unique line separating the two points, by the signed counts on the whole diagonal. To see the convention, crossing $L_g$ by $\widetilde\sigma$ corresponds by deck translation to crossing $L_1$ by $g^{-1}\widetilde\sigma$. The counts on the latter lines are one at $g=1$ and zero otherwise.

## 3. Computing the stabilizer

The stabilizer of the inner region is $H$, and applying $d$ to the inner region gives the outer one. We give details to fix the word order.

Deform the suffix by the fixed-triangle deformation of [A55 §3](marked.md) to the semicircle through $C$ and then to the straight chord $[B,D]$, keeping $B,D$ as deleted ends. The last motion can be made by reducing the height above the chord in the half-disk away from $A$. The two chosen points can be taken close and far enough to avoid the moving suffix throughout, by compactness. Their deck translates avoid it as well.

For any two of these lifted points, being in the same region is unchanged by the deformation. Indeed sameness means no lifted line separates them. Test each line by intersection modulo two with a fixed compact path between the points. This parity stays constant, since the path projects away from the punctures and its ends miss the entire moving set. Homotopy lifting labels each line continuously. This argument needs no differentiability of the original curve or of the deformation.

For the straight chord, the stabilizer is the image of loops in the plane minus $A$ and the segment $[B,D]$, based at the inner point and transported to $C$ along the diagonal. Indeed a lift connects the inner point to its translate within the same complementary region exactly for such a loop. Two generating loops go around $A$ and around the segment, respectively. For example take small disjoint disk and capsule neighborhoods and join them to the inner point along the diagonal. The two boundaries with these approaches generate by retracting the twice-holed plane onto this pair of loops with their connecting segment. The small loop about $A$ reads $a$. The positive capsule loop starts on the side toward $A$, passes first around $B$ across its leftward cut, then around $D$ across its upward cut. Both crossings are positive, giving $bd$. The diagonal approaches add no letters.

Finally, go from the inner point to the far one above $D$, crossing the upward cut from left to right and no other cut. For example go vertically up to ordinate 1, to the right beyond the far point, down to its ordinate and back horizontally. This misses the chord and has word $d^{-1}$ after transport along the diagonal at both ends. The inner region is therefore the $d^{-1}$ translate of the outer one. This proves both assertions.

It follows that regions correspond to cosets $wH$ by translating the inner region by $w$. The normalized line has trivial stabilizer since it covers the open suffix one-to-one. Thus the edge across $g^{-1}\widetilde\sigma$ has precisely the distinct index $g$ in (1).

## 4. Signs and the endpoint

Let $V$ be the region of the basepoint over $C$. A lifted line separates the far point from this basepoint exactly when its signed partial count is nonzero. These lines are exactly the edges between $J$ and $V$ in the tree. By translation of the whole-diagonal computation, the outward probe has positive count for this line exactly when its starting point over $C$ is on the $g^{-1}I$ side and its far end is on the $g^{-1}J$ side. The tree path runs back from the far end to the corner, so it then uses the positive edge of (1). Interchanging the sides reverses the sign. This proves the claim.

In particular the signed vector is recovered from its endpoint alone. Write $\nu(w)$ for the exponent of $d$ minus the exponent of $b$ in $w$. This is a homomorphism vanishing on $H$, so $\nu$ is well defined on cosets as a function. Each positive edge decreases it by one. Consequently
$$
 \operatorname{wind}_C(\sigma+[D,B])=1-\nu(V),\qquad
 k_1=1\ \Longleftrightarrow\ V\text{ lies on the }I\text{ side of }E_1.
$$

Here is another way to read the signs for $V=wH$. Freely reduce $d^{-1}w$ in the basis $a,c=bd,d$. Starting at $dH$, append the letters on the right of the current representative. Letters in $a,c$ and their inverses leave the current coset unchanged. Each $d$ traverses an edge negatively, each $d^{-1}$ positively, by (1). This walk has no immediate reversal, since opposite steps would have to be separated by an identity block in $a,c$, contradicting free reduction. It is therefore the unique simple path. A final change of representative in $H$ leaves the sequence of steps unchanged.

## 5. When only one letter remains

Suppose the nonzero indices are powers of $d$. The possible edges are along the line of vertices $d^jH$ for integer $j$, with $E_{d^n}$ directed from $d^{1-n}H$ to $d^{-n}H$. These vertices are distinct by $\nu$. A simple path from $dH$ in this line cannot reverse direction. Writing $m$ for the ordinary signed suffix winding, the exact list in path order is therefore
$$
\begin{array}{ll}
 1,d,\ldots,d^{m-1} & (m>0,\text{ all positive}),\\
 d^{-1},d^{-2},\ldots,d^m & (m<0,\text{ all negative}).
\end{array}
$$
For $m=0$ the path is empty. When only powers of $b$ occur the same statement holds with $d$ replaced by $b^{-1}$, since $J=b^{-1}H$. In either case $k_1=1$ exactly when $m>0$, including positive even $m$.

The remaining generator $a$ is different. For indices in $H$ all the possible edges point toward $I$. Hence if there are only powers of $a$, a nonempty path starts with the positive identity edge and has at most one further edge, of negative sign. In this case $m=0$ allows both an empty path and a two-edge path at the level of the tree test.

These restrictions can be combined with the support test of A56 §5. For example suppose a traversal has no positive cyclic square. If the $k_1=1$ spanning family has some contact with $A$ on a support line and some contact with $D$ on a support line, its ordinary signed winding must be positive everywhere. If just one of these vertices ever attains a support line, only the corresponding letter is automatically excluded by this argument.

## 6. A restriction near collapse

Suppose a connected family has a fixed nonzero count $k_g$ with $g\ne1$. Use nested nonempty connected subsets $T_j$ of this family with $0<h<1/j$. Then the triangle vertices on these subsets must converge uniformly to **one boundary point** as $j\to\infty$.

First we prove a pointwise angular restriction. Choose a letter of $g$ and let $X$ be its puncture. The comparison loop of A56 §2 between a reference hit on the whole diagonal and a hit of class $g$ on its outward part must meet the cut from $X$. We can rotate this cut through any interval of directions avoiding the rays from $X$ to the other two punctures and to $C$. Indeed an increasing angular homeomorphism about $X$ supported in that interval carries one cut to the other and is isotopic to the identity relative to all four points. Thus the subgroup of based loops representable off the cut remains exactly the words omitting $X$. Whenever the new cut also misses the positive diagonal, **the open suffix itself must meet it**.

* At $A$ all directions with argument in $(0,3\pi/2)$ work, starting at the northwest cut. Also, the closed suffix joins the directions $-i,1$ with argument change $+\pi/2$ about $A$, by the zero complementary winding of A55. Thus it meets every direction about $A$. Any real argument lift on the suffix has oscillation at least $2\pi$ and total variation at least $7\pi/2$, since it must visit both its extreme values and its net change is $\pi/2$.
* At $B$, start at the leftward cut. The directions to $A,D,C$ have arguments $\pi/2,\pi/4,0$. The positive diagonal seen from $B$ has direction $(\rho,1-\rho)$, with argument strictly between $-\pi/4$ and $\pi/2$. All directions in $(\pi/2,7\pi/4]$ therefore work. The closure of the set of directions includes $\pi/4$ from $D$, and also a direction strictly between $7\pi/4$ and $2\pi$ from an outward diagonal hit. The omitted gaps can therefore have length at most $\pi/4$ between $\pi/4$ and $\pi/2$, and strictly less than $\pi/2$ in the other complementary interval. Thus the suffix directions cannot fit in any closed angular interval of length $3\pi/2$. The analogous statement holds at $D$ by reflecting the cut geometry across $AC$.

Now use physical coordinates for distances. There cannot be arbitrarily small gaps in the family at which $X$ is a fixed point with an exterior tangent disk of radius $r>0$. Write $n$ for the unit direction from $X$ to the disk center. Every other suffix point $Y$ satisfies
$$
 n\cdot\frac{Y-X}{|Y-X|}\le |Y-X|/(2r).
$$
If all suffix points were within $\sqrt 2\,r$ of $X$, the directions would fit in a closed interval of length $3\pi/2$, impossible. At $X=A$ a suffix point even lies at distance at least $2r$, by using direction $n$. Either bound precludes arbitrarily small gaps by uniform continuity of the traversal.


Finally the closures of the projections of the $T_j$ to this vertex are nested compact connected sets on the Jordan curve. If their intersection is nondegenerate it contains a subarc. Points with exterior tangent disks are dense there, as seen by taking nearest points of the closed Jordan region to exterior points approaching the boundary. Choose three such distinct points interior to the subarc. Each connected projection must hit one of them. Otherwise its closure would be contained in the closure of a single component after deleting the three points, missing one of the three. One point therefore occurs at arbitrarily small gaps, which we just excluded. The nested closures shrink to a singleton. All three vertices converge together by uniform continuity.

Such nested sets can be taken for the fixed-vector families constructed as in [A54 §4](suffix.md), allowing passage to a limit within that class. Indeed take compact continua in the class spanning $[1/n,1/2]$ and confined to those bands. Take a Hausdorff limit in the compactified coordinates $(s,h,u)$ allowing zero gap. The limit is a continuum spanning $[0,1/2]$ whose positive-gap points stay in the same class by compactness inside positive bands.

In this continuum take the component of the positive-gap set containing a chosen maximum-gap point. Its closure must meet gap zero. Otherwise the component would be compact, since it is relatively closed in the positive part. Enclose it in a relatively open neighborhood with closure in the positive part. In that closure the component remains a component, so a clopen neighborhood separates it from the relative boundary by compactness and equality of components and quasicomponents. This would disconnect the original continuum. The positive part of the component's closure is the component itself.

Within that closure, take a compact subcontinuum spanning $[0,1/3]$ and confined there, by the level separation argument of A54 §4. Repeat the component construction and continue with upper endpoints $1/4,1/5,\ldots$. Taking the positive components with upper endpoint $1/(j+1)$ gives the nested $T_j$.

The [checker](../TREEPATH.md) reconstructs the directed path and reads its signs independently from the endpoint. An empty path and a path of length one are both compatible with the general constraints. The argument does not rule out the two spanning families of A56.
