# A143 · Equal area for the two completed corners

Status: Proof draft

Give two corners of a square independent clocks. The other two sweep **the same area counted with multiplicity** on every open set of clock pairs. If the two input traces have zero area, the positive and negative contributions agree separately for a side. For a diagonal they exchange signs. The proof works directly with continuous simple arcs. It uses no square-existence theorem, inscribed-square exclusion, or fixed interior observer.

## 1. Two measures of coverage

Let $S(s),Q(q)$ be injective continuous plane arcs or Jordan traversals. They may be unrelated. For a prescribed side put
$$
          P=S+i(Q-S),\qquad R=Q+i(Q-S).
$$
The geometric order is $P,S,Q,R$. Use oriented clock coordinates $(s,q)$. For an open clock set $U$ and either map $F$, let
$$
 M_U(F)=\int_{\mathbb C}\#\{x\in U:F(x)=z\}\,dA(z).
$$
The value can be infinite. The integrand is measurable by compact exhaustion, testing for $n$ preimages separated by at least $1/k$ on a compact set.

For each sign define $n_U^\pm(F,z)$ as the supremum of the number of disjoint open coordinate rectangles with closures in $U$ on each of which $F$ has **strictly positive**, respectively **strictly negative**, degree at $z$. Require $z$ off each frontier image. Use ordinary nonwrapping boxes in clock charts. Let $M_U^\pm(F)$ be their integrals. Each count is lower semicontinuous. A finite family of these hits persists on an open disk of target values and under small uniform perturbations.

**Side law.** For arbitrary input arcs,
$$
                            M_U(P)=M_U(R).                         \tag{1}
$$
For area-zero input traces we also have
$$
       M_U^+(P)=M_U^+(R),\quad M_U^-(P)=M_U^-(R),\qquad
       M_U(F)=M_U^+(F)+M_U^-(F).                                  \tag{2}
$$
For the two completions of a diagonal $S,Q$, (1) and the last equality of (2) still hold and the two sign equalities pair **opposite** signs.

These are identities of nonnegative extended numbers. We never subtract two infinite quantities. The domain must be the same for both maps. No statement for arbitrary subsets of the clock plane is needed.

## 2. An exact grid formula

For $F=u(s)+v(q)$ with injective arcs on a closed coordinate rectangle, let $H$ be its open interior. Partition the two closed clock intervals and form
$$
          D_{ab}=\det(\Delta u_a,\Delta v_b).
$$
Then
$$
  M_H(F)=\sup\sum_{a,b}|D_{ab}|,\qquad
  M_H^\pm(F)=\sup\sum_{a,b}(\pm D_{ab})_+                         \tag{3}
$$
with the sign formulas assuming null traces. The suprema run over the finite grids.

### Each grid gives lower bounds

In one cell take its two displacements $a,b$. If independent, reduce the map modulo the lattice they generate. Opposite sides agree on the quotient. Straightening the two input paths to their chords by linear interpolation gives a homotopy to an affine torus isomorphism of degree $\operatorname{sign}\det(a,b)$. Thus the closed image covers the quotient. Summing translates over one fundamental parallelogram gives plane area at least $|\det(a,b)|$. For the open cell apply this to closed rectangles just inside it and pass to the displacement limit. Disjoint open cells contribute additively to actual multiplicity.

For null traces the cell frontier has null image, also after projection. Almost every target class avoids that image. At such a class the torus degree equals the sum of planar degrees on the open cell at the finitely many relevant lifts, by excision and the local degree of the covering projection. At least one lift has the indicated sign. Thus the planar set with that degree sign has area at least $|\det(a,b)|$. Inset the cells slightly so their closures are in $H$ and sum the sign bounds, then take limits. Dependent displacements require no argument.

### The cardinality upper bound

If the absolute grid supremum is finite and neither arc is contained in a line, fix two nonparallel chord displacements in the second arc. Each can be made a single partition increment. This bounds the variation of the first arc projected onto two independent normals, hence its length. The other arc also has finite length. Change each to arclength time, preserving multiplicity and the grid supremum. By the Lipschitz area formula the integral is now
$$
                  \int |\det(u'(s),v'(q))|\,ds\,dq.
$$
It is the limit of the absolute grid sums on refining uniform meshes. The cell averages of each derivative converge in $L^1$, and products use independent variables.

If one arc is straight, rotate it to a horizontal interval of length $l$. Let $g$ be the height of the other arc. At height $y$ each preimage of $y$ under $g$ contributes one horizontal interval of length $l$ with multiplicity. An infinite fiber gives infinite horizontal integral by using finite subsets. Fubini and the one-dimensional Banach indicatrix theorem give $l\operatorname{Var}(g)$, exactly the absolute grid supremum. Endpoints do not affect the integral. An infinite grid supremum was already sufficient by the lower bound.

### The two signs

With finite actual multiplicity at $z$, each box of positive degree contains an isolated preimage of positive local degree, by additivity. The analogous fact holds for negative boxes. Thus $n_H^++n_H^-$ is at most the actual count, also trivially if the latter is infinite. At finite total mass, the two grid lower bounds exhaust it. Indeed the signed sum is the same determinant of total displacements on every grid, so both sign suprema are approached on grids maximizing the absolute sum. If the absolute supremum is infinite, the fixed signed sum instead makes **both** sign suprema infinite. This proves (3).

## 3. Passing to an open set and comparing corners

First take null traces. If a box compactly contained in $U$ has infinite mass, (3) makes both signs infinite there. Otherwise a countable cover by such open boxes shows that for almost every target the fiber in $U$ is locally finite. At these targets each sign count equals the number of isolated preimages with the corresponding local degree sign. Indeed finite sets of them can be isolated in disjoint boxes, and each qualifying box contains one such preimage by compactness.

Cut each circular clock at one point and tile $U$ up to grid seams by maximal open dyadic squares with closures in the cut domain inside $U$. All omitted seams have null images since a coordinate line maps into a translated input trace. Thus all three integrals are sums over the squares in the locally finite case. For general traces the cardinality assertion still follows. If a compactly contained product box has an input subarc of positive area, fixing arbitrarily many distinct times in the other open interval gives arbitrarily many translated copies counted with multiplicity. Otherwise the clock projections of $U$ have null images by a countable cover.

For a prescribed side set $u=-iS$, $v=(1+i)Q$. Then
$$
                     R=u+v,\qquad P=(1+i)(u+v/2).
$$
Each signed grid determinant agrees. For a diagonal use $u=(1+i)S/2$, $v=(1-i)Q/2$. The two completions are $u+v$ and $-i(u-v)$, giving opposite determinants. Formula (3) and the open-set argument prove (1)–(2), including the infinite cases.

In particular, infinite mass on a bounded selection of null traces forces arbitrarily many stable hits on open target disks for **each** map. One sign has infinite integral. Its count has open superlevel sets, which cannot all vanish above a finite bound. If a single compactly contained box has infinite mass this applies to both signs. The target disks for different maps, signs or bounds need not agree.

## 4. Application to both parities

Return to one positively traversed Jordan curve $\Gamma$ with open interior $\Omega$ and closed disk $K$. Take a supported pivot $V$, open pocket $E$, pair $b$ and nonzero reading $N$ as in [L162 §1](raypair.md). Write $S,Q$ for independently clocked points on $\Gamma$. Define
$$
 W=\{P(s,q):R(s,q)\in\partial E\},\qquad
 D=\text{component of }K\setminus W\text{ containing }V.
$$
The set $W$ is compact and misses $V$ by L162's turn bound on the hull chord and local square exclusion on the gap. The component is relatively open and path connected by a closed disk chart, and meets $\Omega$.

For any open $B\subset D\cap\Omega$ use the open clock set
$$
 U_B=\{P\in B,\ R\in E,\ (e_R^K(P,S),e_R^K(S,Q))=b\}.
$$
The defects use lifted increments through $K$ minus principal increments in whole turns. The two principal angles are $\pi/4$. Then
$$
                    M_{U_B}(R)=M_{U_B}(P)\ge |N|\,|B| .           \tag{4}
$$
For null traces the **single sign** $-\operatorname{sign}N$ already carries this lower bound on both sides. In particular an almost everywhere upper bound $k$ on the number of stable hits of that sign in the pocket gives
$$
                            |N|\,|B|\le k\,|E|.
$$
Under global square exclusion the trace is null by continuity of translation in area applied to four copies. A positive-area trace would contain all four vertices of some small axis-aligned square. By L162 §2 odd $S_{104}$ gives a nonzero reading with $b=0$ and odd $D_{104}$ gives one with $b\ne0$, allowing reflection. Neither parity is used to prove the area law.

### The degree sign and the factor $|N|$

At $P=V$ the degree on the selected clock pairs of $P$ is $-N$. In physical $(S,Q)$ variables use the four outputs
$$
                    (\delta(S),\delta(Q),P-V)
$$
with signed distance positive inside. Changing variables to $(P,R)$ preserves orientation by complex linearity. Eliminating the last two outputs leaves precisely the L162 degree at $R\in E$ with the given label. Instead use positive clock then inward collar coordinate for each point. Homotope the two distances to these inward coordinates by sign. Eliminating columns two and four introduces a minus sign, leaving the claimed clock degree. The eliminations use isolating neighborhoods of the compact roots. Along a compact path of pivot values in $D$ no selected pole reaches the pocket boundary, and collapse there would also put the pivot in $W$. Continuity of the angle labels along disk-chart paths thus preserves this degree over $D$.

If the common mass on $U_B$ is infinite from a compactly contained box, both signs are infinite for null traces. For the general degree lower bound, at any $z\in B$ with finite selected fiber every local degree belongs to $\{-1,0,1\}$. Indeed locally this is an isolated intersection of the simple arcs $u(s)$ and $z-v(q)$. Straighten the second by an orientation-preserving plane homeomorphism using the planar arc theorem. This preserves the winding of their difference on a small parameter box boundary. The space of ordered distinct plane pairs retracts onto a circle via the difference direction, and moving one point positively around the fixed other generates its fundamental group, preserved by the homeomorphism. After straightening, use the coordinate along the line as second clock and eliminate it by the product rule. The remaining scalar local degree is at most one in absolute value. Hence each finite fiber has at least $|N|$ hits of the required sign. Infinite fibers already suffice for actual cardinality.

For the single-sign assertion with null traces when all compact boxes have finite mass, almost every fiber is locally finite by §3 and compact for $z\in B$ by the choice of $D$. It is therefore finite. This proves (4) in all cases.

## 5. Exact polygon calculation

Take the [six-vertex example](../PAIRAREA.md) of L157. Use the open interior for $P$, the pocket of the gap from clock 4 through 0 to 1 for $R$, and split by the pair $b$. This selection for (1)–(2) uses the whole interior, without requiring a constant degree throughout it. The table gives ordinary area of each image and the common positive and negative areas counted with multiplicity, rounded to two decimals.
$$
 \begin{array}{c|rr|rr}
 b& P\text{ image}&R\text{ image}&M^+&M^-\\\hline
 (-1,0)&3793.56&3793.56&0&3793.56\\
 (0,-1)&17871.23&7958.25&12454.60&12525.56\\
 (0,0)&34084.08&18003.32&15444.54&29316.83
 \end{array}
$$
For the middle row the peak multiplicities are two and four. The integral of absolute net degree is about $10762.31$ for $P$ but only $70.96$ for $R$. Positive and negative sheets cancel differently over the two images.

Thus the area identity by itself gives no equality of image areas, integrated absolute degrees, or the two parities. The open issue for this approach is control of multiplicity, including the possibility of infinite mass.
