# A123 · Detecting large squares from one side length

Status: Proof draft

A single length separates a cyclic square count from a noncyclic one. The input uses just three points on the original Jordan curve and the fourth corner **strictly outside**. There is no need to assume that the curve is square-free. The result uses the size calculation of [L141](smallturn.md) and the exterior lifts of [L145](mixedpair.md).

## 1. The test

Let $\Gamma$ be a positively oriented Jordan curve, $\delta$ its signed distance, positive inside. Choose an interior point $o$ at distance $b$ from the curve. Fix
$$
                    0<\ell<\sqrt2\,b .
$$
If there is a square at this length we already have a size witness. Otherwise take
$$
 z=\ell e^{i\theta},\qquad (Z_0,Z_1,Z_2,Z_3)=(A,B,C,D)
             =(A,A+z,A+(1+i)z,A+iz).
$$
Count $A,B,C\in\Gamma$ with $D$ strictly exterior, using the degree of
$$
       (-\delta(A),\delta(B),\delta(C))
       \quad\text{in }(\Re A,\Im A,\theta).                       \tag{1}
$$
The triangle locus is compact and separated from a fourth contact. All counts below use isolated parts of the zero set. In particular there is no genericity requirement.

At each of the three boundary poles $Z_i$ take the exterior angle defect $h_i=e_i^*(i+1,i-1)$ of L145, with subscripts modulo four. Explicitly, lift the argument of $(Z-Z_i)/(Z-o)$ on the closed exterior in the sphere minus the pole to a real function $\Lambda_i$. This domain is a punctured closed disk with the puncture on its boundary. Put
$$
  2\pi h_i=\Lambda_i(Z_{i-1})-\Lambda_i(Z_{i+1})
      +\operatorname{Arg}\frac{Z_{i-1}-o}{Z_{i+1}-o}-\pi/2.
$$
All four vertices have distance at least $b$ from $o$. Each pair of rays at $o$ has angle strictly less than $\pi$ by the diameter bound $\sqrt2\ell<2b$. The integers are locally constant by the disk lift argument in L145 §4.

Write $n_{uv}$ for (1) at $(h_0,h_1)\equiv(u,v)$ modulo two. For each integer $r$ let $P_r$ be the degree on $h_0+h_2=r$, and $Q_r$ the same degree weighted by $h_1$. A weight means summing the separate degrees times the indicated integer. Only finitely many occur.

**Size consequences.** Each of the following tests concerns squares of side strictly greater than $\ell$.

* If $n_{00}$ is even, a cyclic square exists, allowing either direction of traversal.
* If $n_{00}+n_{01}$ is odd, a noncyclic square exists.
* If any $P_r$ or $Q_r$ is nonzero, a square exists with unequal opposite sums as defined in §2.

The first two tests can succeed simultaneously, forcing two geometrically different squares. If there is no larger square, **all four entries are odd** and every $P_r,Q_r$ is zero. In particular at least four different triangles occur at this exact length.

## 2. What the entries measure

At an inscribed square of any size, use the interior defect $A_i$ of L145 at $Z_i$. This is the lifted angle from the next vertex to the preceding vertex about $Z_i$ on the closed interior disk minus the pole, less $\pi/2$, in turns. Write $m$ for the sum in laps of the four positive clock gaps in geometric order. It is $1$ for positive cyclic order, $3$ for negative cyclic order and $2$ for any other order. Define
$$
 R=A_0+A_2+m-2,\qquad S'=A_1+A_3+m-2.                          \tag{2}
$$
Here $S'$ is unrelated to the side count $S$ of L104. A cyclic relabeling by one place exchanges $R,S'$.

We have $\sum_i A_i=1-m$. To see this take times $t_i$ in a single lap and write $x_i=[t_i>t_{i+1}]$. The lift of the secant direction on $s<t<s+1$ increases by $\pi$ under $(s,t)\mapsto(t,s+1)$, as on the circle by deformation through positive Jordan traversals. Thus if $\beta_i$ is the lifted forward direction from $i$ to $i+1$, the lifted direction at $i$ toward $i-1$ is $\beta_{i-1}+\pi-2\pi x_{i-1}$. At fixed pole the difference of these directions equals the interior increment by following the boundary path avoiding the pole. Sum over the four poles and subtract $4\cdot\pi/2$. This proves the formula since $\sum x_i=m$. Consequently
$$
                        R+S'=m-3.
$$
Their parities differ exactly for noncyclic squares.

For the larger squares let $C$ be the mod-two orbit count with $R,S'$ both odd, and $J$ the mod-two orbit count in noncyclic order. Use the free cyclic quotient of [L142 §4](levelgap.md) for geometric counts. Then
$$
 \begin{aligned}
        n_{00}&=n_{11},\qquad \sum_{u,v}n_{uv}=0,\\
        C&\equiv1+n_{00},\qquad J\equiv n_{00}+n_{01}\pmod2 .
 \end{aligned}                                                     \tag{3}
$$
The first line holds over the integers. For the signed formulas choose a positive labeling of each larger square and write $\epsilon$ for the local degree of
$$
 (\delta(A),\delta(B),\delta(C),\delta(D))
 \quad\text{in }(\Re A,\Im A,\Re z,\Im z).
$$
Under a one-step rotation $\epsilon$ changes sign. Thus the following products do not depend on the labeling.
$$
 \begin{aligned}
 P_r/2 &=\sum_{\rm larger}\epsilon\big([R=r]-[S'=r]\big),\\
 Q_r   &=\sum_{\rm larger}\epsilon\big([R=r]S'-[S'=r]R\big).
 \end{aligned}                                                     \tag{4}
$$
For nonisolated squares take the signed sums by adding over the whole **labeled** locus and dividing by four. Equivalently if $R\ne S'$ select the two labelings with $R<S'$ and divide their sum by two. A small transverse perturbation on the quotient, lifted to the four sheets, verifies the divisibilities. When $R=S'$ both weights vanish.

## 3. The length cut

Pass to a sufficiently close smooth regular Jordan approximation with positive clock, for instance an interior conformal level. The signed distances converge uniformly on compact sets by convergence of the traces and stability of winding away from the trace. Counts at $\ell$ and counts of larger squares agree with those on the original curve by compactness and isolation. The strict clearance inequality persists. Interior and exterior disk lifts vary continuously locally in the poles and targets by disk charts along the approximation, as in L145. One may move the leaves of a collar by ambient homeomorphisms tending uniformly to the identity. For larger squares, take a compact range above the cut containing all such zeros and use degree stability on the labeled cover or the quotient. No condition is imposed on smaller squares on the original curve.

On the smooth approximation a sufficiently short right triangle on the curve is impossible. Otherwise its three times approach one time and its perpendicular sides approach a single tangent line. Vary the side length $\rho$ from a positive value below this threshold to $\ell$. Use the three equations of (1) with $-\delta(D)\ge0$. The labels extend across the fourth-contact face since the clearance calculation holds throughout the band.

The upper end degree for each selection equals **minus** the four-distance degree on the fourth-contact face for the same labels. Indeed orient the inverse curve of the three equations by placing the three outputs first, then the curve coordinate. The change of the indicator $[-\delta(D)>0]$ counts crossings of the fourth equation with the sign of the four-output degree. The two signed-distance negations cancel. A positive derivative of $\rho$ corresponds to a negative three-output sign on its slice, since deleting row four and column three in $(\Re A,\Im A,\rho,\theta)$ has negative cofactor. The lower end is empty. This proves the sign, also the convention of L141 §5. For arbitrary zeros isolate the selected compact part before perturbing the four equations slightly to be transverse, including at the length faces. Degree stability gives the same result.

## 4. Why the reference point cancels

At every inscribed square below $\ell$ on the smooth curve, define $h_i$ at all four vertices. We claim
$$
                  h_0+h_2=R,\qquad h_1+h_3=S'.                   \tag{5}
$$
The clock times may be far apart. The point $o$ lies outside the closed square since any point in it has a vertex within one circumradius, here strictly less than the clearance. Thus the directions of the four vertices about $o$ admit representatives $\phi_i$ in a single open semicircle. Write the continuous argument about $o$ along the traversal at $t_i$ as $\phi_i+2\pi k_i$.

Compute the exterior defect using the boundary path from $i+1$ to $i-1$ avoiding $i$. This same path computes the interior increment. To put a time $t_j$ in the lap after $t_i$ add $[t_j<t_i]$. Since the argument about $o$ gains one turn per lap,
$$
               h_i=A_i+x_i+x_{i-1}-1+k_{i+1}-k_{i-1}.
$$
The last two terms cancel in opposite sums, proving (5). In particular the right sides of (3) and (4) require no exterior lift at larger squares.

## 5. Rotation and the larger squares

Set $e_i=h_i\bmod2$ as a bit. At a small geometric square the four labelings give pairs $(e_i,e_{i+1})$ with alternating signs. The signed difference between the $00$ and $11$ entries is zero because
$$
 \sum_{i=0}^3(-1)^i\big((1-e_i)(1-e_{i+1})-e_i e_{i+1}\big)=0 .
$$
The total is also zero. Modulo two the multiplicity of $11$ is
$(e_0+e_2)(e_1+e_3)\equiv RS'$. The first row has parity $\sum_i e_i\equiv R+S'$. By (5) these detect precisely the two classes in (3) among smaller squares.

On the entire smooth approximation the orbit count is odd for the positive cyclic type with all interior defects zero and even for each other cyclic orbit of types by L142 §4. The odd type has $R=S'=-1$. Thus the total counts in the two classes are respectively one and zero modulo two. Subtract the smaller squares to get (3).

For the signed counts, the two even shifts at a small square have $h_0+h_2=R$ and their $h_1$ values add to $S'$. The odd shifts reverse the sign and exchange the roles. Thus the contributions to $P_r/2,Q_r$ are the negatives of the expressions in (4) summed over smaller squares. On the whole smooth curve each of those expressions sums to zero since it is a signed combination of full labeled type degrees, all zero by L142 §4. This proves (4). For nonisolated solutions separate the finitely many locally constant patterns on the compact zero set and use the same lifted perturbation as in §2.

## 6. Consequence for collapse

If a counterexample exists, each $0<\ell<\sqrt2 b$ gives at least one triangle with $h_0,h_1$ **both odd**. Its two open diagonals must meet the bounded interior. Indeed along any such segment contained in the closed exterior both angle changes, about the pole and about $o$, would be principal. This gives zero for the corresponding defect. In addition at least one of the two sides $CD,DA$ enters the interior since otherwise traveling from $C$ to $A$ via $D$ gives the principal right angle at $B$ and the principal change about $o$. For the last claim $o$ lies outside this square by the same clearance bound.

This holds at each length on the original curve, without choosing another contour. It does not exclude triangles with these properties on a wild curve. An independent proof of $S=D$ in [L104](route.md) is still open.

The [checker](../LENGTHBINS.md) computes both sides of (3) and (4) independently on polygons.
