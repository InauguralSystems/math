# A111 · Exterior sides through every interior point

Status: Proof draft

[A110](splitpole.md) reads the parities on a loop of diagonals. Here we recover them from **one type of exterior side**, with no prescribed time gap. The conclusion forces these sides to cover the entire open interior, even after fixing four angle readings.

## 1. Two tests on the same side

Suppose a positively traversed Jordan curve $\Gamma$ has no inscribed square in any order. Write $I$ for its interior, $K$ for the closed interior and $E$ for the open exterior. Use geometric counterclockwise order $U,P,Q,R$. For an arbitrary fixed $O\in I$ impose
$$
          U,P,Q\in\Gamma,\quad R\in E,\quad O\in(U,R).
$$
Here $(U,R)$ denotes the open straight segment. Use all three boundary clocks and a fourth variable $0<t<1$. Write $r_U$ for the mod-two degree of
$$
         Q=P+i(P-U),\qquad O=U+t(R-U),\qquad R:=U+i(P-U).
$$
The last formula defines $R$. The two complex equations give four real residuals. All counts below are degrees on isolating neighborhoods, so tangencies and nonisolated hits are allowed.

As in [A108](outside.md), for $T\in E\cup\Gamma$ use a continuous argument $\phi_T(Z)$ of $Z-T$ on $K\setminus\{T\}$. A closed disk chart gives such a lift. Write
$$
 e_T(X,Y)=\frac{\phi_T(Y)-\phi_T(X)-\operatorname{Arg}((Y-T)/(X-T))}{2\pi}
$$
with principal argument. Apply the following tests to each hit.
$$
 \begin{array}{c|c|c}
     \text{base}&\text{targets}&\text{pass condition}\\\hline
     R& U,P,Q & e_R(U,P)=e_R(P,Q)=0\\
     U& P,Q,O & e_U(P,Q)=e_U(P,O)=0
 \end{array}                                                     \tag{1}
$$
The first row uses the two windings of A110. In the second row the interior point $O$ supplies a definite lifted direction on the ray from $U$ to $R$. No path to $R$ in the exterior has to be chosen.

Recall the interior counts of [A81](route.md) with $R\in I$. The degrees $x_I,z_I,y_I$ prescribe the time gap on $UP,PQ,UQ$ respectively. A boundary vertex is good if its three lifted directions to the other corners fit in an interval of length less than $\pi$. Put $S=x_I[U,P\text{ good}]$ and $D=y_I[P\text{ bad}]$. Then for every $O\in I$,
$$
 \boxed{\quad r_U[\text{both pass}]=S,\qquad
       r_U[\text{one passes}]=D,\qquad
       r_U[\text{neither passes}]=0.\quad}                         \tag{2}
$$
Here one means exactly one. In fact the degree for **each individual four-tuple** in (1) is independent of $O$. Since $S+D=1$ modulo two by A81, one fixed tuple of odd degree works for every interior point. In particular if $D$ is odd, the same specific test can be required to fail everywhere.

## 2. A side containing the observer

For the proof call the four corners $A,B,C,H$ in counterclockwise order. First put $A,B,C$ on the curve and $H$ strictly inside. Fix the ordinary angle tuple
$$
       e_A(B,C),\quad e_A(C,H),\quad e_B(C,H),\quad e_B(C,A).        \tag{3}
$$
For this tuple the degree imposing $O\in(B,A)$ equals the $x_I$ degree prescribing the gap $AB$.

Indeed let $p$ be the period-one traversal. Write $A=p(a), B=p(a+q)$ with $\eta\le q\le1-\eta$. In addition to the equation $C-B-i(B-A)=0$ impose
$$
          (1-s)p(a+v q)+s(A+v(B-A))=O,\qquad 0\le s,v\le1 .
$$
There are five variables including the time of $C$ and four real equations. The selected zeros are compact on the band. The gap excludes collapse, square exclusion keeps $H$ off the boundary, and the tuple is locally constant. The sum of boundary degrees is zero. One may perturb on an isolating neighborhood and count the ends of a compact regular one-manifold modulo two.

There are no hits at $s=0$ or $v=0,1$. At $q=\eta$ the deformation stays uniformly close to the curve for small $\eta$. At $q=1-\eta$ the degree in $(s,v)$ is one for every $a$. The long boundary arc closed by the straight return winds once about $O$, since the omitted short arc and chord lie in a small ball about $A$ missing $O$. Thus this face contributes the prescribed gap degree. To see the product rule, first perturb the triangle residual in the two free clocks to have isolated regular zeros on the face neighborhood. The fiber boundary exclusions are uniform, and every such zero gets weight one.

At $s=1$ we count the stated segment. This includes all its hits for small $\eta$ since the length is at least $\operatorname{dist}(O,\Gamma)$. The claim follows.

## 3. Replacing the direction to a boundary endpoint

On these segment hits put
$$
       n=e_B(C,O)-e_B(C,A)=\frac{\phi_B(O)-\phi_B(A)}{2\pi}.
$$
The rays coincide geometrically but can differ by full turns in the lift. **For each fixed tuple (3) and each fixed nonzero $n$, the segment degree is zero.**

Indeed $B$ cannot be supported, since a supporting half-plane would give one angular branch on the entire disk. Split the count by the component containing $B$ in the open set of curve points off the convex hull boundary. These components give a disjoint open cover of the compact selected hits. Hence only finitely many occur, and each part is also relatively closed.

For one component choose an extreme point $Y$ of the convex hull outside its closure. There are at least three extreme points, all on the curve, and the closure contains at most its two supported endpoints as extreme points. Move $O$ along an interior path tending to $Y$, using a disk chart. On each compact initial part the selected degree in this component is unchanged. The observer has positive clearance there, and $B$ cannot leave the component while $n$ stays nonzero.

If hits survived arbitrarily far along the path, a subsequence would give
$$
            Y=(1-t_*)B_*+t_*A_*,\qquad B_*\ne Y .
$$
Extremality forces $t_*=1$ and $A_*=Y$. Now $O$ and $A$ approach the same point away from $B$, so their lifted difference tends to zero. To see continuity, measure it along the image of a straight segment in a closed disk chart. These paths shrink to $Y$. This contradicts the fixed nonzero $n$.

Consequently replacing $e_B(C,A)$ by $e_B(C,O)$ in (3) preserves the degree for each prescribed tuple. For a fixed observer only finitely many integer readings occur on the compact hit set. Fixing the modified tuple and $n$ also fixes the ordinary tuple. Thus all discarded terms vanish in either grouping.

## 4. Transferring the modified tuple to the exterior

Keep $B,C$ on the curve and impose
$$
     A=B+i(C-B),\qquad H=C+i(C-B),\qquad O=B+t(A-B).
$$
Use the two clocks and $0\le t\le1$. On the observer equation restrict to
$$
                 f=\min(-\delta(A),\delta(H))\ge0 ,
$$
where signed distance is positive inside. The selected set is compact. Neither $B$ nor $A$ can equal $O$, and collapse is impossible. The modified tuple
$$
       e_A(B,C),\quad e_A(C,H),\quad e_B(C,H),\quad e_B(C,O)        \tag{4}
$$
is defined on this entire set. To see local constancy as $A$ reaches the boundary, measure each change of argument along a chord in a Jordan disk chart. Its open part is interior and the limiting path misses the pole. The principal angles stay fixed throughout. This reasoning also justifies the other uses of local constancy above.

On the part with fixed tuple the degrees of the two faces $f=0$ agree. Here is a direct degree argument. Retain the two observer residuals and take $f$ as the third residual. Cut $f$ off to a negative constant outside a neighborhood of the selected set, with transition on observer zeros only where $f<0$. Such a cutoff exists since the fixed tuple separates compact parts of the observer zeros with $f\ge0$. The total degree is zero by deforming the scalar to a negative constant. There is no observer zero at $t=0$, and at $t=1$ any observer zero has $A=O$ and $f<0$.

The faces are disjoint by square exclusion. Near either face the scalar tests just one boundary contact. Replacing it by a clock matching that corner to $p$ gives the same mod-two degree. In a Jordan chart the tangential coordinate solves for the new clock with local degree one and the normal coordinate tests the side. Applying the chart to both points preserves intersection with the diagonal. This argument applies on isolating neighborhoods by excision or small perturbation there.

* At $A\in\Gamma$, $H\in I$, solving for $A$ instead of $C$ changes the triangle equation only by a nonzero complex factor. In the observer residual one may interpolate between the computed and matched $A$ since they agree on triangle zeros. Sections 2 and 3 identify this degree with $x_I$ at (3).
* At $H\in\Gamma$, $A\in E$, set $(U,P,Q,R)=(B,C,H,A)$. This is precisely the exterior side incidence, and (4) becomes the tuple in (1).

This face comparison alone needs only the absence of an inscribed square with $O$ on the tested side. The preceding two sections use square exclusion over the whole deformation.

## 5. Reading the parities

On the interior face the first two entries of (3) vanish together exactly when $A$ is good. The last two do so exactly when $B$ is good. This follows because the three physical rays at each apex occupy a right angle. Thus the first count is $S$. On the support loop for $x_I$ at least one prescribed endpoint is supported and therefore good. This gives zero for the last count. The middle count is
$$
  x_I[U\text{ bad}]+x_I[P\text{ bad}]
   =z_I[P\text{ bad}]+x_I[P\text{ bad}]=y_I[P\text{ bad}]=D
$$
by the two transfers in A81 §2. This proves (2). The argument uses A81 directly. The comparison in A110 is independent. Neither proof gives the missing equality of $S$ and $D$.

## 6. The diagonal through the same observer

For comparison the total exterior incidence degree with $O\in(P,R)$ is **even**. Keep $U,Q$ on the curve, compute $P,R$ from that diagonal and use the observer residual
$$
               (1-t)P+tR-O,\qquad 0\le t\le1 .
$$
Impose $f=-\max(\delta(P),\delta(R))\ge0$. Both completed corners are in the closed exterior, so no endpoint of the segment or collapsed diagonal can give a hit. The two residual coordinates and $f$ are invariant under
$$
                  (U,Q,t)\longmapsto(Q,U,1-t).
$$
Off the collapsed diagonal this action is free. Work on the quotient near the compact selected zeros. The scalar deformation of §4 gives total mod-two degree zero there. On $f=0$ each orbit has exactly one representative with $P\in\Gamma$, $R\in E$. The local chart argument of §4 therefore gives the asserted degree. This uses only exclusion of inscribed squares whose diagonal contains $O$. It concerns incidence through $O$, a different constraint from the prescribed diagonal in A110.
