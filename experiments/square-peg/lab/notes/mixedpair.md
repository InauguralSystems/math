# A122 · Squares on two nested curves

Status: Proof draft

Suppose a Jordan curve $\Gamma$ has no inscribed square in any order. Take **any two disjoint nested Jordan curves** going once round a sufficiently thin annular neighborhood of $\Gamma$. Either curve may be $\Gamma$ itself. Count geometric squares with vertices on both curves. Then there are at least

* four with opposite sides on the two curves,
* two with opposite vertices on each curve,
* two with three vertices on the outer curve and one on the inner,
* four with three vertices on the inner curve and one on the outer.

This gives **twelve distinct squares**, without assuming transversality. The two counts of [L104](route.md) can be recovered separately on each pair. These statements are conditional. The side identity in §1 holds without square exclusion.

## 1. A test on a fixed pair

Write $O,I$ for the outer and inner curves, with positive period-one clocks. Use counterclockwise geometric order $A,B,C,D$. Take the Brouwer degree at zero in four clock variables in this order, with complex residuals
$$
 C-C_*,\quad D-D_*,\qquad C_*=B+i(B-A),\quad D_*=A+i(B-A).
$$
The domain is a four-torus. Distinct levels prevent collapse. The unrestricted degree is zero since the target is Euclidean. Degrees on isolated parts of the zero set are integers, including for nonisolated solutions.

Put $A,B$ on $O$ and $C,D$ on $I$. Cut the two forward gaps $AB,CD$ at $s,t\in(0,1)$ respectively, assuming no solution on either cut. Use $0$ below a cut and $1$ above it. Write $N_{ij}$ for the four degrees, with $AB$ indexing rows. Write $\delta_I$ for signed distance, positive inside. At gap $s$ on $O$ take
$$
 W_O=\operatorname{wind}_{a}\big(\delta_I(D_*),\delta_I(C_*)\big),
 \qquad A=O(a),\quad B=O(a+s).
$$
Define $W_I$ by exchanging the curves and using $t$. Then
$$
 N_{10}+N_{11}=W_O,\quad N_{01}+N_{11}=W_I,\quad
 N_{11}-N_{00}=W_O+W_I.                                      \tag{1}
$$

Indeed, eliminating the last two clocks gives the degree of $(\delta_I(D_*),\delta_I(C_*))$ in $(a,g)$ with $B=O(a+g)$. To check the sign, first take $I$ smooth. In each output plane use positive tangent then inward normal. The two tangent rows, first and third, eliminate columns three and four positively apart from a permutation of sign $-1$. The normal residuals give $-\delta_I(C_*),-\delta_I(D_*)$ at the projected foot points. Swapping their order absorbs the minus sign. Equivalently, use tubular coordinates near the hits and the product rule for degree. Uniform smooth approximation with positive clocks preserves both degrees by isolation and convergence of the signed distances.

On $s\le g\le1$ the lower edge has positive $a$ orientation. The upper edge has both distances negative. Boundary winding gives the row formula. Rotating labels by two preserves both orientations and gives the column formula. The third identity follows by the zero total.

## 2. Which gap is short

Now impose square exclusion on $\Gamma$. Choose a product collar with phase $\alpha$ in laps, equal to the positive clock on $\Gamma$. We can take the interior half from a Riemann map extended by Carathéodory and attach the exterior half by Jordan–Schoenflies. Take the collar so thin that the phases of any square with all vertices in it lie in one interval shorter than $1/8$. Otherwise a compact limit gives a square on $\Gamma$ or four coincident points with phases failing to cluster.

For two vertices $X,Y$ on one of the two curves, follow its positive arc from $X$ to $Y$. Round the increment of a lift of $\alpha$ to the nearest integer. This integer is locally constant on the solutions. Call readings $0,1$ short and long. A general traversal may backtrack in phase, so other integers are allowed. On the conformal levels these readings agree with cutting clock gaps at $1/2$. They also agree for uniformly close parametrizations, by taking a phase lift uniformly close to the clock.

Choose two fixed smooth interior conformal levels near $\Gamma$ within this collar. Require the proposed pair to lie in a still thinner collar outside both fixed levels. Slide the proposed pair to the fixed pair, keeping it disjoint and nested. Indeed the four curves in order can be made leaves of one topological annulus by the planar annulus theorem. Match the positive boundary clocks on successive annuli by interpolating increasing lifts. Interpolating the two leaf coordinates preserves their strict order. On the compact slide there is no collapse and the readings are locally constant. Hence every selected degree agrees with that on the fixed pair. In particular all degrees with other integer readings vanish.

For the final comparison keep the outer smooth level fixed and let the inner smooth level increase to it. At a collapse both clocks approach the same point of the regular limiting curve, and every same-level secant approaches the tangent line, by uniform $C^1$ regularity. This has three consequences.

* With $A,B$ outer and $C,D$ inner, only $01$ can collapse. A long $AB$ would tend in direction to the negative tangent, so $D_*-A=i(B-A)$ would point outwards. Signed distance to the outer level would be negative at $D_*$ for all sufficiently small such squares. Thus $AB$ is short. The opposite vector $D-C$ then forces $CD$ long.
* With $A,C$ outer and $B,D$ inner, collapse would require perpendicular diagonals both approaching the tangent line.
* With $A,B,C$ on either curve and $D$ on the other, the same problem occurs for $AB$ and $BC$.

It follows by compactness and degree homotopy that in all the protected classes the count equals the count of noncollapsed squares on the common smooth curve with the same readings. One can excise a uniform neighborhood of the collapsed diagonal for these classes. No such excision is asserted for $01$ in the first assignment.

## 3. The signed tables

On the common level start the chronological reading after the unique long gap and name the first vertex $A$. Use [L83 §4](orders.md) with its chronological domain orientation.
$$
\begin{array}{c|rrrrrr}
 &ABCD&ABDC&ACBD&ACDB&ADBC&ADCB\\\hline
 \text{degree}&P_0&u&v&w&q&N
\end{array}
$$
We take the levels sufficiently close for that result. Thus $P_0$ is odd, $N$ even and $v-q+w-u=0$. The last entry $N$ has no subscripts.

For the second assignment write $K_{ij}$ with the readings of $AC,BD$ in that order. To go from chronological to geometric clock order multiply by the sign of the displayed permutation. Each subsequent cyclic relabeling reverses this sign. The change of residuals is invertible complex linear and preserves real orientation. For each labeling the reading is one precisely when the second vertex precedes the first. Summing the four labelings gives the following coefficients of the six degrees.
$$
\begin{array}{c|rrrrrr}
 &P_0&u&v&w&q&N\\\hline
 N_{00}&2&0&-2& 2&0&0\\
 N_{11}&0&0& 2&-2&0&2\\
 N_{10}&-1&0&0&0&0&-1\\
 K_{00}&1&-1&-1&-1&-1&1
\end{array}
$$
For example $ACBD$ has two $00$ side labelings of sign $-1$ and two $11$ of sign $+1$. Exactly one labeling has both diagonal readings zero. The table uses degree on whole order classes and requires no transversality.

Subtraction from zero gives $N_{01}=N_{10}=-P_0-N$, including any contribution near collapse. Rotation by two flips both diagonal readings and preserves sign. The diagonal total vanishes, giving
$$
 K_{00}=K_{11}=-K_{10}=-K_{01}=P_0+N-2(v+w).
$$
For either three-vertex assignment, the sum with $AB$ long at the common level is the identical four-clock sum $N_{10}+N_{11}=-P_0+N+2(v-w)$. The short sum is its negative.

Both off-diagonal side entries are odd. Exactly one of the two equal-reading entries is $2$ modulo four since their halves sum to $P_0+N$. The long-long half has parity $v+w\equiv q-u=M_y$ modulo two in L83's notation. This last count uses **one chronological order**. The bad-angle count of L104 uses both orders.

There is one compatible labeling per geometric square in the side and each three-vertex assignment. Each diagonal square has two, related by rotation by two. Thus the four odd diagonal entries force at least two distinct squares. The three nonzero side entries and the two nonzero rows for each three-vertex assignment give the other seven. A side entry of magnitude at least two requires at least two squares if transverse. The four assignments are disjoint as geometric sets.

## 4. Separating squares by an exterior angle

The first count improves to **four** and the last to **four** using a lift on the other side of the inner curve. This will require no regularity of the mixed solutions.

Use subscripts $0,1,2,3$ cyclically for the corners $Z_i=A,B,C,D$. At a vertex on the outer curve use the defect $e_i(j,k)$ from the interior lift. It is the change of real argument from $Z_j$ to $Z_k$ about $Z_i$ on the closed disk punctured at $Z_i$, minus the principal change, in turns. Put
$$
 A_i=e_i(i+1,i-1),\qquad B_i=e_i(i+1,i+2).
$$

For the inner curve choose $o$ in the interior of $\Gamma$ away from the closed collar. Shrink the wider collar before choosing the comparison levels so that all four directions from $o$ to every square in the collar lie in an arc shorter than a quarter turn. This is possible by compactness as in §2. On the closed exterior of the inner curve on the sphere, punctured at $Z_i$, lift the argument of $(Z-Z_i)/(Z-o)$ to a real function $\Lambda_i$. The quotient equals one at infinity. Put
$$
 2\pi e_i^*(j,k)=\Lambda_i(Z_k)-\Lambda_i(Z_j)
     +\operatorname{Arg}\frac{Z_k-o}{Z_j-o}
     -\operatorname{Arg}\frac{Z_k-Z_i}{Z_j-Z_i}.
$$
Use stars likewise on $A_i,B_i$. This integer amounts to choosing an exterior path whose change of angle about $o$ is principal, by adding or removing whole laps. The closed disk with one boundary point removed is contractible, so the lift exists. Both kinds of defects vary locally constantly on the solutions through disjoint motion and up to noncollapsed coalescence. Indeed transport a disk chart with the annulus, rotate to fix the preimage of the pole and lift continuously along chords in the parameter disk. Both principal changes stay off their cuts.

At the common smooth level let $t_i$ be the times lifted to the short chronological interval. Then
$$
 e_i^*(j,k)=e_i(j,k)+[t_j<t_i]-[t_k<t_i].
$$
Compute the two changes on the boundary path from $j$ to $k$ avoiding $i$. To put the two times in the lap following $t_i$, add one to each time below $t_i$. Each added lap contributes one positive turn about $o$. On the original short time interval the lift about $o$ gives principal changes. For this last detail choose the levels sufficiently close that the entire interval lies in a small neighborhood in the plane, using uniform convergence of the traversals and uniform clustering of square times.

Write $x_i=[t_i>t_{i+1}]$, $z_i=[t_i>t_{i+2}]$, and $m=\sum_i x_i$. We obtain
$$
 A_i^*=A_i+x_i+x_{i-1}-1,\qquad B_i^*=B_i+x_i-z_i.             \tag{2}
$$

**Opposite sides.** Separate each of $00,11$ by $B_0+B_2^*$ modulo two. At the common level a two-step rotation preserves the class and sign but flips this parity. Indeed the sum of the two readings modulo two is $x_0+x_2+z_0+z_2=1$, since $x_0=x_2$ and $z_0+z_2=1$. Thus the two restricted degrees equal half the corresponding entry. One equal-reading class therefore gives two distinct squares even without transversality. The two unequal-reading classes still give one each.

**Three inner vertices.** With $A,B,C$ inner keep $(A_0^*,A_1^*)$ modulo two. At the common level put $h_i=A_i^*\bmod2$ at all four vertices. A geometric orbit contributes the four successive pairs $(h_i,h_{i+1})$. By (2), over $\mathbb F_2$ put
$$
 a=h_0+h_2=A_0+A_2+m,\qquad b=h_1+h_3=A_1+A_3+m.
$$
The multiplicities modulo two are
$$
 n_{00}=n_{11}=ab,\qquad n_{01}=n_{10}=a+b+ab.
$$
For instance $n_{11}=\sum_i h_i h_{i+1}=ab$. Complementing the appropriate factors gives the other three. The right sides depend only on the cyclic type with its interior defects. Indeed $m$ is the sum of the four positive geometric gaps in laps, independent of the chronological cut. Exchanging $a,b$ has no effect.

By the quotient count of [L142 §4](levelgap.md) only the positively ordered type with all interior defects zero has odd orbit count. To recall the argument, deform the smooth level through regular embeddings to a noncircular ellipse. Compactness excludes collapse by the tangent test. Cyclic order and interior defects persist on the zeros. Count modulo two on the free cyclic quotient, where the four signed distances of the vertices form a section with coordinates permuted by rotation. The ellipse has one transverse orbit of the indicated type. The multiplicity calculation also applies to nonisolated zeros. Separate the compact parts with their locally constant label patterns up to rotation, perturb the quotient section to be transverse in these neighborhoods and lift it to all four sheets. On each sheet its mod-two degree agrees with the clock degree by tangent elimination as in §1.

For the odd type $m=1$ and $A_i=0$, so $a=b=1$. Thus **each of the four pairs has odd degree**. The sole outer vertex fixes the labeling, giving four different squares. Combining the assignments now gives $4+2+2+4=12$.


## 5. Recovering the two tests

For this section $D$ as a count means the parity from L104. At a vertex on $O$ lift the argument of points of the closed outer disk about that vertex, omitting the vertex. Call it good if the arguments of the three other corners span less than $\pi$. Use the outer labels of [A119 §1](levelgap.md)
$$
 L=(e_A(B,D),e_A(B,C),e_B(C,A),e_B(C,D)).
$$
These are $A_0,B_0,A_1,B_1$ from §4. The labels vanish together exactly when both $A,B$ are good. The rays occupy a geometric right angle and the differences are never antipodal. These tests persist under the disjoint slide, by transporting a disk chart with the annulus and lifting with the moving pole fixed in the chart. The chart extends over the inner disk by Schoenflies.

Write $N^L$ for side degrees with these labels. Write $T$ for the four-clock degree with $A,B,C$ on $O$ and $D$ on $I$, restricted as indicated. Then modulo two
$$
\begin{aligned}
 S&\equiv N_{10}^{0}+N_{11}^{0}
   \equiv T[AB\text{ long},\,A,B\text{ good}],\\
 D&\equiv\sum_{L\ne0}(N_{10}^{L}+N_{11}^{L})
   \equiv T[AC\text{ long},\,B\text{ bad}].
\end{aligned}\tag{3}
$$
In using the side row, other $CD$ readings have degree zero even with labels, by the disjoint slide. For (3) compare both pairs to the same fixed pair by §2. We may therefore compute with $O=\Gamma$ and $I$ a very close inner conformal level.

**Three vertices on the outer curve.** Prescribe the gap $g$ of $AB$ or $AC$. Write $a$ for its starting time and $b$ for the free third time. Let $F$ be the complex residual of the third vertex, actual minus required, and $H$ signed distance to $I$ of the required fourth vertex. In the $AC$ case solve for $B_*=A+(1-i)(C-A)/2$ first. The change to these two complex residuals before eliminating the fourth time is invertible complex linear. Eliminating that time gives the degree of $(F,H)$ up to sign by the tangent and normal calculation of §1.

Use $1/2\le g\le1$. On $F=0,H\ge0$ retain the indicated good or bad test. Here all targets are in the closed outer disk and collapse is impossible since $I$ is a positive distance from $\Gamma$. The upper face is empty of such contacts. At the lower face, a triangle with its fourth vertex on $\Gamma$ would give a square on $\Gamma$. Thus the compact triangle locus there stays a positive distance from simultaneous contact. For $I$ sufficiently close, $H>0$ selects exactly the fourth vertices strictly inside $\Gamma$.

Consequently the degree modulo two on $F=H=0$ is the degree of $F$ at $g=1/2$ on the selected $H>0$ part. Indeed isolate the selected compact subset of $F=0,H\ge0$, then perturb the equations to regular ones. The resulting compact curves $F=0,H\ge0$ have ends only on those two faces, namely $H=0$ and $g=1/2$. Counting ends proves the assertion. The lower counts are exactly $S,D$ by the loop homotopy of [L104 §1](route.md), with $A,B,C,D$ in the roles $U,P,Q,R$.

**Two vertices on each side.** In the elimination of §1 keep the labels on $\delta_I(C_*)=0,\delta_I(D_*)\ge0$. They are defined on that entire compact set. Apply the same boundary argument with $F=\delta_I(C_*)$, $H=\delta_I(D_*)$. The lower face now counts entries of $C_*$ into $I$ with $D_*$ inside $I$. Moving $I$ out to $\Gamma$ preserves each of these counts by isolation at this fixed gap. More explicitly, use the free boundary time of $C$ and the equation $C-C_*=0$ instead of signed distance. These have equal degree modulo two by the crossing calculation of [L83 §2](orders.md). The equation varies continuously up to the limiting traversal and no simultaneous contact occurs. On $\Gamma$ the zero label selects exactly $S$. The remaining labels select $D$ by the same-side and three-gap identities of [L104 §2](route.md).

## 6. What remains

For a counterexample, every nested pair sufficiently far into the collar must pass all four tests, including the two readings of (3). All of the mixed squares must shrink as the collar shrinks, by the same compactness argument as in §2. Separation only bounds their size from below on a **fixed** pair. We have no independent proof of $S=D$ for an arbitrary Jordan curve.

The [polygon checker](../MIXEDPAIR.md) verifies (1) on finite inputs. Its angle counts need not agree across assignments on such inputs. The annulus here is a topological collar with no radius constraint. This argument makes no claim about the round annulus bound in Matschke's Theorem 1.3.
