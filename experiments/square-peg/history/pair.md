## The two-square experiment

### What the observer is trying to retain

A useful binary rule would separate solutions into groups and allow an odd group to be followed without losing all of its size. There are two distinct requirements.

1. The label must remain meaningful as a square moves.
2. A selected group of odd local count must stay away from collapse or have a proof that losses through collapse contribute even parity.

A sign can do the first job and fail the second. All square counts below use geometric squares once per cyclic orbit. An **ordered square** is encountered in the counterclockwise geometric order A, B, C, D during counterclockwise traversal of the curve. The square's edges may leave the domain. A local count refers to isolated solutions in a specified region. The stated complete enumeration is for ordered squares.

### The disk test

Write the center of a square as M, its circumradius as r, and fix an observer O. For opposite corners A and C the sign from the spiral experiment has the coordinate-free expression

\[
S_O=(A-O)\cdot(C-O)=|M-O|^2-r^2.
\]

Both diagonals give the same answer. For \(A\ne O\) its sign is also that of \(\operatorname{Re}((C-O)/(A-O))\) in complex notation. A negative reading puts O inside the circumdisk.

**A real size guarantee.** If O is off the curve at distance d and \(S_O\le 0\), every selected square has side at least \(\sqrt2 d\). Indeed a radius pointing to a vertex makes angle at most 45 degrees with the direction toward O. That vertex is within distance r of O because
\(r^2+|O-M|^2-\sqrt2 r|O-M|\le r^2\). The centered case is immediate. This bound stays positive when the curve converges in Hausdorff distance to a compact set missing O.

**Failure of selection.** Even a unique transverse square can cross the sign boundary. Translate the ellipse \(x^2/9+y^2=1\) so its center moves from \((0,0)\) to \((2,0)\), keeping the observer at zero inside throughout. Its unique square is centered, with offsets \((\pm3/\sqrt{10},\pm3/\sqrt{10})\). Its circumradius is \(3/\sqrt5<2\), so the sign changes. To see uniqueness, apply the inverse linear stretch to get a parallelogram inscribed in a circle. It is centered. The two perpendicular radius directions on the ellipse have equal length only on the angle bisectors. The angular equation has simple roots. The opposite-pair equations determine the center with independent derivatives, and the radial equation has nonzero radial derivative. Consequently the sign change requires no singularity.

### A controlled crossing with two nearby squares

The example displayed above bends a small part of the diameter of the lower half-disk of radius 64. Traverse the diameter from right to left, followed by the circular cap. The entire modification lies in the disk of radius 6. The exact polygonal arc has 49 edges. Its initial vertices, measured in millionths, are in the k0q-1 entry of arcs.json. Edge indices start at zero.

For \(-2\cdot10^{-6}\le x\le2\cdot10^{-6}\), the marked square is

\[
 A=5,\quad B=(6+x+i(6-x))/2,\quad C=x+i,\quad
 D=(4+x+i(x-4))/2.
\]

Move both endpoints of edges 8, 19 and 35 by the changes in B, C and D from \(x=0\), respectively. Edge 3 stays fixed. The segments connecting moving vertices follow automatically. The observer at the origin reads \(S_0=5x\). The two ordered squares on the modified diameter occupy the following edges throughout the interval.

| Square | Edges A, B, C, D | Extra turns | Local sign | Disk reading |
|---|---|---:|---:|---|
| Marked | 3, 8, 19, 35 | 0 | +1 | \(5x\) |
| Companion | 4, 8, 18, 34 | 0 | −1 | strictly negative |

At \(x=0\), the squared side lengths are 13 and approximately 12.96807. They are distinct. As x increases, the negative and positive groups go from counts 2 and 0 to counts 1 and 1. At the crossing one root is on the sign boundary. There is no birth, merger or tangency of the roots.

### How the complete count was checked

The included programs use rational arithmetic for the polygon counts and integer intervals for the continuous crossing. This is a reproducible computer-assisted check. It has not been formally verified.

* **At zero.** Enumerate the nondecreasing lists of four candidate edge indices in traversal order. Two adjacent vertices may share an edge. Three vertices on one straight line are impossible. Two rays from one corner cannot carry all four vertices. Each ray would contain two, a diagonal pair would straddle the other line, and side pairs would require parallel lines.
* **Linear system.** After choosing the first two edge parameters, the other points are forced by \(C=B+i(B-A)\) and \(D=A+i(B-A)\). Membership on their supporting lines gives two affine equations. Check all parameter ranges and order by exact arithmetic. A singular consistent line of solutions is tested against the closed parameter box. Edge-endpoint hits and unresolved singular cases stop the program. All reported contacts are in edge interiors.
* **Whole interval.** The independent check in slab.py starts from the enumerated zero configuration. Edges whose endpoints never move retain their mutual solutions. For tuples involving a moving edge it bounds completed corners by coordinate intervals, then forms the four original real equations in the four edge parameters. For determinant \(d\) and Cramer numerator \(n_j\), every solution has \(n_j=d\,t_j\), even at a singular matrix. An interval disjoint from all such products for \(0\le t_j\le1\) rules out the tuple. Of 243 moving systems reaching this stage, only the two listed remain. Their determinants are bounded away from zero, their parameters are strictly interior, and the companion's dot product is strictly negative. The arc is also checked for simplicity over the whole interval. Moving contacts do not pass an endpoint.
* **Winding and sign.** Walk the chord vectors from AC to BC and then BD along the polygon. Closing by the straight segment from BD to AC subtracts the final quarter turn. Count crossings of a ray using exact determinants. The local signs use the original four real equations with the oriented edge vectors as derivatives.

The crossing is certified only on the interval stated. The additional wider snapshots in crossing.py are individual tests. Treating a wider range at once by the same coarse intervals can leave undecided systems.

### Completing the curve and shrinking the pair

There is exactly one further square with a vertex on the open circular cap, even if the order restriction is removed. Here are the details.

If both an altered vertex \(P\) with \(|P|\le6\) and a cap vertex occur, the side \(\ell\) is at least \(58/\sqrt2\). An adjacent vertex on the cap would require \(\ell\ge58\), which puts the opposite vertex outside radius 64. Thus the opposite vertex must be on the cap and the two adjacent vertices are on the diameter arc. Their vertical displacements from P each have magnitude at most 12. Since the two sides are perpendicular and equal, this gives \(\ell\le12\sqrt2\), a contradiction.

With no altered vertex, the vertices belong to the ordinary lower half-disk boundary. At least two must lie on the diameter, since three on the circle determine the centered circumcircle and four points of a square cannot lie on one closed semicircle. The diameter vertices must be adjacent by the half-plane condition. This determines the unique large square with top vertices \((\pm64/\sqrt5,0)\) and lower vertices \((\pm64/\sqrt5,-128/\sqrt5)\). It is ordered and unaffected by the modification.

Now scale only the altered arc by \(\lambda>0\), keeping the outer diameter pieces horizontal, with \(0<\lambda\le1\). Every square confined to the diameter arc has side at most \(12\lambda\) by its vertical span. One vertex must be in the modified part, so all are within radius \((6+12\sqrt2)\lambda\). Rescaling therefore gives an exact bijection with the local solutions at scale one. The two local roots have the same signs at every positive scale. A common clock assigns the scaled piece a time interval proportional to \(\lambda\). The displacement from the unmodified diameter is at most \(12\lambda\). The limit is simple.

**The failure is explicit.** Choose \(x=2\cdot10^{-6}\). Each local disk-sign group contains one isolated root for every positive scale. Both roots disappear at zero size. The full curve still contains the unchanged large square. The observer approaches the boundary in this experiment, so the fixed-clearance estimate above is respected.

### Other exact counts

Four frozen integer arcs were tested. Each has the same outer cap. The sign in this table starts at the first visited vertex on the diameter. The extra turn count is defined in the next section. These counts exclude the one large square.

| Arc | Edges | Turns −1, signs + / − | Turns 0, signs + / − | Turns +1, signs + / − | Total |
|---|---:|---:|---:|---:|---:|
| k0q+1 | 49 | 0 / 0 | 2 / 2 | 0 / 0 | 4 |
| k0q−1 | 49 | 0 / 0 | 1 / 1 | 0 / 0 | 2 |
| k1q+1 | 109 | 10 / 10 | 48 / 48 | 2 / 2 | 120 |
| k1q−1 | 109 | 9 / 9 | 48 / 48 | 3 / 3 | 120 |

These are deterministic tests. The same construction supplied all four arcs, so the rows give no statistical estimate for arbitrary curves.
