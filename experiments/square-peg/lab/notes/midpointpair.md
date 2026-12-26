# Two rectangles on the curve at almost every small diameter

Status: Proof draft

## 1. Claim

Suppose a Jordan curve $\Gamma$ has no positive square. Let $B$ be a compact subset of its trace. Under either hypothesis of [L227](tipdiameter.md),

* $B$ is countable and $\Gamma\setminus B$ is regular $C^1$, or
* $B$ has upper box dimension below $1/2$ and $\Gamma\setminus B$ is regular $C^2$,

**almost every sufficiently small diameter occurs for at least two geometrically distinct inscribed rectangles on $\Gamma$**. Diameter here is the full diagonal length $D$. Geometric distinction means different four-point sets. We have no lower bound on their separation or on the angle uniform as $D\to0$.

In particular, under these hypotheses it suffices for a square that in each $(0,\delta)$ a positive-measure set of diameters admit at most one rectangle. These are measurable conditions by compact exhaustion imposing lower bounds on side lengths and on the Hausdorff distance between the two four-point sets.

We argue at a **fixed** diameter. A key freedom is to change the approximation near a putative unique rectangle. With two exceptional vertices we do this in the plane of diagonal midpoints.

## 2. Two separated residues and the excluded diameters

Normalize the enclosed area to $\pi$. The trace is null and has a graph patch. Put $\Theta=\pi/2$. By [L253](graphhalf.md), $0<a<\pi/2$. Choose disjoint closed intervals inside $(0,\pi)$ about $a,\pi-a$, respectively, each containing its center in its interior.

For every sufficiently small fixed $D>0$, on **any** sequence of simple positive polygons converging as traversals to $\Gamma$, all late polygons have a nonsquare rectangle of diameter $D$ in each interval, using the residue
$$
 \frac{\pi}{A_n}\big(f_n(X)+f_n(Z)-f_n(W)-f_n(Y)\big)\pmod\pi.       \tag{1}
$$
Here $A_n$ is the polygon area, $df_n=(x\,dy-y\,dx)/2$ along it, and the diagonals $X-Z,W-Y$ are in clockwise acute order as in [L252](tworectangles.md). Indeed $A_n\to\pi$, and the squared half-diagonal after normalization is $r_n=\pi D^2/(4A_n)$. This eventually exceeds the largest square value by compactness. In L252 each level differs from its initial value by at most $\Theta r_n$ and the angle correction costs at most another $\Theta r_n$. This proves the assertion. For uniformity, if arbitrarily small $D_j\downarrow0$ failed, take one violating polygon per diameter within $1/j$ of the limit from its failing sequence, with largest square diameter below $D_j$. Apply L252 to this single diagonal sequence. Both residues tend to the interiors of the specified intervals, a contradiction. We keep $D$ in the original coordinates during all the constructions below.

Use polygons converging in regular charts as in L227 §2, by fine inscribed polygons on the smooth approximations. Thus as the ends of any short chord approach a regular point its line tends to the tangent, and short boundary increments there tend to zero. These properties require control only on compact regular subarcs.

Exclude the null sets in L227 §3 for ordinary diameter. Then

1. no two points of $B$ are distance $D$ apart,
2. whenever $P\in B$ and $Z$ is regular at distance $D$ from $P$, the derivative of distance from $P$ in a regular clock at $Z$ is nonzero.

For these diameters neither selected rectangle can collapse. If the angle tends to zero, at least one of the two limiting endpoints belongs to $B$ by (1). The other is regular by 1. The short sides are perpendicular in the limit to the long chord, contrary to 2 and convergence of their lines at the regular endpoint. The angle cannot tend to $\Theta$ either, by square exclusion.

We also exclude diameters admitting a rectangle with one exceptional vertex $P$, opposite regular vertex $Z$, and two other regular vertices $W,Y$ **both** tangent to their common circumcircle. Only these last two tangencies are required. This set is null after the preceding exclusions.

To see this, solve $|Z-P|=D$ locally for $Z=Z(P,D)$ on the regular patch using 2, allowing $P$ to vary in an open plane neighborhood. Write
$$
            W,Y=\tfrac12(P+Z(P,D)\pm D e(\theta)),
              \qquad e(\theta)=(\cos\theta,\sin\theta).
$$
Take regular defining functions of the patches through $W,Y$ and evaluate each at its displayed point. At the two tangencies both $\theta$ derivatives vanish. The $D$ derivatives are nonzero scalar multiples of $e\cdot Z_D+1$ and $e\cdot Z_D-1$, respectively. At least one is nonzero. Its equation gives $D=b(P,\theta)$ locally, with $b_\theta=0$ at the configuration. A countable collection of these charts suffices.

For countable $B$ use one-dimensional Sard for each $P$. Under the second hypothesis $b$ is $C^2$. On compact subcharts take $d$ strictly between the upper box dimension and $1/2$. Cover $B$ by $O(\rho^{-2d})$ balls of radius $\rho^2$ and mesh $\theta$ at step $\rho$. On a box containing a critical pair the oscillation is $O(\rho^2)$ by the Lipschitz bound in $P$ and Taylor's formula in $\theta$ at that pair. The resulting total length is $O(\rho^{1-2d})$. Exhaust the charts to obtain the asserted null set.

## 3. Local coordinates for the two diagonals

Fix a remaining small $D$. There is at least one genuine rectangle on $\Gamma$ by §2 and compactness. Suppose it is unique. On any sequence of the polygons just described both selections must converge to that same four-point set. All four vertices cannot be regular. Indeed match corresponding vertices in the two selections. For a nonsquare rectangle the clockwise acute convention determines the input diagonal uniquely and is stable under small changes. The four short increments between corresponding vertices would all tend to zero modulo the period, contradicting the disjoint intervals for (1).

Use local names $p,z$ for the ends of one diagonal and $q,y$ for the other, independently of which is the input. By §2 at most one end of each diagonal belongs to $B$. Choose $p$ exceptional and $z$ regular. If the other diagonal has an exceptional end take it as $q$. Otherwise choose $y$ to have nonzero distance derivative from $q$, possible by the last exclusion in §2. Thus on **both** diagonals the second end is regular and transverse to the circle of radius $D$ about the first.

For $x$ in a plane neighborhood of $p$, solve for the unique $z(x)$ close to $z$ on its regular arc with $|x-z(x)|=D$. The midpoint map
$$
                       M(x)=(x+z(x))/2
$$
is a local $C^1$ diffeomorphism. Indeed with $t$ a nonzero tangent at $z$ and $n=z-p$, the derivative of $z(x)$ at $p$ is
$$
                h\longmapsto t\,\frac{n\cdot h}{n\cdot t}.
$$
This is a projection of rank one, so $\det DM(p)=1/2$. Construct the analogous map $N$ near $q$ using the arc at $y$.

On sufficiently small disjoint closed clock intervals about the four vertices, diameter-$D$ rectangles correspond locally to intersections of two simple arcs
$$
            M(\Gamma\text{ near }p),\qquad N(\Gamma\text{ near }q).
$$
The second ends are recovered uniquely in their regular patches. Take the first-end intervals small enough that all recovered ends lie inside the second-end intervals. Conversely, equal midpoints and lengths give a rectangle, and the four intervals ensure distinctness. Thus the two arcs meet only at the original midpoint $m$. The description still holds if the first-end arcs are changed within these charts while the second-end arcs are fixed.

## 4. Replacing short arcs in the midpoint plane

Take a closed disk centered at $m$ of radius $\rho$ tending to zero. For each **exceptional** first end, work on its image arc in the midpoint plane. From each of the two outer ends of this arc stop at the first hit of the disk. Replace the subarc between these hits by the straight segment joining them. The retained pieces miss the closed disk except at their stopping points. The new open segment lies in the open disk, so the resulting arc is simple. Pull it back by the corresponding inverse map. The two physical changes, if both are made, are in disjoint charts.

The removed clock intervals shrink to the specified clocks, by injectivity and compactness. Hence we have Jordan curves $\Gamma_\rho\to\Gamma$ as traversals, keeping the original clocks outside those intervals. To see simplicity globally, the inserted pieces lie arbitrarily close to the respective vertices, away from the compact complement of the corresponding chart arcs. Each inserted bridge is regular $C^1$ in its interior and of length $O(\rho)$ by the bounded derivatives of the inverse maps. We require no regularity at the joins.

Every diameter-$D$ rectangle on $\Gamma_\rho$ in the four closed clock intervals now uses the **interior** of every inserted bridge. Indeed outside the disk both arcs were retained wherever still present and there were no original intersections there. On the boundary an intersection would have been an original one as well. Inside the disk each modified arc consists solely of its new open segment. This reasoning also covers coincident segments and a retained regular arc that enters the disk several times. We only need to confine all possible crossings to the short pieces.

## 5. Passing to polygons in the right order

At **fixed** $\rho$ the rectangle equations on the four closed clock intervals form a compact set of solutions. Choose a compact subinterval in the interior of each bridge whose relative interior contains the entire projection of this set there. If there are no solutions, choose any smaller nontrivial interior piece. For all sufficiently close polygonal approximations to $\Gamma_\rho$ as traversals, every solution in the four intervals still uses those subintervals. Otherwise passing to a limit at fixed $\rho$ contradicts the choice of their interiors. Empty solution sets stay empty in these intervals.

For $\rho_j\downarrow0$ choose one such polygon per $j$, with traversal error tending to zero. In addition require the length on each chosen bridge subinterval to be bounded by the length of that bridge plus $1/j$, and retain regular chart convergence on an increasing exhaustion of the original regular part. These choices are possible by L227 §2 applied at fixed $j$ to the finitely many compact regular pieces, then by fine polygonal interpolation. For clarity, first choose the $j$th compact regular pieces, then take $\rho_j$ sufficiently small to miss them in the replacements. The bridge subintervals lie inside regular pieces of the new trace. The construction needs no control elsewhere. Length control on compact regular pieces follows from convergence of graphs and slopes, taking the interpolation fine enough also at the end clocks.

The resulting polygons converge as traversals to $\Gamma$, so §2 gives the two selections. They must both eventually lie in the four specified intervals by noncollapse and the assumed uniqueness. Match corresponding vertices. At a regular limit their short increments tend to zero as before. At an exceptional limit both vertices lie on the same approximated bridge subinterval, of length tending to zero. The form $(x\,dy-y\,dx)/2$ has bounded norm on the common compact region, so these increments too tend to zero modulo the enclosed area. Thus the two residues (1) approach each other on the circle of period $\pi$, a contradiction.

The replacement was made under the assumption of a unique limiting rectangle. This proves multiplicity on the curve. It does not identify distinct limits of two particular selections on an arbitrary preassigned sequence of polygons.
