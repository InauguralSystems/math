# A116 · Four distances determined by the same curve

Status: Proof draft

Here is a candidate invariant that uses the disk itself in all four slots. Start at an interior point $O$. Vary a square with $O$ on one open side. Put the two endpoints of that side outside the disk and the two opposite endpoints inside. Divide the four distances to the boundary by their sum.

**The signed volume covered in distance coordinates, counted with multiplicity, is an integer times $1/6$.** This integer can be computed separately for the two angle tests. The definition, volume formula and comparison with the boundary contacts require no square-peg theorem. We even allow inscribed squares elsewhere.

## 1. Coordinates and degree

Let $\Gamma$ bound $\Omega$ and let $K=\overline\Omega$. Write $\delta$ for signed Euclidean distance, positive inside. Assume only that $O\in\Omega$ lies on no edge of an inscribed square. Put
$$
 X=O-it z,\quad Y=X+z,\quad H=Y+iz,\quad R=X+iz,\qquad
 z\in\mathbb C,\quad 0<t<1 .
$$
Use oriented coordinates $(\Re z,\Im z,t)$. Define
$$
 u=-\delta(X),\qquad v=\delta(Y),\qquad
 h=\delta(H),\qquad w=-\delta(R),\qquad s=u+v+h+w .
$$
On the closed region where the four entries are nonnegative, $s>0$. This region is compact, since
$$
      2\operatorname{dist}(O,\Gamma)\le |z|=|H-Y|\le\operatorname{diam}\Gamma
$$
and the first and last distances $|O-X|,|O-R|$ are each at least $\operatorname{dist}(O,\Gamma)$. In particular neither endpoint time can occur.

Take any relatively open and closed selection $L$ there. On its strict part the map
$$
     \xi=(u,v,h,w)/s\ \longrightarrow\
     \Delta=\{\xi_j>0,\ \textstyle\sum_j\xi_j=1\}
$$
is proper. Orient $\Delta$ by its first three coordinates. Let $k(L)$ be the degree at any point of this open simplex, with zero for an empty selection. It is constant by connectedness.

A useful consequence is that the desired ratios may **depend continuously on the proposed square**. Let $c:L\to\Delta$ be any continuous prescription on the closed selection. The degree of the first three components of $\xi-c$ at zero is still $k(L)$, by straight interpolation from a constant prescription. Compactness keeps all four requested fractions positive throughout. Thus a nonzero degree forces a solution of $\xi=c$.

For example, take the four desired fractions proportional to the four distances from $O$ to the vertices themselves. No vertex can equal $O$. At some square all four ratios
$$
              \frac{\operatorname{dist}(P,\Gamma)}{|P-O|},
              \qquad P=X,Y,H,R,
$$
are equal. A constant equal prescription instead makes the four **absolute** distances to the boundary equal. Both conclusions here assume $k(L)\ne0$.

## 2. Computing the integer at a vertex

Use the simplex vertex $(0,0,0,1)$. At this vertex $X,Y,H$ are on $\Gamma$ and $R$ is strictly outside. Write $r$ for the selected signed count of [A115 §1](sideflux.md), in the variable order used there. Then
$$
                            k(L)=-r .                              \tag{1}
$$
Indeed near that compact fiber extend the first three signed coordinates across zero, with $w>0$. All roots for sufficiently close positive targets in the selection lie in this neighborhood. Conversely, positive targets force all four signs there. The degree may therefore be evaluated at zero in the extension, with the positive denominator dropped.

Append the observer $W=X+it(Y-X)$ as the last two outputs and let $X,Y$ vary freely. The coordinate change from $(X,Y,t)$ to $(z,t,W)$ has positive determinant one, by first using $(X,Y-X,t)$. In each plane use Jordan collar coordinates in the order positive clock, inward coordinate. Distance can be replaced at its zero by that inward coordinate, by homotopy preserving strict signs. Eliminating $u,v$ from the first two rows uses columns two and four. The permutation has negative sign, cancelled by the minus in $u$. The remaining map is $(\delta(H),W)$ in the two clocks and $t$. Its degree is $-r$ by the clock elimination of A115. This argument takes place on isolating neighborhoods and uses no differentiability of the collar.

The opposite calculation at $(0,1,0,0)$ tests $X,H,R$ on $\Gamma$ with $Y$ inside. Ignoring signs and labels, this is the directed edge test of [L13](../../../../lemmas/topology/L13-filled-square-parity.md) with the starting corner $R$ and the next corner $X$. On the face $u=w=0$, $v,h>0$ we recover the two-distance ratios in its review. We use no conclusion of L13 here.

## 3. Which angle classes extend?

Use the argument defects of [A111](sight.md), now with **both** bases in the closed exterior. The four readings on the closed region are
$$
              e_R(O,Y),\quad e_R(Y,H),\qquad
              e_X(Y,H),\quad e_X(Y,O).                             \tag{2}
$$
The two tests require both entries of the corresponding pair to vanish. All targets are in $K$, distinct from the relevant base. No pair of directions becomes opposite. As with A111, disk-chart paths give local constancy. This supplies the selections for (1).

There is a subtle change in the first entry. A111 uses $e_R(X,Y)$ at its exterior contacts. The two geometric rays from $R$ to $X$ and $O$ coincide but their lifts may differ. To identify the two **degrees** for the original parities, now suppose there is no inscribed square anywhere. We show that the change leaves each signed tuple count unchanged.

On the contact face with $X,Y,H$ on $\Gamma$ and $R$ exterior, fix the original tuple and the integer
$$
           n=(\phi_R(O)-\phi_R(X))/(2\pi),
$$
where $\phi_R$ is a real argument on $K$ about $R$. If $n\ne0$, $R$ lies in the open convex hull of $K$, since a separating or supporting half-plane would give one branch. Join three distinct extreme points of the hull by a simple tripod whose open legs and center lie in $\Omega$, using a disk chart. In the open hull the tripod cuts out three sectors. The closure of each misses one of the extreme points, by crosscut separation. Split the count by the sector of $R$. It cannot cross the tripod in the exterior or reach the hull boundary with this $n$.

Move $O$ within $\Omega$ toward the extreme point $Z$ missed by that sector. On compact initial parts of the path the degree persists by isolation, since no square can occur. If hits survived to the limit, pass to a convergent subsequence. Then $Z=(1-t_*)X_*+t_*R_*$ with $R_*\ne Z$ in the hull. Extremality gives $X_*=Z$ and $t_*=0$. Paths in the closed disk from $O$ to $X$ obtained from straight segments in a disk chart shrink to $Z$, away from $R$. Their changes of argument tend to zero, contradicting $n\ne0$. Each such degree therefore vanishes. At fixed $O$ only finitely many readings occur by compactness, and fixing either tuple and $n$ determines the other. Thus both groupings discard only zero terms.

By A111 and (1) we obtain, under this global assumption,
$$
        k[\text{both pass}]\equiv S,\qquad
        k[\text{exactly one passes}]\equiv D\pmod2 .               \tag{3}
$$
The same one of these classes must realize every positive prescription at every interior observer.

## 4. A volume law with bounded derivatives

Return to the local hypothesis of §1. On the strict selected region write $J_\xi$ for the almost everywhere Jacobian determinant of $(\xi_1,\xi_2,\xi_3)$ in $(\Re z,\Im z,t)$. For every bounded Borel function $F$ on the simplex,
$$
 \boxed{\displaystyle
 \int_{L\ {\rm strict}} F(\xi)\,J_\xi\,d^2z\,dt
       = k(L)\int_\Delta F(a,b,c,1-a-b-c)\,da\,db\,dc .}           \tag{4}
$$
In particular the signed volume for $F=1$ equals $k(L)/6$. No derivative of $F$ or of a cutoff selecting the angle tuple occurs. The same identity holds for restrictions of $F$ to arbitrarily small regions of the simplex.

Indeed signed distance is Lipschitz, including across the trace since an inside-to-outside segment meets it. All maps in (4) are Lipschitz on the bounded region with $s$ bounded below. The nondifferentiability set has null image and the zero-Jacobian set does also by the Lipschitz area formula. Other fibers are finite by properness and isolation from the invertible first-order approximation at each root. The sign of the derivative gives its local degree by the same approximation. The area formula with signs proves (4).

There is a direct bound
$$
                   |J_\xi|\le 2|z|/s^3 .                           \tag{5}
$$
To see it, expand the oriented numerator
$$
 \begin{aligned}
 s^4\,d\xi_1\wedge d\xi_2\wedge d\xi_3
  ={}&w\,du\wedge dv\wedge dh-h\,du\wedge dv\wedge dw\\
     &+v\,du\wedge dh\wedge dw-u\,dv\wedge dh\wedge dw .
 \end{aligned}
$$
Each triple determinant has absolute value at most $2|z|$. We give the linear algebra to retain the constant. Each vertex has form $O+(c-it)z$ with $c=0,1,1+i,i$ respectively. Its signed distance row has the form
$$
        \big(n^t(c-it),\ -n\cdot iz\big)
$$
where complex multiplication in the first block means the real matrix and $|n|\le1$. The distance gradients exist at almost every configuration, by invertibility in $z$ for each $0<t<1$. Hold these four vectors fixed and vary $t$. Every triple determinant is affine in $t$, since the quadratic term uses three columns all obtained from the same two columns of the normal matrix.

At $t=0$ any triple containing $X$ has bound $\sqrt2|z|$ by expanding along that row. For the other triple rotate $z$ to the positive horizontal axis, divide the last column by $|z|$ and name the three normals $(p,q),(r,s'),(m,n)$ of $Y,H,R$. The determinant is
$$
 \begin{vmatrix}
 p&q&-q\\ r+s'&s'-r&-s'\\ n&-m&-n
 \end{vmatrix}
 =p\big(rn-s'(m+n)\big)+q\big(rm+s'(m+n)\big).
$$
For unit normals the squared norm of the coefficient pair is
$$
      r^2+2(s')^2(m+n)^2+2rs'(m+n)(m-n)\le(1+|s'|)^2 .
$$
Indeed put $(m+n,m-n)=\sqrt2(\cos\theta,\sin\theta)$ and bound the resulting double-angle term by its amplitude $2|s'|$. Multilinearity covers shorter normals. The endpoint $t=1$ follows by interchanging $X,R$ and $Y,H$ and reflecting the plane, replacing $t$ by $1-t$. This proves (5).

## 5. A lower bound using the disk's own overlaps

Let $B$ be a disk of radius $b$ whose closure lies in $\Omega$ and misses every edge of every inscribed square. Use
$$
 d=\operatorname{dist}(\overline B,\Gamma),\quad D=\operatorname{diam}\Gamma .
$$
Take any finite disjoint angle classes and let $M$ be the sum of the absolute values of their degrees. These degrees are constant over $B$ by the same compactness and continuation, now allowing $O$ to vary. For $M>0$ let $s_*$ be the minimum of $s$ on the closed sign region for $O\in\overline B$. It is positive.

In the notation of [A113](squareflux.md), let $A_2$ be the mean overlap of two **adjacent** occupied corners, $A_3$ the mean for three, and $A_4$ the overlap for all four. Averages are over the four cyclic choices. Use either open or closed occupancy. Then
$$
 \int_{2d}^{D}\ell\int_0^{2\pi}
       (A_2-2A_3+A_4)(\ell,\theta)\,d\theta\,d\ell
       \ \ge\ \frac{\pi b\,s_*^3}{24}\,M .                        \tag{6}
$$

Indeed integrate (4) with $F=1$ over $B$, taking the sign of each class. The absolute counts give $\pi b^2 M/6$. Change coordinates to $X,Y,t$ as in §2. For fixed $X,Y$ the time with $W$ in $B$ is at most $2b/\ell$, where $\ell=|Y-X|$. By (5) the integral is bounded above by $4b/s_*^3$ times the four-dimensional volume of positions with $Y,H$ strictly inside and $X,R$ strictly outside, $2d\le\ell\le D$. Substitute $Y=X+\ell e^{i\theta}$. The angular integral treats each cyclic choice equally by translation and quarter-turn. Expanding the two missing-corner indicators gives the combination in (6). It counts every strict position for either convention, including when the boundary has positive area.

Under square exclusion, taking the two classes in (3) gives $M\ge1$. The estimate uses a geometric margin $s_*$ which is allowed to depend on the curve and the observer disk. It gives no universal lower bound on that margin. Nor does (4) identify the parities of the two signed volumes with each other. The open comparison of [A81](route.md) remains.

## 6. A geometric test on a face

The same integer imposes a constraint in the original plane. Let
$$
        C_O=\operatorname{conv}(K\cup(2O-K)).
$$
If $k(L)\ne0$, there is a square in the closed selection with
$$
       Y,H\in\Gamma,\qquad X,R\in C_O\setminus\Omega .              \tag{7}
$$
Neither opposite side is required to lie in the disk.

Here is a sharper version. For a unit vector $e$, let $\rho(e)$ be the radial length in direction $e$ of $\operatorname{conv}(K)-\operatorname{conv}(K)$ about zero. Choose continuous ceilings $a(e),b(e)$ bounding the furthest reaches of $K$ from $O$ along $-e,e$ respectively, with $a(e)+b(e)\ge\rho(e)$. Then one can arrange, for $e=iz/|z|$ of the resulting square,
$$
              |X-O|\le a(e),\qquad |R-O|\le b(e)
$$
with $Y,H\in\Gamma$ and $X,R$ in the closed exterior. The radial functions of $C_O$ about $O$ satisfy these conditions, since $(K-K)/2\subset C_O-O$ and the latter set is convex. For another choice, give one endpoint its exact radial bound in $\operatorname{conv}(K)$ and the other the remainder up to $\rho$. The two original radial lengths sum to at most $\rho$. These convex radial functions are continuous because the base point is interior.

To prove the claim fix $\epsilon>0$. In the simplex map replace $u,w$ by
$$
   (|X-O|-a(e))_+ +\epsilon u,\qquad
   (|R-O|-b(e))_+ +\epsilon w .
$$
Their zero sets in the closed region are unchanged. Straight interpolation therefore preserves the degree at all interior targets. By compactness the modified normalized map on $L$ reaches the closed face value $(1/2,0,0,1/2)$. Let $\epsilon$ decrease to zero and take a limit. The two excesses are equal. Both cannot be positive since $|X-R|=|Y-H|\le\rho(e)$ and $O$ lies between $X,R$. This proves the claim.

## 7. All four corners strictly exterior

Drop the angle constraints and let $k$ be the total degree. Keep $u,w>0$ but allow either sign for $v,h$. The degree of
$$
             (z,t)\longmapsto (u,v,h)/(u+w)
$$
is $k$ on $(0,1)\times\mathbb R^2$ off the single arc
$$
        \big(p,-\sqrt{1+p^2},-\sqrt{1+(1-p)^2}\big),\qquad 0<p<1 .
$$
Indeed on the positive part the change of target coordinates from the simplex preserves orientation. In the first three simplex coordinates it divides by $1-\xi_2-\xi_3$ with determinant $(1-\xi_2-\xi_3)^{-4}$. Over compact targets away from the arc, bounded scales cannot lose roots. Vanishing $u+w$ would give four boundary contacts, while one vanishing numerator $u$ or $w$ alone would reach an endpoint of the first target coordinate. The observer rules out endpoint times at bounded scales. If $|z|\to\infty$, each distance to the bounded trace differs from the distance to $O$ by a bounded amount. Hence $u+w=|z|+O(1)$, the first ratio tends along a subsequence to the limit of $t$, and the other two limits are precisely the displayed negative square roots. This proves properness over the complement. That complement is connected, as is seen by subtracting the graph in each two-dimensional fiber.

In particular $(1/2,-1/2,-1/2)$ is available. If $k\ne0$, a square through $O$ on an open side has **all four vertices strictly outside at exactly the same distance from the curve**. The two angle classes need not extend to this target.

For comparison, (7) uses two genuine boundary vertices and keeps the selected angles. Neither consequence puts all four vertices on $\Gamma$. The square peg question remains open.
