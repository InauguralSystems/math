# The midpoint sets at an almost everywhere unique rectangle

Status: Proof draft

## 1. Statement

Assume a square-free Jordan curve has at most one rectangle at almost every sufficiently small diameter. Use $G,K$ of [L264](roughset.md). Take any of the smaller open bands $I$ in [L261 §5](peakbands.md) where almost every diameter has a unique rectangle with exactly two adjacent vertices in $K$ and the diameters admitting a rectangle of opening in $(0,\tau)$ form a null set for some $\tau>0$.

For almost every $D\in I$ choose disjoint compact clock intervals about the four vertices, with the vertices in their interiors. On each diagonal let $A$ denote the arc around the vertex in $K$, and $Z$ the opposite arc, contained in $G$. For sufficiently small such intervals in a countable clock basis put
$$
      F_D=\{(a,z)\in A\times Z:|a-z|=D\},\qquad
      M_D=\{(a+z)/2:(a,z)\in F_D\}.
$$
Then the following hold for both diagonals.

* The midpoint map on $F_D$ is a homeomorphism onto $M_D$. The two compact midpoint sets meet only at the original midpoint.
* $M_D$ has planar measure zero. Its components are points, simple arcs or Jordan curves. For every $\epsilon>0$ it contains only finitely many pairwise disjoint connected compact sets of diameter at least $\epsilon$ in any one disjoint family.
* The part of $M_D$ coming from $a\in K$ is compact and totally disconnected. In particular every nontrivial subarc in $M_D$ contains an open piece with both ends of the corresponding diagonal in $G$.

Here the intervals may be chosen after $D$ from the fixed countable basis of closed intervals with rational ends in a period-one clock. No derivative of the curve at a selected vertex is assumed.

## 2. The opposite arc

It suffices to use a countable list of arc products with all distances inside $I$, directions in a narrow cone, $A$ containing at least two points of $K$ and $Z$ contained in $G$. These are available by perfection of $K$ and the conclusion of L261. At the end choose two such products so small that the four arcs are disjoint.

Take two different points $a_1,a_2\in A\cap K$. For each, distance along $Z$ is monotone on either side of a maximum by L261 §5. Use slightly enlarged arcs if needed at the endpoints. Partition $Z$ at these two maxima. At any interior point of a piece away from the line $\ell$ through $a_1,a_2$, the two monotonicity inequalities imply a local Lipschitz graph by [L260 §4](densepair.md), item 1. The part on $\ell$ is contained in a line segment. Consequently $Z$ is covered by countably many Lipschitz images of compact intervals, including the partition points. In addition **every** nonempty open subinterval contains an open Lipschitz graph patch. Either it has a smaller interval off the line and away from the partition points, or it is straight.

The set of $(m,D)$ obtained from $A\times Z$ has three-dimensional measure zero. Indeed on a parameterization $u\mapsto z(u)$ of any of the covering images the map
$$
                  (a,u)\longmapsto ((a+z(u))/2,|a-z(u)|)
$$
is Lipschitz, and $A$ has planar measure zero. This uses only countably many three-dimensional null sets. Fubini proves the assertion on the area of $M_D$ for almost every $D$.

Take a countable family of compact Lipschitz graph subarcs with every nonempty open subinterval of $Z$ containing one with nonempty interior. For each rational clock on $A$ and each of these subarcs, almost every $D$ has a finite fiber of distance from that fixed point on the subarc. This is the one-dimensional area formula for the Lipschitz distance function in a graph parameter, whose integral of multiplicity is bounded by its variation. Omit the resulting null set. Also omit every radius of a circular subarc of the whole curve. There are at most countably many by taking rational subintervals and using uniqueness of a circle through a nontrivial circular arc. Then no vertical or horizontal clock fiber of $F_D$ contains an interval of positive length.

## 3. Components of the incidence level

Work in the compact clock rectangle. No infinite sequence of pairwise disjoint subcontinua of $F_D$ can have diameters bounded below by a positive number. Otherwise take a Hausdorff-convergent subsequence. Its limit is a nontrivial continuum, whose projection to $Z$ is a nontrivial interval by the fiber exclusion. Take one of the graph subarcs of §2 strictly inside this projection. Each sufficiently late continuum contains a subcontinuum traversing this entire subarc in projection, staying over the subarc. Indeed a continuum crossing a closed strip has a component of its restriction to the strip touching both faces. Otherwise partition the restriction into two relatively clopen sets containing the respective faces, by compact component separation, and attach the portions outside the strip to separate the original continuum.

Extract a Hausdorff limit of the subcontinua. Its projection onto $Z$ is that full subarc, so its projection onto $A$ is a nontrivial interval too. Choose a rational clock in the interior of the latter interval. Every late subcontinuum meets this same vertical inside the chosen graph subarc. This contradicts the finite fiber from §2. The argument uses the graph patch only after extracting the first limit.

Each connected component $C$ of $F_D$ is locally connected. Indeed restrict $C$ to a closed ball about one of its points, with part of $C$ outside the ball. Every component of this restriction meets the sphere. Otherwise clopen separation in the restriction gives a clopen piece away from the sphere, separating $C$. Thus only finitely many of these components can meet the concentric ball of half the radius. By compact separation from the other finitely many, the central component is a connected neighborhood of the point. Arbitrarily small such neighborhoods give local connectedness. The clopen separations used here follow from equality of components and quasi-components in compact Hausdorff spaces and finite subcovers.

Exclude also the at most countably many levels containing a simple triod, three arcs with only one common endpoint and otherwise pairwise disjoint. Here is the planar triod argument. Different levels are disjoint. For each triod choose three disjoint rational closed disks with the common vertex outside, each containing a different tip in its interior and missing both other arms. Three triods using the same disks would embed $K_{3,3}$ in the plane. Stop each arm at first entry and connect each stop to its disk center by a radius. The resulting edges have disjoint interiors, impossible by planarity. Countably many triples suffice.

A locally connected metric continuum with no simple triod is a point, arc or simple closed curve. To recall the classification, a nontrivial such continuum is arcwise connected by the Hahn–Mazurkiewicz theorem and arc extraction from paths. If it contains a circle, an arc from outside stopped at first entry would give a triod. Otherwise joining arcs are unique, as distinct arcs between the same endpoints contain a circle in their union. It is thus a dendrite, namely a locally connected continuum with no simple closed curve. A nontrivial dendrite has at least two endpoints by the classical endpoint theorem for dendrites (see Nadler, *Continuum Theory*, chapter on dendrites). The arc joining two endpoints exhausts it, since an extra point gives either a triod or an extension at an endpoint.

## 4. Transfer to the midpoint plane

All null exclusions have been made for only countably many products. Choose a remaining diameter with the uniqueness and vertex properties of §1. Two different diagonals in one product with a common midpoint would already give a rectangle, different from the specified one since its four vertices would lie on just two of the four arcs. Thus the midpoint map is injective on each compact incidence set. Likewise a common point of the two images recovers the unique rectangle. Homeomorphism and uniform continuity on compact sets transfer the conclusions of §3.

Finally every connected subset of the incidence level over $A\cap K$ has constant first coordinate since $K$ has empty interior in the Jordan curve by L264. The second coordinate must then be constant too by the circular arc exclusion. This proves total disconnectedness. Its image is closed, so every nontrivial subarc in the midpoint set has a relatively open subarc missing this part.
